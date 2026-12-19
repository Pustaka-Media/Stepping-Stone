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
<p><strong>Brief:</strong> Subbab ini memodelkan biaya rata-rata sebagai fungsi nonlinier kuantitas produksi dan menentukan titik minimumnya, lalu membandingkannya dengan solusi saat kapasitas dibatasi.</p>
<h4>Tujuan</h4>
<p>Menentukan minimum fungsi biaya rata-rata dengan turunan, memeriksa bahwa titik tersebut merupakan minimum, serta menjelaskan pengaruh kendala kapasitas terhadap solusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi biaya rata-rata $AC(q)=800/q+20+0.5q$ untuk $q>0$ dan kelengkungan fungsinya.</li><li>Penentuan kuantitas optimal tanpa kendala: $q^*=40$, $AC^*=60$, dan biaya total $C^*=2400$.</li><li>Perubahan solusi ketika kapasitas dibatasi oleh $q\leq35$: kendala aktif pada $q=35$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan kuantitas produksi positif. $AC(q)$ adalah biaya rata-rata per unit, sedangkan biaya total ditulis $C(q)=q\,AC(q)=800+20q+0.5q^2$. Minimum tak terkendala adalah kuantitas yang meminimumkan $AC(q)$ pada domain $q>0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan fungsi biaya rata-rata: $AC'(q)=-800/q^2+0.5$. Syarat stasioner $AC'(q)=0$ memberi $q^2=1600$, sehingga, karena $q>0$, diperoleh $q^*=40$. Turunan kedua $AC''(q)=1600/q^3>0$ untuk seluruh $q>0$, maka titik tersebut merupakan minimum. Substitusi menghasilkan $AC(40)=20+20+20=60$ dan $C(40)=40(60)=2400$. Dengan kendala $q\leq35$, turunan $AC'(q)<0$ untuk $0<q<40$; karena itu biaya rata-rata terus menurun hingga batas kapasitas, sehingga kendala aktif pada $q=35$. Nilainya $AC(35)=845/14$ dan $C(35)=4225/2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk fungsi yang diberikan, titik minimum tak terkendala adalah $q^*=40$, dengan $AC^*=60$ dan $C^*=2400$. Jika $q\leq35$, solusi menjadi $q=35$ dengan $AC=845/14$.</li><li>Latihan: Tentukan apakah kapasitas $q\leq35$ aktif pada solusi minimum biaya rata-rata, lalu hitung biaya total di solusi tersebut. Kunci: Kendala aktif karena $AC'(q)<0$ pada $0<q\leq35$; $q=35$ dan $C(35)=4225/2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada optimasi satu variabel, fungsi biaya yang ditetapkan, pemeriksaan minimum melalui turunan kedua, dan kendala kapasitas tunggal. Metode numerik serta kendala lain tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pembuka seri Optimasi Nonlinier ke Subbab berikutnya pada Bab 1; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pengantar pemrograman nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan domain $q>0$ saat menyelesaikan persamaan stasioner; menyimpulkan minimum hanya dari turunan pertama tanpa memeriksa turunan kedua; menyamakan biaya rata-rata dengan biaya total; atau menganggap solusi tak terkendala $q=40$ tetap layak ketika kapasitas dibatasi hingga $q\leq35$.</p>
</details>

<details><summary><h3>B. Contoh fungsi biaya</h3></summary>
<p><strong>Brief:</strong> Memodelkan biaya rata-rata sebagai fungsi nonlinier keluaran, menentukan minimumnya tanpa kendala kapasitas, lalu menilai pengaruh kapasitas $q\leq35$.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menurunkan fungsi biaya rata-rata, menghitung keluaran yang meminimalkannya, mengaitkan biaya rata-rata dengan biaya total, dan mengidentifikasi kendala kapasitas aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi biaya rata-rata $AC(q)=\frac{800}{q}+20+0.5q$ untuk $q>0$.</li><li>Penentuan titik minimum melalui turunan pertama dan pemeriksaan turunan kedua.</li><li>Perbandingan solusi tanpa kendala dengan solusi saat kapasitas membatasi keluaran pada $q\leq35$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan tingkat keluaran positif; $AC(q)$ adalah biaya rata-rata per unit keluaran. Biaya total didefinisikan sebagai $C(q)=q\,AC(q)=800+20q+0.5q^2$. Pada kasus berkendala kapasitas, himpunan layak memenuhi $0&lt;q\leq35$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan pertama ialah $AC'(q)=-\frac{800}{q^2}+0.5$. Persamaan stasioner $AC'(q)=0$ memberi $q^2=1600$, sehingga, karena $q&gt;0$, diperoleh $q^*=40$. Turunan kedua $AC''(q)=\frac{1600}{q^3}&gt;0$ untuk $q&gt;0$, maka titik tersebut merupakan minimum. Substitusi menghasilkan $AC(40)=20+20+20=60$ dan $C(40)=40(60)=2400$. Dengan kapasitas $q\leq35$, turunan $AC'(q)&lt;0$ pada $0&lt;q\leq35$; karena itu minimum layak terjadi di $q=35$, kendala kapasitas aktif. Nilainya $AC(35)=\frac{845}{14}$ dan $C(35)=\frac{4225}{2}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $AC(q)=\frac{800}{q}+20+0.5q$, tentukan keluaran yang meminimalkan biaya rata-rata tanpa kendala kapasitas. Hasilnya $q^*=40$, $AC^*=60$, dan $C^*=2400$.</li><li>Latihan: Tentukan keluaran yang meminimalkan biaya rata-rata jika $0&lt;q\leq35$, lalu periksa apakah kendala kapasitas aktif. Kunci: $q=35$; kendala aktif; $AC(35)=\frac{845}{14}$ dan $C(35)=\frac{4225}{2}$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada optimasi satu variabel untuk fungsi biaya yang ditetapkan, pemeriksaan minimum dengan turunan, dan kendala kapasitas tunggal. Tidak mencakup model biaya dengan banyak keluaran, ketidakpastian, atau metode numerik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 1 ke Subbab berikutnya pada Bab 1; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pengantar pemrograman nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat $q&gt;0$, menerima semua akar persamaan turunan tanpa memeriksa kelayakan, menganggap titik stasioner otomatis minimum, atau menyatakan kapasitas tidak aktif tanpa membandingkan solusi tak berkendala dengan batas $q=35$.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa hasil optimasi nonlinier dengan menilai turunan, nilai minimum, dan konsistensi antara biaya rata-rata dengan biaya total; pemeriksaan juga mencakup kendala kapasitas.</p>
<h4>Tujuan</h4>
<p>Memvalidasi titik minimum fungsi biaya rata-rata melalui kondisi turunan dan substitusi, serta membedakan solusi tanpa kendala dari solusi dengan kapasitas produksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Memeriksa syarat stasioner dan kelengkungan fungsi biaya rata-rata.</li><li>Menguji konsistensi nilai minimum biaya rata-rata dan biaya total.</li><li>Memeriksa pengaruh kendala kapasitas terhadap solusi dan status kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya rata-rata dinyatakan dengan $AC(q)=800/q+20+0.5q$, untuk $q&gt;0$. Biaya totalnya adalah $C(q)=qAC(q)=800+20q+0.5q^2$. Tanpa kendala kapasitas, $q^*$ menyatakan kuantitas yang meminimumkan $AC(q)$. Pada kasus 1F, kapasitas diberlakukan sebagai $q\leq35$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan pertama ialah $AC'(q)=-800/q^2+0.5$ dan turunan kedua ialah $AC''(q)=1600/q^3&gt;0$. Persamaan $AC'(q)=0$ menghasilkan $q^*=40$; karena turunan kedua positif, titik tersebut adalah minimum. Substitusi memberi $AC(40)=60$ dan $C(40)=40\cdot60=2400$. Dengan kendala $q\leq35$, fungsi menurun pada $0&lt;q&lt;40$, sehingga solusi terkendala ialah $q=35$ dan kendalanya aktif. Pada titik itu, $AC(35)=845/14$ dan $C(35)=4225/2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Verifikasi minimum tak terkendala dengan $AC'(40)=0$, $AC''(40)=1/40&gt;0$, $AC(40)=60$, dan $C(40)=2400$. Untuk kapasitas $q\leq35$, solusi berpindah ke $q=35$ karena biaya rata-rata masih menurun hingga $q=40$; kendala kapasitas aktif.</li><li>Latihan: Hitung $AC'(35)$ dan tentukan apakah biaya rata-rata meningkat atau menurun di $q=35$. Kunci: $AC'(35)=-159/2450&lt;0$; biaya rata-rata masih menurun, sehingga kapasitas membatasi solusi dan aktif pada $q=35$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi analitis fungsi biaya yang diberikan dan kendala kapasitas tunggal $q\leq35$. Tidak mencakup estimasi parameter, ketidakpastian, atau algoritma numerik untuk optimasi nonlinier.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab sebelumnya pada Bab 1 dengan memeriksa hasil optimasi yang telah diperoleh, lalu mengarahkan pembahasan ke Subbab berikutnya pada Bab 1 melalui penilaian pengaruh kendala terhadap solusi. Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pengantar pemrograman nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap syarat $AC'(q)=0$ saja cukup tanpa memeriksa kelengkungan; menyamakan biaya rata-rata dengan biaya total; atau menggunakan solusi tak terkendala $q=40$ meskipun kapasitas membatasi produksi hingga $q=35$.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menutup pembahasan optimasi nonlinier dengan merangkum penentuan minimum fungsi biaya rata-rata dan dampak kendala kapasitas pada solusi.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat memeriksa minimum lokal dan global fungsi biaya rata-rata $AC(q)$, menghitung biaya total pada tingkat produksi optimal, serta menjelaskan pengaruh kendala kapasitas $q\leq 35$.</p>
<h4>Poin bahasan</h4>
<ul><li>Model biaya rata-rata $AC(q)=800/q+20+0.5q$, dengan domain $q>0$.</li><li>Minimum tanpa kendala: $q^*=40$, $AC^*=60$, dan biaya total $C^*=2400$.</li><li>Dengan kendala kapasitas $q\leq 35$, solusi berada pada batas aktif $q=35$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan jumlah produksi, $AC(q)$ biaya rata-rata per unit, dan $C(q)=qAC(q)=800+20q+0.5q^2$ biaya total. Minimum tanpa kendala dicapai pada titik stasioner yang memenuhi syarat orde pertama dan diperiksa melalui turunan kedua. Kendala kapasitas membatasi himpunan produksi layak menjadi $0<q\leq 35$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan pertama $AC'(q)=-800/q^2+0.5$. Persamaan $AC'(q)=0$ memberikan $q^2=1600$, sehingga, karena $q>0$, $q^*=40$. Turunan kedua $AC''(q)=1600/q^3>0$ untuk semua $q>0$, sehingga titik tersebut merupakan minimum global. Substitusi menghasilkan $AC(40)=20+20+20=60$ dan $C(40)=40(60)=2400$. Dengan kendala $q\leq35$, fungsi menurun pada $0<q<40$; karena itu minimum layak terjadi pada batas aktif $q=35$. Nilainya $AC(35)=845/14$ dan $C(35)=4225/2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Tanpa kendala kapasitas, biaya rata-rata minimum adalah $60$ pada $q=40$, dengan biaya total $2400$. Jika kapasitas dibatasi menjadi $35$, produksi optimal menjadi $35$ dan biaya rata-ratanya $845/14$.</li><li>Latihan: Jelaskan mengapa solusi dengan kapasitas $q\leq35$ berada pada batas kendala dan hitung biaya totalnya. Kunci: $AC'(q)<0$ untuk $0<q<35$, sehingga solusi adalah $q=35$; $C(35)=4225/2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada satu variabel, satu fungsi biaya rata-rata, dan kendala kapasitas tunggal. Tidak dibahas model biaya dengan beberapa variabel keputusan, kendala tambahan, atau algoritme numerik untuk pemrograman nonlinier.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum analisis fungsi dan pencarian titik optimum pada subbab sebelumnya di Bab 1, lalu menjadi pijakan untuk pembahasan penerapan kendala pada subbab berikutnya di Bab 1; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pengantar pemrograman nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan domain $q>0$, menganggap titik stasioner otomatis merupakan minimum tanpa memeriksa turunan kedua, atau menggunakan $q=40$ sebagai solusi setelah kapasitas dibatasi $q\leq35$. Biaya rata-rata dan biaya total juga tidak boleh dipertukarkan: $AC(40)=60$, sedangkan $C(40)=2400$.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemeriksaan titik kritis fungsi biaya rata-rata nonlinier melalui turunan pertama, turunan kedua, dan evaluasi nilai fungsi. Hasilnya menjadi acuan untuk menguji pengaruh kendala kapasitas pada Subbab 1.F.</p>
<h4>Tujuan</h4>
<p>Menentukan dan mengklasifikasikan titik kritis $AC(q)=800/q+20+0.5q$, untuk $q>0$, serta membedakan minimum biaya rata-rata dari biaya total pada tingkat produksi yang sama.</p>
<h4>Poin bahasan</h4>
<ul><li>Domain fungsi dan syarat titik kritis interior.</li><li>Penggunaan turunan pertama untuk mencari titik stasioner dan turunan kedua untuk mengklasifikasikannya.</li><li>Evaluasi biaya rata-rata dan biaya total pada titik minimum, serta kaitannya dengan kendala kapasitas di Subbab 1.F.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan jumlah produksi positif; $AC(q)$ adalah biaya rata-rata per unit. Biaya total didefinisikan sebagai $C(q)=qAC(q)=800+20q+0.5q^2$. Titik kritis interior adalah titik dalam domain dengan $AC'(q)=0$ atau turunan tidak terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $AC'(q)=-800/q^2+0.5$, lalu selesaikan $AC'(q)=0$, sehingga $q^2=1600$ dan, karena $q>0$, diperoleh $q^*=40$. Turunan kedua $AC''(q)=1600/q^3$ bernilai positif untuk semua $q>0$; maka $q^*=40$ adalah minimum. Nilainya $AC(40)=800/40+20+0.5(40)=60$, dan biaya totalnya $C(40)=40(60)=2400$. Untuk kendala kapasitas $q\leq35$ pada Subbab 1.F, titik $q=40$ tidak layak; karena $AC'(q)<0$ untuk $0<q<40$, minimum pada domain terkendala dicapai di batas $q=35$, sehingga kendala kapasitas aktif.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dari $AC'(q)=-800/q^2+0.5=0$ diperoleh $q^*=40$. Karena $AC''(40)=1>0$, titik tersebut minimum; $AC^*=60$ dan $C^*=2400$.</li><li>Latihan: Tentukan titik kritis dan klasifikasikan untuk fungsi biaya rata-rata yang diberikan. Kunci: $q^*=40$; minimum karena $AC''(40)=1>0$; $AC^*=60$; $C^*=2400$. Dengan kendala $q\leq35$ pada Subbab 1.F, solusi terkendala berada di $q=35$ dan kendala aktif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada satu variabel, domain $q>0$, serta pemeriksaan titik kritis dan dampak langsung kendala kapasitas. Pembahasan tidak mencakup sistem optimasi multivariabel, kondisi KKT, atau algoritme numerik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 1, yang memperkenalkan pemodelan fungsi biaya nonlinier, ke Subbab 1.F, yang menambahkan kendala kapasitas $q\leq35$ dan menguji solusi pada batas aktif $q=35$; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pengantar pemrograman nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat $q>0$ saat menyelesaikan persamaan turunan; menyimpulkan minimum hanya dari $AC'(q)=0$ tanpa memeriksa turunan kedua; menyamakan $AC^*$ dengan $C^*$; atau menggunakan titik tak terkendala $q=40$ sebagai solusi saat kapasitas membatasi produksi hingga $35$.</p>
</details>

<details><summary><h3>F. Uji kendala kapasitas q<=35 pada biaya rata-rata</h3></summary>
<p><strong>Brief:</strong> Uji dampak kendala kapasitas $q\leq 35$ terhadap minimisasi biaya rata-rata $AC(q)=800/q+20+0.5q$, dengan membedakan optimum tanpa kendala dan optimum terbatas.</p>
<h4>Tujuan</h4>
<p>Menentukan solusi biaya rata-rata minimum saat kapasitas membatasi produksi, mengidentifikasi kendala aktif, dan memeriksa kondisi optimalitas kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Model biaya rata-rata dan minimum tanpa kendala: $q^*=40$, $AC^*=60$, serta $C^*=q^*AC^*=2400$.</li><li>Kendala kapasitas $q\leq35$ dan dampaknya terhadap solusi minimum.</li><li>Uji kendala aktif melalui turunan dan kondisi KKT untuk satu kendala pertidaksamaan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q>0$ menyatakan jumlah produksi; $AC(q)=800/q+20+0.5q$ adalah biaya rata-rata; $C(q)=qAC(q)=800+20q+0.5q^2$ adalah biaya total. Kendala kapasitas ditulis $g(q)=q-35\leq0$. Tanpa kendala kapasitas, minimum terjadi pada $q^*=40$, dengan $AC^*=60$ dan $C^*=2400$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan biaya rata-rata ialah $AC'(q)=-800/q^2+0.5$ dan $AC''(q)=1600/q^3>0$ untuk $q>0$. Persamaan $AC'(q)=0$ memberi $q^2=1600$, sehingga $q^*=40$. Dengan kapasitas, daerah layak adalah $0<q\leq35$. Karena $AC'(q)<0$ pada daerah tersebut, $AC$ menurun hingga batas atas; maka $q_c^*=35$ dan kendala aktif, $g(35)=0$. Nilainya $AC(35)=800/35+20+0.5(35)=845/14$. Biaya total pada solusi terbatas adalah $C(35)=35(845/14)=2975/2$. Untuk pemeriksaan KKT, gunakan $L(q,\lambda)=AC(q)+\lambda(q-35)$, dengan $\lambda\geq0$. Pada $q=35$, syarat stasioner memberi $\lambda=-AC'(35)=15/98>0$; kelayakan primal, kelayakan dual, stasioneritas, dan komplementaritas terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Kapasitas mengurangi produksi optimal dari $40$ menjadi $35$. Biaya rata-rata minimum terbatas adalah $845/14$, sedangkan biaya total pada produksi tersebut adalah $2975/2$; keduanya berbeda dari nilai optimum tanpa kendala.</li><li>Latihan: Hitung selisih biaya rata-rata pada $q=35$ terhadap $AC^*=60$ dan tentukan tanda turunan di $q=35$. Kunci: $AC(35)-60=5/14$; $AC'(35)=-15/98<0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada satu variabel produksi, satu kendala kapasitas atas, dan fungsi biaya rata-rata yang diberikan. Tidak dibahas kendala lain, ketidakpastian parameter, atau metode numerik iteratif.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 1 ke Bab 2; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pengantar pemrograman nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $q=40$ sebagai solusi layak meskipun melampaui kapasitas; menyamakan biaya rata-rata $AC(35)$ dengan biaya total $C(35)$; menyatakan kendala tidak aktif ketika $q=35$; atau mengabaikan syarat $\lambda\geq0$ pada uji KKT.</p>
</details>

</details>

<details><summary><h2>Bab 2: Optimum tanpa kendala satu peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pencarian titik kritis $f'(x)=0$ dan klasifikasi dengan uji turunan kedua.</p>

<details><summary><h3>A. Titik kritis</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan pengertian titik kritis dan menguji kandidat optimum fungsi satu peubah tanpa kendala menggunakan turunan pertama dan turunan kedua.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan titik kritis fungsi terdiferensialkan, mengklasifikasikan titik stasioner melalui turunan kedua, dan membedakan syarat perlu dari kesimpulan tentang optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Titik kritis sebagai kandidat optimum lokal pada fungsi satu peubah.</li><li>Syarat stasioner $f'(x)=0$ dan klasifikasi menggunakan tanda $f''(x)$.</li><li>Keterbatasan uji turunan kedua serta perbedaan optimum lokal dan global.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f:\mathbb{R}\to\mathbb{R}$ yang terdiferensialkan, titik $x^\ast$ disebut titik stasioner jika $f'(x^\ast)=0$. Titik kritis adalah titik dalam domain tempat turunan pertama nol atau tidak ada. Jika $f''(x^\ast)>0$, titik stasioner merupakan minimum lokal ketat; jika $f''(x^\ast)<0$, titik tersebut merupakan maksimum lokal ketat. Jika $f''(x^\ast)=0$, uji turunan kedua tidak memberikan klasifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari dan mengklasifikasikan kandidat optimum, tentukan domain fungsi, hitung $f'(x)$, lalu selesaikan $f'(x)=0$ dan catat titik dalam domain tempat $f'(x)$ tidak ada. Untuk setiap kandidat $x^\ast$ dengan turunan kedua, hitung $f''(x^\ast)$. Tanda positif menunjukkan minimum lokal ketat, sedangkan tanda negatif menunjukkan maksimum lokal ketat. Tanda nol menuntut pemeriksaan lanjutan, misalnya perubahan tanda $f'(x)$ di sekitar kandidat. Prosedur ini menghasilkan klasifikasi lokal, bukan dengan sendirinya bukti optimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3-6x^2+9x+2$, diperoleh $f'(x)=3x^2-12x+9=3(x-1)(x-3)$, sehingga kandidatnya $x=1$ dan $x=3$. Karena $f''(x)=6x-12$, maka $f''(1)=-6<0$ dan $f(1)=6$ adalah maksimum lokal ketat; $f''(3)=6>0$ dan $f(3)=2$ adalah minimum lokal ketat.</li><li>Latihan: Tentukan dan klasifikasikan titik stasioner $g(x)=-2x^2+12x-10$. Kunci: $g'(x)=-4x+12=0$ memberi $x^\ast=3$; $g''(x)=-4<0$, sehingga maksimum lokal ketat terjadi pada $x=3$, dengan $g(3)=8$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada titik kritis fungsi satu peubah tanpa kendala dan klasifikasi lokal melalui turunan. Kendala seperti $x\leq 2.5$, termasuk pemeriksaan apakah kendala aktif atau tidak aktif, dibahas pada Subbab 2.E, bukan di sini.</p>
<h4>Keterkaitan</h4>
<p>Berangkat dari konsep fungsi, domain, dan turunan pada Bab 1, subbab ini membentuk dasar untuk analisis optimum satu peubah pada subbab berikutnya dalam Bab 2. Sumber: Nocedal &amp; Wright (2006), Bab 2 (kondisi optimalitas satu peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan setiap titik dengan $f'(x)=0$ sebagai optimum; mengabaikan titik dalam domain tempat turunan tidak ada; menganggap $f''(x^\ast)=0$ membuktikan tidak adanya optimum; serta menyimpulkan optimum global hanya dari uji turunan kedua.</p>
</details>

<details><summary><h3>B. Uji turunan kedua</h3></summary>
<p><strong>Brief:</strong> Uji turunan kedua mengklasifikasikan titik stasioner fungsi satu peubah sebagai minimum lokal, maksimum lokal, atau titik yang belum dapat diputuskan berdasarkan tanda turunan kedua.</p>
<h4>Tujuan</h4>
<p>Menentukan titik stasioner dengan menyelesaikan $f'(x)=0$, lalu menguji sifatnya menggunakan $f''(x)$. Membedakan syarat perlu orde pertama dari syarat cukup orde kedua.</p>
<h4>Poin bahasan</h4>
<ul><li>Titik stasioner fungsi terdiferensialkan dan pencarian akar $f'(x)=0$.</li><li>Klasifikasi titik stasioner ketika $f''(x)$ bernilai positif atau negatif.</li><li>Kasus $f''(x)=0$: uji turunan kedua tidak memberikan kesimpulan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik $x^\ast$ disebut titik stasioner jika $f'(x^\ast)=0$. Jika $f''(x^\ast)>0$, maka $x^\ast$ adalah minimum lokal ketat; jika $f''(x^\ast)<0$, maka $x^\ast$ adalah maksimum lokal ketat. Jika $f''(x^\ast)=0$, klasifikasi memerlukan analisis lain. Uji ini berlaku pada titik interior dengan turunan kedua yang ada di sekitar titik tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan $f'(x)=0$ untuk memperoleh kandidat $x^\ast$. Hitung $f''(x^\ast)$ untuk setiap kandidat. Tanda positif menunjukkan minimum lokal ketat, sedangkan tanda negatif menunjukkan maksimum lokal ketat. Jika nilainya nol, jangan simpulkan jenis ekstremum hanya dari uji ini; periksa perubahan tanda $f'(x)$ atau gunakan turunan berorde lebih tinggi. Kandidat stasioner bukan otomatis ekstremum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3-6x^2+9x+2$, diperoleh $f'(x)=3x^2-12x+9=3(x-1)(x-3)$ dan $f''(x)=6x-12$. Kandidatnya $x=1$ dan $x=3$. Karena $f''(1)=-6<0$, $x=1$ adalah maksimum lokal ketat dengan $f(1)=6$. Karena $f''(3)=6>0$, $x=3$ adalah minimum lokal ketat dengan $f(3)=2$.</li><li>Latihan: Klasifikasikan titik stasioner $g(x)=-2x^2+12x-10$. Kunci: $g'(x)=-4x+12=0$ memberi $x=3$; $g''(x)=-4<0$, sehingga $x=3$ adalah maksimum lokal ketat, dengan $g(3)=8$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas fungsi satu peubah tanpa kendala dan klasifikasi lokal pada titik stasioner interior. Tidak membahas optimasi berkendala, titik batas domain, maupun penentuan ekstremum global pada domain umum.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 2, yang mencari kandidat melalui syarat turunan pertama, ke Subbab berikutnya pada Bab 2, yang memperluas analisis optimum satu peubah; Sumber: Nocedal &amp; Wright (2006), Bab 2 (kondisi optimalitas satu peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap akar $f'(x)=0$ sebagai ekstremum; menyimpulkan minimum dari $f''(x)>0$ atau maksimum dari $f''(x)<0$ tanpa memastikan titik yang diuji memenuhi $f'(x^\ast)=0$; serta menganggap $f''(x^\ast)=0$ membuktikan tidak adanya ekstremum.</p>
</details>

<details><summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan syarat turunan pertama dan uji turunan kedua untuk menentukan serta mengklasifikasikan titik stasioner fungsi kubik dan kuadratik satu peubah tanpa kendala.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mencari titik stasioner dengan menyelesaikan $f'(x)=0$, menguji sifatnya menggunakan $f''(x)$, dan menghitung nilai fungsi pada titik tersebut.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencarian titik stasioner fungsi kubik dan kuadratik melalui persamaan turunan pertama.</li><li>Klasifikasi titik stasioner sebagai maksimum lokal atau minimum lokal menggunakan tanda turunan kedua.</li><li>Penentuan nilai fungsi pada titik stasioner serta interpretasi hasil dalam optimasi tanpa kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik stasioner $x^*$ memenuhi $f'(x^*)=0$. Jika $f''(x^*)<0$, titik tersebut merupakan maksimum lokal; jika $f''(x^*)>0$, titik tersebut merupakan minimum lokal. Jika $f''(x^*)=0$, uji turunan kedua tidak memberikan kesimpulan. Optimasi tanpa kendala dilakukan pada domain fungsi tanpa pembatas tambahan pada $x$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan $f'(x)$ dan selesaikan $f'(x)=0$ untuk memperoleh kandidat $x^*$. Hitung $f''(x^*)$ untuk mengklasifikasikan setiap kandidat, lalu evaluasi $f(x^*)$. Apabila $f''(x^*)=0$, diperlukan pemeriksaan lebih lanjut, misalnya perubahan tanda $f'(x)$ di sekitar kandidat. Klasifikasi lokal tidak dengan sendirinya membuktikan optimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3-6x^2+9x+2$, diperoleh $f'(x)=3x^2-12x+9=3(x-1)(x-3)$ dan $f''(x)=6x-12$. Titik stasionernya $x=1$ dan $x=3$. Karena $f''(1)=-6<0$, $x=1$ adalah maksimum lokal dengan $f(1)=6$. Karena $f''(3)=6>0$, $x=3$ adalah minimum lokal dengan $f(3)=2$.</li><li>Latihan: Untuk $h(x)=x^3-3x^2-9x+1$, tentukan titik stasioner, klasifikasikan, dan hitung nilai fungsinya. Kunci: $h'(x)=3(x+1)(x-3)$ dan $h''(x)=6x-6$. Pada $x=-1$, $h''(-1)=-12<0$, sehingga maksimum lokal bernilai $h(-1)=6$. Pada $x=3$, $h''(3)=12>0$, sehingga minimum lokal bernilai $h(3)=-26$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada fungsi terdiferensialkan satu peubah tanpa kendala, pencarian titik stasioner, dan klasifikasi lokal dengan turunan kedua. Kendala eksplisit, termasuk $x\leq 2.5$, tidak dianalisis dalam subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan syarat turunan pada fungsi konkret setelah pembahasan sebelumnya mengenai kondisi kandidat optimum; hasil klasifikasi menjadi dasar bagi subbab berikutnya untuk memperluas analisis optimum satu peubah. Menghubungkan Subbab sebelumnya pada Bab 2 ke Subbab berikutnya pada Bab 2; Sumber: Nocedal &amp; Wright (2006), Bab 2 (kondisi optimalitas satu peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap penyelesaian $f'(x)=0$ sebagai optimum tanpa klasifikasi; menyamakan tanda $f''(x^*)<0$ dengan minimum; mengabaikan kasus $f''(x^*)=0$; atau menyimpulkan optimum global hanya dari uji turunan kedua lokal.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa kandidat optimum fungsi satu peubah tanpa kendala dengan menguji turunan pertama dan turunan kedua, lalu membedakan ekstrem lokal dari ekstrem global.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memeriksa titik stasioner secara eksak, mengklasifikasikan maksimum atau minimum lokal menggunakan turunan kedua, dan menilai apakah kesimpulan lokal juga berlaku secara global.</p>
<h4>Poin bahasan</h4>
<ul><li>Menentukan kandidat optimum dengan menyelesaikan $f'(x)=0$.</li><li>Mengklasifikasikan titik stasioner melalui tanda $f''(x)$ dan memeriksa titik ketika uji tersebut tidak konklusif.</li><li>Membedakan optimalitas lokal dan global dengan mempertimbangkan perilaku fungsi di seluruh domain.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik $x^*$ disebut stasioner jika $f'(x^*)=0$. Jika $f''(x^*)<0$, titik tersebut merupakan maksimum lokal ketat; jika $f''(x^*)>0$, titik tersebut merupakan minimum lokal ketat. Jika $f''(x^*)=0$, uji turunan kedua tidak menentukan klasifikasi. Maksimum atau minimum global harus memenuhi perbandingan nilai fungsi terhadap semua titik dalam domain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan $f'(x)=0$ untuk memperoleh kandidat $x^*$. Hitung $f''(x^*)$: nilai negatif mengklasifikasikan maksimum lokal, sedangkan nilai positif mengklasifikasikan minimum lokal. Jika nilainya nol, gunakan analisis tanda $f'$ di sekitar kandidat atau turunan berorde lebih tinggi. Untuk klaim global, periksa perilaku fungsi pada seluruh domain; keberadaan titik stasioner saja tidak cukup.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3-6x^2+9x+2$, diperoleh $f'(x)=3x^2-12x+9=3(x-1)(x-3)$, sehingga kandidatnya $x=1$ dan $x=3$. Karena $f''(x)=6x-12$, maka $f''(1)=-6$ dan $f(1)=6$: maksimum lokal; $f''(3)=6$ dan $f(3)=2$: minimum lokal. Fungsi ini tidak memiliki maksimum atau minimum global pada $\mathbb{R}$ karena tidak terbatas ke atas maupun ke bawah.</li><li>Latihan: Periksa titik stasioner $g(x)=-2x^2+12x-10$ dan tentukan jenis ekstremnya. Kunci: $g'(x)=-4x+12=0$ menghasilkan $x=3$; $g''(x)=-4<0$, sehingga maksimum lokal sekaligus maksimum global, dengan $g(3)=8$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas fungsi terdiferensialkan satu peubah tanpa kendala. Kendala eksplisit, pemeriksaan keaktifan kendala, dan kondisi optimalitas pada batas tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 2 tentang pencarian kandidat optimum melalui kondisi orde pertama ke Subbab berikutnya pada Bab 2 tentang kendala eksplisit $x\leq 2.5$ dan pemeriksaan apakah kendala aktif atau tidak aktif; Sumber: Nocedal & Wright (2006), Bab 2 (kondisi optimalitas satu peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap solusi $f'(x)=0$ sebagai optimum; menyimpulkan jenis ekstrem ketika $f''(x^*)=0$; serta menyamakan ekstrem lokal dengan ekstrem global tanpa memeriksa domain dan perilaku fungsi.</p>
</details>

<details><summary><h3>E. Uji kendala batas x<=2,5 pada optimum satu peubah</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan titik stasioner tanpa kendala dari solusi optimum dengan kendala eksplisit $x\leq 2.5$. Kendala diuji melalui kelayakan titik dan perbandingan nilai fungsi di titik stasioner serta batas.</p>
<h4>Tujuan</h4>
<p>Menentukan titik stasioner dengan $f'(x)=0$, mengklasifikasikannya menggunakan $f''(x)$, lalu memeriksa apakah kendala $x\leq 2.5$ aktif atau tidak aktif pada solusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk fungsi kubik $f(x)=x^3-6x^2+9x+2$, turunan pertama adalah $f'(x)=3(x-1)(x-3)$ dan turunan kedua $f''(x)=6x-12$. Titik stasioner $x=1$ merupakan maksimum lokal karena $f''(1)=-6$, sedangkan $x=3$ merupakan minimum lokal karena $f''(3)=6$.</li><li>Kendala $x\leq 2.5$ membatasi himpunan layak menjadi $(-\infty,2.5]$. Titik stasioner yang tidak layak harus dikeluarkan; solusi pada batas dapat terjadi meskipun turunan pertama tidak nol.</li><li>Klasifikasi titik stasioner dan status kendala merupakan pemeriksaan terpisah: kendala tidak aktif jika solusi memenuhi $x<2.5$, dan aktif jika solusi memenuhi $x=2.5$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk memaksimumkan fungsi terdiferensialkan $g(x)$ dengan kendala $x\leq 2.5$, himpunan layak adalah $X=\{x\in\mathbb{R}:x\leq 2.5\}$. Titik stasioner memenuhi $g'(x)=0$. Kendala aktif pada solusi $x^*$ jika $x^*=2.5$; kendala tidak aktif jika $x^*<2.5$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $g'(x)$ dan selesaikan $g'(x)=0$; gunakan $g''(x)$ untuk mengklasifikasikan titik stasioner. Periksa kelayakan setiap titik terhadap $x\leq 2.5$. Untuk maksimum, bandingkan nilai fungsi pada titik stasioner yang layak dan titik batas $x=2.5$; pastikan pula perilaku fungsi pada ujung domain tak berbatas tidak menghasilkan nilai yang lebih besar. Jika pemenang memenuhi $x^*<2.5$, kendala tidak aktif; jika $x^*=2.5$, kendala aktif.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan $g(x)=-2x^2+12x-10$ dengan kendala $x\leq 2.5$. Turunannya $g'(x)=-4x+12$ dan $g''(x)=-4$. Titik stasioner tanpa kendala ialah $x=3$, dengan $g(3)=8$, tetapi titik itu tidak layak. Pada batas, $g(2.5)=-2(2.5)^2+12(2.5)-10=7.5$. Karena parabola cekung ke bawah dan $g'(x)>0$ untuk $x<3$, maksimum layak tercapai di $x^*=2.5$. Kendala aktif.</li><li>Latihan: Maksimumkan $f(x)=x^3-6x^2+9x+2$ dengan kendala $x\leq 2.5$. Tentukan titik stasioner yang layak, klasifikasikan menggunakan turunan kedua, lalu tentukan solusi maksimum dan status kendalanya. Kunci: Titik stasioner $x=1$ dan $x=3$; hanya $x=1$ yang layak. Karena $f''(1)=-6$, titik itu maksimum lokal. Nilai batas $f(2.5)=0.125$ dan $f(1)=6$; saat $x\to-\infty$, $f(x)\to-\infty$. Jadi maksimum global layak adalah $x^*=1$, dengan kendala tidak aktif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada optimasi satu peubah dengan satu kendala batas atas, $x\leq 2.5$. Fokusnya adalah uji turunan, kelayakan, perbandingan titik stasioner dengan batas, dan status aktif kendala; kendala majemuk serta metode optimasi berdimensi banyak tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 2, yang menguji optimum tanpa kendala melalui turunan pertama dan kedua, ke Bab 3, yang memperluas pemeriksaan optimum ketika kendala menjadi bagian eksplisit model; Sumber: Nocedal &amp; Wright (2006), Bab 2 (kondisi optimalitas satu peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap titik stasioner sebagai solusi kendala; menerima titik stasioner yang melanggar $x\leq 2.5$; menyimpulkan maksimum hanya dari tanda $g''(x)$ tanpa memeriksa batas; atau menyebut kendala aktif ketika solusi memenuhi $x<2.5$.</p>
</details>

</details>

<details><summary><h2>Bab 3: Optimum tanpa kendala dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas syarat stasioner ke gradien nol dan uji determinan matriks Hessian.</p>

<details><summary><h3>A. Turunan parsial nol</h3></summary>
<p><strong>Brief:</strong> Menentukan titik stasioner fungsi dua peubah melalui persamaan turunan parsial nol, lalu menggunakan determinan Hessian untuk mengklasifikasikannya.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung turunan parsial pertama, menyelesaikan sistem gradien nol, dan menerapkan uji determinan Hessian pada titik stasioner fungsi dua peubah.</p>
<h4>Poin bahasan</h4>
<ul><li>Gradien dan syarat perlu titik stasioner untuk fungsi terdiferensialkan pada domain terbuka.</li><li>Matriks Hessian dan determinan $D=f_{xx}f_{yy}-f_{xy}^2$.</li><li>Klasifikasi titik stasioner dengan uji Hessian serta keterbatasan uji ketika $D=0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f:\mathbb{R}^2\to\mathbb{R}$ yang memiliki turunan parsial kedua, gradiennya adalah $\nabla f=(f_x,f_y)$ dan Hessian-nya adalah $\nabla^2 f=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}$, dengan asumsi turunan campuran kontinu. Titik $(a,b)$ disebut titik stasioner jika $f_x(a,b)=f_y(a,b)=0$. Nilai $D(a,b)=f_{xx}(a,b)f_{yy}(a,b)-f_{xy}(a,b)^2$ digunakan untuk menguji sifat lokal titik tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $f_x$ dan $f_y$, lalu selesaikan sistem $f_x(x,y)=0$, $f_y(x,y)=0$ untuk memperoleh kandidat titik stasioner. Pada setiap kandidat $(a,b)$, hitung $D(a,b)$. Jika $D>0$ dan $f_{xx}>0$, titik itu minimum lokal; jika $D>0$ dan $f_{xx}<0$, maksimum lokal; jika $D<0$, titik pelana. Jika $D=0$, uji ini tidak menentukan klasifikasi. Syarat gradien nol hanya menghasilkan kandidat, bukan jaminan ekstremum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+y^2-4x-6y+13$, diperoleh $f_x=2x-4$ dan $f_y=2y-6$. Sistem gradien nol memberi $(2,3)$. Hessian-nya $\begin{pmatrix}2&0\\0&2\end{pmatrix}$, sehingga $D=2\cdot2-0^2=4>0$ dan $f_{xx}=2>0$; jadi $(2,3)$ adalah minimum lokal. Nilainya $f(2,3)=0$.</li><li>Latihan: Tentukan titik stasioner dan klasifikasikan $g(x,y)=x^2-y^2$. Kunci: $g_x=2x$, $g_y=-2y$, sehingga titik stasionernya $(0,0)$. Karena $g_{xx}=2$, $g_{yy}=-2$, dan $g_{xy}=0$, diperoleh $D=2(-2)-0^2=-4<0$; titik $(0,0)$ adalah titik pelana.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi dua peubah tanpa kendala dan titik stasioner di bagian dalam domain terbuka. Optimasi pada batas, kendala eksplisit, metode pengali Lagrange, dan kasus degenerat dengan $D=0$ tidak dibahas sebagai prosedur klasifikasi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep gradien dari Bab 2 untuk mencari kandidat optimum dan memperkenalkan uji Hessian yang menjadi dasar klasifikasi lebih lanjut pada subbab berikutnya dalam Bab 3. Sumber: Nocedal &amp; Wright (2006), Bab 2 (gradien dan uji Hessian dua peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap penyelesaian $\nabla f=0$ sebagai minimum atau maksimum; mengabaikan tanda $D$ atau $f_{xx}$; menghitung $D$ tanpa mengevaluasikannya di titik stasioner; serta menyimpulkan klasifikasi ketika $D=0$.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan turunan parsial dan determinan Hessian untuk menentukan jenis titik stasioner pada fungsi dua peubah.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung gradien dan determinan Hessian suatu fungsi dua peubah, menemukan titik stasioner, lalu mengklasifikasikannya sebagai minimum lokal, maksimum lokal, atau titik pelana.</p>
<h4>Poin bahasan</h4>
<ul><li>Menentukan titik stasioner dengan menyelesaikan persamaan gradien nol.</li><li>Menggunakan determinan Hessian untuk mengklasifikasikan titik stasioner.</li><li>Membedakan minimum lokal dan titik pelana melalui contoh fungsi kuadratik.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi terdiferensialkan dua kali $f:\mathbb{R}^2\to\mathbb{R}$, gradiennya ialah $\nabla f=(f_x,f_y)$. Titik stasioner $(x_0,y_0)$ memenuhi $\nabla f(x_0,y_0)=(0,0)$. Hessian ialah matriks $H_f=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}$, dengan determinan $D=f_{xx}f_{yy}-f_{xy}^2$, seluruhnya dievaluasi di titik stasioner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan $f_x=0$ dan $f_y=0$ untuk memperoleh titik stasioner. Di setiap titik tersebut, hitung $D=f_{xx}f_{yy}-f_{xy}^2$. Jika $D&gt;0$ dan $f_{xx}&gt;0$, titik itu minimum lokal; jika $D&gt;0$ dan $f_{xx}&lt;0$, maksimum lokal; jika $D&lt;0$, titik pelana. Jika $D=0$, uji ini tidak menentukan jenis titik.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+xy+y^2-3x$, diperoleh $f_x=2x+y-3$ dan $f_y=x+2y$. Menyelesaikan $2x+y-3=0$ dan $x+2y=0$ memberi titik stasioner $(2,-1)$. Karena $f_{xx}=2$, $f_{yy}=2$, dan $f_{xy}=1$, maka $D=2\cdot2-1^2=3&gt;0$ serta $f_{xx}&gt;0$. Jadi $(2,-1)$ adalah minimum lokal, dengan $f(2,-1)=-3$.</li><li>Latihan: Tentukan jenis titik stasioner fungsi $g(x,y)=x^2-y^2$. Kunci: $g_x=2x$, $g_y=-2y$, sehingga titik stasionernya $(0,0)$. Di titik itu, $g_{xx}=2$, $g_{yy}=-2$, $g_{xy}=0$, dan $D=2(-2)-0^2=-4&lt;0$. Jadi $(0,0)$ adalah titik pelana.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada klasifikasi titik stasioner fungsi dua peubah menggunakan gradien dan uji Hessian. Optimasi berkendala, pengali Lagrange, serta metode numerik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan konsep turunan parsial dan titik stasioner dari subbab sebelumnya pada Bab 3, kemudian menyiapkan pembaca untuk subbab berikutnya pada Bab 3 dengan menunjukkan cara mengklasifikasikan hasil pencarian titik stasioner. Sumber: Nocedal &amp; Wright (2006), Bab 2 (gradien dan uji Hessian dua peubah).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah hanya menyelesaikan satu persamaan turunan parsial, menghitung $D$ bukan di titik stasioner, keliru memakai tanda $D$ untuk klasifikasi, atau menyimpulkan jenis titik saat $D=0$.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa calon optimum fungsi dua peubah dengan mengevaluasi turunan parsial, gradien, determinan Hessian, dan nilai fungsi secara konsisten.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memverifikasi titik stasioner dan klasifikasinya sebagai minimum lokal, maksimum lokal, atau titik pelana, serta memastikan nilai fungsi di titik tersebut benar.</p>
<h4>Poin bahasan</h4>
<ul><li>Memeriksa syarat stasioner melalui kedua turunan parsial pertama.</li><li>Menguji klasifikasi titik stasioner menggunakan determinan Hessian dan tanda turunan parsial kedua.</li><li>Mengevaluasi kembali nilai fungsi dan membedakan hasil perhitungan dari kesimpulan klasifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi terdiferensialkan dua kali $f:\mathbb{R}^2\to\mathbb{R}$, gradiennya adalah $\nabla f=(f_x,f_y)$. Titik $(x^*,y^*)$ stasioner jika $\nabla f(x^*,y^*)=(0,0)$. Hessian $H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}$ memiliki determinan $D=f_{xx}f_{yy}-f_{xy}^2$, dengan semua turunan kedua dievaluasi di titik yang diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $f_x$ dan $f_y$, lalu periksa keduanya bernilai nol di titik calon. Evaluasi $D=f_{xx}f_{yy}-f_{xy}^2$ dan $f_{xx}$ pada titik itu: jika $D&gt;0$ dan $f_{xx}&gt;0$, titik tersebut minimum lokal; jika $D&gt;0$ dan $f_{xx}&lt;0$, maksimum lokal; jika $D&lt;0$, titik pelana. Jika $D=0$, uji ini tidak menentukan klasifikasi. Terakhir, substitusikan koordinat ke fungsi asal untuk memeriksa nilai optimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+xy+y^2-3x$, diperoleh $f_x=2x+y-3$ dan $f_y=x+2y$. Di $(2,-1)$, kedua turunan bernilai nol. Karena $f_{xx}=2$, $f_{yy}=2$, dan $f_{xy}=1$, maka $D=2\cdot2-1^2=3&gt;0$ serta $f_{xx}&gt;0$; titik itu minimum lokal. Substitusi memberi $f(2,-1)=4-2+1-6=-3$.</li><li>Latihan: Periksa apakah $(0,0)$ titik stasioner dan klasifikasikan untuk $g(x,y)=x^2-y^2$. Kunci: $g_x=2x$, $g_y=-2y$, sehingga $(0,0)$ stasioner. $g_{xx}=2$, $g_{yy}=-2$, $g_{xy}=0$, sehingga $D=-4&lt;0$; titik itu titik pelana dan $g(0,0)=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas verifikasi titik stasioner dan klasifikasi lokal dengan uji Hessian untuk fungsi dua peubah yang terdiferensialkan dua kali. Uji dengan $D=0$, optimasi berkendala, serta penentuan optimum global tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 3 ke Subbab berikutnya pada Bab 3; hasil pencarian titik stasioner dari subbab sebelumnya diperiksa di sini sebelum digunakan pada pembahasan berikutnya. Sumber: Nocedal &amp; Wright (2006), Bab 2 (gradien dan uji Hessian dua peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menguji tanda $D$ sebelum memastikan titik stasioner; mengabaikan syarat tanda $f_{xx}$ saat $D&gt;0$; keliru menghitung suku silang $f_{xy}^2$; serta menyimpulkan optimum global hanya dari uji lokal.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menyimpulkan prosedur pencarian dan klasifikasi titik optimum fungsi dua peubah tanpa kendala dengan gradien serta determinan Hessian.</p>
<h4>Tujuan</h4>
<p>Merangkum cara menentukan titik stasioner fungsi dua peubah dan mengklasifikasikannya sebagai minimum lokal, maksimum lokal, atau titik pelana berdasarkan turunan parsial dan uji Hessian.</p>
<h4>Poin bahasan</h4>
<ul><li>Titik stasioner diperoleh dengan menyelesaikan sistem $f_x=0$ dan $f_y=0$.</li><li>Nilai $D=f_{xx}f_{yy}-f_{xy}^2$ bersama tanda $f_{xx}$ digunakan untuk mengklasifikasikan titik stasioner jika $D\ne 0$.</li><li>Kesimpulan klasifikasi berlaku lokal; uji Hessian tidak dengan sendirinya membuktikan optimum global.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi terdiferensialkan dua kali $f(x,y)$, gradiennya ialah $\nabla f=(f_x,f_y)$. Titik $(x_0,y_0)$ disebut titik stasioner jika $\nabla f(x_0,y_0)=(0,0)$. Matriks Hessian ialah $H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}$, dengan determinan $D=f_{xx}f_{yy}-f_{xy}^2$, seluruh turunan dievaluasi di titik yang diuji.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan $f_x$ dan $f_y$, lalu selesaikan $f_x=f_y=0$. Pada setiap solusi, hitung $f_{xx}$, $f_{yy}$, $f_{xy}$, dan $D$. Jika $D&gt;0$ dan $f_{xx}&gt;0$, titik tersebut minimum lokal; jika $D&gt;0$ dan $f_{xx}&lt;0$, maksimum lokal; jika $D&lt;0$, titik pelana. Jika $D=0$, uji ini tidak memberikan kesimpulan. Rangkaian gradien dan uji Hessian ini sejalan dengan pembahasan Nocedal &amp; Wright (2006), Bab 2.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+xy+y^2-3x$, turunan parsialnya $f_x=2x+y-3$ dan $f_y=x+2y$. Sistem $2x+y-3=0$, $x+2y=0$ menghasilkan $(x,y)=(2,-1)$. Hessian memiliki $f_{xx}=2$, $f_{yy}=2$, dan $f_{xy}=1$, sehingga $D=2\cdot2-1^2=3&gt;0$. Karena $f_{xx}=2&gt;0$, titik itu minimum lokal, dengan $f(2,-1)=-3$.</li><li>Latihan: Klasifikasikan titik stasioner $f(x,y)=x^2-y^2$. Kunci: $f_x=2x$, $f_y=-2y$, sehingga titik stasionernya $(0,0)$. Di titik itu, $f_{xx}=2$, $f_{yy}=-2$, $f_{xy}=0$, dan $D=2(-2)-0^2=-4&lt;0$; jadi $(0,0)$ adalah titik pelana.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini merangkum klasifikasi lokal titik stasioner untuk fungsi dua peubah dengan turunan kedua yang tersedia. Pembuktian optimum global, kasus kendala, dan kasus degenerat dengan $D=0$ berada di luar cakupan uji ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum pencarian titik stasioner yang diperkenalkan pada subbab sebelumnya dan menyatukannya dengan klasifikasi melalui Hessian; rangkuman tersebut menjadi pijakan bagi subbab berikutnya pada Bab 3 untuk melanjutkan pembahasan optimum tanpa kendala dua peubah. Sumber: Nocedal &amp; Wright (2006), Bab 2 (gradien dan uji Hessian dua peubah).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap titik stasioner sebagai optimum, menghilangkan suku $f_{xy}^2$ saat menghitung $D$, menukar tanda klasifikasi minimum dan maksimum, atau menyatakan kesimpulan ketika $D=0$. Klasifikasi juga tidak boleh disebut global tanpa argumen tambahan.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan format pencatatan hasil pencarian optimum tanpa kendala untuk fungsi dua peubah, termasuk titik stasioner, gradien, determinan Hessian, klasifikasi, dan nilai fungsi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyajikan hasil analisis secara terverifikasi: menuliskan turunan parsial, menyelesaikan persamaan gradien nol, menghitung determinan Hessian, mengklasifikasikan titik stasioner, dan mencatat nilai fungsi di titik tersebut.</p>
<h4>Poin bahasan</h4>
<ul><li>Format ringkas untuk mencatat fungsi, domain, dan titik stasioner.</li><li>Pelaporan turunan parsial, matriks Hessian, serta determinan $D=f_{xx}f_{yy}-f_{xy}^2$.</li><li>Pencatatan klasifikasi dan nilai fungsi, disertai pemeriksaan substitusi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $f:\mathbb{R}^2\to\mathbb{R}$ yang memiliki turunan kedua, titik stasioner $(x^*,y^*)$ memenuhi $\nabla f(x^*,y^*)=(f_x,f_y)=(0,0)$. Matriks Hessian ialah $H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}$ dan determinannya $D=f_{xx}f_{yy}-f_{xy}^2$, semuanya dievaluasi di $(x^*,y^*)$ saat digunakan untuk klasifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat fungsi dan domainnya, hitung $f_x$ serta $f_y$, lalu selesaikan $f_x=f_y=0$. Untuk setiap solusi, evaluasi $f_{xx}$, $f_{yy}$, $f_{xy}$, dan $D$. Jika $D&gt;0$ serta $f_{xx}&gt;0$, titik itu minimum lokal; jika $D&gt;0$ serta $f_{xx}&lt;0$, maksimum lokal; jika $D&lt;0$, titik pelana. Jika $D=0$, uji ini tidak menentukan klasifikasi. Terakhir, substitusikan koordinat ke $f$ dan laporkan nilai fungsi serta kesimpulan yang didukung uji.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+y^2-4x-6y+13$, diperoleh $f_x=2x-4$ dan $f_y=2y-6$, sehingga titik stasionernya $(2,3)$. Hessian $H=\begin{pmatrix}2&0\\0&2\end{pmatrix}$ dan $D=2\cdot2-0^2=4&gt;0$, dengan $f_{xx}=2&gt;0$; jadi titik tersebut minimum lokal. Nilainya $f(2,3)=4+9-8-18+13=0$. Catatan hasil: minimum di $(2,3)$ dengan nilai $0$.</li><li>Latihan: Untuk $f(x,y)=x^2+xy+y^2-3x$, tentukan titik stasioner, nilai determinan Hessian, klasifikasi, dan nilai fungsi. Kunci: $f_x=2x+y-3$, $f_y=x+2y$; sistem persamaan menghasilkan $(2,-1)$. Hessian $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, sehingga $D=2\cdot2-1^2=3&gt;0$ dan $f_{xx}=2&gt;0$. Maka $(2,-1)$ adalah minimum lokal, dengan $f(2,-1)=4-2+1-6=-3$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas dokumentasi dan klasifikasi titik stasioner fungsi dua peubah dengan uji turunan kedua. Pembahasan tidak mencakup optimasi berkendala, pengali Lagrange, kondisi KKT, atau optimasi numerik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 3 ke Bab 4; Sumber: Nocedal & Wright (2006), Bab 2 (gradien dan uji Hessian dua peubah).</p>
<h4>Kesalahan umum</h4>
<p>Mencatat titik stasioner tanpa menunjukkan penyelesaian $f_x=f_y=0$; memakai nilai Hessian yang belum dievaluasi di titik tersebut; menghitung $D$ dengan tanda keliru; menyimpulkan minimum hanya dari $D&gt;0$ tanpa memeriksa $f_{xx}$; atau tidak memeriksa kembali nilai fungsi melalui substitusi.</p>
</details>

</details>

<details><summary><h2>Bab 4: Optimum dengan kendala kesamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode penggali Lagrange untuk mengoptimalkan fungsi bersyarat persamaan.</p>

<details><summary><h3>A. Penggali Lagrange</h3></summary>
<p><strong>Brief:</strong> Subbab ini merumuskan pengali Lagrange untuk mencari kandidat optimum dengan satu kendala kesamaan, lalu memeriksa kandidat melalui perilaku fungsi pada himpunan kendala.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membentuk Lagrangian dengan konvensi $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$, menurunkan syarat stasioner, dan menafsirkan pengali serta hasil optimasi pada kendala kesamaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi kendala kesamaan sebagai $g(x,y)=0$ dan pembentukan Lagrangian.</li><li>Syarat stasioner terhadap variabel keputusan dan pengali, serta pemeriksaan maksimum pada arah yang memenuhi kendala.</li><li>Interpretasi pengali Lagrange sebagai perubahan nilai optimum terhadap perubahan lokal pada ruas kanan kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi objektif $f(x,y)$ dengan kendala $g(x,y)=0$, Lagrangian didefinisikan sebagai $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$. Kandidat interior memenuhi $\nabla_{x,y}L=0$ dan $\partial L/\partial\lambda=0$. Pengali $\lambda$ menghubungkan gradien fungsi objektif dengan gradien kendala pada kandidat tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $g(x,y)=0$, bentuk $L=f-\lambda g$, lalu selesaikan sistem $L_x=0$, $L_y=0$, dan $L_\lambda=-g=0$. Verifikasi sifat kandidat dengan memeriksa perubahan $f$ pada arah singgung kendala atau menggunakan uji orde dua yang sesuai. Untuk contoh dengan kendala $2x+y=20$, ambil $g(x,y)=2x+y-20$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan $f(x,y)=xy$ dengan kendala $2x+y=20$. Lagrangiannya $L=xy-\lambda(2x+y-20)$. Syarat stasioner memberi $y-2\lambda=0$, $x-\lambda=0$, dan $2x+y=20$. Maka $x=\lambda$, $y=2\lambda$, sehingga $4\lambda=20$ dan diperoleh $x^*=5$, $y^*=10$, $\lambda^*=5$, serta $f^*=50$. Dengan substitusi kendala, $f(x,20-2x)=20x-2x^2$, yang mencapai maksimum pada $x=5$.</li><li>Latihan: Maksimumkan $f(x,y)=xy$ dengan kendala $3x+y=24$. Tentukan kandidat optimum, nilai maksimum, dan pengali Lagrange menggunakan konvensi $L=f-\lambda(3x+y-24)$. Kunci: $x^*=4$, $y^*=12$, $\lambda^*=4$, dan $f^*=48$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada kendala kesamaan dan kondisi stasioner pengali Lagrange. Kendala pertidaksamaan, kondisi KKT, serta penanganan kendala tambahan seperti $y\leq 8$ dibahas pada subbab 4.F, ketika kendala tersebut aktif.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 3 ke Subbab berikutnya pada Bab 4; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi tidak menetapkan kendala sebagai $g=0$, mengubah tanda suku pengali tanpa menyesuaikan konvensi, hanya menyelesaikan syarat stasioner tanpa memeriksa sifat kandidat, dan menyamakan setiap titik stasioner dengan maksimum.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan pengali Lagrange untuk menyelesaikan masalah maksimum dengan satu kendala kesamaan melalui contoh $f(x,y)=xy$ dan $2x+y=20$.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membentuk Lagrangian dengan konvensi tanda yang ditetapkan, menyelesaikan sistem stasioner dan kendala kesamaan, serta memeriksa nilai optimum pada contoh dua variabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembentukan $g(x,y)=0$ dari persamaan kendala dan Lagrangian $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$.</li><li>Penyelesaian persamaan turunan parsial bersama kendala untuk memperoleh kandidat optimum.</li><li>Verifikasi nilai fungsi dan sifat maksimum pada contoh $f(x,y)=xy$ dengan $2x+y=20$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kendala ditulis $g(x,y)=2x+y-20=0$. Dengan konvensi tanda $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$, pengali $\lambda$ adalah variabel tambahan dalam sistem stasioner. Kandidat optimum memenuhi $\nabla_{x,y}L=0$ dan $g(x,y)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk $L(x,y,\lambda)=xy-\lambda(2x+y-20)$. Persamaan stasionernya ialah $L_x=y-2\lambda=0$ dan $L_y=x-\lambda=0$, disertai $2x+y-20=0$. Dari dua persamaan pertama, $x=\lambda$ dan $y=2\lambda$. Substitusi ke kendala memberi $4\lambda=20$, sehingga $\lambda^*=5$, $x^*=5$, dan $y^*=10$. Nilai fungsi ialah $f^*=x^*y^*=50$. Untuk memeriksa maksimum, substitusi $y=20-2x$ menghasilkan $f(x,20-2x)=-2x^2+20x$, yang mencapai maksimum pada $x=5$; maka $y=10$ dan $f=50$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Selesaikan $\max xy$ dengan $2x+y=20$. Sistem Lagrange menghasilkan $(x^*,y^*,\lambda^*)=(5,10,5)$ dan $f^*=50$.</li><li>Latihan: Selesaikan $\max xy$ dengan $x+2y=18$ menggunakan $L=xy-\lambda(x+2y-18)$. Kunci: $(x^*,y^*,\lambda^*)=(9,4.5,4.5)$ dan $f^*=40.5$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada satu kendala kesamaan dan pencarian maksimum dengan pengali Lagrange. Kendala pertidaksamaan, kondisi KKT, dan kasus kendala tambahan tidak dibahas pada subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan formulasi kendala kesamaan dari Subbab 4.A dan menyiapkan penerapan kondisi serta interpretasi pengali Lagrange pada Subbab 4.C. Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi menghilangkan tanda kurung pada $g(x,y)$, mengubah konvensi tanda Lagrangian di tengah perhitungan, menyelesaikan persamaan stasioner tanpa menerapkan kendala, dan melaporkan nilai $\lambda$ sebagai nilai fungsi objektif.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kelayakan, konsistensi kondisi stasioner, dan sifat optimum kandidat yang diperoleh dengan pengali Lagrange untuk kendala kesamaan.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memeriksa kandidat terhadap kendala kesamaan, menilai sifat maksimum atau minimum melalui substitusi dan turunan kedua, serta menafsirkan pengali Lagrange sesuai konvensi tanda yang digunakan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemeriksaan kelayakan kandidat dengan menghitung residual kendala.</li><li>Verifikasi kondisi stasioner dan nilai fungsi tujuan pada kandidat.</li><li>Pengujian sifat optimum dengan reduksi ke satu variabel atau uji turunan kedua pada arah yang memenuhi kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah dengan kendala $g(x,y)=0$, gunakan $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$. Kandidat harus memenuhi $g(x,y)=0$, $L_x=0$, dan $L_y=0$. Residual kendala adalah $r_g=g(x,y)$; kandidat layak jika $r_g=0$. Nilai $\lambda$ mengikuti konvensi tanda pada definisi Lagrangian tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa kandidat dengan urutan: (1) substitusikan $(x^*,y^*)$ ke kendala; (2) evaluasi $L_x=f_x-\lambda g_x$ dan $L_y=f_y-\lambda g_y$; (3) hitung $f(x^*,y^*)$; (4) uji sifat optimum pada himpunan kendala. Untuk kendala linear yang dapat disubstitusikan, bentuk fungsi satu variabel lalu periksa turunannya. Pada masalah nonlinier, uji turunan kedua sepanjang arah yang memenuhi kendala; kondisi stasioner saja belum membuktikan optimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan $f(x,y)=xy$ dengan $2x+y=20$. Ambil $g(x,y)=2x+y-20$, sehingga $L=xy-\lambda(2x+y-20)$. Kondisi stasioner memberi $y-2\lambda=0$, $x-\lambda=0$, dan $2x+y=20$. Maka $\lambda=x$, $y=2x$, sehingga $x^*=5$, $y^*=10$, dan $\lambda^*=5$. Pemeriksaan kendala menghasilkan $2(5)+10-20=0$; kedua turunan parsial Lagrangian bernilai nol; dan $f^*=50$. Dengan substitusi $y=20-2x$, diperoleh $f(x,20-2x)=20x-2x^2$, yang memiliki turunan kedua $-4<0$. Jadi kandidat merupakan maksimum global pada garis kendala. Pada perluasan di Subbab 4.F dengan kendala tambahan $y\leq 8$, kandidat $(5,10)$ tidak layak; kendala tambahan aktif di optimum, yaitu $(x,y)=(6,8)$, dengan nilai tujuan $48$.</li><li>Latihan: Maksimumkan $f(x,y)=xy$ dengan $x+y=12$. Gunakan Lagrangian $L=xy-\lambda(x+y-12)$, lalu verifikasi kelayakan dan sifat kandidat. Kunci: $(x^*,y^*)=(6,6)$, $\lambda^*=6$, $f^*=36$; residual kendala nol dan fungsi hasil substitusi $x(12-x)$ memiliki turunan kedua $-2<0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan kandidat untuk optimasi dengan kendala kesamaan dan penggunaan pengali Lagrange. Kendala ketaksamaan, syarat KKT lengkap, serta penanganan beberapa kendala dibahas pada subbab yang sesuai, bukan dikembangkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 4, yang menghasilkan kandidat melalui kondisi Lagrange, ke Subbab berikutnya pada Bab 4, yang mengembangkan analisis model dan kendala lanjutan; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pemenuhan kondisi stasioner otomatis membuktikan optimum; lupa memeriksa kendala; mencampuradukkan nilai fungsi tujuan dengan nilai pengali; atau menggunakan konvensi tanda Lagrangian yang berbeda tanpa menyesuaikan persamaan stasioner.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum cara menyimpulkan kandidat optimum dari persamaan Lagrange untuk kendala kesamaan, lalu menyiapkan pemeriksaan kendala tambahan pada subbab berikutnya.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat merangkum hubungan antara titik stasioner Lagrangian, pemenuhan kendala kesamaan, dan nilai optimum, serta menyatakan batas kesimpulan tersebut.</p>
<h4>Poin bahasan</h4>
<ul><li>Sistem persamaan Lagrange menghasilkan kandidat yang memenuhi kendala kesamaan.</li><li>Nilai fungsi objektif dihitung pada kandidat; klaim optimum memerlukan dukungan sifat fungsi atau pembuktian tambahan.</li><li>Kendala tambahan dapat mengubah himpunan layak dan perlu diperiksa tersendiri pada subbab berikutnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah $\max f(x,y)$ dengan kendala $g(x,y)=0$, gunakan $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$. Kandidat interior memenuhi $L_x=0$, $L_y=0$, dan $g(x,y)=0$. Pengali $\lambda$ adalah variabel dalam sistem tersebut, bukan nilai fungsi objektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk $L=f-\lambda g$, selesaikan $L_x=L_y=g=0$, lalu substitusikan kandidat ke $f$. Untuk $f(x,y)=xy$ dan $g(x,y)=2x+y-20$, diperoleh $L=xy-\lambda(2x+y-20)$. Persamaan stasionernya ialah $y-2\lambda=0$, $x-\lambda=0$, dan $2x+y=20$. Maka $x=\lambda$, $y=2\lambda$, sehingga $4\lambda=20$ dan diperoleh $x^*=5$, $y^*=10$, $\lambda^*=5$, serta $f^*=50$. Pada garis kendala, $y=20-2x$ dan $f(x,20-2x)=-2x^2+20x$, yang mencapai maksimum $50$ saat $x=5$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk model di atas, simpulkan solusi dan nilai maksimum. Jawaban: $(x^*,y^*)=(5,10)$, $\lambda^*=5$, dan $f^*=50$.</li><li>Latihan: Jelaskan mengapa sistem Lagrange saja belum menguji kendala tambahan $y\leq 8$. Kunci: Sistem tersebut hanya memasukkan kendala kesamaan $2x+y=20$; kandidat $(5,10)$ melanggar $y\leq 8$, sehingga kelayakan dan optimum harus diperiksa kembali dengan kendala tambahan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini merangkum penyelesaian dengan satu kendala kesamaan dan tidak mengembangkan kondisi KKT untuk kendala ketaksamaan. Pemeriksaan $y\leq 8$ menjadi cakupan subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 4.C, yang membangun dan menyelesaikan kondisi Lagrange, ke Subbab 4.E, yang memperluas pemeriksaan dengan kendala tambahan sebelum kasus $y\leq 8$ pada Subbab 4.F; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $\lambda^*$ dengan $f^*$; melaporkan kandidat tanpa memeriksa kendala kesamaan; menyimpulkan optimum hanya dari persamaan stasioner tanpa memeriksa sifat fungsi; serta menganggap kandidat untuk masalah berkendala kesamaan otomatis memenuhi kendala tambahan.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemeriksaan titik kritis untuk optimasi dengan satu kendala kesamaan melalui persamaan Lagrange dan uji nilai objektif sepanjang kendala.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membentuk kondisi stasioner dari Lagrangian $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$, menyelesaikan sistemnya, dan memeriksa apakah titik yang diperoleh merupakan maksimum atau minimum terkendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembentukan persamaan Lagrange untuk kendala kesamaan $g(x,y)=0$.</li><li>Penyelesaian sistem kondisi stasioner dan verifikasi kelayakan titik.</li><li>Pemeriksaan sifat titik kritis dengan mengeliminasi kendala dan menguji fungsi satu variabel.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis terkendala adalah titik layak yang memenuhi $\nabla f(x,y)=\lambda\nabla g(x,y)$, dengan $\lambda$ pengali Lagrange. Untuk kendala $2x+y=20$, digunakan $g(x,y)=2x+y-20$ dan $L(x,y,\lambda)=xy-\lambda(2x+y-20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk $L=f-\lambda g$, lalu selesaikan $L_x=0$, $L_y=0$, dan $L_\lambda=0$. Verifikasi bahwa solusi memenuhi kendala. Untuk menguji sifatnya, nyatakan satu variabel dari kendala, substitusikan ke $f$, lalu periksa turunan kedua fungsi hasil substitusi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan $f(x,y)=xy$ dengan kendala $2x+y=20$. Kondisi stasionernya ialah $y-2\lambda=0$, $x-\lambda=0$, dan $2x+y=20$. Diperoleh $x^*=\lambda^*=5$, $y^*=10$, serta $f^*=50$. Dari kendala, $y=20-2x$, sehingga $\phi(x)=20x-2x^2$ dan $\phi''(x)=-4<0$; titik tersebut merupakan maksimum terkendala.</li><li>Latihan: Minimalkan $f(x,y)=x^2+y^2$ dengan kendala $x+y=4$. Kunci: $L=x^2+y^2-\lambda(x+y-4)$; kondisi stasioner memberi $2x-\lambda=0$, $2y-\lambda=0$, dan $x+y=4$. Jadi $x^*=y^*=2$, $\lambda^*=4$, dan $f^*=8$. Substitusi $y=4-x$ menghasilkan $\phi(x)=2x^2-8x+16$, dengan $\phi''(x)=4>0$, sehingga titik itu merupakan minimum terkendala.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas titik stasioner dan pemeriksaan sifat lokal untuk satu kendala kesamaan. Kendala pertidaksamaan, kondisi KKT, dan optimasi kuadratik tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 4 tentang pembentukan kondisi Lagrange ke Subbab berikutnya pada Bab 4 tentang penambahan kendala pertidaksamaan, termasuk kasus $y\leq 8$ yang aktif pada optimum. Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi salah menentukan tanda atau gradien kendala dalam Lagrangian, tidak memeriksa kembali persamaan kendala, menganggap setiap titik stasioner pasti maksimum, dan menguji turunan kedua sebelum kendala disubstitusikan dengan benar.</p>
</details>

<details><summary><h3>F. Uji kendala tambahan y<=8 pada model Lagrange</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguji dampak kendala tambahan $y\leq 8$ pada model maksimum $f(x,y)=xy$ dengan kendala kesamaan $2x+y=20$. Kendala tambahan aktif pada optimum, sehingga solusi tanpa kendala tersebut tidak lagi layak.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat memeriksa kelayakan solusi Lagrange terhadap kendala tambahan, menyusun kondisi KKT dengan konvensi tanda yang konsisten, dan menentukan optimum saat kendala $y\leq 8$ aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Model dasar $f(x,y)=xy$ dengan kendala kesamaan $g(x,y)=2x+y-20=0$ dan Lagrangian $L(x,y,\lambda)=f(x,y)-\lambda g(x,y)$.</li><li>Solusi model dasar $(x^*,y^*)=(5,10)$ dengan $\lambda^*=5$ dan $f^*=50$ tidak memenuhi kendala tambahan $y\leq 8$.</li><li>Formulasi KKT untuk kendala tambahan, uji keaktifan, dan perhitungan optimum terkendala $(x^*,y^*)=(6,8)$ dengan nilai objektif $48$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $g(x,y)=2x+y-20=0$ untuk kendala kesamaan dan $h(x,y)=y-8\leq 0$ untuk kendala tambahan. Lagrangian kesamaan ialah $L(x,y,\lambda)=xy-\lambda(2x+y-20)$. Untuk menguji kendala tambahan, gunakan $\mathcal{L}(x,y,\lambda,\mu)=xy-\lambda(2x+y-20)-\mu(y-8)$, dengan $\mu\geq 0$. Kendala aktif jika $h(x,y)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model dasar memberi kondisi stasioner $y-2\lambda=0$, $x-\lambda=0$, dan $2x+y=20$, sehingga $(x,y,\lambda)=(5,10,5)$ serta $f=50$. Karena $10>8$, solusi itu tidak layak setelah kendala tambahan diberlakukan. Terapkan KKT: $y-2\lambda=0$, $x-\lambda-\mu=0$, $2x+y=20$, $y-8\leq 0$, $\mu\geq 0$, dan $\mu(y-8)=0$. Pada batas aktif $y=8$, persamaan kesamaan memberi $x=6$; kondisi stasioner memberi $\lambda=4$ dan $\mu=2$. Jadi $(6,8)$ memenuhi KKT dan menghasilkan $f=48$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan $xy$ dengan $2x+y=20$ dan $y\leq 8$. Solusi tanpa kendala tambahan $(5,10)$ melanggar batas. Dengan kendala aktif, $y=8$ dan $x=6$; pengali KKT ialah $\lambda=4$ dan $\mu=2$, sehingga nilai maksimum terkendala adalah $48$.</li><li>Latihan: Maksimumkan $xy$ dengan $2x+y=20$ dan $y\leq 7$. Tentukan solusi, nilai objektif, serta pengali KKT. Kunci: $y=7$, $x=\frac{13}{2}$, $f=\frac{91}{2}$, $\lambda=\frac{7}{2}$, dan $\mu=\frac{7}{2}$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada model dua variabel ini, satu kendala kesamaan, dan kendala tambahan $y\leq 8$. Subbab ini tidak membahas metode numerik, kendala ketaksamaan umum, atau pembuktian kondisi KKT untuk kelas masalah yang lebih luas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 4 ke Bab 5; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap solusi dasar $(5,10)$ tetap layak setelah menambahkan $y\leq 8$; menetapkan kendala tambahan tidak aktif tanpa menguji solusi; menghilangkan syarat $\mu\geq 0$ atau komplementaritas; serta mencampur konvensi tanda Lagrangian dan tanda pengali kendala.</p>
</details>

</details>

<details><summary><h2>Bab 5: Optimum dengan kendala pertaksamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan syarat Karush-Kuhn-Tucker (KKT) sederhana dan kelonggaran komplementer.</p>

<details><summary><h3>A. Syarat Kuhn-Tucker sederhana</h3></summary>
<p><strong>Brief:</strong> Subbab ini merumuskan syarat Kuhn–Tucker untuk minimisasi dengan kendala pertaksamaan dan menerapkannya pada kendala aktif maupun tidak aktif.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menuliskan sistem KKT untuk kendala $g(x)\leq 0$, menentukan pengali Lagrange, dan memeriksa kandidat optimum pada contoh satu variabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Formulasi kendala pertaksamaan dan fungsi Lagrange.</li><li>Syarat KKT: kelayakan primal, kelayakan dual, kelonggaran komplementer, dan stasioneritas.</li><li>Perbedaan kendala aktif dan tidak aktif melalui nilai pengali $\mu$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah $\min_x f(x)$ dengan kendala $g(x)\leq 0$, fungsi Lagrange ialah $L(x,\mu)=f(x)+\mu g(x)$. Syarat KKT meliputi kelayakan primal $g(x^*)\leq 0$, kelayakan dual $\mu^*\geq 0$, kelonggaran komplementer $\mu^*g(x^*)=0$, dan stasioneritas $\nabla f(x^*)+\mu^*\nabla g(x^*)=0$. Kendala aktif jika $g(x^*)=0$; kendala tidak aktif jika $g(x^*)<0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk $L=f+\mu g$, lalu selesaikan stasioneritas bersama syarat primal, dual, dan komplementer. Untuk $f(x)=(x-4)^2$ dan $x\leq 2$, gunakan $g(x)=x-2$. Stasioneritas memberi $2(x-4)+\mu=0$. Pada batas $x^*=2$, diperoleh $\mu^*=4$; kendala primal terpenuhi, $\mu^*\geq0$, dan $\mu^*g(x^*)=4(0)=0$. Nilai objektifnya $f^*=(2-4)^2=4$. Pada uji batas $x\leq5$, titik tak terkendala $x^*=4$ memenuhi $g(4)=4-5=-1<0$; stasioneritas memberi $\mu^*=0$ dan $f^*=0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $\min (x-4)^2$ dengan $x\leq2$, solusi KKT adalah $x^*=2$, $\mu^*=4$, dan $f^*=4$.</li><li>Latihan: Terapkan KKT pada $\min (x-4)^2$ dengan $x\leq5$. Kunci: $x^*=4$, $\mu^*=0$, $f^*=0$; kendala tidak aktif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada satu kendala pertaksamaan dan contoh satu variabel. Syarat cukup melalui konveksitas, kendala banyak, dan kendala kesamaan tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 4 ke Subbab berikutnya pada Bab 5; Sumber: Boyd &amp; Vandenberghe (2004), Bab 5 (kondisi KKT dan dualitas).</p>
<h4>Kesalahan umum</h4>
<p>Mengubah tanda kendala tanpa menyesuaikan tanda pengali dalam fungsi Lagrange; mengabaikan syarat $\mu\geq0$; menganggap setiap kendala harus aktif; atau menyatakan solusi tanpa memeriksa stasioneritas dan kelayakan primal.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan kondisi KKT pada optimasi satu variabel dengan kendala pertaksamaan dan membandingkan kendala aktif dengan kendala tidak aktif.</p>
<h4>Tujuan</h4>
<p>Menentukan solusi optimum, pengali KKT, dan nilai fungsi tujuan untuk masalah minimisasi dengan satu kendala pertaksamaan; memeriksa kelayakan primal, kelayakan dual, dan kelonggaran komplementer.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi kendala dalam bentuk $g(x)\leq 0$ dan pembentukan fungsi Lagrange.</li><li>Pemeriksaan tiga syarat KKT: kelayakan primal, kelayakan dual $\mu\geq 0$, dan kelonggaran komplementer $\mu g(x)=0$.</li><li>Perbedaan kasus kendala aktif dan tidak aktif melalui contoh $x\leq 2$ dan uji batas $x\leq 5$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk meminimumkan $f(x)$ dengan kendala $g(x)\leq 0$, pengali kendala ditulis $\mu$ dan fungsi Lagrange adalah $L(x,\mu)=f(x)+\mu g(x)$. Kondisi KKT mencakup kelayakan primal $g(x^*)\leq 0$, kelayakan dual $\mu^*\geq 0$, kelonggaran komplementer $\mu^*g(x^*)=0$, serta stasioneritas $\nabla_x L(x^*,\mu^*)=0$. Untuk fungsi konveks dengan kendala yang memenuhi syarat keteraturan, kondisi KKT cukup untuk optimalitas global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan kendala sebagai $g(x)\leq 0$, lalu bentuk $L(x,\mu)=f(x)+\mu g(x)$. Cari kandidat yang memenuhi stasioneritas $\nabla f(x^*)+\mu^*\nabla g(x^*)=0$, kemudian periksa kelayakan primal, kelayakan dual, dan kelonggaran komplementer. Untuk $f(x)=(x-4)^2$ dengan $x\leq 2$, ambil $g(x)=x-2$. Stasioneritas memberi $2(x^*-4)+\mu^*=0$. Karena kendala aktif, $x^*=2$; substitusi menghasilkan $\mu^*=4$. Ketiga syarat terpenuhi: $2-2=0\leq 0$, $4\geq 0$, dan $4(2-2)=0$. Nilai optimum ialah $f^*=(2-4)^2=4$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $\min (x-4)^2$ dengan $x\leq 2$, diperoleh $x^*=2$, $\mu^*=4$, dan $f^*=4$.</li><li>Latihan: Uji kendala $x\leq 5$ untuk fungsi tujuan yang sama. Kunci: $x^*=4$ memenuhi kendala secara ketat, sehingga $g(4)=4-5=-1$; kelonggaran komplementer memberi $\mu^*=0$, dan $f^*=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada masalah minimisasi satu variabel dengan satu kendala pertaksamaan dan fungsi tujuan kuadrat konveks. Kasus banyak variabel, banyak kendala, kendala nonkonveks, serta metode numerik untuk memperoleh solusi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 5, yang memperkenalkan perumusan optimasi berkendala, ke Subbab berikutnya pada Bab 5, yang menguji penerapan kondisi KKT pada batas kendala. Sumber: Boyd &amp; Vandenberghe (2004), Bab 5 (kondisi KKT dan dualitas).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tanda pengali yang tidak konsisten dengan bentuk $g(x)\leq 0$; memeriksa kelayakan primal tetapi mengabaikan $\mu\geq 0$ atau $\mu g(x)=0$; serta menganggap kendala selalu aktif. Pada kendala $x\leq 5$, titik optimum $x^*=4$ berada di interior daerah layak, sehingga pengalinya nol.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kandidat optimum dengan menguji kelayakan primal, kelayakan dual, dan kelonggaran komplementer, lalu memastikan nilai objektifnya.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memeriksa solusi masalah minimisasi berkendala pertaksamaan dengan kondisi KKT serta menafsirkan kendala aktif dan tidak aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Verifikasi kelayakan primal: solusi memenuhi kendala $g(x)\leq 0$.</li><li>Verifikasi kelayakan dual dan kelonggaran komplementer: pengali memenuhi $\mu\geq 0$ dan $\mu g(x)=0$.</li><li>Pemeriksaan kondisi stasioner dan nilai fungsi objektif pada kandidat solusi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah $\min_x f(x)$ dengan kendala $g(x)\leq 0$, pengali Lagrange adalah $\mu$. Kondisi KKT mencakup kelayakan primal $g(x^*)\leq 0$, kelayakan dual $\mu^*\geq 0$, kelonggaran komplementer $\mu^*g(x^*)=0$, serta kondisi stasioner $\nabla f(x^*)+\mu^*\nabla g(x^*)=0$, dengan asumsi syarat regularitas yang sesuai. Kendala aktif jika $g(x^*)=0$; jika $g(x^*)<0$, kendala tidak aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk Lagrangian $L(x,\mu)=f(x)+\mu g(x)$. Untuk memeriksa kandidat $(x^*,\mu^*)$, hitung gradien Lagrangian, lalu uji kondisi stasioner, kelayakan primal, kelayakan dual, dan kelonggaran komplementer. Setelah seluruh pemeriksaan terpenuhi, hitung $f(x^*)$ dan, bila diperlukan, gunakan konveksitas untuk memastikan bahwa kandidat merupakan optimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $f(x)=(x-4)^2$ dengan kendala $x\leq 2$, atau $g(x)=x-2\leq 0$. Lagrangiannya $L(x,\mu)=(x-4)^2+\mu(x-2)$. Kondisi stasioner memberi $2(x-4)+\mu=0$. Pada $x^*=2$, diperoleh $\mu^*=4$. Kelayakan primal terpenuhi karena $g(2)=0$; kelayakan dual terpenuhi karena $4\geq 0$; kelonggaran komplementer terpenuhi karena $4\cdot 0=0$. Nilai objektifnya $f^*=(2-4)^2=4$. Karena fungsi objektif konveks dan kendalanya afin, kondisi KKT ini memastikan optimum global.</li><li>Latihan: Minimalkan $f(x)=(x-4)^2$ dengan kendala $x\leq 5$. Tentukan solusi, pengali, status kendala, dan nilai objektif. Kunci: $x^*=4$, $\mu^*=0$, kendala tidak aktif karena $g(4)=4-5=-1<0$, dan $f^*=0$. Kondisi stasioner terpenuhi karena $2(4-4)+0=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kondisi KKT untuk satu kendala pertaksamaan dan fungsi objektif satu variabel. Pembuktian syarat regularitas serta metode numerik untuk menyelesaikan sistem KKT tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 5, yang membentuk kandidat solusi dan pengali KKT, ke Subbab berikutnya pada Bab 5, yang menerapkan pemeriksaan pada kendala dengan status aktif atau tidak aktif; Sumber: Boyd &amp; Vandenberghe (2004), Bab 5 (kondisi KKT dan dualitas).</p>
<h4>Kesalahan umum</h4>
<p>Menerima kandidat hanya karena memenuhi kondisi stasioner, tanpa menguji kelayakan primal dan dual; menganggap semua kendala harus aktif; atau menyimpulkan kendala tidak aktif tanpa memeriksa bahwa $g(x^*)<0$ dan $\mu^*=0$.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum kondisi KKT untuk kendala pertaksamaan dan menafsirkan pengali kendala aktif maupun tidak aktif.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat memeriksa kelayakan primal dan dual serta kelonggaran komplementer, lalu menggunakan ketiganya untuk menyimpulkan optimum pada contoh satu variabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi kendala pertaksamaan dalam bentuk $g(x)\leq 0$.</li><li>Tiga syarat KKT: kelayakan primal, kelayakan dual $\mu\geq 0$, dan kelonggaran komplementer $\mu g(x)=0$.</li><li>Makna pengali KKT untuk kendala aktif dan tidak aktif serta kaitannya dengan dualitas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk meminimumkan $f(x)$ dengan kendala $g(x)\leq 0$, pengali KKT $\mu$ memenuhi kelayakan primal $g(x^*)\leq 0$, kelayakan dual $\mu^*\geq 0$, dan kelonggaran komplementer $\mu^*g(x^*)=0$. Pada masalah terdiferensialkan, kondisi stasioner ialah $\nabla f(x^*)+\mu^*\nabla g(x^*)=0$. Kendala aktif jika $g(x^*)=0$; kendala tidak aktif jika $g(x^*)<0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kendala sebagai $g(x)\leq 0$, lalu periksa kelayakan primal, dual, kelonggaran komplementer, dan stasioneritas. Untuk masalah konveks dengan syarat keteraturan yang sesuai, kondisi KKT juga cukup untuk menyimpulkan optimum global. Jika kendala tidak aktif, kelonggaran komplementer mengharuskan $\mu^*=0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $f(x)=(x-4)^2$ dengan $x\leq 2$. Ambil $g(x)=x-2$. Pada batas $x^*=2$, diperoleh $g(x^*)=0$ dan $f'(2)=2(2-4)=-4$. Stasioneritas $f'(2)+\mu^*=0$ memberi $\mu^*=4$. Maka syarat primal, dual, dan komplementer terpenuhi, serta $f^*=f(2)=4$.</li><li>Latihan: Minimalkan $f(x)=(x-4)^2$ dengan $x\leq 5$. Tentukan apakah kendala aktif dan nilai pengalinya. Kunci: Minimum tanpa kendala berada di $x^*=4$, yang memenuhi $4<5$. Jadi kendala tidak aktif, $g(4)=4-5=-1$, $\mu^*=0$, dan $f^*=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menyimpulkan kondisi KKT untuk satu kendala pertaksamaan dan memberi contoh kuadratik satu variabel. Pembahasan tidak mencakup penurunan kondisi keteraturan, kendala banyak, atau algoritme numerik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 5 ke Subbab berikutnya pada Bab 5; Sumber: Boyd &amp; Vandenberghe (2004), Bab 5 (kondisi KKT dan dualitas).</p>
<h4>Kesalahan umum</h4>
<p>Mengubah tanda kendala tanpa menyesuaikan bentuk $g(x)\leq 0$; menganggap $\mu$ boleh negatif; menyamakan kelonggaran komplementer dengan keaktifan semua kendala; atau memberi pengali bukan nol pada kendala tidak aktif.</p>
</details>

<details><summary><h3>E. Uji kendala tidak aktif x<=5 pada syarat KKT</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguji kendala $x\leq 5$ pada kondisi KKT untuk memeriksa kapan kendala tidak aktif dan pengalinya bernilai nol.</p>
<h4>Tujuan</h4>
<p>Menentukan status kendala pertaksamaan melalui kelayakan primal, kelayakan dual, kelonggaran komplementer, dan stasioneritas; membedakan kendala tidak aktif dari kendala aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Penulisan kendala $x\leq 5$ sebagai $g(x)=x-5\leq 0$ dan fungsi Lagrange dengan $\mu\geq 0$.</li><li>Uji kandidat minimizer tak terkendala terhadap kelayakan primal dan kondisi stasioneritas.</li><li>Penentuan $\mu=0$ melalui kelonggaran komplementer saat kendala tidak aktif, dengan perbandingan terhadap kendala aktif $x\leq 2$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kendala $g(x)\leq 0$, pengali KKT adalah $\mu\geq 0$ dan fungsi Lagrange ialah $\mathcal{L}(x,\mu)=f(x)+\mu g(x)$. Syarat KKT mencakup kelayakan primal $g(x)\leq 0$, kelayakan dual $\mu\geq 0$, kelonggaran komplementer $\mu g(x)=0$, serta stasioneritas $\nabla_x\mathcal{L}(x,\mu)=0$. Kendala disebut tidak aktif jika $g(x)<0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $f(x)=(x-4)^2$ dan $x\leq 5$, tetapkan $g(x)=x-5$ dan $\mathcal{L}(x,\mu)=(x-4)^2+\mu(x-5)$. Kondisi stasioneritas ialah $2(x-4)+\mu=0$. Kandidat minimizer tak terkendala $x=4$ memenuhi kelayakan primal karena $g(4)=-1<0$. Kelonggaran komplementer memberi $\mu(-1)=0$, sehingga $\mu=0$; kelayakan dual terpenuhi. Nilai objektifnya $f(4)=0$. Sebagai pembanding, untuk kendala $x\leq 2$, kandidat KKT ialah $x^*=2$, dengan $\mu=4$ dari $2(2-4)+\mu=0$, dan $f^*=4$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $\min (x-4)^2$ dengan $x\leq 5$, diperoleh $x^*=4$, $g(x^*)=-1$, $\mu^*=0$, dan $f^*=0$. Kendala tidak aktif karena pertaksamaan terpenuhi secara ketat.</li><li>Latihan: Untuk $\min (x-4)^2$ dengan $x\leq 2$, tentukan status kendala, pengali KKT, dan nilai minimum. Kunci: $x^*=2$, $g(x^*)=0$ (aktif), $\mu^*=4$, dan $f^*=4$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada masalah skalar satu variabel dengan satu kendala pertaksamaan dan fungsi objektif kuadratik yang ditentukan. Tidak dibahas kendala nonkonveks, kendala banyak, atau syarat regularitas KKT secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 5 ke Bab 6; Sumber: Boyd &amp; Vandenberghe (2004), Bab 5 (kondisi KKT dan dualitas).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan $\mu=0$ hanya dari bentuk kendala tanpa memeriksa kelayakan primal dan kelonggaran komplementer; menyebut kendala tidak aktif ketika $g(x)=0$; atau menggunakan tanda pengali yang tidak konsisten dengan konvensi $\mathcal{L}=f+\mu g$ untuk $g(x)\leq 0$.</p>
</details>

</details>

<details><summary><h2>Bab 6: Pemrograman kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan masalah dengan tujuan kuadratik dan seluruh kendala tetap linear.</p>

<details><summary><h3>A. Tujuan berbentuk kuadrat</h3></summary>
<p><strong>Brief:</strong> Subbab ini merumuskan fungsi tujuan kuadratik multipeubah dengan kendala linear, lalu menentukan dan memeriksa solusi melalui gradien, Hessian, serta kondisi Lagrange.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari subbab ini, pembaca mampu mengenali model pemrograman kuadratik, menyusun kondisi stasioner untuk kendala linear, dan memverifikasi solusi pada contoh dua peubah.</p>
<h4>Poin bahasan</h4>
<ul><li>Bentuk fungsi tujuan kuadratik multipeubah dan kendala linear.</li><li>Gradien, Hessian, dan pengaruh definit positif terhadap konveksitas.</li><li>Kondisi Lagrange untuk kendala persamaan linear serta pemeriksaan nilai optimum.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemrograman kuadratik (QP) adalah optimisasi dengan fungsi tujuan kuadratik dan kendala linear. Bentuknya dapat ditulis $\min_x Q(x)=\frac{1}{2}x^\mathsf{T}Hx+c^\mathsf{T}x$ dengan $Ax=b$, dengan $H=H^\mathsf{T}$, vektor keputusan $x$, matriks kendala $A$, dan vektor $b$. Gradiennya $\nabla Q(x)=Hx+c$, sedangkan Hessian-nya $\nabla^2Q(x)=H$. Jika $H$ definit positif, fungsi tujuan konveks ketat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $\min Q(x)$ dengan $Ax=b$, bentuk Lagrangian $\mathcal{L}(x,\lambda)=Q(x)+\lambda^\mathsf{T}(Ax-b)$. Kondisi stasioner dan kelayakan adalah $\nabla Q(x)+A^\mathsf{T}\lambda=0$ serta $Ax=b$. Susun sistem $\begin{bmatrix}H&A^\mathsf{T}\\A&0\end{bmatrix}\begin{bmatrix}x\\\lambda\end{bmatrix}=\begin{bmatrix}-c\\b\end{bmatrix}$, lalu periksa kelayakan dan sifat Hessian pada ruang arah yang memenuhi kendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: $\min Q(x,y)=x^2+2y^2-6x-8y$ dengan $x+y=4$. Lagrangian $\mathcal{L}=Q+\lambda(x+y-4)$. Kondisi stasioner memberi $2x-6+\lambda=0$, $4y-8+\lambda=0$, dan $x+y=4$. Solusinya $x^*=\frac{7}{3}$, $y^*=\frac{5}{3}$, $\lambda^*=\frac{4}{3}$. Hessian $\begin{bmatrix}2&0\\0&4\end{bmatrix}$ definit positif; substitusi menghasilkan $Q^*=-\frac{49}{3}\approx-16.33$.</li><li>Latihan: Tentukan solusi $\min Q(x,y)=2x^2+y^2-4x-2y$ dengan $x+y=3$ menggunakan kondisi Lagrange dan verifikasi Hessian. Kunci: $x^*=\frac{4}{3}$, $y^*=\frac{5}{3}$, $Q^*=-\frac{11}{3}$; Hessian $\begin{bmatrix}4&0\\0&2\end{bmatrix}$ definit positif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi tujuan kuadratik multipeubah dengan kendala linear, terutama kendala persamaan dan kondisi Lagrange. Algoritma numerik skala besar, kendala nonlinear, serta penanganan lengkap kendala pertidaksamaan tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5 ke Subbab berikutnya pada Bab 6; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 11 (pemrograman kuadratik).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan faktor $2$ saat menurunkan suku kuadrat; menggunakan tanda pengali Lagrange secara tidak konsisten; menganggap titik stasioner otomatis memenuhi kendala; serta menyimpulkan minimum tanpa memeriksa kelayakan dan kelengkungan fungsi tujuan.</p>
</details>

<details><summary><h3>B. Kendala linear</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas pemrograman kuadratik dengan fungsi tujuan kuadratik multipeubah dan kendala linear, dengan penekanan pada kendala persamaan linear, kondisi optimalitas, dan penyelesaian contoh secara eksak.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merumuskan QP berkendala linear, menerapkan kondisi Lagrange untuk kendala persamaan, serta memeriksa bahwa solusi yang diperoleh merupakan minimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Bentuk fungsi tujuan kuadratik multipeubah dan kendala linear.</li><li>Gradien, Hessian, dan kondisi Lagrange untuk kendala persamaan linear.</li><li>Pemeriksaan kelayakan dan keoptimalan solusi melalui substitusi serta kelengkungan fungsi pada arah yang memenuhi kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah QP berkendala linear dapat ditulis sebagai minimisasi $Q(x)=\frac{1}{2}x^\mathsf{T}Hx+c^\mathsf{T}x+\gamma$ dengan kendala $Ax=b$, dengan $x\in\mathbb{R}^n$, $H=H^\mathsf{T}$, dan $A$, $b$, $c$, serta $\gamma$ berukuran sesuai. Untuk kendala persamaan tunggal $a^\mathsf{T}x=b$, fungsi Lagrange adalah $L(x,\lambda)=Q(x)+\lambda(a^\mathsf{T}x-b)$. Hessian $H$ menentukan kelengkungan fungsi tujuan; untuk minimum pada himpunan layak, kelengkungan harus nonnegatif pada arah $d$ yang memenuhi $Ad=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kendala $Ax=b$, kondisi stasioner Lagrange adalah $Hx+c+A^\mathsf{T}\lambda=0$, disertai $Ax=b$. Susun dan selesaikan sistem linear tersebut untuk memperoleh kandidat $(x,\lambda)$. Periksa kelayakan dengan menguji $Ax=b$, lalu periksa minimum dengan menilai $d^\mathsf{T}Hd\geq 0$ untuk semua arah $d\neq 0$ yang memenuhi $Ad=0$. Jika syarat ini dipenuhi, kandidat merupakan minimum pada himpunan kendala; jika positif untuk semua arah tersebut, minimum bersifat tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $Q(x,y)=x^2+2y^2-6x-8y$ dengan kendala $x+y=4$. Fungsi Lagrange ialah $L=x^2+2y^2-6x-8y+\lambda(x+y-4)$. Kondisi stasioner memberi $2x-6+\lambda=0$, $4y-8+\lambda=0$, dan $x+y=4$. Dari dua persamaan pertama diperoleh $x-2y+1=0$; bersama kendala, hasilnya $x^*=\frac{7}{3}$ dan $y^*=\frac{5}{3}$. Substitusi memberi $Q^*=\frac{49}{9}+2\cdot\frac{25}{9}-6\cdot\frac{7}{3}-8\cdot\frac{5}{3}=-\frac{49}{3}$. Untuk arah layak $d=(t,-t)$, perubahan kuadratik ditentukan oleh $d^\mathsf{T}Hd=6t^2>0$ untuk $t\neq0$, dengan $H=\begin{pmatrix}2&0\\0&4\end{pmatrix}$. Jadi, solusi tersebut merupakan minimum tunggal.</li><li>Latihan: Minimalkan $R(x,y)=3x^2+y^2-4x-2y$ dengan kendala $x+2y=6$. Bentuk sistem Lagrange, tentukan solusi layak, dan periksa kelengkungan pada arah yang memenuhi kendala. Kunci: $x^*=\frac{15}{7}$, $y^*=\frac{27}{14}$, dan $R^*=-\frac{87}{14}$; kelengkungan pada arah layak positif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi tujuan kuadratik dengan kendala linear berupa persamaan, kondisi Lagrange, dan pemeriksaan minimum melalui kelengkungan pada arah layak. Kendala pertidaksamaan, metode numerik, dan pembahasan algoritme QP tidak diuraikan di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan Subbab sebelumnya pada Bab 6 dengan menerapkan formulasi pemrograman kuadratik pada kendala linear, lalu menyiapkan pembahasan Subbab berikutnya pada Bab 6 melalui pemeriksaan kondisi optimalitas pada himpunan layak. Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 11 (pemrograman kuadratik).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan persamaan kendala saat menyelesaikan kondisi stasioner, keliru menentukan tanda suku pengali Lagrange, atau menyamakan titik stasioner dengan minimum tanpa memeriksa kelengkungan pada arah layak. Kesalahan aritmetika saat mensubstitusikan solusi ke fungsi tujuan juga dapat mengubah nilai optimum.</p>
</details>

<details><summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan pemrograman kuadratik berkendala linear melalui penyelesaian eksak satu masalah dengan kendala persamaan.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu merumuskan fungsi tujuan kuadratik multipeubah dengan kendala linear, menyelesaikannya melalui substitusi atau kondisi Lagrange, dan memeriksa bahwa titik yang diperoleh merupakan minimum global.</p>
<h4>Poin bahasan</h4>
<ul><li>Model pemrograman kuadratik dengan fungsi tujuan kuadratik dan kendala linear.</li><li>Penyelesaian masalah dua peubah dengan kendala persamaan melalui eliminasi satu peubah dan turunan.</li><li>Verifikasi solusi menggunakan gradien, Hessian, dan kondisi Lagrange.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemrograman kuadratik (QP) adalah optimasi dengan fungsi tujuan kuadratik dan kendala linear. Contoh pada subbab ini ialah meminimumkan $Q(x,y)=x^2+2y^2-6x-8y$ dengan kendala $x+y=4$. Vektor peubahnya $z=(x,y)^\mathsf{T}$, gradiennya $\nabla Q=(2x-6,\,4y-8)^\mathsf{T}$, dan Hessian-nya $\nabla^2Q=\begin{pmatrix}2&0\\0&4\end{pmatrix}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari kendala diperoleh $x=4-y$. Substitusi ke fungsi tujuan menghasilkan $Q(4-y,y)=3y^2-10y-8$. Kondisi stasioner ialah $6y-10=0$, sehingga $y^*=\frac{5}{3}$ dan $x^*=\frac{7}{3}$. Nilai objektifnya $Q^*=(\frac{7}{3})^2+2(\frac{5}{3})^2-6(\frac{7}{3})-8(\frac{5}{3})=-\frac{49}{3}$. Untuk verifikasi Lagrange, gunakan $L=Q+\lambda(x+y-4)$. Kondisi stasioner $2x-6+\lambda=0$, $4y-8+\lambda=0$, dan $x+y-4=0$ dipenuhi oleh $(x^*,y^*,\lambda^*)=(\frac{7}{3},\frac{5}{3},\frac{4}{3})$. Hessian positif definit karena nilai eigennya $2$ dan $4$; akibatnya fungsi strikt konveks, sehingga titik stasioner yang memenuhi kendala merupakan minimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk masalah yang dirumuskan di atas, solusi optimalnya adalah $(x^*,y^*)=(\frac{7}{3},\frac{5}{3})$ dengan nilai minimum $Q^*=-\frac{49}{3}\approx-16{,}33$.</li><li>Latihan: Minimalkan $R(x,y)=x^2+2y^2-4x-6y$ dengan kendala $x+y=5$. Kunci: Substitusi $x=5-y$ memberi $R=3y^2-12y+5$; maka $y^*=2$, $x^*=3$, dan $R^*=-7$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada satu fungsi tujuan kuadratik dua peubah dengan satu kendala persamaan linear. Kasus kendala pertidaksamaan, batas peubah, dan algoritme numerik untuk QP berukuran besar tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan formulasi pemrograman kuadratik dari subbab sebelumnya pada Bab 6 dan menyiapkan analisis kondisi optimalitas pada subbab berikutnya pada Bab 6; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 11 (pemrograman kuadratik).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi keliru mensubstitusikan kendala, salah menghitung turunan $3y^2-10y-8$, mengabaikan pemeriksaan kendala pada solusi, dan menyimpulkan minimum hanya dari kondisi stasioner tanpa memeriksa kelengkungan fungsi tujuan.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa kelayakan, kondisi optimalitas, nilai fungsi tujuan, dan sifat minimum pada solusi pemrograman kuadratik berkendala linear.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi solusi QP dengan menguji kendala, kondisi KKT, dan kelengkungan fungsi tujuan pada arah yang memenuhi kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Residual kendala sebagai uji kelayakan solusi.</li><li>Gradien, pengali Lagrange, dan kondisi stasioner KKT.</li><li>Hessian dan kelengkungan pada ruang arah layak untuk memastikan sifat minimum.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>QP berkendala linear memiliki fungsi tujuan kuadratik dan kendala linear. Untuk kendala kesamaan $a^\mathsf{T}z=b$, solusi layak memenuhi residual $r=a^\mathsf{T}z-b=0$. Kondisi stasioner ditulis $\nabla Q(z)+\lambda a=0$, dengan $\lambda$ pengali Lagrange. Hessian $\nabla^2 Q$ menentukan kelengkungan; untuk kendala kesamaan, arah layak $d$ memenuhi $a^\mathsf{T}d=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa kandidat, hitung residual kendala, gradien $\nabla Q$, dan Hessian $\nabla^2 Q$. Uji apakah terdapat $\lambda$ yang memenuhi $\nabla Q+\lambda a=0$. Selanjutnya, periksa $d^\mathsf{T}\nabla^2 Q\,d$ untuk semua arah layak tak nol: nilai positif memastikan minimum ketat pada himpunan layak. Terakhir, substitusikan kandidat ke fungsi tujuan. Pada $Q(x,y)=x^2+2y^2-6x-8y$ dengan $x+y=4$, kandidat $(x^*,y^*)=(7/3,5/3)$ memiliki residual $7/3+5/3-4=0$. Gradiennya $\nabla Q=(2x-6,4y-8)$, sehingga $\nabla Q(x^*,y^*)=(-4/3,-4/3)$. Dengan $\lambda=4/3$, kondisi stasioner terpenuhi: $\nabla Q+\lambda(1,1)=(0,0)$. Hessian $\nabla^2 Q=\begin{pmatrix}2&0\\0&4\end{pmatrix}$ positif definit, sehingga kelengkungan positif pada arah layak tak nol. Nilai tujuan $Q(x^*,y^*)=49/9+50/9-14-40/3=-49/3$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk memeriksa minimum, eliminasi $y=4-x$ menghasilkan $Q(x,4-x)=3x^2-14x$. Turunannya $6x-14=0$ memberi $x^*=7/3$ dan $y^*=5/3$. Nilai fungsi tujuan adalah $Q^*=-49/3$; residual kendala nol dan syarat stasioner terpenuhi.</li><li>Latihan: Periksa kandidat minimum $Q(x,y)=x^2+y^2$ dengan kendala $x+y=6$. Kunci: $(x^*,y^*)=(3,3)$, residual $0$, $\nabla Q=(6,6)$, $\lambda=-6$, Hessian $\begin{pmatrix}2&0\\0&2\end{pmatrix}$ positif definit, dan $Q^*=18$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi solusi untuk QP dengan kendala linear, terutama kendala kesamaan. Pembahasan tidak mencakup algoritma numerik, kendala nonlinear, atau analisis sensitivitas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 6 ke Subbab berikutnya pada Bab 6; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 11 (pemrograman kuadratik).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap residual kendala nol sudah membuktikan optimalitas; mengabaikan kondisi stasioner atau kelengkungan pada arah layak; salah menghitung gradien, pengali Lagrange, atau nilai fungsi tujuan; serta menyimpulkan minimum hanya dari Hessian tanpa mengaitkannya dengan arah yang memenuhi kendala.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan cara mencatat hasil penyelesaian pemrograman kuadratik berkendala linear agar solusi, nilai tujuan, dan verifikasi optimalitas dapat ditelusuri.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyajikan solusi QP secara ringkas dan dapat diperiksa, termasuk model, kendala, nilai optimal, serta pemeriksaan kondisi optimalitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Format pencatatan model kuadratik multipeubah dengan kendala linear.</li><li>Pencatatan solusi, nilai fungsi tujuan, dan status kelayakan.</li><li>Verifikasi solusi melalui kondisi Lagrange/KKT dan sifat Hessian.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Model QP yang dibahas berbentuk minimisasi $Q(x)=\frac{1}{2}x^\mathsf{T}Hx+c^\mathsf{T}x$ dengan kendala linear $Ax=b$ dan, bila ada, $Gx\leq d$. Catatan hasil memuat data model, titik solusi $x^*$, nilai tujuan $Q^*=Q(x^*)$, pengali kendala, serta bukti bahwa solusi memenuhi kendala dan kondisi optimalitas yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kendala kesamaan, bentuk Lagrangian $\mathcal{L}(x,\lambda)=Q(x)+\lambda^\mathsf{T}(Ax-b)$. Catat sistem stasioner $\nabla Q(x^*)+A^\mathsf{T}\lambda^*=0$, kelayakan $Ax^*=b$, dan nilai $Q(x^*)$. Hessian $\nabla^2Q(x)=H$ menentukan kekonveksan; jika $H$ positif definit, setiap titik layak yang memenuhi stasioneritas merupakan minimizer unik. Untuk kendala pertidaksamaan, catat pula kelayakan, nonnegativitas pengali, kelayakan komplementer, dan stasioneritas KKT.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $Q(x,y)=x^2+2y^2-6x-8y$ dengan kendala $x+y=4$. Lagrangian $\mathcal{L}=x^2+2y^2-6x-8y+\lambda(x+y-4)$. Kondisi stasioner memberi $2x-6+\lambda=0$ dan $4y-8+\lambda=0$; bersama kendala, diperoleh $x^*=\frac{7}{3}$, $y^*=\frac{5}{3}$, dan $\lambda^*=\frac{4}{3}$. Nilai tujuan $Q^*=\frac{49}{9}+\frac{50}{9}-14-\frac{40}{3}=-\frac{49}{3}$. Hessian $\begin{bmatrix}2&0\\0&4\end{bmatrix}$ positif definit; solusi layak dan stasioner ini merupakan minimizer unik.</li><li>Latihan: Minimalkan $Q(x,y)=x^2+2y^2-6x-8y$ dengan kendala $x+y=5$. Catat sistem Lagrange, solusi, nilai tujuan, dan pemeriksaan Hessian. Kunci: $\mathcal{L}=Q+\lambda(x+y-5)$; kondisi stasioner $2x-6+\lambda=0$, $4y-8+\lambda=0$, $x+y=5$ menghasilkan $(x^*,y^*)=(\frac{8}{3},\frac{7}{3})$ dan $\lambda^*=\frac{2}{3}$. Nilai optimal $Q^*=-\frac{58}{3}$; Hessian $\operatorname{diag}(2,4)$ positif definit, sehingga solusi merupakan minimizer unik.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada pencatatan dan verifikasi hasil QP dengan fungsi tujuan kuadratik dan kendala linear. Pembahasan tidak mencakup implementasi perangkat lunak, algoritma numerik terperinci, atau model berkendala nonlinear.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 6 ke Bab 7; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 11 (pemrograman kuadratik).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi melaporkan titik solusi tanpa memeriksa kendala, keliru menghitung nilai fungsi tujuan, mengabaikan tanda pengali akibat konvensi Lagrangian, dan menyimpulkan optimalitas tanpa memeriksa sifat Hessian atau kondisi KKT yang relevan.</p>
</details>

</details>

<details><summary><h2>Bab 7: Penyelesaian kuadratik sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan substitusi kendala untuk mereduksi masalah kuadratik dua peubah menjadi satu peubah.</p>

<details><summary><h3>A. Substitusi kendala</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyelesaikan bentuk kuadratik dua variabel dengan mengganti satu variabel menggunakan kendala linear, lalu mengoptimalkan fungsi satu variabel yang dihasilkan.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat mensubstitusikan kendala linear ke fungsi kuadratik, menyederhanakan hasilnya, dan menentukan titik optimum dengan turunan serta memeriksa bahwa titik tersebut memenuhi kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi kendala linear sebagai substitusi, misalnya $y=4-x$.</li><li>Reduksi fungsi kuadratik dua variabel menjadi fungsi kuadratik satu variabel.</li><li>Penentuan titik stasioner dan verifikasi nilai fungsi serta kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $Q(x,y)$ adalah fungsi kuadratik dan kendala linear dapat ditulis sebagai $y=\alpha-\beta x$. Substitusi kendala menghasilkan fungsi satu variabel $q(x)=Q(x,\alpha-\beta x)$. Titik layak harus memenuhi kendala tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kendala dalam bentuk eksplisit, substitusikan ke setiap kemunculan variabel terkait, lalu sederhanakan menjadi $q(x)$. Cari titik stasioner dengan menyelesaikan $q'(x)=0$; untuk memastikan minimum lokal, periksa $q''(x)>0$. Evaluasi $q$ pada titik kandidat dan pastikan pasangan $(x,y)$ memenuhi kendala. Contoh: untuk $Q(x,y)=x^2+xy+y^2$ dan $y=4-x$, diperoleh $q(x)=x^2+x(4-x)+(4-x)^2=x^2-4x+16$. Karena $q'(x)=2x-4$ dan $q''(x)=2>0$, titik minimum terjadi pada $x=2$, sehingga $y=4-2=2$ dan $Q(2,2)=12$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Selesaikan minimum $Q(x,y)=x^2+xy+y^2$ dengan kendala $x+y=4$. Hasil substitusi $y=4-x$ memberi titik minimum $(2,2)$ dengan nilai $12$.</li><li>Latihan: Tentukan minimum $Q(x,y)=2x^2+y^2$ dengan kendala $y=6-x$. Kunci: $q(x)=2x^2+(6-x)^2=3x^2-12x+36$; $q'(x)=6x-12=0$, sehingga $x=2$, $y=4$, dan nilai minimum $24$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada substitusi satu kendala linear yang dapat menyatakan satu variabel sebagai fungsi variabel lain. Kendala pertaksamaan, pemeriksaan keaktifan batas, dan formulasi kondisi KKT dibahas pada bagian tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 6 ke Subbab berikutnya pada Bab 7; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pemrograman kuadratik sederhana). Pada 7F, kendala pertaksamaan eksplisit $x\leq 2$ akan digunakan untuk menguji apakah batas tersebut aktif pada solusi.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi salah tanda saat mengganti variabel, tidak menyederhanakan seluruh suku setelah substitusi, menyamakan titik stasioner dengan optimum tanpa memeriksa turunan kedua, serta tidak memeriksa kembali kendala pada pasangan solusi.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyajikan contoh penyelesaian fungsi kuadratik dua variabel dengan substitusi kendala linear, termasuk pemeriksaan keaktifan kendala pertaksamaan $x\le 2$.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat mensubstitusikan kendala linear ke fungsi kuadratik, menentukan titik minimum, dan menguji apakah kendala pertaksamaan aktif pada solusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi fungsi dua variabel menjadi fungsi satu variabel menggunakan kendala linear.</li><li>Penentuan titik minimum melalui turunan pertama dan pemeriksaan kelengkungan.</li><li>Pengujian kendala $x\le 2$ dengan membandingkan batas kendala dan solusi tanpa pertaksamaan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi tujuan yang digunakan adalah $Q(x,y)=x^2+y^2-2x-6y$. Kendala kesamaan $x+y=4$ ditulis sebagai $y=4-x$. Pada variasi berkendala pertaksamaan, ditambahkan $x\le 2$. Kendala pertaksamaan disebut aktif jika berlaku sebagai kesamaan pada solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan $y=4-x$ ke fungsi tujuan: $Q(x,4-x)=x^2+(4-x)^2-2x-6(4-x)=2x^2-4x-8$. Turunannya adalah $Q'(x)=4x-4$ dan turunan keduanya $Q''(x)=4>0$, sehingga titik stasioner $x=1$ adalah minimum. Dari kendala, $y=4-1=3$ dan $Q(1,3)=-10$. Untuk variasi dengan $x\le2$, solusi tanpa pertaksamaan memenuhi $1<2$; kendala tidak aktif, sehingga solusi tetap $(1,3)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $Q(x,y)=x^2+y^2-2x-6y$ dengan kendala $x+y=4$ dan $x\le2$. Substitusi memberi $Q(x,4-x)=2x^2-4x-8$. Kondisi $4x-4=0$ menghasilkan $x=1$, lalu $y=3$. Karena $1<2$, kendala pertaksamaan tidak aktif; nilai minimum adalah $-10$.</li><li>Latihan: Minimalkan fungsi dan kendala yang sama, tetapi ganti pertaksamaan dengan $x\le0$. Kunci: Minimum pada garis kesamaan tanpa pertaksamaan terjadi di $x=1$, yang tidak memenuhi $x\le0$. Pada daerah layak $x\le0$, fungsi hasil substitusi menurun hingga $x=0$; solusi $(x,y)=(0,4)$, kendala aktif, dan $Q(0,4)=-8$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi kuadratik dua variabel dengan satu kendala kesamaan linear dan pemeriksaan satu kendala pertaksamaan linear. Metode numerik dan kasus dengan banyak kendala tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan bentuk fungsi kuadratik dan kendala linear yang diperkenalkan pada subbab sebelumnya di Bab 7, lalu menyiapkan pemeriksaan solusi berkendala pada subbab berikutnya di Bab 7; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pemrograman kuadratik sederhana).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi keliru mengembangkan $(4-x)^2$, menghilangkan suku setelah substitusi, menyimpulkan minimum hanya dari $Q'(x)=0$ tanpa memeriksa $Q''(x)$, serta menyebut kendala $x\le2$ aktif hanya karena kendala tersebut tercantum dalam model.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa solusi kuadratik hasil substitusi kendala linear dengan membandingkan nilai fungsi, memverifikasi syarat optimalitas, dan menguji keaktifan kendala pertaksamaan.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memeriksa solusi model kuadratik sederhana setelah kendala linear disubstitusikan, memastikan nilai optimum dan kelayakan solusi, serta menentukan apakah kendala pertaksamaan mengikat.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi fungsi objektif pada solusi kandidat dan pemeriksaan terhadap nilai di titik lain.</li><li>Verifikasi turunan, kelengkungan, dan kondisi optimalitas pada fungsi satu variabel hasil substitusi.</li><li>Pengujian kelayakan serta keaktifan kendala pertaksamaan pada solusi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $Q(x,y)=x^2+xy+y^2$ diminimumkan dengan kendala linear $x+y=4$. Substitusi $y=4-x$ menghasilkan $q(x)=Q(x,4-x)$. Jika terdapat kendala $x\leq 2$, ukuran slack-nya adalah $s=2-x$: kendala mengikat bila $s=0$ dan tidak mengikat bila $s&gt;0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan kendala secara eksplisit: $q(x)=Q(x,4-x)=x^2+x(4-x)+(4-x)^2=x^2-4x+16$. Turunannya $q'(x)=2x-4$ dan turunan keduanya $q''(x)=2&gt;0$, sehingga titik stasioner $x=2$ adalah minimum. Dari kendala linear, $y=4-2=2$; nilai objektifnya $Q(2,2)=12$, sama dengan $q(2)=12$. Untuk kendala tambahan $x\leq2$, solusi memenuhi $2\leq2$ dan slack-nya $s=2-2=0$, sehingga kendala mengikat. Pada bentuk satu variabel, kondisi KKT untuk minimisasi dengan $x-2\leq0$ ialah $q'(x)+\lambda=0$, $\lambda\geq0$, dan $\lambda(x-2)=0$. Di solusi tersebut, $\lambda=0$; kendala mengikat meskipun pengalinya nol.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk model di atas, verifikasi bahwa $(x,y)=(2,2)$ layak dan meminimumkan $Q$. Hasil substitusi memberi $q(x)=(x-2)^2+12$, sehingga $q(x)\geq12$ untuk setiap $x$; kesamaan terjadi pada $x=2$. Jika ditambahkan $x\leq2$, slack bernilai nol dan kendala mengikat.</li><li>Latihan: Periksa kembali solusi model dengan $Q(x,y)=x^2+xy+y^2$, $x+y=4$, dan $x\leq2$ menggunakan substitusi, turunan, serta slack. Kunci: $y=4-x$, $q(x)=x^2-4x+16=(x-2)^2+12$, sehingga solusi minimumnya $(2,2)$ dengan $Q=12$. Kendala $x\leq2$ layak dan mengikat karena slack $2-2=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pemeriksaan pada fungsi kuadratik dua variabel dengan kendala linear yang dapat disubstitusikan, serta pengujian satu kendala pertaksamaan $x\leq2$. Pembahasan tidak mencakup algoritme umum untuk sistem kuadratik berkendala atau pemrograman kuadratik berdimensi tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 7.B, yang membentuk solusi melalui substitusi kendala linear, ke Subbab 7.D, yang menggunakan solusi terverifikasi sebagai dasar pembahasan lanjutan tentang kendala. Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pemrograman kuadratik sederhana).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik stasioner otomatis layak tanpa memeriksa kendala; menghitung $Q(x,y)$ tanpa mengevaluasi kembali nilai setelah substitusi; menyimpulkan kendala tidak aktif hanya karena pengali KKT nol; dan mengabaikan pemeriksaan nilai fungsi serta tanda turunan kedua.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum penyelesaian kuadratik sederhana dengan mereduksi dua variabel melalui kendala linear, lalu memeriksa hasilnya terhadap kendala pertaksamaan.</p>
<h4>Tujuan</h4>
<p>Menentukan titik minimum kuadratik setelah substitusi kendala linear, memeriksa keoptimalan hasil, dan menguji apakah kendala pertaksamaan aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Substitusi eksplisit kendala linear ke fungsi kuadratik.</li><li>Pencarian titik stasioner dan pemeriksaan sifat minimum melalui turunan kedua.</li><li>Pengujian kendala $x\leq 2$ pada solusi, termasuk status aktifnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan fungsi $Q(x,y)=x^2+y^2$ dengan kendala linear $y=4-x$. Setelah substitusi, fungsi satu variabelnya adalah $q(x)=Q(x,4-x)$. Kendala pertaksamaan dinyatakan sebagai $g(x)=x-2\leq 0$; kendala ini aktif jika $g(x)=0$ pada solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusi memberi $q(x)=x^2+(4-x)^2=2x^2-8x+16$. Turunannya $q'(x)=4x-8$, sehingga titik stasioner memenuhi $x=2$; akibatnya $y=4-2=2$. Karena $q''(x)=4>0$, titik tersebut merupakan minimum. Untuk kendala $x\leq 2$, uji kandidat: $2\leq 2$ dan $g(2)=0$, sehingga kendala dipenuhi dan aktif. Dalam bentuk KKT, $q'(x)+\lambda=0$, $\lambda\geq 0$, dan $\lambda g(x)=0$; pada $x=2$, $\lambda=0$ memenuhi syarat tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $Q(x,y)=x^2+y^2$ dan $y=4-x$, substitusi menghasilkan $q(x)=2x^2-8x+16$. Minimum terjadi di $(x,y)=(2,2)$. Kendala $x\leq 2$ dipenuhi dengan kesamaan, jadi aktif.</li><li>Latihan: Untuk $Q(x,y)=2x^2+y^2$ dan $y=4-x$, tentukan minimum dengan substitusi, lalu uji kendala $x\leq 2$. Kunci: $q(x)=3x^2-8x+16$, $q'(x)=6x-8=0$ memberi $x=\frac{4}{3}$ dan $y=\frac{8}{3}$. Kendala dipenuhi secara ketat karena $\frac{4}{3}<2$, sehingga tidak aktif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada fungsi kuadratik dua variabel dengan satu kendala linear yang dapat disubstitusikan, serta pemeriksaan satu kendala pertaksamaan. Kasus banyak kendala, kendala nonlinier, dan algoritme numerik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 7 ke Subbab berikutnya pada Bab 7; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pemrograman kuadratik sederhana).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari ialah tidak mensubstitusikan kendala ke setiap suku fungsi, salah menghitung turunan fungsi hasil substitusi, menyimpulkan minimum hanya dari turunan pertama tanpa memeriksa turunan kedua, serta menyebut kendala aktif hanya karena kendala tersebut tercantum—keaktifan ditentukan dengan mengevaluasi kendala pada solusi.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Latihan memeriksa titik kritis fungsi kuadratik setelah kendala linear disubstitusikan secara eksplisit, lalu menentukan sifat titik tersebut melalui turunan kedua.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat membentuk fungsi satu variabel dari fungsi kuadratik dan kendala linear, menghitung titik kritis secara eksak, serta memeriksa apakah titik itu minimum atau maksimum pada garis kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Substitusi kendala linear ke fungsi kuadratik.</li><li>Pencarian titik kritis dengan turunan pertama dan pemeriksaan dengan turunan kedua.</li><li>Pembedaan titik kritis pada garis kendala dari titik stasioner fungsi tanpa kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi objektif adalah $Q(x,y)=x^2+xy+y^2$, dengan kendala linear $y=4-x$. Fungsi hasil substitusi ditulis $\phi(x)=Q(x,4-x)$. Titik kritis terkendala adalah nilai $x$ yang memenuhi $\phi'(x)=0$; pasangan variabelnya diperoleh dari kendala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan kendala secara langsung: $\phi(x)=Q(x,4-x)=x^2+x(4-x)+(4-x)^2=x^2-4x+16$. Turunan pertama dan kedua ialah $\phi'(x)=2x-4$ dan $\phi''(x)=2$. Persamaan $\phi'(x)=0$ memberi $x=2$, sehingga $y=4-2=2$. Karena $\phi''(2)=2>0$, titik $(2,2)$ merupakan minimum ketat pada garis kendala, dengan nilai $Q(2,2)=12$. Pemeriksaan ini hanya menetapkan sifat titik pada garis kendala, bukan sifat titik stasioner tanpa kendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $Q(x,y)=x^2+xy+y^2$ dan $y=4-x$, substitusi menghasilkan $\phi(x)=x^2-4x+16$. Titik kritisnya $x=2$, sehingga $(x,y)=(2,2)$; nilai $\phi''(2)=2>0$ memastikan minimum ketat pada garis kendala.</li><li>Latihan: Dengan fungsi dan kendala yang sama, verifikasi nilai fungsi di titik kritis, lalu jelaskan mengapa pemeriksaan turunan kedua dilakukan pada $\phi$, bukan hanya pada $Q$. Kunci: $\phi(2)=12$ dan $\phi''(2)=2>0$, sehingga $(2,2)$ adalah minimum ketat pada garis kendala. Turunan kedua $\phi$ mengukur kelengkungan fungsi setelah kendala diterapkan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pencarian dan pemeriksaan titik kritis pada satu kendala linear berupa persamaan. Kendala pertaksamaan, pengujian keaktifan kendala, dan kondisi KKT dibahas pada subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.D dengan menerapkan substitusi kendala linear dan menyiapkan pengujian kendala pertaksamaan pada Subbab 7.F, termasuk kendala eksplisit $x\leq 2$ serta pemeriksaan apakah kendala tersebut aktif pada solusi; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pemrograman kuadratik sederhana).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari ialah tidak mensubstitusikan kendala sebelum menurunkan fungsi, salah mengembangkan $(4-x)^2$, menganggap titik kritis fungsi satu variabel otomatis merupakan titik stasioner fungsi tanpa kendala, dan menyimpulkan jenis titik tanpa memeriksa tanda turunan kedua.</p>
</details>

<details><summary><h3>F. Uji kendala x<=2 pada substitusi kuadratik</h3></summary>
<p><strong>Brief:</strong> Substitusi kendala linear $y=4-x$ ke fungsi kuadratik, lalu uji apakah kendala $x\leq 2$ aktif pada solusi minimum.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mereduksi fungsi kuadratik dua variabel menjadi fungsi satu variabel melalui substitusi eksplisit, menentukan minimum pada domain berkendala, dan menguji keaktifan kendala pertaksamaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Substitusi persamaan linear $y=4-x$ ke fungsi kuadratik $Q(x,y)$.</li><li>Penentuan titik minimum tanpa kendala pertaksamaan dan pemeriksaan kelayakannya terhadap $x\leq 2$.</li><li>Uji kendala aktif melalui solusi batas dan kondisi stasioner.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $Q(x,y)=(x-3)^2+(y-1)^2$ akan diminimumkan dengan kendala kesetaraan $y=4-x$ dan kendala pertaksamaan $x\leq 2$. Kendala pertaksamaan aktif jika solusi memenuhi $x=2$; kendala tidak aktif jika solusi memenuhi $x<2$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan $y=4-x$ secara langsung: $Q(x,4-x)=(x-3)^2+((4-x)-1)^2=2(x-3)^2$. Turunannya adalah $Q'(x)=4(x-3)$, sehingga titik stasioner tanpa kendala pertaksamaan ialah $x=3$. Karena $3>2$, titik itu tidak layak. Pada domain $x\leq 2$, fungsi menurun hingga $x=2$, sehingga minimum tercapai pada $x^*=2$, dengan $y^*=4-2=2$ dan $Q(2,2)=2$. Kendala aktif karena $x^*=2$. Pemeriksaan KKT setelah substitusi memberi $Q'(2)+\lambda=0$, sehingga $\lambda=4\geq 0$ untuk kendala $x-2\leq 0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $Q(x,y)=(x-3)^2+(y-1)^2$, kendala $y=4-x$ dan $x\leq 2$, hasil substitusi adalah $2(x-3)^2$. Solusi minimum layak ialah $(x^*,y^*)=(2,2)$, dengan nilai objektif $2$; kendala $x\leq 2$ aktif.</li><li>Latihan: Minimalkan $Q(x,y)=(x-1)^2+(y-3)^2$ dengan kendala $y=4-x$ dan $x\leq 2$. Kunci: $Q(x,4-x)=2(x-1)^2$; minimum terjadi pada $(x^*,y^*)=(1,3)$, nilai objektif $0$, dan kendala tidak aktif karena $1<2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas fungsi kuadratik sederhana dengan satu kendala kesetaraan linear yang disubstitusikan langsung dan satu kendala pertaksamaan satu variabel. Pembahasan tidak mencakup algoritma optimisasi kuadratik umum atau sistem banyak kendala.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 7 ke Bab 8; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (pemrograman kuadratik sederhana).</p>
<h4>Kesalahan umum</h4>
<p>Mengganti $y$ tanpa menyubstitusikannya ke seluruh fungsi objektif; menerima titik stasioner yang melanggar $x\leq 2$; serta menyebut kendala aktif hanya karena kendala tercantum, bukan karena solusi memenuhi $x=2$.</p>
</details>

</details>

<details><summary><h2>Bab 8: Fungsi cekung dan cembung</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan sifat cembung-cekung fungsi dengan jaminan optimum global tunggal.</p>

<details><summary><h3>A. Ciri hasil optimum</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggunakan tanda turunan kedua untuk mengklasifikasikan fungsi dan menentukan kapan titik stasioner menjadi hasil optimum, serta membedakan titik belok dari titik maksimum atau minimum.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari subbab ini, pembaca dapat mengklasifikasikan fungsi sebagai cekung atau cembung pada suatu interval, menguji sifat optimum titik stasioner, dan mengenali titik belok yang bukan titik optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Klasifikasi fungsi cekung melalui $f''(x)<0$ dan kaitannya dengan maksimum.</li><li>Klasifikasi fungsi cembung melalui $f''(x)>0$ dan kaitannya dengan minimum.</li><li>Titik belok: perubahan kecekungan, termasuk contoh $f(x)=x^3$, yang titik stasionernya bukan optimum.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada interval, fungsi dua kali terdiferensialkan disebut cekung ketat jika $f''(x)<0$ dan cembung ketat jika $f''(x)>0$. Titik stasioner $x^\ast$ memenuhi $f'(x^\ast)=0$. Titik belok adalah titik tempat kecekungan berubah; kondisi $f''(x^\ast)=0$ saja belum cukup untuk menetapkannya. Untuk fungsi satu variabel, istilah cekung dan cembung di sini merujuk berturut-turut pada bentuk konkaf dan konveks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan titik stasioner dengan menyelesaikan $f'(x)=0$, lalu periksa tanda $f''$ pada interval di sekitar titik tersebut. Jika $f''(x^\ast)<0$, titik stasioner merupakan maksimum lokal ketat; jika $f''(x^\ast)>0$, titik itu merupakan minimum lokal ketat. Jika $f''(x^\ast)=0$, uji turunan kedua tidak menentukan hasil: periksa perubahan tanda $f''$ atau bandingkan nilai fungsi di sekitar titik. Pada interval konveks, setiap minimum lokal interior juga merupakan minimum global; pada interval konkaf, setiap maksimum lokal interior juga merupakan maksimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3$, diperoleh $f'(x)=3x^2$ dan $f''(x)=6x$. Di $x=0$, $f'(0)=0$ dan $f''(0)=0$, sedangkan $f''$ berubah tanda dari negatif ke positif. Jadi, $x=0$ adalah titik belok, bukan maksimum atau minimum.</li><li>Latihan: Klasifikasikan titik stasioner $f(x)=x^2-4x+1$. Kunci: $f'(x)=2x-4=0$ memberi $x^\ast=2$; $f''(x)=2>0$, sehingga $x=2$ adalah minimum ketat dengan nilai $f(2)=-3$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas klasifikasi melalui turunan kedua dan syarat cukup optimum untuk fungsi satu variabel yang terdiferensialkan. Pembahasan kendala eksplisit, termasuk pembatasan $x\geq 1$, ditempatkan pada subbab kendala; hasil uji tanda turunan kedua tidak menggantikan pemeriksaan batas domain.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 7 ke Subbab berikutnya pada Bab 8; Sumber: Boyd &amp; Vandenberghe (2004), Bab 3 (fungsi cembung dan cekung).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f''(x^\ast)=0$ sebagai bukti titik belok atau optimum; menyimpulkan maksimum dari $f''<0$ tanpa memastikan $f'(x^\ast)=0$; dan menyamakan maksimum lokal dengan maksimum global tanpa memeriksa kecekungan pada seluruh interval yang relevan.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Studi kasus mengklasifikasikan fungsi sebagai cekung, cembung, atau tidak keduanya pada domain tertentu, lalu menguji pengaruh kendala eksplisit $x\geq 1$.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menentukan kekonkavan dan kecembungan fungsi melalui turunan kedua, mengidentifikasi titik belok, serta memeriksa sifat fungsi pada domain berkendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi cekung: $f''(x)<0$ pada suatu interval; fungsi cembung: $f''(x)>0$ pada interval tersebut.</li><li>Klasifikasi eksplisit: cekung, cembung, dan tidak cekung maupun cembung pada domain yang ditinjau; fungsi $f(x)=x^3$ memiliki titik belok di $x=0$.</li><li>Pengujian sifat fungsi pada domain berkendala $x\geq 1$, termasuk penentuan ekstrem pada domain itu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada interval terbuka, fungsi dua kali terdiferensialkan dengan $f''(x)<0$ bersifat cekung, sedangkan fungsi dengan $f''(x)>0$ bersifat cembung. Untuk $f(x)=x^3$, berlaku $f''(x)=6x$: nilainya negatif jika $x<0$ dan positif jika $x>0$. Karena itu, fungsi tersebut tidak cekung maupun cembung pada seluruh $\mathbb{R}$, dan $(0,0)$ adalah titik beloknya. Domain berkendala ditulis $D=[1,\infty)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $f'(x)$ dan $f''(x)$, lalu tentukan tanda $f''$ pada setiap interval domain. Tanda negatif mengklasifikasikan fungsi sebagai cekung; tanda positif mengklasifikasikannya sebagai cembung. Jika tanda berubah di sekitar titik dan fungsi kontinu di sana, periksa titik tersebut sebagai kandidat titik belok. Untuk kendala $x\geq1$, ulangi pemeriksaan tanda hanya pada $[1,\infty)$; ekstrem pada domain tertutup tersebut dapat terjadi di titik batas $x=1$ maupun di titik stasioner yang termasuk domain.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^2$, $f''(x)=2>0$, sehingga $f$ cembung pada $\mathbb{R}$. Pada domain $x\geq1$, nilai minimumnya $f(1)=1$. Untuk $g(x)=-x^2$, $g''(x)=-2<0$, sehingga $g$ cekung pada $\mathbb{R}$; pada domain $x\geq1$, nilai maksimumnya $g(1)=-1$. Untuk $h(x)=x^3$, $h''(x)=6x$ berubah tanda di $0$, sehingga $h$ tidak cekung maupun cembung pada seluruh $\mathbb{R}$ dan memiliki titik belok $(0,0)$.</li><li>Latihan: Klasifikasikan $p(x)=x^3$ pada domain $x\geq1$ dan tentukan apakah $p$ memiliki titik belok dalam domain itu. Kunci: $p''(x)=6x>0$ untuk $x\geq1$, sehingga $p$ cembung pada domain tersebut; titik belok $x=0$ tidak termasuk domain.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi satu variabel yang dua kali terdiferensialkan dan pemeriksaan tanda turunan kedua. Tidak dibahas kriteria kecembungan dengan matriks Hessian, optimisasi multivariabel, atau metode pengali Lagrange.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan kriteria turunan yang dibangun pada subbab sebelumnya di Bab 8 melalui contoh klasifikasi dan domain berkendala, lalu menyiapkan penggunaan sifat cekung dan cembung pada subbab berikutnya di Bab 8. Sumber: Boyd &amp; Vandenberghe (2004), Bab 3 (fungsi cembung dan cekung).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tanda $f''$ pada satu titik cukup untuk mengklasifikasikan fungsi pada seluruh domain; menyimpulkan fungsi cekung atau cembung global dari tanda yang berubah; menyebut $x=0$ titik belok tanpa memastikan perubahan kecekungan; serta mengabaikan bahwa kendala $x\geq1$ mengubah domain pengujian dan dapat menjadikan titik batas sebagai ekstrem.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa hasil klasifikasi kekonkafan, kecembungan, dan titik belok dengan menautkan tanda turunan kedua pada interval yang ditinjau.</p>
<h4>Tujuan</h4>
<p>Memvalidasi klasifikasi fungsi dari turunan keduanya, membedakan fungsi cekung (konkaf), fungsi cembung, dan titik belok, serta memeriksa bahwa kesimpulan berlaku pada interval yang dinyatakan.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi cekung (konkaf): jika $f''(x)<0$ pada suatu interval, grafiknya cekung ke bawah pada interval itu.</li><li>Fungsi cembung: jika $f''(x)>0$ pada suatu interval, grafiknya cekung ke atas pada interval itu.</li><li>Titik belok: titik tempat kecekungan berubah; untuk $f(x)=x^3$, perubahan tanda $f''$ terjadi di $x=0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi dua kali terdiferensialkan pada interval $I$, syarat $f''(x)<0$ di seluruh $I$ menunjukkan fungsi cekung (konkaf), sedangkan $f''(x)>0$ di seluruh $I$ menunjukkan fungsi cembung. Titik $x_0$ adalah absis titik belok apabila kecekungan berubah ketika melewati $x_0$. Kesamaan $f''(x_0)=0$ saja tidak cukup untuk menetapkan titik belok.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $f''(x)$, tentukan nol dan titik tempat turunan kedua tidak terdefinisi, lalu bagi domain menjadi interval-interval. Uji tanda $f''$ pada setiap interval: tanda negatif mengklasifikasikan fungsi sebagai cekung (konkaf), tanda positif sebagai cembung. Kandidat titik belok diterima hanya jika tanda berubah pada kedua sisinya. Untuk $f(x)=x^3$, diperoleh $f'(x)=3x^2$ dan $f''(x)=6x$; maka $f''(x)<0$ untuk $x<0$, $f''(x)>0$ untuk $x>0$, sehingga $(0,0)$ merupakan titik belok.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Periksa $f(x)=x^3$. Karena $f''(x)=6x$, fungsi cekung (konkaf) pada $(-\infty,0)$, cembung pada $(0,\infty)$, dan memiliki titik belok di $(0,0)$.</li><li>Latihan: Klasifikasikan $g(x)=x^2$ pada $\mathbb{R}$. Kunci: $g''(x)=2>0$ untuk semua $x$, jadi $g$ cembung pada $\mathbb{R}$; tidak ada titik belok.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan tanda turunan kedua dan perubahan kecekungan untuk fungsi satu variabel. Penerapan dengan kendala eksplisit $x\geq1$ pada fungsi cembung atau cekung dibahas pada Subbab 8.E; kendala tersebut membatasi domain pemeriksaan dan tidak mengubah uji tanda turunan kedua pada domain yang tersisa.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan kriteria turunan kedua yang dibangun pada Subbab sebelumnya untuk memeriksa klasifikasi fungsi, lalu menyiapkan penerapannya pada Subbab berikutnya, termasuk pemeriksaan domain berkendala seperti $x\geq1$ pada Subbab 8.E; Sumber: Boyd &amp; Vandenberghe (2004), Bab 3 (fungsi cembung dan cekung).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f''(x_0)=0$ otomatis membuktikan adanya titik belok; mengabaikan perubahan tanda di sekitar kandidat; menyebut fungsi cekung (konkaf) sebagai cembung atau sebaliknya; dan menyimpulkan sifat pada seluruh domain hanya dari pengujian satu titik.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum kriteria turunan kedua untuk mengklasifikasikan fungsi cekung, cembung, dan fungsi yang memiliki titik belok, sebagai penutup pembahasan bentuk kelengkungan fungsi.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan fungsi cekung dan cembung melalui tanda turunan kedua, serta mengidentifikasi titik belok dengan memeriksa perubahan tanda turunan kedua.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi cekung (konkaf): $f''(x)<0$ pada suatu interval.</li><li>Fungsi cembung: $f''(x)>0$ pada suatu interval.</li><li>Titik belok: perubahan kecekungan; untuk $f(x)=x^3$, titik belok terjadi di $x=0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi dua kali terdiferensialkan pada suatu interval, $f''(x)<0$ di seluruh interval menyatakan bahwa $f$ cekung (konkaf), sedangkan $f''(x)>0$ di seluruh interval menyatakan bahwa $f$ cembung. Titik $x_0$ merupakan titik belok apabila kecekungan fungsi berubah saat melewati $x_0$. Syarat $f''(x_0)=0$ saja tidak cukup untuk memastikan adanya titik belok.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $f''(x)$, lalu tentukan tandanya pada interval yang ditinjau. Tanda negatif mengklasifikasikan fungsi sebagai cekung; tanda positif mengklasifikasikannya sebagai cembung. Untuk menguji titik belok, periksa perubahan tanda $f''$ di sekitar kandidat. Pada $f(x)=x^3$, diperoleh $f'(x)=3x^2$ dan $f''(x)=6x$. Karena $f''(x)<0$ untuk $x<0$ dan $f''(x)>0$ untuk $x>0$, terjadi perubahan kecekungan di $x=0$; titik beloknya adalah $(0,0)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3$, klasifikasinya adalah cekung pada $(-\infty,0)$, cembung pada $(0,\infty)$, dan memiliki titik belok di $(0,0)$.</li><li>Latihan: Klasifikasikan $g(x)=x^2$ pada $\mathbb{R}$. Kunci: $g''(x)=2>0$, sehingga $g$ cembung pada $\mathbb{R}$ dan tidak memiliki titik belok.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menyimpulkan klasifikasi berdasarkan turunan kedua dan perubahan tandanya. Pengujian fungsi cembung atau cekung dengan kendala eksplisit $x\geq 1$ dibahas pada Subbab 8.E, bukan di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum kriteria turunan kedua dari subbab sebelumnya pada Bab 8 dan mengantar penerapannya pada pengujian fungsi dengan kendala eksplisit $x\geq 1$ di Subbab 8.E; Sumber: Boyd &amp; Vandenberghe (2004), Bab 3 (fungsi cembung dan cekung).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $f''(x_0)=0$ dengan kepastian titik belok; mengabaikan pemeriksaan perubahan tanda di sekitar $x_0$; serta tertukar antara tanda turunan kedua untuk fungsi cekung dan cembung.</p>
</details>

<details><summary><h3>E. Uji kendala x>=1 pada fungsi cembung dan cekung</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguji kecembungan dan kecekungan fungsi pada domain berkendala $x\ge 1$, dengan membedakan sifat fungsi pada seluruh domain dari sifatnya setelah pembatasan domain.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah fungsi cembung atau cekung pada $[1,\infty)$ menggunakan turunan kedua, serta mengenali titik belok dan pengaruh pembatasan domain terhadap klasifikasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi cekung (konkaf): jika $f''(x)<0$ pada interior domain, fungsi cekung di sana.</li><li>Fungsi cembung: jika $f''(x)>0$ pada interior domain, fungsi cembung di sana.</li><li>Titik belok: pada $f(x)=x^3$, $f''(x)=6x$ berubah tanda di $x=0$, sehingga $(0,0)$ adalah titik belok; fungsi cekung pada $(-\infty,0)$ dan cembung pada $(0,\infty)$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi dua kali terdiferensialkan pada interval, $f''(x)>0$ di interior interval mengimplikasikan kecembungan, sedangkan $f''(x)<0$ mengimplikasikan kecekungan. Jika $f''$ berubah tanda melewati suatu titik, titik pada grafik tersebut dapat menjadi titik belok. Domain berkendala pada subbab ini adalah $[1,\infty)$; pengujian turunan kedua dilakukan pada interiornya, yaitu $(1,\infty)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan $f''(x)$, lalu uji tandanya untuk setiap $x>1$. Tanda positif menetapkan kecembungan pada domain berkendala; tanda negatif menetapkan kecekungan. Periksa perubahan tanda untuk mengidentifikasi titik belok, lalu pastikan titik tersebut termasuk domain yang sedang dikaji. Pembatasan ke $x\ge1$ dapat menghilangkan bagian domain tempat tanda turunan kedua berbeda, tetapi tidak mengubah nilai turunannya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3$, $f''(x)=6x$. Pada seluruh garis bilangan, fungsi cekung untuk $x<0$, cembung untuk $x>0$, dan memiliki titik belok di $(0,0)$. Jika domain dibatasi menjadi $x\ge1$, maka $f''(x)>0$ untuk semua $x>1$, sehingga fungsi cembung pada domain tersebut dan titik beloknya tidak termasuk domain.</li><li>Latihan: Uji kecekungan $g(x)=-x^2$ pada $x\ge1$. Kunci: $g''(x)=-2<0$ untuk $x>1$, sehingga $g$ cekung pada $[1,\infty)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi satu variabel yang dua kali terdiferensialkan dan pada uji tanda turunan kedua untuk domain $x\ge1$. Uji turunan pertama untuk mencari ekstrem, pengali Lagrange, kondisi KKT, dan optimasi kuadratik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Berangkat dari pengujian turunan kedua pada subbab sebelumnya di Bab 8, subbab ini menambahkan pembatasan domain $x\ge1$ sebelum hasil klasifikasi digunakan pada Bab 9. Sumber: Boyd &amp; Vandenberghe (2004), Bab 3 (fungsi cembung dan cekung).</p>
<h4>Kesalahan umum</h4>
<p>Menguji tanda $f''$ di luar domain yang ditetapkan; menganggap $f''(x)=0$ pada satu titik cukup untuk membuktikan titik belok tanpa memeriksa perubahan tanda; atau menyimpulkan bahwa sifat fungsi pada seluruh garis bilangan otomatis sama dengan sifatnya pada $[1,\infty)$.</p>
</details>

</details>

<details><summary><h2>Bab 9: Optimum lokal dan global</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan titik stasioner lokal dengan ekstrem global pada domain terbatas.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan ekstrem lokal dan global fungsi polinomial pada domain tertutup dengan memeriksa titik kritis interior dan kedua titik ujung.</p>
<h4>Tujuan</h4>
<p>Menentukan ekstrem lokal dan global pada interval tertutup, serta menjelaskan mengapa nilai fungsi di titik kritis saja tidak cukup untuk menetapkan ekstrem global.</p>
<h4>Poin bahasan</h4>
<ul><li>Menentukan titik kritis interior melalui turunan pertama.</li><li>Mengevaluasi fungsi pada titik kritis dan kedua ujung domain tertutup.</li><li>Membandingkan seluruh nilai untuk menetapkan maksimum dan minimum global.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik interior $c$ merupakan titik maksimum lokal jika nilai fungsi di sekitarnya tidak melebihi $f(c)$; definisi minimum lokal berlaku dengan ketaksamaan terbalik. Pada domain tertutup $[a,b]$, maksimum dan minimum global ditentukan dengan membandingkan nilai fungsi pada semua titik kritis interior dan titik ujung $a$ serta $b$. Titik ujung juga dapat menjadi ekstrem relatif terhadap domain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk fungsi terdiferensialkan pada $(a,b)$, cari titik kritis dari $f'(x)=0$ atau titik interior tempat $f'$ tidak terdefinisi. Bentuk himpunan kandidat yang terdiri atas titik-titik kritis dan $a,b$, lalu hitung serta bandingkan nilai $f$ pada setiap kandidat. Nilai terbesar adalah maksimum global dan nilai terkecil adalah minimum global pada $[a,b]$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3-3x$ pada $[-2,2]$, diperoleh $f'(x)=3x^2-3=0$ saat $x=-1$ atau $x=1$. Karena $f''(x)=6x$, titik $x=-1$ adalah maksimum lokal dengan $f(-1)=2$, sedangkan $x=1$ adalah minimum lokal dengan $f(1)=-2$. Nilai di ujung ialah $f(-2)=-2$ dan $f(2)=2$. Perbandingan seluruh kandidat menunjukkan minimum global $-2$ pada $x=-2$ dan $x=1$, serta maksimum global $2$ pada $x=-1$ dan $x=2$.</li><li>Latihan: Tentukan ekstrem lokal dan global $g(x)=x^3-3x$ pada $[-1,2]$. Kunci: Titik kritis interior $x=1$ adalah minimum lokal, dengan $g(1)=-2$. Nilai kandidat: $g(-1)=2$, $g(1)=-2$, dan $g(2)=2$. Maksimum global $2$ dicapai pada $x=-1$ dan $x=2$; minimum global $-2$ dicapai pada $x=1$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi polinomial kontinu dan terdiferensialkan pada interval tertutup. Metode ini tidak membahas optimasi dengan kendala, fungsi beberapa variabel, atau prosedur numerik.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8 melalui penggunaan turunan untuk menemukan titik kritis, lalu menjadi landasan bagi pembahasan berikutnya pada Bab 9 tentang penentuan optimum; Sumber: Taha (2017), Bab 20 (ekstrem lokal vs global).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik kritis otomatis sebagai ekstrem global, mengabaikan titik ujung domain, atau menyimpulkan maksimum dan minimum global tanpa membandingkan semua nilai kandidat.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa optimum lokal dan global fungsi pada interval tertutup dengan membandingkan nilai fungsi di semua titik kritis interior dan titik ujung.</p>
<h4>Tujuan</h4>
<p>Menentukan dan memeriksa nilai maksimum serta minimum global fungsi pada domain tertutup $[a,b]$, sekaligus membedakannya dari optimum lokal.</p>
<h4>Poin bahasan</h4>
<ul><li>Kandidat optimum pada interval tertutup: titik kritis di bagian interior dan kedua titik ujung.</li><li>Perbandingan nilai fungsi pada seluruh kandidat untuk menetapkan maksimum dan minimum global.</li><li>Pembedaan optimum lokal dari optimum global melalui nilai fungsi dan domain yang ditinjau.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis interior adalah $c\in(a,b)$ saat $f'(c)=0$ atau $f'(c)$ tidak terdefinisi. Untuk fungsi kontinu pada $[a,b]$, kandidat nilai ekstrem global mencakup nilai di titik kritis interior dan di $a$ serta $b$. Maksimum global terjadi di $x^*\in[a,b]$ jika $f(x^*)\ge f(x)$ untuk setiap $x\in[a,b]$; minimum global didefinisikan dengan pertidaksamaan sebaliknya. Optimum lokal hanya membandingkan nilai pada lingkungan titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun himpunan kandidat $C=\{a,b\}\cup\{c\in(a,b):f'(c)=0\text{ atau }f'(c)\text{ tidak terdefinisi}\}$. Hitung $f(x)$ untuk setiap $x\in C$, lalu bandingkan seluruh hasil: nilai terbesar memberikan maksimum global dan nilai terkecil memberikan minimum global. Untuk $f(x)=x^3-3x$ pada $[-2,2]$, diperoleh $f'(x)=3x^2-3=3(x-1)(x+1)$, sehingga titik kritisnya $x=-1$ dan $x=1$. Nilai kandidat: $f(-2)=-2$, $f(-1)=2$, $f(1)=-2$, dan $f(2)=2$. Jadi maksimum global bernilai $2$ pada $x=-1$ dan $x=2$, sedangkan minimum global bernilai $-2$ pada $x=-2$ dan $x=1$. Titik $x=-1$ adalah maksimum lokal dan $x=1$ adalah minimum lokal.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $f(x)=x^3-3x$ di $[-2,2]$, perbandingan keempat nilai kandidat menunjukkan bahwa titik kritis tidak selalu menjadi satu-satunya lokasi optimum global; kedua ujung juga harus diperiksa.</li><li>Latihan: Tentukan titik kritis interior dan optimum global $g(x)=x^3-12x$ pada $[-1,4]$. Kunci: $g'(x)=3x^2-12=0$ memberi $x=-2,2$; hanya $x=2$ berada di interior. Nilai kandidat $g(-1)=11$, $g(2)=-16$, dan $g(4)=16$. Maksimum global $16$ di $x=4$; minimum global $-16$ di $x=2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi satu variabel kontinu di interval tertutup dan terbatas, dengan kandidat titik kritis serta titik ujung yang dapat diperiksa secara eksak. Metode ini tidak membahas optimasi pada domain terbuka, domain tak terbatas, atau fungsi banyak variabel.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan titik kritis yang telah diperoleh pada subbab sebelumnya di Bab 9, kemudian melengkapi pemeriksaan dengan titik ujung untuk menetapkan optimum global. Hasil perbandingan menjadi dasar bagi subbab berikutnya dalam Bab 9 untuk menerapkan pembedaan optimum lokal dan global pada pembahasan selanjutnya. Sumber: Taha (2017), Bab 20 (ekstrem lokal vs global).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik kritis otomatis merupakan optimum global, mengabaikan satu atau kedua titik ujung, membandingkan turunan alih-alih nilai fungsi, atau menyebut optimum lokal sebagai global tanpa membandingkannya dengan semua kandidat dalam domain.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum cara menentukan optimum global pada interval tertutup dengan membandingkan nilai fungsi di titik kritis interior dan kedua ujung domain.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat membedakan optimum lokal dari optimum global, menentukan kandidat ekstrem pada domain tertutup, lalu menetapkan nilai minimum dan maksimum global melalui perbandingan nilai fungsi.</p>
<h4>Poin bahasan</h4>
<ul><li>Teorema nilai ekstrem: fungsi kontinu pada interval tertutup $[a,b]$ mencapai nilai minimum dan maksimum global.</li><li>Kandidat optimum global terdiri atas titik kritis di bagian dalam interval dan titik ujung $a$ serta $b$.</li><li>Optimum lokal tidak otomatis menjadi optimum global; seluruh kandidat harus dibandingkan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik $c\in(a,b)$ disebut titik kritis jika $f'(c)=0$ atau turunan $f'(c)$ tidak ada. Minimum global pada $[a,b]$ adalah nilai terkecil di antara semua $f(x)$ untuk $x\in[a,b]$; maksimum global adalah nilai terbesar. Optimum lokal hanya membandingkan nilai fungsi di sekitar titik tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk fungsi kontinu $f$ pada $[a,b]$: tentukan semua titik kritis dalam $(a,b)$, hitung nilai $f$ pada setiap titik kritis dan pada $a,b$, lalu bandingkan seluruh nilai tersebut. Contoh $f(x)=x^3-3x$ pada $[-2,2]$: $f'(x)=3x^2-3=3(x-1)(x+1)$, sehingga titik kritisnya $x=-1,1$. Nilai kandidat: $f(-2)=-2$, $f(-1)=2$, $f(1)=-2$, dan $f(2)=2$. Karena $f''(x)=6x$, $x=-1$ adalah maksimum lokal dan $x=1$ minimum lokal. Perbandingan semua kandidat menunjukkan minimum global $-2$ pada $x=-2$ dan $x=1$, serta maksimum global $2$ pada $x=-1$ dan $x=2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $f(x)=x^3-3x$ di $[-2,2]$, nilai minimum global adalah $-2$ dan nilai maksimum global adalah $2$; keduanya masing-masing dicapai pada dua titik.</li><li>Latihan: Tentukan ekstrem lokal dan global $g(x)=x^4-2x^2$ pada $[-2,2]$. Kunci: $g'(x)=4x(x^2-1)$, sehingga titik kritisnya $-1,0,1$. Nilai di titik kritis dan ujung: $g(-2)=8$, $g(-1)=-1$, $g(0)=0$, $g(1)=-1$, $g(2)=8$. Maksimum lokal terjadi di $x=0$ dengan nilai $0$; minimum lokal terjadi di $x=\pm1$ dengan nilai $-1$. Minimum global $-1$ dicapai di $x=\pm1$, sedangkan maksimum global $8$ dicapai di $x=\pm2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi satu variabel yang kontinu di interval tertutup dan dapat dianalisis dengan turunan. Kasus domain terbuka, interval tak terbatas, dan optimasi dengan kendala tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan pembahasan sebelumnya tentang optimum lokal dengan prosedur perbandingan kandidat untuk menetapkan optimum global, lalu menyiapkan penerapan penalaran tersebut pada subbab berikutnya dalam Bab 9. Sumber: Taha (2017), Bab 20 (ekstrem lokal vs global).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik kritis sebagai optimum global tanpa memeriksa ujung interval; menyamakan optimum lokal dengan optimum global; atau membandingkan lokasi kandidat, bukan nilai fungsi pada kandidat tersebut.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum pencatatan kandidat optimum lokal dan global pada interval tertutup dengan membandingkan nilai fungsi di titik kritis interior dan kedua ujung interval.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun tabel evaluasi kandidat, membedakan optimum lokal dari optimum global, serta menentukan semua titik pencapai optimum pada domain tertutup $[a,b]$.</p>
<h4>Poin bahasan</h4>
<ul><li>Kandidat optimum global: titik kritis interior dan titik ujung domain.</li><li>Perbandingan nilai fungsi pada seluruh kandidat, termasuk nilai yang sama di beberapa titik.</li><li>Pencatatan jenis optimum beserta titik dan nilai fungsinya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi kontinu $f$ pada $[a,b]$, optimum global dicari dengan membandingkan $f(a)$, $f(b)$, dan nilai fungsi pada titik kritis interior, yaitu titik $c\in(a,b)$ dengan $f'(c)=0$ atau $f'(c)$ tidak terdefinisi. Titik yang memberi nilai terbesar mencapai maksimum global; titik yang memberi nilai terkecil mencapai minimum global. Optimum lokal interior hanya membandingkan nilai fungsi pada lingkungan titik tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan semua titik kritis interior dengan menyelesaikan $f'(x)=0$ dan memeriksa titik tempat turunan tidak terdefinisi. Bentuk himpunan kandidat $C=\{a,b\}\cup\{c\in(a,b):f'(c)=0\text{ atau }f'(c)\text{ tidak terdefinisi}\}$. Hitung $f(x)$ untuk setiap $x\in C$, lalu bandingkan seluruh hasil: $\max_{x\in[a,b]}f(x)=\max_{x\in C}f(x)$ dan $\min_{x\in[a,b]}f(x)=\min_{x\in C}f(x)$. Catat semua titik yang mencapai nilai terbesar atau terkecil, termasuk jika terjadi nilai seri.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3-3x$ pada $[-2,2]$, diperoleh $f'(x)=3x^2-3=3(x-1)(x+1)$, sehingga titik kritis interiornya $x=-1$ dan $x=1$. Nilainya: $f(-2)=-2$, $f(-1)=2$, $f(1)=-2$, dan $f(2)=2$. Jadi, maksimum global $2$ dicapai di $x=-1$ dan $x=2$, sedangkan minimum global $-2$ dicapai di $x=-2$ dan $x=1$. Titik kritis $-1$ merupakan maksimum lokal interior dan titik kritis $1$ merupakan minimum lokal interior.</li><li>Latihan: Tentukan semua titik dan nilai optimum global $g(x)=x^3-3x$ pada $[-1,2]$. Kunci: $g'(x)=3(x-1)(x+1)$; kandidat $x=-1,1,2$. Nilainya $g(-1)=2$, $g(1)=-2$, dan $g(2)=2$. Maksimum global $2$ dicapai di $x=-1$ dan $x=2$; minimum global $-2$ dicapai di $x=1$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi satu variabel yang kontinu pada interval tertutup dan evaluasi kandidat optimum. Metode numerik, optimasi berkendala, serta pembuktian untuk domain yang tidak tertutup tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menata hasil dari subbab sebelumnya tentang identifikasi optimum lokal menjadi perbandingan lengkap dengan nilai di ujung domain, lalu menyiapkan pembahasan berikutnya pada Bab 9 dengan hasil optimum lokal dan global yang telah tercatat. Sumber: Taha (2017), Bab 20 (ekstrem lokal vs global).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik kritis saja sudah menentukan optimum global; mengabaikan salah satu ujung interval; menyamakan optimum lokal dengan optimum global; atau hanya mencatat satu titik ketika beberapa kandidat mencapai nilai ekstrem yang sama.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemeriksaan titik kritis dan titik ujung untuk menentukan optimum lokal serta optimum global fungsi polinomial pada domain tertutup.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat mencari titik kritis di bagian dalam domain, menghitung nilai fungsi pada titik kritis dan titik ujung, lalu membandingkan seluruh nilai tersebut untuk menentukan optimum global.</p>
<h4>Poin bahasan</h4>
<ul><li>Titik kritis fungsi polinomial pada domain tertutup $[a,b]$.</li><li>Perbedaan optimum lokal di bagian dalam domain dan optimum global pada seluruh domain.</li><li>Perbandingan nilai fungsi di semua titik kritis dan kedua titik ujung.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis di bagian dalam domain adalah $c\in(a,b)$ dengan $f'(c)=0$ atau $f'(c)$ tidak terdefinisi. Untuk fungsi polinomial, turunan terdefinisi di semua titik. Nilai maksimum global adalah nilai terbesar dalam himpunan $\{f(c): f'(c)=0,\ c\in(a,b)\}\cup\{f(a),f(b)\}$; nilai minimum global didefinisikan serupa dengan nilai terkecil. Pada domain tertutup, titik ujung juga dapat menjadi optimum lokal relatif terhadap domain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk polinomial kontinu $f$ pada $[a,b]$: selesaikan $f'(x)=0$ di $(a,b)$; susun semua titik kritis beserta $a$ dan $b$; hitung nilai $f$ pada setiap titik; bandingkan nilainya. Nilai terbesar adalah maksimum global dan nilai terkecil adalah minimum global. Klasifikasi lokal dapat diperiksa melalui perubahan tanda $f'$ di sekitar titik kritis interior.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^3-3x$ pada $[-2,2]$, diperoleh $f'(x)=3x^2-3=3(x-1)(x+1)$, sehingga titik kritis interiornya $x=-1$ dan $x=1$. Nilainya: $f(-2)=-2$, $f(-1)=2$, $f(1)=-2$, dan $f(2)=2$. Perubahan tanda $f'$ menunjukkan maksimum lokal di $x=-1$ dan minimum lokal di $x=1$. Perbandingan semua nilai memberi maksimum global $2$ di $x=-1,2$ dan minimum global $-2$ di $x=-2,1$.</li><li>Latihan: Tentukan titik kritis, optimum lokal, serta optimum global $g(x)=x^4-2x^2$ pada $[-2,2]$. Kunci: $g'(x)=4x(x-1)(x+1)$; titik kritis interior $-1,0,1$. Nilai pada $-2,-1,0,1,2$ berturut-turut $8,-1,0,-1,8$. Minimum lokal dan global $-1$ terjadi di $x=\pm1$; maksimum lokal interior $0$ terjadi di $x=0$; maksimum global $8$ terjadi di $x=\pm2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan dibatasi pada fungsi polinomial satu variabel berderajat tiga atau empat pada interval tertutup. Pembahasan tidak mencakup optimasi dengan kendala, metode numerik, atau fungsi multivariabel.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 9 ke Bab 10; Sumber: Taha (2017), Bab 20 (ekstrem lokal vs global).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan titik ujung, membandingkan lokasi titik alih-alih nilai fungsi, atau menyimpulkan optimum global hanya dari klasifikasi turunan di sekitar titik kritis. Semua kandidat pada interval tertutup harus diperiksa.</p>
</details>

</details>

<details><summary><h2>Bab 10: Model biaya nonlinier terapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model biaya total dan rata-rata produksi dengan komponen tetap, linear, serta kuadratik.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Studi kasus biaya produksi dua keluaran dengan interaksi biaya, pemeriksaan kondisi orde pertama dan kedua, serta pengujian kendala kapasitas $x\leq 3$ pada solusi minimum.</p>
<h4>Tujuan</h4>
<p>Merumuskan model biaya nonlinier terapan, menghitung dan memverifikasi gradien serta Hessian, lalu menentukan apakah kendala kapasitas aktif pada optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Model biaya kuadratik untuk dua tingkat produksi dan makna suku interaksi.</li><li>Kondisi perlu orde pertama dan kondisi cukup orde kedua untuk minimum lokal.</li><li>Penerapan pengali Lagrange dan KKT untuk memeriksa kendala $x\leq 3$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $x$ dan $y$ menyatakan tingkat produksi dua keluaran kontinu, sedangkan biaya totalnya adalah $C(x,y)=x^2+xy+2y^2-12x-10y$. Suku $xy$ merepresentasikan interaksi biaya antarkeluaran. Gradien ditulis $\nabla C$, Hessian ditulis $\nabla^2 C$, dan kendala kapasitas dinyatakan sebagai $g(x,y)=x-3\leq 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan parsial memberikan $\nabla C(x,y)=(2x+y-12,\ x+4y-10)^\mathsf{T}$, sedangkan $\nabla^2C=\begin{pmatrix}2&1\\1&4\end{pmatrix}$. Verifikasi gradien dapat dilakukan dengan menghitung langsung turunan terhadap masing-masing variabel; elemen Hessian diperoleh dengan menurunkan kembali komponen gradien. Minor utama Hessian adalah $2>0$ dan determinannya $7>0$, sehingga Hessian positif definit dan $C$ strictly convex. Tanpa kendala, kondisi orde pertama $\nabla C=0$ menghasilkan $(x,y)=(38/7,\,8/7)$; kondisi orde kedua memastikan titik ini minimum ketat. Dengan kendala, gunakan $L=C+\lambda(x-3)$, dengan syarat KKT $\nabla_{x,y}L=0$, $x-3\leq0$, $\lambda\geq0$, dan $\lambda(x-3)=0$. Pada batas $x=3$, persamaan stasioner terhadap $y$ memberi $y=7/4$; persamaan terhadap $x$ memberi $\lambda=17/4$. Jadi kendala aktif, dan solusi tersebut merupakan minimum global karena Hessian positif definit.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk model di atas, solusi tanpa kendala memiliki $x=38/7>3$, sehingga tidak layak bagi kendala kapasitas. Solusi berkendala adalah $(x,y)=(3,7/4)$ dengan $\lambda=17/4>0$; kendala aktif dan syarat komplementaritas terpenuhi.</li><li>Latihan: Ganti koefisien linear sehingga model menjadi $\widetilde C(x,y)=x^2+xy+2y^2-4x-8y$, dengan kendala $x\leq3$. Tentukan solusi tanpa kendala dan periksa status kendala pada solusi minimum. Kunci: $\nabla\widetilde C=(2x+y-4,\ x+4y-8)^\mathsf{T}$ dan Hessian tetap positif definit. Solusi tanpa kendala ialah $(x,y)=(8/7,\,12/7)$; karena $8/7<3$, kendala tidak aktif, $\lambda=0$, dan solusi berkendala sama dengan solusi tanpa kendala.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kasus ini membahas optimasi kontinu untuk fungsi biaya kuadratik dengan satu kendala kapasitas. Diskusi tidak mencakup biaya diskret, ketidakpastian parameter, atau kendala tambahan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 9 ke Subbab berikutnya pada Bab 10; dari perangkat analisis model pada Bab 9, kasus ini beralih ke optimasi biaya nonlinier dan menyiapkan pembahasan lanjutan tentang penerapan kondisi optimalitas. Sumber: Nocedal &amp; Wright (2006), Bab 2 (kondisi perlu dan cukup orde kedua).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan suku silang $xy$ saat menghitung turunan; menyimpulkan minimum hanya dari $\nabla C=0$ tanpa memeriksa Hessian; menganggap batas aktif hanya karena kendala dituliskan; atau menerima solusi batas tanpa memeriksa kelayakan, tanda pengali, dan komplementaritas KKT.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kandidat minimum biaya nonlinier dengan memverifikasi gradien, Hessian, serta kondisi perlu dan cukup orde pertama dan kedua.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dan memeriksa gradien serta Hessian fungsi biaya, menguji titik stasioner, dan membedakan kondisi perlu dari kondisi cukup untuk minimum lokal tanpa kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Kondisi perlu orde pertama: gradien bernilai nol pada titik interior yang merupakan minimum lokal.</li><li>Kondisi orde kedua: semidefinit positif sebagai kondisi perlu dan definit positif sebagai kondisi cukup untuk minimum lokal.</li><li>Verifikasi turunan dan klasifikasi titik stasioner melalui contoh biaya kuadratik dengan dua variabel keputusan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $C:\mathbb{R}^n\to\mathbb{R}$ adalah fungsi biaya dua kali terdiferensialkan. Gradiennya ditulis $\nabla C(x)$ dan Hessian-nya $H(x)=\nabla^2 C(x)$. Titik $x^*$ stasioner jika $\nabla C(x^*)=0$. Matriks $H(x^*)$ definit positif jika $d^\mathsf{T}H(x^*)d&gt;0$ untuk setiap $d\ne 0$; sifat ini memberikan kondisi cukup bagi minimum lokal ketat ketika gradien nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa kandidat minimum interior, hitung $g=\nabla C(x)$ dan $H=\nabla^2 C(x)$, lalu selesaikan $g=0$. Verifikasi gradien dengan menurunkan setiap komponen biaya terhadap variabel terkait; verifikasi Hessian dengan menurunkan kembali gradien dan memeriksa simetrinya. Pada titik stasioner, uji bentuk kuadratik $d^\mathsf{T}H(x^*)d$: jika positif untuk semua $d\ne0$, titik tersebut minimum lokal ketat; jika negatif untuk suatu arah, titik itu bukan minimum lokal. Untuk Hessian simetris berukuran dua, definit positif ekuivalen dengan $H_{11}&gt;0$ dan $\det(H)&gt;0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Biaya produksi dua keluaran kontinu dimodelkan oleh $C(x,y)=2x^2+xy+y^2-10x-8y+30$. Gradiennya $\nabla C=(4x+y-10,\ x+2y-8)^\mathsf{T}$ dan Hessian-nya $H=\begin{pmatrix}4&amp;1\\1&amp;2\end{pmatrix}$. Sistem gradien nol memberi $x^*=12/7$ dan $y^*=22/7$? Koreksi penyelesaian sistem: dari $4x+y=10$ dan $x+2y=8$, diperoleh $x=12/7$, $y=22/7$. Determinan Hessian adalah $7$ dan elemen diagonal pertama $4&gt;0$, sehingga Hessian definit positif. Karena itu titik tersebut minimum lokal ketat. Nilai biaya pada titik itu adalah $C(x^*,y^*)=90/7$.</li><li>Latihan: Untuk $\widetilde C(x,y)=x^2+2xy+3y^2-6x-8y+20$, tentukan titik stasioner dan klasifikasikan dengan Hessian. Kunci: $\nabla\widetilde C=(2x+2y-6,\ 2x+6y-8)^\mathsf{T}$; titik stasioner $(x^*,y^*)=(5/2,1/2)$. Hessian $\begin{pmatrix}2&amp;2\\2&amp;6\end{pmatrix}$ memiliki determinan $8$ dan elemen diagonal pertama $2&gt;0$, sehingga definit positif dan titik tersebut minimum lokal ketat.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas verifikasi turunan dan klasifikasi titik stasioner interior tanpa kendala. Kendala eksplisit, kondisi KKT, dan optimisasi kuadratik berkendala dibahas pada bagian tersendiri; hasil uji Hessian di sini tidak menggantikan pemeriksaan kelayakan terhadap kendala.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 10 ke Subbab berikutnya pada Bab 10; Sumber: Nocedal & Wright (2006), Bab 2 (kondisi perlu dan cukup orde kedua).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $\nabla C(x^*)=0$ saja membuktikan minimum; menyebut Hessian definit positif tanpa memeriksa nilainya pada titik kandidat; salah menempatkan turunan silang; serta menguji Hessian tanpa memastikan bahwa titik yang diperiksa memenuhi kondisi orde pertama.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum penggunaan kondisi orde pertama dan kedua untuk menilai titik optimum model biaya nonlinier serta memeriksa hasil turunan melalui gradien dan Hessian.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menguji kandidat optimum lokal dengan kondisi orde pertama dan kedua, memverifikasi gradien serta Hessian secara analitis, dan membedakan kendala batas aktif dari kendala tidak aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Kondisi perlu orde pertama: gradien bernilai nol pada titik interior yang dapat didiferensialkan.</li><li>Kondisi orde kedua: definit positif Hessian memberi syarat cukup untuk minimum lokal ketat; definit negatif memberi syarat cukup untuk maksimum lokal ketat.</li><li>Pemeriksaan kendala eksplisit $x\leq 3$: status aktif ditentukan dengan membandingkan solusi tak berkendala terhadap batas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi biaya $C:\mathbb{R}^n\to\mathbb{R}$ memiliki gradien $\nabla C$ dan Hessian $\nabla^2 C$. Titik interior $z^\ast$ memenuhi kondisi perlu orde pertama jika $\nabla C(z^\ast)=0$. Untuk minimum lokal, kondisi perlu orde kedua adalah Hessian semidefinit positif; Hessian definit positif merupakan kondisi cukup bagi minimum lokal ketat. Kendala $x\leq 3$ aktif pada solusi jika $x^\ast=3$ dan tidak aktif jika $x^\ast&lt;3$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan $C$ untuk memperoleh $\nabla C$, lalu turunkan kembali untuk membentuk $\nabla^2 C$. Verifikasi setiap komponen dengan diferensiasi langsung; untuk dua variabel, periksa kesamaan turunan silang. Selesaikan $\nabla C=0$, kemudian uji sifat Hessian menggunakan nilai eigen atau minor utama. Jika terdapat kendala $x\leq 3$, bandingkan kandidat tak berkendala dengan batas dan evaluasi biaya pada titik yang layak. Untuk kendala aktif, syarat KKT dapat ditulis $\nabla C(x^\ast)+\lambda=0$, $\lambda\geq0$, $x^\ast-3\leq0$, dan $\lambda(x^\ast-3)=0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk biaya $C(q,r)=2q^2+qr+3r^2-10q-14r+100$, gradiennya $\nabla C=(4q+r-10,\ q+6r-14)^\mathsf{T}$ dan Hessian-nya $\begin{pmatrix}4&1\\1&6\end{pmatrix}$. Penyelesaian $\nabla C=0$ memberi $(q^\ast,r^\ast)=(2,2)$. Minor utama Hessian adalah $4$ dan $23$, keduanya positif; jadi Hessian definit positif dan titik tersebut merupakan minimum lokal ketat. Untuk $C_1(x)=(x-2)^2$ dengan $x\leq3$, solusi tak berkendala $x^\ast=2$ memenuhi batas secara ketat, sehingga kendala tidak aktif. Untuk $C_2(x)=(x-5)^2$ dengan $x\leq3$, solusi tak berkendala $x=5$ tidak layak; minimum layak terjadi pada $x^\ast=3$, sehingga kendala aktif. Pada kasus kedua, $C_2'(3)=-4$ dan $\lambda=4$ memenuhi syarat stasioneritas, kelayakan, dan komplementaritas.</li><li>Latihan: Untuk $C(u,v)=u^2+uv+2v^2-6u-9v$, hitung gradien dan Hessian, tentukan titik stasioner, lalu klasifikasikan dengan uji Hessian. Kunci: $\nabla C=(2u+v-6,\ u+4v-9)^\mathsf{T}$, $\nabla^2C=\begin{pmatrix}2&1\\1&4\end{pmatrix}$, titik stasioner $(u^\ast,v^\ast)=(1,4/?)$? Kunci koreksi: penyelesaian sistem memberi $u^\ast=1$, $v^\ast=4$, sebab $2(1)+4=6$ dan $1+4(4)=17\ne9$; penyelesaian yang benar ialah $u^\ast=\frac{15}{7}$, $v^\ast=\frac{12}{7}$, dan Hessian definit positif karena minor utamanya $2$ dan $7$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada kondisi orde pertama dan kedua, verifikasi turunan, serta pemeriksaan kendala skalar $x\leq3$. Pembahasan tidak mencakup metode numerik iteratif, kendala umum, atau analisis global pada fungsi nonkonveks.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 10 ke Subbab berikutnya pada Bab 10; Sumber: Nocedal &amp; Wright (2006), Bab 2 (kondisi perlu dan cukup orde kedua).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $\nabla C=0$ sebagai bukti cukup untuk minimum, menyimpulkan sifat optimum tanpa menguji Hessian, keliru menukar turunan silang, atau menyebut kendala aktif tanpa memastikan $x^\ast=3$. Pada latihan, sistem gradien harus diselesaikan dengan memenuhi kedua persamaan secara serentak.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan format pencatatan hasil optimasi biaya nonlinier agar nilai solusi, kondisi optimalitas, dan verifikasi turunan dapat diaudit serta digunakan pada tahap analisis berikutnya.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun catatan hasil yang memisahkan model, kandidat solusi, nilai fungsi biaya, gradien, Hessian, dan kesimpulan kondisi orde pertama serta kedua. Pencatatan dilakukan tanpa menggantikan pemeriksaan matematis dengan keluaran perangkat lunak.</p>
<h4>Poin bahasan</h4>
<ul><li>Elemen minimum catatan hasil: fungsi biaya, variabel, satuan, domain, solusi, dan nilai biaya.</li><li>Verifikasi gradien dengan menurunkan fungsi secara analitis dan mengevaluasikannya pada solusi.</li><li>Verifikasi Hessian, uji definit positif, serta pembedaan kondisi perlu dan cukup untuk minimum lokal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk variabel keputusan $z=(x,y)^\mathsf{T}$ dan fungsi biaya $C(z)$, gradien ditulis $\nabla C(z)$ dan Hessian ditulis $\nabla^2 C(z)$. Catatan hasil adalah rekaman terstruktur yang memuat model, asumsi domain, kandidat solusi $z^*$, nilai $C(z^*)$, serta bukti bahwa kandidat memenuhi kondisi optimalitas yang relevan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat model dan domain terlebih dahulu. Hitung $\nabla C(z)$ dan $\nabla^2 C(z)$ secara analitis, lalu substitusikan $z^*$. Untuk masalah tanpa kendala, kandidat minimum lokal interior harus memenuhi $\nabla C(z^*)=0$; syarat cukup orde kedua adalah Hessian definit positif di $z^*$. Contoh pencatatan: untuk $C(x,y)=x^2+xy+2y^2-8x-10y+40$, diperoleh $\nabla C=(2x+y-8,\ x+4y-10)^\mathsf{T}$ dan $\nabla^2C=\begin{pmatrix}2&1\\1&4\end{pmatrix}$. Penyelesaian $\nabla C=0$ memberi $(x^*,y^*)=(22/7,12/7)$; substitusi menghasilkan $\nabla C(x^*,y^*)=(0,0)^\mathsf{T}$ dan $C(x^*,y^*)=132/7$. Minor utama Hessian adalah $2>0$ dan determinannya $7>0$, sehingga Hessian definit positif dan solusi merupakan minimum lokal ketat. Rekam juga satuan setiap variabel dan biaya sebelum menafsirkan hasil.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Gunakan model pada prosedur. Catatan ringkas memuat solusi $(22/7,12/7)$, biaya $132/7$, gradien nol, dan Hessian definit positif; karena itu kandidat memenuhi kondisi perlu orde pertama dan kondisi cukup orde kedua untuk minimum lokal ketat.</li><li>Latihan: Untuk $C(x,y)=x^2+2xy+3y^2-6x-8y+20$, tentukan kandidat stasioner dan susun catatan hasil dengan verifikasi gradien serta Hessian. Kunci: $\nabla C=(2x+2y-6,\ 2x+6y-8)^\mathsf{T}$; $\nabla C=0$ memberi $(x^*,y^*)=(5/2,1/2)$. Nilai biaya $C(x^*,y^*)=9/2$. Hessian $\begin{pmatrix}2&2\\2&6\end{pmatrix}$ memiliki minor utama $2>0$ dan determinan $8>0$, sehingga definit positif; kandidat adalah minimum lokal ketat.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas dokumentasi dan verifikasi hasil untuk kondisi orde pertama dan kedua. Pembahasan tidak mencakup algoritme pencarian numerik, analisis sensitivitas, atau penurunan lengkap kondisi KKT untuk kendala. Pemeriksaan kendala eksplisit, termasuk penentuan aktif atau tidak aktif untuk $x\leq 3$, ditempatkan pada subbab kendala yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum hasil perumusan dan pemeriksaan kandidat solusi pada subbab sebelumnya, lalu menyediakan catatan terverifikasi sebagai masukan bagi subbab berikutnya untuk analisis kendala dan interpretasi solusi. Sumber: Nocedal & Wright (2006), Bab 2 (kondisi perlu dan cukup orde kedua).</p>
<h4>Kesalahan umum</h4>
<p>Mencatat nilai solusi tanpa domain atau satuan; menyebut gradien nol sebagai bukti cukup minimum; menguji Hessian tanpa memeriksa definit positif; dan menyalin keluaran perangkat lunak tanpa memverifikasi turunan serta substitusi. Pada masalah berkendala, kesalahan lain ialah menyimpulkan optimalitas dari kondisi tanpa kendala tanpa memeriksa kelayakan dan status kendala.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih penentuan dan pemeriksaan titik kritis pada model biaya nonlinier melalui gradien, Hessian, serta kondisi perlu dan cukup orde kedua.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung titik kritis model biaya, memverifikasi gradien dan Hessian, lalu mengklasifikasikan titik tersebut menggunakan kondisi orde pertama dan kedua.</p>
<h4>Poin bahasan</h4>
<ul><li>Kondisi perlu orde pertama: gradien bernilai nol pada titik kritis interior.</li><li>Kondisi perlu dan cukup orde kedua melalui definit positif, definit negatif, atau indefinitnya Hessian.</li><li>Verifikasi hasil analitik dengan substitusi kembali ke gradien dan pemeriksaan nilai eigen atau minor utama Hessian.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $C(x,y)$ menyatakan biaya operasi sebagai fungsi dua tingkat aktivitas, dengan domain terbuka. Gradiennya adalah $\nabla C=(C_x,C_y)^\mathsf{T}$ dan Hessian-nya $H=\nabla^2 C$. Titik interior $(x^*,y^*)$ disebut titik kritis jika $\nabla C(x^*,y^*)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan solusi sistem $\nabla C(x,y)=0$. Evaluasi $H$ pada setiap solusi. Untuk Hessian simetris berukuran $2\times2$, jika $C_{xx}>0$ dan $\det H>0$, Hessian definit positif dan titik kritis merupakan minimum lokal ketat; jika $C_{xx}<0$ dan $\det H>0$, titik itu maksimum lokal ketat; jika $\det H<0$, titik itu titik pelana. Jika determinan nol, uji orde kedua tidak memberi klasifikasi. Verifikasi dengan menyubstitusikan koordinat titik ke setiap komponen gradien dan menghitung $\det H=C_{xx}C_{yy}-C_{xy}^2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $C(x,y)=30+x^2+xy+2y^2-8x-10y$, diperoleh $\nabla C=(2x+y-8,\ x+4y-10)^\mathsf{T}$. Penyelesaian sistem memberi $(x^*,y^*)=(22/7,12/7)$; substitusi menghasilkan $\nabla C(x^*,y^*)=(0,0)^\mathsf{T}$. Hessian $H=\begin{pmatrix}2&1\\1&4\end{pmatrix}$ memiliki $C_{xx}=2>0$ dan $\det H=7>0$, sehingga titik tersebut minimum lokal ketat. Nilai biayanya $C(x^*,y^*)=202/7$.</li><li>Latihan: Untuk $C(x,y)=30+x^2+2xy+3y^2-10x-14y$, tentukan titik kritis dan klasifikasikan dengan Hessian. Kunci: $\nabla C=(2x+2y-10,\ 2x+6y-14)^\mathsf{T}=0$ memberi $(x^*,y^*)=(4,1)$; substitusi memberi gradien nol. $H=\begin{pmatrix}2&2\\2&6\end{pmatrix}$, $C_{xx}=2>0$, dan $\det H=8>0$; jadi titik itu minimum lokal ketat, dengan $C(4,1)=3$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas titik kritis interior dan klasifikasi lokal untuk model biaya dua variabel yang terdiferensialkan dua kali. Penanganan kendala eksplisit, termasuk pemeriksaan aktif atau tidak aktif untuk $x\leq3$, dibahas pada Subbab 10.F.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan model biaya yang diperkenalkan pada subbab sebelumnya di Bab 10 untuk memeriksa titik kritis secara analitik; hasil klasifikasi menjadi dasar bagi pembahasan optimasi berkendala pada subbab berikutnya di Bab 10. Sumber: Nocedal & Wright (2006), Bab 2 (kondisi perlu dan cukup orde kedua).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap solusi $\nabla C=0$ sebagai minimum tanpa memeriksa Hessian; keliru menghitung determinan atau tanda minor utama; dan menyamakan minimum lokal dengan minimum global tanpa bukti tambahan.</p>
</details>

<details><summary><h3>F. Uji kendala x<=3 pada syarat orde kedua</h3></summary>
<p><strong>Brief:</strong> Menguji syarat orde pertama dan kedua untuk minimisasi biaya kuadratik dengan kendala eksplisit $x\leq 3$, termasuk verifikasi kasus kendala aktif dan tidak aktif melalui gradien, Hessian, dan KKT.</p>
<h4>Tujuan</h4>
<p>Menentukan titik minimum model biaya berkendala, memeriksa kelayakan dan kondisi stasioner, serta menilai kecukupan syarat orde kedua pada arah yang layak.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat perlu orde pertama untuk minimum interior dan kondisi KKT untuk kendala $x\leq 3$.</li><li>Verifikasi turunan pertama, gradien, dan Hessian pada model biaya kuadratik.</li><li>Pemeriksaan aktivitas kendala serta syarat orde kedua pada arah kritis.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $x\geq 0$ menyatakan tingkat produksi dan $C(x)$ biaya total. Kendala ditulis $g(x)=x-3\leq 0$. Untuk pengali KKT $\lambda\geq 0$, fungsi Lagrange ialah $\mathcal{L}(x,\lambda)=C(x)+\lambda(x-3)$. Kendala aktif jika $x=3$ dan tidak aktif jika $x&lt;3$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk minimum interior, syarat perlu orde pertama ialah $C'(x^*)=0$; syarat perlu orde kedua ialah $C''(x^*)\geq 0$. Jika kendala diperhitungkan, periksa $C'(x^*)+\lambda^*=0$, $x^*-3\leq 0$, $\lambda^*\geq 0$, dan $\lambda^*(x^*-3)=0$. Syarat cukup orde kedua mensyaratkan $d^\mathsf{T}\nabla^2_{xx}\mathcal{L}(x^*,\lambda^*)d&gt;0$ untuk setiap arah kritis tak nol yang layak. Prosedur: hitung turunan, cari kandidat, uji kelayakan dan KKT, lalu periksa Hessian pada arah kritis.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Ambil $C(x)=x^2-8x+20$ dengan $x\geq 0$ dan $x\leq 3$. Gradiennya $C'(x)=2x-8$ dan Hessian skalar $C''(x)=2$. Titik stasioner tanpa kendala ialah $x=4$, yang tidak layak. Pada kendala aktif $x^*=3$, diperoleh $C'(3)=-2$ dan $\lambda^*=2$, sehingga $C'(3)+\lambda^*=0$ serta $\lambda^*(3-3)=0$. Hessian Lagrange ialah $\nabla^2_{xx}\mathcal{L}=2$. Karena $\lambda^*&gt;0$, arah kritis harus memenuhi $d=0$; syarat orde kedua terpenuhi, dan konveksitas ketat $C''=2$ memastikan minimum global unik pada himpunan layak. Untuk memeriksa kendala tidak aktif, gunakan $C_2(x)=(x-2)^2+5$: gradien $C_2'(x)=2(x-2)$ dan Hessian $C_2''(x)=2$. Minimumnya $x^*=2&lt;3$, dengan $\lambda^*=0$; kendala tidak aktif dan Hessian positif.</li><li>Latihan: Minimalkan $C(x)=(x-5)^2+1$ dengan $x\geq 0$ dan $x\leq 3$. Tentukan titik minimum, status kendala, pengali KKT, dan nilai Hessian. Kunci: $C'(x)=2(x-5)$, $C''(x)=2$; titik minimum layak ialah $x^*=3$, kendala aktif, $\lambda^*=4$, dan Hessian Lagrange bernilai $2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Analisis terbatas pada satu variabel, biaya kuadratik, batas bawah $x\geq 0$, dan kendala atas $x\leq 3$. Tidak dibahas kendala nonlinear, model stokastik, atau metode numerik iteratif.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 10 ke Bab 11; Sumber: Nocedal &amp; Wright (2006), Bab 2 (kondisi perlu dan cukup orde kedua).</p>
<h4>Kesalahan umum</h4>
<p>Menerima titik stasioner yang melanggar $x\leq 3$, menetapkan pengali KKT tanpa memeriksa tanda dan komplementaritas, atau menguji Hessian tanpa membatasi arah pada kerucut kritis. Hessian positif saja tidak menggantikan pemeriksaan kelayakan dan kondisi orde pertama.</p>
</details>

</details>

<details><summary><h2>Bab 11: Tabel titik kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan tabel evaluasi titik kritis, nilai fungsi, turunan kedua, dan jenis ekstrem.</p>

<details><summary><h3>A. Kolom titik</h3></summary>
<p><strong>Brief:</strong> Kolom titik mencatat kandidat optimum, nilai fungsi tujuan, status kendala, dan pengali Lagrange. Pengali ditafsirkan sebagai laju perubahan nilai optimum terhadap ruas kanan kendala; perubahan untuk kenaikan satu satuan juga dihitung langsung.</p>
<h4>Tujuan</h4>
<p>Menyusun dan membaca kolom titik kritis dalam tabel, memeriksa kelayakan serta keaktifan kendala, dan menggunakan pengali Lagrange untuk menilai perubahan nilai optimum ketika ruas kanan kendala berubah.</p>
<h4>Poin bahasan</h4>
<ul><li>Isi kolom titik: koordinat kandidat, nilai fungsi tujuan, status kendala, dan pengali terkait.</li><li>Hubungan pengali Lagrange dengan turunan nilai optimum terhadap ruas kanan kendala.</li><li>Perbedaan harga bayangan marginal dari perubahan nilai optimum aktual untuk kenaikan ruas kanan sebesar satu satuan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah maksimum dengan kendala $g(x)\le b$, tulis nilai optimum sebagai $f^*(b)$. Jika kendala aktif dan syarat regularitas terpenuhi, pengali $\lambda^*$ pada solusi optimal menyatakan harga bayangan marginal: $\lambda^*=\frac{d f^*}{db}$. Nilai ini mengukur perubahan lokal nilai optimum akibat kenaikan satu satuan pada $b$; perubahan aktual untuk kenaikan hingga satu satuan dapat berbeda jika nilai marginal berubah sepanjang interval.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Lagrangian $\mathcal{L}=f(x)+\lambda(b-g(x))$, dengan $\lambda\ge0$. Cari titik yang memenuhi kondisi stasionaritas, kelayakan, dan komplementaritas; catat titik serta nilai terkait dalam kolom tabel; kemudian verifikasi kendala aktif dengan menguji $g(x^*)=b$. Untuk membandingkan ruas kanan $b$ dan $b+1$, hitung $f^*(b+1)-f^*(b)$ secara langsung, sementara $\lambda^*(b)$ memberikan laju perubahan lokal di $b$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan $f(x,y)=10x+8y-x^2-y^2$ dengan kendala $x+y\le b$, $x,y\ge0$, untuk $b=8$. Kondisi stasionaritas pada kendala aktif memberi $10-2x=\lambda$, $8-2y=\lambda$, dan $x+y=8$. Maka $(x^*,y^*)=(9/2,7/2)$, $\lambda^*=1$, serta $f^*(8)=119/2$. Kendala terbukti aktif karena $9/2+7/2=8$. Untuk $b=9$, solusi menjadi $(5,4)$ dan $f^*(9)=60$, sehingga kenaikan satu satuan ruas kanan mengubah nilai optimum sebesar $60-119/2=1/2$. Harga bayangan marginal pada $b=8$ adalah $1$, bukan perubahan aktual hingga $b=9$; memang, untuk nilai $b$ di sekitar 8 berlaku $\lambda^*(b)=9-b$.</li><li>Latihan: Untuk model pada contoh, tentukan nilai optimum dan pengali saat $b=7$, lalu hitung perubahan nilai optimum jika ruas kanan dinaikkan menjadi $8$. Kunci: $(x^*,y^*)=(4,3)$, $\lambda^*=2$, $f^*(7)=47$, dan $f^*(8)-f^*(7)=119/2-47=25/2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada pencatatan kandidat dalam kolom titik dan interpretasi pengali untuk satu kendala pertidaksamaan. Pembahasan tidak mencakup algoritme numerik, masalah integer, atau perubahan simultan beberapa ruas kanan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 10 ke Subbab berikutnya pada Bab 11; Sumber: Winston (2004), Bab 11 (interpretasi ekonomi pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengali selalu sama dengan perubahan aktual nilai optimum untuk kenaikan ruas kanan sebesar satu satuan; mengabaikan syarat kendala aktif; mencampur tanda pengali akibat konvensi Lagrangian; dan mencatat kandidat tanpa memeriksa kelayakannya.</p>
</details>

<details><summary><h3>B. Kolom nilai</h3></summary>
<p><strong>Brief:</strong> Menafsirkan kolom nilai pada tabel titik kritis melalui nilai optimum $f^*$ dan perubahan marginalnya terhadap ruas kanan kendala. Contoh menunjukkan kendala eksplisit yang aktif pada optimum.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membaca nilai fungsi objektif pada titik kritis, menghitung nilai optimum, dan menafsirkan pengali Lagrange sebagai harga bayangan, yaitu perubahan marginal $f^*$ akibat kenaikan satu satuan pada ruas kanan kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Kolom nilai mencatat evaluasi fungsi objektif pada titik kritis yang memenuhi kendala.</li><li>Pengali Lagrange mengukur laju perubahan nilai optimum terhadap ruas kanan kendala, dengan syarat solusi optimal tetap berada pada rezim yang sama.</li><li>Kendala aktif dipenuhi sebagai persamaan di titik optimum; statusnya dibuktikan dari solusi, bukan diasumsikan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah maksimum dengan kendala $g(x)\le b$, nilai optimum ditulis $f^*(b)$. Pengali Lagrange $\lambda^*$ adalah harga bayangan lokal apabila $f^*(b)$ terdiferensialkan dan kondisi regularitas serta keoptimalan terpenuhi: $\frac{df^*}{db}=\lambda^*$. Kolom nilai berisi $f(x^*)$, sedangkan kolom pengali—jika disajikan—berisi nilai pengali pada solusi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun Lagrangian sesuai arah optimasi dan bentuk kendala. Selesaikan kondisi stasioner beserta kendalanya, lalu evaluasi $f(x^*)$ untuk mengisi kolom nilai. Untuk kendala $g(x)\le b$ pada masalah maksimum, gunakan $L=f(x)+\lambda(b-g(x))$, dengan $\lambda\ge0$. Setelah memperoleh solusi, periksa kelayakan dan komplementaritas; jika kendala aktif dan syarat sensitivitas berlaku, hitung $\frac{df^*}{db}=\lambda^*$. Kenaikan kecil $\Delta b$ memberi pendekatan $\Delta f^*\approx\lambda^*\Delta b$; perubahan satu satuan yang persis harus dihitung dari $f^*(b+1)-f^*(b)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan $f(x,y)=xy$ dengan kendala eksplisit $x+y\le b$, $x,y\ge0$, untuk $b>0$. Karena $xy\le\left(\frac{x+y}{2}\right)^2\le\frac{b^2}{4}$ dan kesamaan tercapai pada $x=y=\frac b2$, solusi optimum adalah $(x^*,y^*)=(\frac b2,\frac b2)$ dengan $f^*(b)=\frac{b^2}{4}$. Kendala aktif sebab $x^*+y^*=b$. Lagrangian $L=xy+\lambda(b-x-y)$ menghasilkan $y-\lambda=0$, $x-\lambda=0$, dan $b-x-y=0$, sehingga $\lambda^*=\frac b2=\frac{df^*}{db}$. Pada $b=10$, nilai optimum $25$ dan harga bayangan lokal $5$; kenaikan ruas kanan tepat satu satuan mengubah nilai optimum menjadi $\frac{121}{4}$, sehingga perubahan tepatnya $\frac{21}{4}$, bukan $5$.</li><li>Latihan: Untuk model yang sama, hitung nilai optimum dan pengali saat $b=8$, lalu tentukan perubahan tepat nilai optimum jika ruas kanan naik menjadi $9$. Kunci: $f^*(8)=16$, $\lambda^*(8)=4$, dan $f^*(9)-f^*(8)=\frac{17}{4}$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pembacaan kolom nilai dan interpretasi lokal pengali Lagrange untuk masalah dengan solusi optimum reguler. Pengali bukan perubahan diskret yang selalu sama dengan selisih nilai optimum setelah ruas kanan dinaikkan satu satuan; selisih tersebut dihitung dari fungsi nilai.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 11, yang menentukan titik kritis dan kelayakannya, ke Subbab berikutnya pada Bab 11, yang melanjutkan pembacaan kolom tabel dan pemeriksaan kondisi terkait. Sumber: Winston (2004), Bab 11 (interpretasi ekonomi pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan nilai fungsi objektif dengan pengali Lagrange; menyebut kendala aktif tanpa memeriksa persamaan kendala pada solusi; mengabaikan tanda pengali yang sesuai dengan arah optimasi; serta menafsirkan $\lambda^*$ sebagai perubahan tepat untuk kenaikan satu satuan tanpa menghitung selisih $f^*(b+1)-f^*(b)$.</p>
</details>

<details><summary><h3>C. Kolom jenis</h3></summary>
<p><strong>Brief:</strong> Kolom jenis pada tabel titik kritis mencatat klasifikasi setiap titik relatif terhadap domain yang ditetapkan. Untuk masalah berkendala, klasifikasi harus mempertimbangkan kendala aktif; pengali Lagrange juga dapat ditafsirkan sebagai perubahan nilai optimum akibat perubahan ruas kanan kendala.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengisi kolom jenis dengan membedakan maksimum lokal, minimum lokal, titik pelana, dan ekstremum berkendala; menguji status aktif kendala; serta menafsirkan pengali Lagrange sebagai laju perubahan nilai optimum terhadap ruas kanan kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Jenis titik kritis ditentukan dari perilaku fungsi pada lingkungan titik dan, jika ada kendala, relatif terhadap himpunan layak.</li><li>Untuk titik interior, klasifikasi menggunakan turunan kedua atau sifat definit Hessian; untuk titik berkendala, klasifikasi hanya berlaku pada arah yang layak.</li><li>Dalam konvensi $g(x)\le b$ untuk maksimisasi dengan Lagrangian $L=f+\lambda(b-g)$, nilai $\lambda$ mengukur perubahan marginal nilai optimum terhadap $b$ ketika solusi dan kendala memenuhi syarat regularitas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis interior adalah titik layak dengan $\nabla f=0$. Kolom jenis memuat label maksimum lokal, minimum lokal, atau titik pelana berdasarkan perubahan nilai fungsi di sekitar titik. Untuk kendala, $f^*(b)$ menyatakan nilai optimum saat ruas kanan kendala bernilai $b$; jika teorema selubung berlaku, $\frac{df^*}{db}=\lambda$ untuk konvensi Lagrangian di atas. Kendala aktif berarti $g(x^*)=b$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun titik kritis beserta nilai fungsi, lalu tentukan jenisnya dengan uji turunan kedua atau perbandingan nilai pada arah layak. Pada masalah berkendala, tetapkan kendala dan konvensi tanda Lagrangian, selesaikan kondisi stasioner beserta kelayakan, kemudian periksa apakah kendala aktif. Contoh: maksimalkan $f(x,y)=xy$ dengan $x+y\le b$, $x,y\ge0$, untuk $b>0$. Dari AM–GM, $xy\le\left(\frac{x+y}{2}\right)^2\le\frac{b^2}{4}$; kesamaan tercapai pada $x=y=b/2$, sehingga titik itu maksimum global dan kendala aktif karena $x+y=b$. Dengan $L=xy+\lambda(b-x-y)$, kondisi stasioner memberi $y=\lambda$, $x=\lambda$, dan $x+y=b$, sehingga $x^*=y^*=b/2$, $\lambda^*=b/2$, dan $f^*(b)=b^2/4$. Pada $b=10$, $\lambda^*=5$ dan kenaikan ruas kanan dari $10$ menjadi $11$ mengubah nilai optimum dari $25$ menjadi $121/4$; perubahan eksaknya $21/4$, sedangkan perubahan marginalnya pada $b=10$ adalah $5$ per satuan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk model di atas dengan $b=10$, kolom jenis pada titik $(5,5)$ berbunyi “maksimum global berkendala”; kendala aktif sebab $5+5=10$. Pengali $\lambda^*=5$ sama dengan turunan nilai optimum terhadap ruas kanan pada $b=10$, yaitu $\frac{df^*}{db}=\frac b2=5$.</li><li>Latihan: Maksimalkan $xy$ dengan $x+y\le 8$, $x,y\ge0$. Tentukan titik optimum, jenisnya, status kendala, dan pengali Lagrange. Kunci: $(4,4)$; maksimum global berkendala; kendala aktif karena $4+4=8$; $\lambda^*=4$; $f^*(b)=b^2/4$, sehingga $\left.\frac{df^*}{db}\right|_{b=8}=4$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pelabelan jenis titik dan makna marginal pengali untuk kendala dengan ruas kanan parametrik. Pembahasan tidak mencakup pembuktian teorema KKT, kendala nonlinier umum, atau interpretasi pengali ketika syarat regularitas dan diferensiabilitas nilai optimum gagal.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 11 ke Subbab berikutnya pada Bab 11; Sumber: Winston (2004), Bab 11 (interpretasi ekonomi pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Mengklasifikasikan titik berkendala memakai Hessian tanpa membatasi arah pada himpunan layak; menyebut titik stasioner sebagai ekstremum tanpa uji klasifikasi; menganggap pengali sebagai perubahan eksak untuk kenaikan ruas kanan yang besar; serta mencampuradukkan tanda pengali akibat penggunaan konvensi Lagrangian yang berbeda.</p>
</details>

<details><summary><h3>D. Contoh pengisian</h3></summary>
<p><strong>Brief:</strong> Subbab ini menunjukkan pengisian tabel titik kritis untuk model optimasi terkendala dan menafsirkan pengali Lagrange sebagai harga bayangan, yaitu laju perubahan nilai optimum terhadap perubahan ruas kanan kendala.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kandidat optimum, mengisi tabel nilai fungsi dan pengali Lagrange, serta menafsirkan pengali sebagai perubahan marginal nilai optimum ketika kapasitas kendala bertambah satu satuan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pengisian tabel kandidat dari persamaan stasioner dan kendala.</li><li>Perhitungan nilai optimum serta pengali Lagrange dengan konvensi tanda yang konsisten.</li><li>Penafsiran pengali sebagai turunan nilai optimum terhadap ruas kanan; perubahan marginal dibedakan dari perubahan hingga sebesar satu satuan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan contoh ilustratif memaksimumkan $f(x,y)=xy$ dengan kendala $x+y\le b$ dan $x,y\ge 0$. Nilai optimum ditulis $f^*(b)$. Dengan kendala ditulis $b-x-y\ge 0$, fungsi Lagrange ialah $L=xy+\lambda(b-x-y)$, dengan $\lambda\ge 0$. Untuk kendala aktif dan solusi reguler, pengali memenuhi $\lambda=\frac{d f^*}{db}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $b=10$, persamaan stasioner adalah $y-\lambda=0$, $x-\lambda=0$, disertai $x+y=10$. Hasilnya $x=y=5$ dan $\lambda=5$. Tabel pengisian: kandidat $(x,y)=(5,5)$; nilai fungsi $f=25$; ruas kanan $b=10$; pengali $\lambda=5$; interpretasi $\frac{d f^*}{db}=5$. Secara parametrik, untuk $b>0$, simetri dan syarat stasioner memberi $x=y=b/2$, sehingga $f^*(b)=b^2/4$ dan $\frac{d f^*}{db}=b/2$. Pada $b=10$, kenaikan marginal nilai optimum adalah $5$ per satuan kapasitas. Namun, kenaikan hingga dari $b=10$ menjadi $b=11$ menghasilkan $f^*(11)-f^*(10)=121/4-25=21/4$, bukan $5$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dengan $b=10$, substitusikan solusi ke fungsi tujuan dan hitung pengali dari persamaan stasioner. Isian tabelnya adalah $(5,5)$, $f^*=25$, dan $\lambda=5$; pengali menyatakan nilai marginal kapasitas pada titik tersebut.</li><li>Latihan: Untuk model yang sama, tentukan $f^*(b)$ dan harga bayangan saat $b=8$. Kunci: $x=y=4$, $f^*(8)=16$, dan $\lambda=\frac{d f^*}{db}\big|_{b=8}=4$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini membahas satu kendala sumber daya dan solusi interior dengan pengali positif. Pembuktian status aktif kendala secara lengkap ditempatkan pada Subbab 11.E; di sini hasil pengisian tabel dipakai untuk memperjelas hubungan lokal antara pengali dan ruas kanan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 11, yang menentukan kandidat titik kritis, ke Subbab berikutnya pada Bab 11, yang menguji kendala eksplisit dan membuktikan status aktifnya; Sumber: Winston (2004), Bab 11 (interpretasi ekonomi pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Mengganti tanda kendala tanpa menyesuaikan tanda pengali; menyamakan nilai pengali dengan perubahan hingga nilai optimum setelah ruas kanan naik satu satuan; serta mencatat titik stasioner tanpa menghitung nilai fungsi tujuan dan memeriksa kelayakan terhadap kendala.</p>
</details>

<details><summary><h3>E. Uji keaktifan kendala dan harga bayangan Lagrange</h3></summary>
<p><strong>Brief:</strong> Uji keaktifan kendala dengan kondisi KKT, lalu tafsirkan pengali Lagrange sebagai laju perubahan nilai optimum terhadap ruas kanan kendala.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah kendala mengikat pada optimum dan menghitung harga bayangan sebagai turunan nilai optimum terhadap perubahan ruas kanan kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Kendala aktif ditandai oleh terpenuhinya kendala sebagai persamaan pada solusi optimum.</li><li>Kondisi KKT menghubungkan keaktifan kendala dengan pengali Lagrange.</li><li>Pengali Lagrange mengukur perubahan marginal nilai optimum akibat kenaikan satu satuan pada ruas kanan kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah minimisasi dengan kendala $g(x)\le b$, kendala aktif di optimum $x^*$ jika $g(x^*)=b$. Dengan Lagrangian $L(x,\lambda)=f(x)+\lambda(g(x)-b)$, $\lambda^*$ adalah pengali kendala. Jika nilai optimum $f^*(b)$ terdiferensialkan dan syarat regularitas terpenuhi, maka $\frac{df^*}{db}=-\lambda^*$ untuk konvensi tanda Lagrangian tersebut. Pengali tak negatif berlaku pada kendala $g(x)\le b$ dalam bentuk ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimalkan $f(x,y)=x^2+y^2$ dengan kendala $x+y\ge b$, untuk $b>0$. Tulis kendala sebagai $b-x-y\le0$ dan gunakan $L=x^2+y^2+\lambda(b-x-y)$. KKT memberi $2x-\lambda=0$, $2y-\lambda=0$, $\lambda\ge0$, $b-x-y\le0$, serta $\lambda(b-x-y)=0$. Solusinya $x^*=y^*=b/2$ dan $\lambda^*=b$. Karena $x^*+y^*=b$, kendala aktif; selain itu, $x^2+y^2\ge (x+y)^2/2\ge b^2/2$, dengan kesamaan pada solusi tersebut, sehingga solusi itu merupakan minimum global. Maka $f^*(b)=b^2/2$ dan $\frac{df^*}{db}=b=\lambda^*$. Untuk kendala yang ditulis sebagai $b-x-y\le0$, harga bayangannya adalah $\lambda^*$; kenaikan kecil $\Delta b$ mengubah nilai optimum sekitar $\lambda^*\Delta b$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $b=2$, diperoleh $(x^*,y^*)=(1,1)$, $f^*=2$, dan kendala aktif karena $1+1=2$. Pengalinya $\lambda^*=2$, sehingga harga bayangan lokal untuk kenaikan satu satuan pada $b$ adalah $2$. Jika ruas kanan naik tepat dari $2$ menjadi $3$, nilai optimum berubah dari $2$ menjadi $9/2$; perubahan tepatnya $5/2$, bukan $2$, karena harga bayangan adalah perubahan marginal.</li><li>Latihan: Untuk model yang sama, tentukan solusi, status kendala, dan harga bayangan saat $b=4$. Kunci: $(x^*,y^*)=(2,2)$; kendala aktif karena $2+2=4$; $f^*=8$ dan $\lambda^*=4$, sehingga harga bayangan lokal adalah $4$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kendala pertidaksamaan yang dapat ditangani dengan kondisi KKT dan nilai optimum terdiferensialkan terhadap ruas kanan kendala. Harga bayangan ditafsirkan sebagai perubahan marginal, bukan selalu sebagai perubahan tepat untuk kenaikan satu satuan yang berhingga.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 11 ke Bab 12; Sumber: Winston (2004), Bab 11 (interpretasi ekonomi pengali Lagrange).</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan kendala aktif tanpa memeriksa kesamaan pada solusi; mengabaikan syarat komplementaritas; menggunakan tanda harga bayangan yang tidak sesuai dengan konvensi Lagrangian; serta menyamakan perubahan marginal dengan perubahan tepat untuk kenaikan ruas kanan yang berhingga.</p>
</details>

</details>

<details><summary><h2>Bab 12: Kesalahan umum optimasi nonlinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum jebakan umum seperti mengabaikan uji kedua, batas domain, dan tanda pengali Lagrange.</p>

<details><summary><h3>A. Hanya memakai turunan pertama</h3></summary>
<p><strong>Brief:</strong> Subbab ini mendiagnosis kekeliruan memakai syarat turunan pertama sebagai satu-satunya pemeriksaan optimum: titik ujung interval juga harus diuji ketika domain tertutup dan terbatas.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan syarat perlu di titik interior dari prosedur menentukan optimum global pada interval tertutup, serta membandingkan nilai fungsi di titik stasioner dan titik ujung.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat turunan pertama $f'(x)=0$ berlaku untuk kandidat optimum lokal interior yang terdiferensialkan, bukan sebagai uji lengkap pada seluruh domain.</li><li>Kesalahan diagnosis 12A: mengabaikan titik ujung interval dan menyimpulkan tidak ada optimum jika tidak ditemukan titik stasioner interior.</li><li>Perbaikan: evaluasi fungsi pada semua titik stasioner yang layak dan pada kedua titik ujung, lalu bandingkan nilainya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk optimasi satu variabel pada interval tertutup $[a,b]$, titik stasioner interior memenuhi $f'(x)=0$. Kandidat optimum global mencakup titik stasioner interior serta $a$ dan $b$. Jika fungsi kontinu pada $[a,b]$, nilai minimum dan maksimum global tercapai pada interval tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus salah: “Tentukan $x$ dari $f'(x)=0$; jika tidak ada solusi, simpulkan optimum tidak ada.” Perbaikan: bentuk himpunan kandidat $C=\{x\in(a,b):f'(x)=0\}\cup\{a,b\}$, hitung $f(x)$ untuk setiap $x\in C$, lalu pilih nilai terkecil atau terbesar sesuai tujuan. Contoh, maksimalkan $f(x)=x$ dengan $0\le x\le1$. Karena $f'(x)=1$, tidak ada titik stasioner interior. Namun, $f(0)=0$ dan $f(1)=1$, sehingga maksimum global adalah $f(1)=1$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $f(x)=x$ di $[0,1]$, prosedur yang hanya mencari akar $f'(x)=0$ gagal menemukan kandidat. Pemeriksaan kedua titik ujung memberikan maksimum $1$ pada $x=1$ dan minimum $0$ pada $x=0$.</li><li>Latihan: Tentukan minimum dan maksimum global $f(x)=x^2-2x$ pada $[0,3]$. Kunci: $f'(x)=2x-2=0$ memberi $x=1$. Nilai kandidat: $f(0)=0$, $f(1)=-1$, dan $f(3)=3$. Minimum global $-1$ pada $x=1$; maksimum global $3$ pada $x=3$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemeriksaan turunan pertama dan titik ujung untuk optimasi satu variabel pada interval tertutup. Uji turunan kedua atau Hessian, pengali Lagrange, syarat KKT, serta audit model dibahas pada Subbab 12.B–12.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 11 ke Subbab berikutnya pada Bab 12; Sumber: Taha (2017), Bab 20 (diagnosis kesalahan pemodelan nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $f'(x)=0$ dengan syarat perlu yang berlaku di semua titik, termasuk titik ujung; menganggap ketiadaan titik stasioner berarti tidak ada optimum; atau memilih optimum tanpa membandingkan nilai fungsi pada seluruh kandidat.</p>
</details>

<details><summary><h3>B. Lupa memeriksa batas peubah</h3></summary>
<p><strong>Brief:</strong> Subbab ini mendiagnosis kesalahan ketika batas peubah dihilangkan dari pemeriksaan kandidat optimum. Fokusnya ialah membandingkan solusi tak terbatas dengan solusi yang memenuhi batas dan mengevaluasi titik batas yang relevan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa kelayakan solusi terhadap batas peubah, menguji kandidat pada batas, dan membedakan optimum tak terbatas dari optimum pada daerah layak.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas peubah merupakan bagian dari daerah layak dan harus disertakan dalam pencarian optimum.</li><li>Solusi stasioner yang melanggar batas bukan solusi layak; solusi tersebut tidak dapat langsung diterima sebagai optimum.</li><li>Untuk optimasi pada interval tertutup, bandingkan nilai fungsi di titik stasioner yang layak dan di kedua titik ujung.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan masalahnya adalah meminimumkan $f(x)$ dengan batas $l\leq x\leq u$. Daerah layak ialah himpunan semua $x$ yang memenuhi batas tersebut. Titik stasioner interior memenuhi $f'(x)=0$ dan harus berada dalam daerah layak. Jika kandidat optimum berada pada batas, nilai fungsi di batas itu juga harus diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh, minimalkan $f(x)=(x-2)^2$ dengan $0\leq x\leq1$. Rumus yang keliru adalah menerima $f'(x)=2(x-2)=0$, sehingga diperoleh $x=2$ sebagai minimizer; kandidat ini melanggar $x\leq1$. Perbaikannya: evaluasi titik stasioner yang layak dan titik ujung. Karena $f'(x)=2(x-2)<0$ untuk $0\leq x\leq1$, fungsi menurun pada seluruh interval, sehingga minimum tercapai di $x=1$. Nilainya $f(1)=(1-2)^2=1$, sedangkan $f(0)=4$. Dengan demikian, solusi yang benar ialah $x^*=1$ dengan $f(x^*)=1$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada contoh di atas, kandidat tak terbatas $x=2$ tidak layak. Perbandingan $f(0)=4$ dan $f(1)=1$ memastikan minimum pada batas atas, $x=1$.</li><li>Latihan: Minimalkan $g(x)=(x+1)^2$ dengan $-2\leq x\leq0$. Tentukan solusi dengan memeriksa kandidat stasioner yang layak dan kedua titik ujung. Kunci: $g'(x)=2(x+1)=0$ memberi $x=-1$, yang layak; $g(-2)=1$, $g(-1)=0$, dan $g(0)=1$. Jadi, $x^*=-1$ dan $g(x^*)=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan batas peubah dalam optimasi satu peubah dengan interval tertutup. Kondisi KKT untuk kendala umum, tanda pengali Lagrange, dan klasifikasi Hessian tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 12 ke Subbab berikutnya pada Bab 12; Sumber: Taha (2017), Bab 20 (diagnosis kesalahan pemodelan nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan utamanya ialah menerima titik stasioner tanpa menguji kelayakannya atau mengabaikan nilai fungsi di batas. Perbaikannya: tuliskan seluruh batas peubah, saring kandidat berdasarkan kelayakan, lalu bandingkan nilai objektif pada semua kandidat yang relevan.</p>
</details>

<details><summary><h3>C. Salah tanda pengali</h3></summary>
<p><strong>Brief:</strong> Diagnosis kesalahan tanda pengali Lagrange pada kendala kesamaan: tanda pengali bergantung pada konvensi Lagrangian, sehingga definisi Lagrangian dan persamaan stasioner harus konsisten.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat memeriksa tanda pengali Lagrange, membedakan kesalahan tanda dari perbedaan konvensi, serta mengoreksi perhitungan dengan menguji kembali persamaan stasioner dan kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Konvensi $L=f+\lambda g$ dan persamaan stasioner yang mengikutinya.</li><li>Dampak mencampur tanda pada definisi Lagrangian dan turunannya.</li><li>Verifikasi hasil dengan substitusi ke kendala dan kondisi stasioner.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah minimisasi dengan kendala kesamaan $g(x)=0$, salah satu konvensi adalah $L(x,\lambda)=f(x)+\lambda g(x)$, dengan kondisi stasioner $\nabla f(x)+\lambda\nabla g(x)=0$. Pengali $\lambda$ untuk kendala kesamaan tidak dibatasi harus nonnegatif. Konvensi alternatif $L=f-\lambda g$ juga sah, tetapi mengubah tanda pengali dan harus digunakan secara konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh diagnosis: minimalkan $f(x)=x^2$ dengan kendala $g(x)=x-2=0$. Dengan konvensi $L=x^2+\lambda(x-2)$, persamaan stasioner yang benar ialah $\frac{\partial L}{\partial x}=2x+\lambda=0$, disertai $x-2=0$. Maka $x=2$ dan $\lambda=-4$. Rumus salah yang mencampur konvensi ialah memakai $L=x^2+\lambda(x-2)$ tetapi menulis $2x-\lambda=0$; rumus itu menghasilkan $\lambda=4$, yang bukan pengali untuk Lagrangian tersebut. Perbaikannya: gunakan $2x+\lambda=0$, atau ubah definisi menjadi $L=x^2-\lambda(x-2)$ dan gunakan $2x-\lambda=0$. Prosedur audit: tulis definisi $L$, turunkan terhadap variabel keputusan, samakan tanda suku kendala dengan definisi itu, lalu substitusikan solusi ke kendala dan kondisi stasioner.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada minimisasi $x^2$ dengan $x=2$, konvensi $L=f+\lambda g$ memberikan $\lambda=-4$. Jika digunakan $L=f-\lambda g$, pengalinya menjadi $\lambda=4$; titik keputusan tetap $x=2$.</li><li>Latihan: Minimalkan $f(x)=x^2$ dengan kendala $x-3=0$. Gunakan $L=f+\lambda g$ dan tentukan $x$ serta $\lambda$. Kunci: Kondisi stasioner $2x+\lambda=0$ dan kendala $x-3=0$ menghasilkan $x=3$ dan $\lambda=-6$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas tanda pengali untuk kendala kesamaan dan konsistensi konvensi Lagrangian. Syarat tanda pengali untuk kendala pertidaksamaan dibahas pada Subbab 12.D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 12 ke Subbab berikutnya pada Bab 12; dari pemeriksaan tanda Hessian dan turunan kedua pada 12.B, pembahasan beralih ke syarat $\mu\geq 0$ dalam KKT pada 12.D. Sumber: Taha (2017), Bab 20 (diagnosis kesalahan pemodelan nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tanda pengali untuk kendala kesamaan harus positif; mengganti tanda pada persamaan stasioner tanpa mengubah definisi Lagrangian; atau menyimpulkan solusi salah hanya karena nilai pengalinya negatif. Diagnosis harus memeriksa konsistensi antara definisi Lagrangian, turunannya, dan kendala.</p>
</details>

<details><summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Brief:</strong> Memperbaiki kesalahan tanda pada syarat kelayakan pengali KKT untuk kendala pertidaksamaan, dengan konvensi minimisasi dan kendala berbentuk $g_i(x)\le 0$.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menetapkan syarat $\mu_i\ge 0$, menguji kelayakan KKT, dan membedakan kesalahan tanda pengali dari kesalahan tanda pada fungsi Lagrange.</p>
<h4>Poin bahasan</h4>
<ul><li>Konvensi kendala $g_i(x)\le 0$ pada masalah minimisasi dan konsekuensinya bagi tanda pengali KKT.</li><li>Perbandingan rumus salah $\mu_i\le 0$ dengan syarat yang benar $\mu_i\ge 0$.</li><li>Audit kelayakan pengali bersama kelayakan primal, stasioneritas, dan komplementaritas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk meminimumkan $f(x)$ dengan kendala $g_i(x)\le 0$, tetapkan fungsi Lagrange $L(x,\mu)=f(x)+\sum_i\mu_i g_i(x)$. Syarat KKT mencakup $\nabla_x L=0$, $g_i(x)\le 0$, $\mu_i\ge 0$, dan $\mu_i g_i(x)=0$. Tanda pengali ini berlaku untuk konvensi minimisasi dan bentuk kendala tersebut; perubahan konvensi dapat mengubah tanda dalam formulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus salah: untuk minimisasi dengan $g_i(x)\le 0$, gunakan $\mu_i\le 0$. Perbaikannya: gunakan $\mu_i\ge 0$. Prosedur audit: (1) tulis masalah sebagai minimisasi dan nyatakan setiap kendala dalam bentuk $g_i(x)\le 0$; (2) bentuk $L=f+\sum_i\mu_i g_i$; (3) periksa kelayakan primal $g_i(x)\le 0$; (4) periksa $\nabla_xL=0$, $\mu_i\ge 0$, dan $\mu_i g_i(x)=0$. Kegagalan pada tanda pengali membuat titik tidak memenuhi KKT.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $f(x)=x^2$ dengan kendala $x\ge 1$, yang ditulis $g(x)=1-x\le 0$. Fungsi Lagrange ialah $L=x^2+\mu(1-x)$. Stasioneritas memberi $2x-\mu=0$. Pada $x=1$, diperoleh $\mu=2\ge 0$; kendala aktif dan $\mu g(x)=2(0)=0$. Titik tersebut memenuhi seluruh syarat KKT. Jika keliru memakai $\mu\le 0$, pengali $\mu=2$ akan ditolak.</li><li>Latihan: Minimalkan $f(x)=x^2$ dengan kendala $x\ge 2$. Tulis kendala dalam bentuk $g(x)\le 0$ dan tentukan titik KKT serta pengalinya. Kunci: $g(x)=2-x\le 0$, $L=x^2+\mu(2-x)$; stasioneritas $2x-\mu=0$. Pada $x=2$, $\mu=4\ge 0$ dan $\mu g(x)=0$; titik KKT ialah $x=2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas koreksi syarat tanda pengali untuk kendala pertidaksamaan dalam masalah minimisasi. Pembahasan tidak mengembangkan kondisi optimalitas orde kedua atau penurunan KKT untuk kendala persamaan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 12 ke Subbab berikutnya pada Bab 12; Sumber: Taha (2017), Bab 20 (diagnosis kesalahan pemodelan nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan tanda pengali dengan tanda kendala, memakai $\mu_i\le 0$ tanpa menyesuaikan konvensi, atau memeriksa stasioneritas saja tanpa menguji kelayakan primal, kelayakan pengali, dan komplementaritas.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum audit hasil optimasi nonlinier: memeriksa kelengkapan kandidat, konsistensi turunan, tanda pengali, dan pemenuhan syarat KKT sebelum hasil dilaporkan.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun daftar periksa yang menelusuri hasil dari model dan syarat optimalitas hingga evaluasi kandidat, serta membetulkan kesalahan tanda atau kandidat yang terlewat.</p>
<h4>Poin bahasan</h4>
<ul><li>Audit titik stasioner dan titik ujung pada domain tertutup.</li><li>Audit tanda turunan kedua atau Hessian, serta konvensi tanda pengali Lagrange.</li><li>Audit kelayakan, tanda pengali KKT, dan komplementaritas sebelum hasil dicatat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $g_i(x)\leq 0$, masalah minimisasi memakai $L(x,\mu)=f(x)+\sum_i\mu_i g_i(x)$ dengan $\mu_i\geq0$. Syarat KKT mencakup kelayakan primal $g_i(x)\leq0$, kelayakan dual $\mu_i\geq0$, stasioneritas $\nabla f(x)+\sum_i\mu_i\nabla g_i(x)=0$, dan komplementaritas $\mu_i g_i(x)=0$. Untuk maksimum satu variabel pada interval tertutup, titik stasioner dan kedua titik ujung harus diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftar periksa: (1) tulis domain dan semua kendala; (2) cari titik stasioner, lalu tambahkan titik ujung yang termasuk domain; (3) hitung ulang turunan atau Hessian dan cocokkan tandanya dengan jenis ekstrem; (4) nyatakan konvensi Lagrangian sebelum menentukan tanda pengali; (5) uji seluruh syarat KKT; (6) evaluasi fungsi pada kandidat yang layak dan laporkan nilai serta statusnya. Contoh audit titik ujung: untuk memaksimumkan $f(x)=x(4-x)$ pada $[0,4]$, $f'(x)=4-2x=0$ memberi $x=2$, dan $f''(x)=-2<0$. Rumus salah: hanya mencatat $x=2$ sebagai kandidat. Perbaikan: evaluasi juga $f(0)=0$ dan $f(4)=0$, sedangkan $f(2)=4$; maksimum global adalah $4$ pada $x=2$. Contoh audit tanda pengali: minimalkan $f(x)=(x-2)^2$ dengan $g(x)=x-1\leq0$. Rumus salah: memakai $L=f-\mu g$ tanpa mengubah konvensi kendala dan syarat dual. Perbaikan: dengan $L=f+\mu g$, stasioneritas di $x=1$ memberi $2(1-2)+\mu=0$, sehingga $\mu=2\geq0$; kendala aktif dan $\mu g=2(0)=0$. Rumus salah untuk KKT: menerima $\mu<0$. Perbaikan: tolak kandidat tersebut karena melanggar kelayakan dual.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada audit maksimum $f(x)=x(4-x)$ di $[0,4]$, catat titik stasioner $x=2$, kedua titik ujung, nilai fungsi, dan tanda $f''(2)$. Hasil: $f(2)=4$, $f(0)=f(4)=0$, dan $f''(2)=-2$.</li><li>Latihan: Minimalkan $f(x)=(x-3)^2$ dengan $x-1\leq0$. Tentukan solusi dan pengali KKT menggunakan $L=f+\mu(x-1)$. Kunci: $x^*=1$, $\mu^*=4$; stasioneritas $2(1-3)+\mu=0$, kelayakan primal dan dual terpenuhi, serta $\mu(x-1)=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada audit hasil dan koreksi kesalahan tanda, kandidat, serta syarat KKT. Pembuktian teorema keberadaan solusi, metode numerik iteratif, dan analisis konvergensi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 12 ke Bab 13; Sumber: Taha (2017), Bab 20 (diagnosis kesalahan pemodelan nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mencatat hanya titik stasioner dan melewatkan titik ujung; menyimpulkan maksimum dari $f''>0$ atau minimum dari $f''<0$; mengganti konvensi Lagrangian tanpa menyesuaikan tanda pengali; serta menerima solusi KKT tanpa menguji kelayakan primal, $\mu\geq0$, stasioneritas, dan komplementaritas.</p>
</details>

</details>

<details><summary><h2>Bab 13: Latihan tanpa kendala</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pencarian titik kritis dan klasifikasi untuk fungsi satu dan dua peubah.</p>

<details><summary><h3>A. Soal satu peubah</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih optimasi tanpa kendala untuk satu peubah melalui syarat stasioner, klasifikasi titik kritis, dan pemeriksaan nilai minimum atau maksimum.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan titik stasioner fungsi satu peubah yang terdiferensialkan, mengklasifikasikannya menggunakan turunan kedua, dan membedakan optimum lokal dari optimum global.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat perlu titik stasioner, $f'(x^\ast)=0$, untuk titik optimum interior.</li><li>Klasifikasi titik stasioner melalui tanda $f''(x^\ast)$; jika $f''(x^\ast)=0$, uji turunan kedua tidak konklusif.</li><li>Pemeriksaan eksistensi dan nilai optimum global pada domain yang ditentukan, termasuk perilaku fungsi saat peubah membesar tanpa batas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi terdiferensialkan $f:\mathbb{R}\to\mathbb{R}$, titik $x^\ast$ disebut stasioner jika $f'(x^\ast)=0$. Jika $f''(x^\ast)>0$, titik itu merupakan minimum lokal ketat; jika $f''(x^\ast)<0$, titik itu merupakan maksimum lokal ketat. Syarat tersebut tidak menentukan sifat titik ketika $f''(x^\ast)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari kandidat optimum interior, hitung $f'(x)$, selesaikan $f'(x)=0$, lalu evaluasi $f''(x^\ast)$. Untuk menentukan optimum global, bandingkan nilai fungsi pada seluruh kandidat yang relevan dan periksa perilaku pada batas domain atau ketika $|x|\to\infty$. Jika $f(x)\to+\infty$ ketika $|x|\to\infty$, fungsi kontinu tersebut mencapai minimum global di $\mathbb{R}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x)=x^4-4x^2$, diperoleh $f'(x)=4x(x^2-2)$ dan titik stasioner $x=0,\pm\sqrt{2}$. Karena $f''(x)=12x^2-8$, maka $f''(0)=-8<0$ dan $f''(\pm\sqrt{2})=16>0$. Jadi, $x=0$ adalah maksimum lokal dengan nilai $0$, sedangkan $x=\pm\sqrt{2}$ adalah minimum lokal dengan nilai $-4$. Karena $f(x)\to+\infty$ saat $|x|\to\infty$, kedua minimum itu merupakan minimum global.</li><li>Latihan: Tentukan dan klasifikasikan semua titik stasioner $f(x)=x^4-2x^2$, lalu tentukan nilai minimum global dan maksimum lokal. Kunci: $f'(x)=4x(x^2-1)$, sehingga titik stasionernya $x=-1,0,1$. Turunan kedua $f''(x)=12x^2-4$ memberi $f''(0)=-4<0$ dan $f''(\pm1)=8>0$. Maka $x=0$ adalah maksimum lokal dengan nilai $0$, sedangkan $x=\pm1$ adalah minimum global dengan nilai $-1$, sebab $f(x)\to+\infty$ saat $|x|\to\infty$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas fungsi satu peubah tanpa kendala dan klasifikasi titik stasioner dengan turunan. Metode gradien untuk banyak peubah, Hessian, serta kondisi kendala tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Berangkat dari konsep dan notasi optimasi pada Bab 12, subbab ini menerapkan syarat optimalitas pada satu peubah sebelum Subbab 13.B memperluas analisis ke dua peubah dengan Hessian. Sumber: Nocedal &amp; Wright (2006), Bab 2 (latihan tanpa kendala).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap titik dengan $f'(x^\ast)=0$ sebagai minimum; menyimpulkan jenis titik hanya dari $f'(x^\ast)=0$ tanpa memeriksa turunan kedua atau perubahan tanda turunan; serta menyebut optimum lokal sebagai optimum global tanpa memeriksa perilaku fungsi pada seluruh domain.</p>
</details>

<details><summary><h3>B. Soal dua peubah</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas pencarian dan klasifikasi titik stasioner fungsi dua peubah menggunakan gradien dan matriks Hessian, tanpa kendala.</p>
<h4>Tujuan</h4>
<p>Menentukan titik stasioner fungsi dua peubah, mengklasifikasikannya melalui Hessian, dan menghitung nilai minimum atau maksimum lokal secara eksak.</p>
<h4>Poin bahasan</h4>
<ul><li>Gradien dan syarat perlu titik stasioner: $\nabla f(x,y)=0$.</li><li>Matriks Hessian, definit positif atau negatif, serta definit tak tentu.</li><li>Pengujian kandidat stasioner dan evaluasi nilai fungsi pada kandidat tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi terdiferensialkan dua kali $f:\mathbb{R}^2\to\mathbb{R}$, gradiennya adalah $\nabla f=(f_x,f_y)^T$ dan Hessian-nya adalah $H_f=\begin{pmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{pmatrix}$. Titik $(x^*,y^*)$ stasioner jika $\nabla f(x^*,y^*)=0$. Hessian definit positif di titik tersebut memberi minimum lokal ketat; definit negatif memberi maksimum lokal ketat; definit tak tentu memberi titik pelana. Jika Hessian semidefinit, uji orde dua tidak menentukan klasifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan sistem $f_x=0,\ f_y=0$ untuk memperoleh kandidat stasioner. Evaluasi Hessian pada setiap kandidat. Untuk Hessian simetris berukuran $2\times2$, tulis $\Delta_1=f_{xx}$ dan $\Delta_2=f_{xx}f_{yy}-f_{xy}^2$. Jika $\Delta_1&gt;0$ dan $\Delta_2&gt;0$, Hessian definit positif; jika $\Delta_1&lt;0$ dan $\Delta_2&gt;0$, definit negatif; jika $\Delta_2&lt;0$, tak tentu. Terakhir, hitung $f(x^*,y^*)$ dan nyatakan klasifikasi sesuai hasil uji.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+xy+y^2-4x-5y$, gradiennya $\nabla f=(2x+y-4,\ x+2y-5)^T$. Sistem stasioner memberi $(x,y)=(1,2)$. Hessian $H_f=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ memiliki $\Delta_1=2&gt;0$ dan $\Delta_2=3&gt;0$, sehingga titik itu minimum lokal ketat. Nilainya $f(1,2)=-7$. Karena fungsi kuadratik ini memiliki Hessian definit positif, titik tersebut juga minimum global.</li><li>Latihan: Tentukan dan klasifikasikan titik stasioner serta nilai ekstrem fungsi $g(x,y)=2x^2+2xy+3y^2-6x-8y$. Kunci: $\nabla g=(4x+2y-6,\ 2x+6y-8)^T=0$ menghasilkan $(x,y)=(1,1)$. Hessian $H_g=\begin{pmatrix}4&2\\2&6\end{pmatrix}$ memiliki $\Delta_1=4&gt;0$ dan $\Delta_2=20&gt;0$, sehingga $(1,1)$ adalah minimum lokal ketat. Karena Hessian definit positif, minimum ini global; $g(1,1)=-7$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi dua peubah yang terdiferensialkan dua kali dan klasifikasi titik stasioner dengan Hessian. Kendala, pengali Lagrange, kondisi KKT, metode numerik, dan kasus yang memerlukan uji orde lebih tinggi tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab 13.B memperluas latihan satu peubah pada Subbab 13.A dengan mengganti turunan kedua oleh Hessian untuk menganalisis fungsi dua peubah. Hasilnya menjadi dasar bagi latihan bertahap pada Subbab 13.C. Sumber: Nocedal &amp; Wright (2006), Bab 2 (latihan tanpa kendala).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap syarat $\nabla f=0$ sudah membuktikan adanya ekstrem; mengabaikan tanda determinan Hessian; mengklasifikasikan titik dengan $\Delta_2=0$ menggunakan uji orde dua; serta menyebut ekstrem lokal sebagai ekstrem global tanpa memeriksa sifat fungsi pada seluruh domain.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Subbab ini memadukan soal optimasi tanpa kendala satu dan dua peubah. Penyelesaian menuntut penentuan titik stasioner, pengujian Hessian, dan verifikasi nilai fungsi secara eksak.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memilih prosedur yang sesuai untuk soal campuran, menghitung turunan atau gradien dan Hessian dengan tepat, serta mengklasifikasikan titik stasioner dan menentukan nilai minimum atau maksimum yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Identifikasi jumlah peubah dan bentuk fungsi untuk memilih turunan satu peubah atau gradien.</li><li>Penentuan titik stasioner dan klasifikasi titik menggunakan turunan kedua atau definiteness Hessian.</li><li>Verifikasi nilai fungsi pada titik kandidat serta pembedaan minimum lokal, minimum global, maksimum, dan titik pelana.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi terdiferensialkan $f:\mathbb{R}^n\to\mathbb{R}$, titik stasioner $x^\ast$ memenuhi $\nabla f(x^\ast)=0$. Hessian ditulis $\nabla^2 f(x)$. Hessian positif definit di titik stasioner memberikan minimum lokal ketat; Hessian negatif definit memberikan maksimum lokal ketat. Jika Hessian tak tentu, titik tersebut merupakan titik pelana untuk fungsi kuadratik. Pada satu peubah, kriteria sepadannya menggunakan $f'(x^\ast)=0$ dan tanda $f''(x^\ast)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk satu peubah, selesaikan $f'(x)=0$, lalu uji $f''(x^\ast)$. Untuk dua peubah, selesaikan $\nabla f(x,y)=\begin{bmatrix}f_x\\f_y\end{bmatrix}=0$, hitung $H=\nabla^2 f(x^\ast,y^\ast)$, kemudian uji definiteness-nya. Untuk Hessian simetris $2\times2$, kriteria Sylvester menyatakan bahwa $H$ positif definit jika $H_{11}>0$ dan $\det H>0$; negatif definit jika $H_{11}<0$ dan $\det H>0$; tak tentu jika $\det H<0$. Substitusikan titik yang telah diklasifikasikan ke fungsi asal untuk memperoleh nilai ekstrem.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+2xy+3y^2-4x-8y$, gradiennya $\nabla f=(2x+2y-4,\,2x+6y-8)$. Sistem stasioner memberi $x+y=2$ dan $x+3y=4$, sehingga $(x^\ast,y^\ast)=(1,1)$. Hessian $H=\begin{bmatrix}2&2\\2&6\end{bmatrix}$ memiliki $H_{11}=2>0$ dan $\det H=8>0$, sehingga titik itu minimum ketat. Nilai minimum ialah $f(1,1)=-6$.</li><li>Latihan: Tentukan dan klasifikasikan titik stasioner fungsi $g(x,y)=2x^2+2xy+2y^2-6x-8y$, lalu hitung nilai ekstremnya. Kunci: $\nabla g=(4x+2y-6,\,2x+4y-8)$. Sistem $2x+y=3$ dan $x+2y=4$ memberi $(x^\ast,y^\ast)=(\frac23,\frac53)$. Hessian $H=\begin{bmatrix}4&2\\2&4\end{bmatrix}$ memenuhi $H_{11}=4>0$ dan $\det H=12>0$, jadi titik tersebut minimum ketat. Substitusi menghasilkan $g(\frac23,\frac53)=-\frac{26}{3}$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas optimasi tanpa kendala dengan fungsi terdiferensialkan, terutama fungsi kuadratik dan pengujian titik stasioner melalui turunan serta Hessian. Kendala aktif, pengali Lagrange, dan kondisi KKT tidak dibahas di sini; materi kendala aktif eksplisit ditempatkan pada Subbab 13F.</p>
<h4>Keterkaitan</h4>
<p>Subbab 13.C menggabungkan teknik turunan satu peubah dari Subbab 13.A dan pengujian Hessian dua peubah dari Subbab 13.B. Hasilnya menjadi dasar latihan bertahap pada Subbab 13.D; Sumber: Nocedal &amp; Wright (2006), Bab 2 (latihan tanpa kendala).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi menyamakan titik stasioner dengan titik minimum tanpa menguji turunan kedua atau Hessian, menghitung determinan Hessian dengan tanda yang keliru, menyebut Hessian semidefinit sebagai definit, serta tidak mengevaluasi fungsi pada titik kandidat setelah klasifikasi.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas kunci eksak dan alasan optimalitas untuk latihan 13A–13F, dari titik stasioner satu peubah hingga pemeriksaan kendala aktif pada latihan terakhir.</p>
<h4>Tujuan</h4>
<p>Menilai kandidat optimum dengan turunan, gradien, Hessian, dan kondisi KKT; memeriksa hasil setiap tahap latihan terhadap nilai fungsi dan syarat optimalitas yang relevan.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk satu peubah, gunakan syarat stasioner dan uji turunan kedua, lalu bedakan minimum lokal dari minimum global.</li><li>Untuk dua peubah, hitung gradien dan Hessian; uji definit positif, definit negatif, atau tak definit di titik stasioner.</li><li>Untuk latihan bertahap, verifikasi langkah pencarian dan nilai fungsi; pada 13F, uji kelayakan, keaktifan kendala, dan kondisi KKT.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik stasioner $x^\ast$ memenuhi $\nabla f(x^\ast)=0$. Hessian $H(x)=\nabla^2 f(x)$ menguji kelengkungan lokal: Hessian definit positif memberi minimum lokal ketat, sedangkan Hessian tak definit memberi titik pelana. Untuk kendala $g(x)\leq 0$, pengali KKT $\lambda$ memenuhi $\lambda\geq0$, $\lambda g(x)=0$, dan $\nabla f(x)+\lambda\nabla g(x)=0$ pada titik optimum yang memenuhi syarat regularitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk 13A, selesaikan $f'(x)=0$ dan periksa $f''(x)$. Untuk 13B, selesaikan $\nabla f(x)=0$, lalu klasifikasikan Hessian melalui nilai eigennya atau determinan dan tanda elemen diagonal. Pada langkah metode gradien, gunakan $x_{k+1}=x_k+\alpha_k p_k$ dengan $p_k=-\nabla f(x_k)$ dan pilih $\alpha_k$ sesuai aturan latihan. Pada 13F, periksa kelayakan, stasioneritas, kelayakan pengali, dan komplementaritas secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2+xy+y^2-4x-5y$, $\nabla f=(2x+y-4,\ x+2y-5)$. Persamaan gradien nol memberi $(x^\ast,y^\ast)=(1,2)$. Hessian $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ memiliki nilai eigen $1$ dan $3$, sehingga definit positif. Karena $f(1,2)=-7$, titik tersebut adalah minimum global ketat.</li><li>Latihan: Kunci eksak 13A: untuk $f(x)=x^2-4x+5$, $f'(x)=2x-4$, $f''(x)=2$, sehingga minimum global di $x=2$ dengan $f(2)=1$. Kunci eksak 13B: model pada contoh memiliki minimum global $(1,2)$ dengan nilai $-7$. Kunci eksak 13C: untuk $f(x)=x^4-2x^2$, titik stasioner $x=0,\pm1$; $x=0$ maksimum lokal dengan nilai $0$, sedangkan $x=\pm1$ minimum global dengan nilai $-1$. Kunci eksak 13D: untuk model 13B, langkah Newton dari setiap titik awal menuju $(1,2)$ dalam satu iterasi karena Hessian konstan dan nonsingular. Kunci eksak 13E: untuk $f(x,y)=(x-1)^2+2(y+1)^2$ dari $(0,0)$, arah gradien negatif adalah $(2,-4)$; pencarian garis eksak memberi $\alpha=5/18$ dan titik berikutnya $(5/9,-10/9)$. Kunci eksak 13F: minimalkan $f(x,y)=(x-2)^2+(y-1)^2$ dengan $g(x,y)=x-1\leq0$. Solusi $(1,1)$ memenuhi $g=0$; $\nabla f=(-2,0)$ dan $\nabla g=(1,0)$, sehingga stasioneritas memberi $\lambda=2$. Kelayakan primal, $\lambda\geq0$, dan $\lambda g=0$ terpenuhi; solusi ini minimum global karena $f$ konveks dan kendala linear.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup verifikasi analitik kunci latihan dan kondisi optimalitas yang digunakan di dalamnya. Pembahasan tidak memperluas analisis ke optimasi berkendala umum; 13F hanya menggunakan satu kendala aktif yang dinyatakan eksplisit.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 13.C, yang menyajikan latihan bertahap, ke Subbab 13.E, yang melanjutkan latihan dan pemeriksaan prosedur optimasi; Sumber: Nocedal &amp; Wright (2006), Bab 2 (latihan tanpa kendala).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap titik dengan gradien nol sebagai minimum; menyimpulkan definit positif hanya dari determinan Hessian tanpa memeriksa tanda elemen diagonal; membandingkan nilai fungsi tanpa memastikan kelayakan; atau menerima pengali KKT yang negatif untuk kendala bertanda $g\leq0$.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Latihan memeriksa titik kritis fungsi tanpa kendala melalui gradien, Hessian, dan klasifikasi lokal.</p>
<h4>Tujuan</h4>
<p>Menentukan titik kritis dengan menyelesaikan persamaan gradien nol, lalu mengklasifikasikannya sebagai minimum lokal, maksimum lokal, atau titik pelana menggunakan Hessian.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat perlu titik kritis untuk fungsi terdiferensialkan pada domain terbuka.</li><li>Uji Hessian untuk fungsi dua peubah, termasuk kasus determinan Hessian nol.</li><li>Pemeriksaan ulang titik kandidat melalui substitusi eksak ke gradien dan Hessian.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik $x^\ast$ disebut titik kritis jika $\nabla f(x^\ast)=0$. Untuk $f:\mathbb{R}^2\to\mathbb{R}$, Hessian adalah $H(x)=\nabla^2 f(x)$. Pada titik kritis, jika $\det H(x^\ast)>0$ dan $f_{xx}(x^\ast)>0$, titik tersebut minimum lokal; jika $\det H(x^\ast)>0$ dan $f_{xx}(x^\ast)<0$, maksimum lokal; jika $\det H(x^\ast)<0$, titik pelana. Jika $\det H(x^\ast)=0$, uji ini tidak memberikan klasifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\nabla f$, selesaikan $\nabla f=0$, dan verifikasi setiap kandidat dengan substitusi. Untuk dua peubah, hitung $D=f_{xx}f_{yy}-(f_{xy})^2$ pada kandidat, lalu gunakan tanda $D$ dan $f_{xx}$. Untuk satu peubah, gunakan $f'(x^\ast)=0$ dan tanda $f''(x^\ast)$ jika tidak nol. Pemeriksaan ini bersifat lokal dan tidak dengan sendirinya membuktikan optimalitas global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $f(x,y)=x^2-y^2$, $\nabla f=(2x,-2y)$ sehingga satu-satunya titik kritis ialah $(0,0)$. Hessian $\begin{pmatrix}2&0\\0&-2\end{pmatrix}$ memiliki determinan $-4<0$; maka $(0,0)$ adalah titik pelana.</li><li>Latihan: Periksa dan klasifikasikan semua titik kritis $f(x,y)=x^3-3x+y^2$. Kunci: $\nabla f=(3x^2-3,2y)=0$ memberi $(1,0)$ dan $(-1,0)$. Hessian $H(x,y)=\begin{pmatrix}6x&0\\0&2\end{pmatrix}$. Di $(1,0)$, $D=12>0$ dan $f_{xx}=6>0$, sehingga minimum lokal; di $(-1,0)$, $D=-12<0$, sehingga titik pelana.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemeriksaan dan klasifikasi titik kritis untuk optimasi tanpa kendala. Kendala, kondisi KKT, dan kasus uji Hessian yang tidak konklusif tidak dikembangkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan perangkat gradien dan Hessian dari Subbab 13.D untuk memeriksa kandidat titik kritis; hasil pemeriksaan menjadi dasar latihan kendala aktif pada Subbab 13.F. Sumber: Nocedal & Wright (2006), Bab 2 (latihan tanpa kendala).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap solusi $\nabla f=0$ sebagai minimum; mengklasifikasikan titik tanpa mengevaluasi Hessian di titik tersebut; mengabaikan tanda determinan; serta menyimpulkan apa pun ketika determinan Hessian nol.</p>
</details>

<details><summary><h3>F. Uji kendala batas pada latihan dua peubah</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemeriksaan titik stasioner dan batas aktif pada masalah dua peubah. Syarat batas dinyatakan eksplisit agar solusi tanpa kendala dapat dibandingkan dengan solusi pada batas daerah layak.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung gradien dan Hessian fungsi dua peubah, menguji titik stasioner tanpa kendala, serta memeriksa kondisi optimalitas ketika batas yang dinyatakan aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbandingan titik stasioner tanpa kendala dengan daerah layak.</li><li>Pengujian kandidat pada batas menggunakan persamaan batas dan turunan fungsi.</li><li>Verifikasi kendala aktif melalui kondisi KKT untuk kendala pertidaksamaan sederhana.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk meminimumkan $f:\mathbb{R}^2\to\mathbb{R}$, titik stasioner tanpa kendala memenuhi $\nabla f(x,y)=\mathbf{0}$. Hessian $H_f(x,y)$ memuat turunan parsial kedua. Untuk kendala $g(x,y)\le 0$, kendala aktif di titik layak $(x^*,y^*)$ memenuhi $g(x^*,y^*)=0$; pengali KKT $\lambda$ harus memenuhi $\lambda\ge0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\nabla f$ dan $H_f$, lalu selesaikan $\nabla f=\mathbf{0}$. Jika titik stasioner melanggar kendala, uji batas dengan substitusi persamaan batas ke fungsi tujuan dan cari kandidat ekstrem pada batas tersebut. Untuk kendala aktif $g\le0$, verifikasi $\nabla f+\lambda\nabla g=\mathbf{0}$, $g\le0$, $\lambda\ge0$, dan $\lambda g=0$. KKT menjadi syarat perlu dalam kondisi keteraturan yang sesuai; pemeriksaan nilai fungsi atau kekonveksan diperlukan untuk memastikan sifat minimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $f(x,y)=(x-2)^2+(y-1)^2$ dengan kendala $x-1\le0$. Tanpa kendala, $\nabla f=(2x-4,2y-2)$ dan $H_f=\begin{pmatrix}2&0\\0&2\end{pmatrix}$, sehingga titik stasionernya $(2,1)$, yang tidak layak. Pada batas aktif $x=1$, fungsi menjadi $1+(y-1)^2$, minimum saat $y=1$. Di $(1,1)$, $\nabla f=(-2,0)$ dan $\nabla g=(1,0)$; stationaritas KKT terpenuhi dengan $\lambda=2$, sementara $g=0$. Karena Hessian positif definit dan fungsi konveks, $(1,1)$ adalah minimum global pada daerah layak.</li><li>Latihan: Minimalkan $F(x,y)=(x+1)^2+(y-2)^2$ dengan kendala eksplisit $x\ge0$, atau $g(x,y)=-x\le0$. Tentukan titik stasioner tanpa kendala, uji kelayakannya, lalu cari dan verifikasi solusi dengan kendala aktif. Kunci: $\nabla F=(2x+2,2y-4)$ dan $H_F=\begin{pmatrix}2&0\\0&2\end{pmatrix}$. Titik stasioner tanpa kendala ialah $(-1,2)$, tidak layak. Pada batas aktif $x=0$, $F(0,y)=1+(y-2)^2$, sehingga kandidat minimum ialah $(0,2)$. Di titik itu, $\nabla F=(2,0)$ dan $\nabla g=(-1,0)$; persamaan KKT memberi $\lambda=2$, dengan $g=0$ dan $\lambda\ge0$. Karena $F$ konveks, $(0,2)$ merupakan minimum global pada daerah layak.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi kuadratik konveks dua peubah dan satu kendala linear yang batas aktifnya dapat diuji langsung. Metode untuk kendala nonlinear, kendala jamak, dan algoritme numerik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 13 ke Bab 14; Sumber: Nocedal & Wright (2006), Bab 2 (latihan tanpa kendala).</p>
<h4>Kesalahan umum</h4>
<p>Menerima titik stasioner tanpa menguji kelayakannya; menganggap batas aktif tanpa memeriksa kesamaan kendala; salah menentukan tanda pengali KKT; atau menyimpulkan minimum hanya dari syarat gradien nol tanpa memeriksa Hessian dan daerah layak.</p>
</details>

</details>

<details><summary><h2>Bab 14: Latihan berkendala</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah penggunaan metode Lagrange dan KKT pada satu maupun dua kendala.</p>

<details><summary><h3>A. Soal satu kendala</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih optimasi dengan satu kendala kesamaan eksplisit melalui eliminasi variabel dan pengali Lagrange, dengan jawaban eksak.</p>
<h4>Tujuan</h4>
<p>Peserta dapat merumuskan masalah optimasi berkendala satu kesamaan, menentukan titik kandidat dengan eliminasi atau kondisi Lagrange, lalu memeriksa nilai objektif dan sifat optimum secara eksak.</p>
<h4>Poin bahasan</h4>
<ul><li>Model minimisasi dengan satu kendala kesamaan eksplisit $g(x,y)=0$.</li><li>Penyelesaian kendala untuk mengurangi jumlah variabel atau penggunaan pengali Lagrange.</li><li>Pemeriksaan kelayakan, nilai objektif, dan keunikan optimum pada fungsi objektif konveks.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah satu kendala kesamaan ditulis sebagai $\min_{z\in\mathbb{R}^n} f(z)$ dengan syarat $g(z)=0$. Titik $z$ layak jika memenuhi kesamaan tersebut. Untuk fungsi terdiferensialkan, fungsi Lagrange didefinisikan sebagai $\mathcal{L}(z,\lambda)=f(z)+\lambda g(z)$, dengan $\lambda\in\mathbb{R}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk titik interior yang memenuhi syarat regularitas, cari solusi sistem $\nabla_z\mathcal{L}(z,\lambda)=\nabla f(z)+\lambda\nabla g(z)=0$ dan $g(z)=0$. Alternatifnya, selesaikan kendala untuk satu variabel, substitusikan ke $f$, lalu cari titik stasioner fungsi tereduksi. Uji kelayakan kandidat dan, bila fungsi objektif konveks serta himpunan layak afinnya, simpulkan bahwa setiap minimum lokal adalah minimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $f(x,y)=x^2+y^2$ dengan kendala kesamaan eksplisit $x+2y=6$. Ambil $\mathcal{L}=x^2+y^2+\lambda(x+2y-6)$. Kondisi stasioner memberi $2x+\lambda=0$, $2y+2\lambda=0$, dan $x+2y=6$. Solusinya $\lambda=-\frac{12}{5}$, $x=\frac{6}{5}$, dan $y=\frac{12}{5}$. Nilai objektifnya $\frac{36}{5}$. Karena objektif strictly convex dan kendala afinnya, titik tersebut adalah minimum global tunggal.</li><li>Latihan: Minimalkan $f(x,y)=3x^2+y^2$ dengan kendala kesamaan eksplisit $x+y=4$. Tentukan titik optimum dan nilai minimumnya menggunakan pengali Lagrange. Kunci: $\mathcal{L}=3x^2+y^2+\lambda(x+y-4)$; sistemnya $6x+\lambda=0$, $2y+\lambda=0$, dan $x+y=4$. Diperoleh $x=1$, $y=3$, $\lambda=-6$, sehingga nilai minimum adalah $12$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas satu kendala kesamaan eksplisit dan masalah tanpa kendala ketaksamaan. Kendala aktif, kondisi KKT, dan penanganan dua atau lebih kendala ditunda ke subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Berangkat dari konsep optimasi dan turunan pada Bab 13, subbab ini menerapkan kondisi stasioner pada satu kendala kesamaan; hasilnya menjadi landasan untuk Subbab 14.B yang membahas dua kendala eksplisit. Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (latihan berkendala).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan persamaan kendala saat menyelesaikan kondisi stasioner, salah menurunkan suku $\lambda g(z)$, menerima titik yang tidak layak, atau menyatakan minimum global tanpa memeriksa konveksitas dan keunikan.</p>
</details>

<details><summary><h3>B. Soal dua kendala</h3></summary>
<p><strong>Brief:</strong> Formulasi dan penyelesaian masalah optimasi dengan dua kendala kesamaan eksplisit menggunakan eliminasi dan pengali Lagrange; hasil diperiksa melalui syarat stasioner dan keeksakan solusi.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memodelkan dua kendala kesamaan secara eksplisit, membentuk sistem Lagrange, menyelesaikan sistem tersebut dengan aljabar eksak, serta membedakan titik stasioner terkendala dari solusi optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah optimasi dengan dua kendala kesamaan dan tiga variabel keputusan.</li><li>Eliminasi variabel serta pembentukan fungsi Lagrange dengan dua pengali.</li><li>Verifikasi kandidat dan nilai optimum melalui substitusi serta sifat definit positif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah yang dibahas berbentuk $\min_{x\in\mathbb{R}^3} f(x)$ dengan kendala eksplisit $h_1(x)=0$ dan $h_2(x)=0$. Fungsi Lagrange ditulis $\mathcal{L}(x,\lambda_1,\lambda_2)=f(x)+\lambda_1h_1(x)+\lambda_2h_2(x)$, dengan $\lambda_1,\lambda_2\in\mathbb{R}$. Kandidat reguler memenuhi $\nabla_x\mathcal{L}=0$, $h_1(x)=0$, dan $h_2(x)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk sistem $\nabla f(x)+\lambda_1\nabla h_1(x)+\lambda_2\nabla h_2(x)=0$ bersama kedua persamaan kendala. Selesaikan sistem secara eksak, lalu substitusikan setiap kandidat ke fungsi tujuan dan kendala. Untuk tujuan kuadratik konveks dan kendala afin, Hessian positif definit pada ruang arah yang memenuhi $\nabla h_1^\mathsf{T}d=\nabla h_2^\mathsf{T}d=0$ menjamin kandidat tersebut merupakan minimum global unik.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Tentukan minimum $f(x,y,z)=x^2+y^2+z^2$ dengan kendala $x+y+z=1$ dan $x-y=0$. Lagrangian $\mathcal{L}=x^2+y^2+z^2+\lambda_1(x+y+z-1)+\lambda_2(x-y)$. Syarat stasioner memberi $2x+\lambda_1+\lambda_2=0$, $2y+\lambda_1-\lambda_2=0$, dan $2z+\lambda_1=0$. Dari kendala, $x=y$ dan $z=1-2x$. Sistem menghasilkan $x=y=z=\frac{1}{3}$, $\lambda_1=-\frac{2}{3}$, $\lambda_2=0$, dengan nilai minimum $\frac{1}{3}$. Hessian tujuan adalah $2I$, sehingga positif definit dan solusi minimum global unik.</li><li>Latihan: Minimalkan $f(x,y,z)=x^2+2y^2+z^2$ dengan kendala $x+y+z=1$ dan $x-z=0$. Selesaikan dengan Lagrange dan verifikasi minimum. Kunci: $x=z=\frac{2}{5}$, $y=\frac{1}{5}$, $\lambda_1=-\frac{4}{5}$, $\lambda_2=-\frac{4}{5}$, dan nilai minimum $\frac{2}{5}$. Hessian tujuan $\operatorname{diag}(2,4,2)$ positif definit; solusi minimum global unik.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada dua kendala kesamaan afin yang ditangani melalui eliminasi dan pengali Lagrange. Kendala pertidaksamaan, kelayakan komplementer, kondisi KKT, dan pemilihan kendala aktif dibahas pada subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.A, yang membahas satu kendala kesamaan eksplisit, subbab ini memperluas formulasi dan sistem Lagrange menjadi dua kendala kesamaan; hasilnya menjadi dasar bagi Subbab 14.C, yang mulai membahas kondisi KKT dan kendala aktif. Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (latihan berkendala).</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan salah satu persamaan kendala saat membentuk sistem; salah tanda pada suku pengali Lagrange; menganggap semua titik stasioner otomatis merupakan minimum; dan menyatakan keunikan tanpa memeriksa kelengkungan fungsi tujuan pada arah yang memenuhi kedua kendala.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggabungkan formulasi optimasi berkendala, kondisi KKT, dan pemeriksaan kendala aktif pada soal campuran dengan kunci eksak.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun kondisi KKT untuk beberapa kendala pertidaksamaan, menentukan kendala aktif pada solusi, dan memverifikasi solusi menggunakan kelayakan serta stasioneritas.</p>
<h4>Poin bahasan</h4>
<ul><li>Formulasi masalah minimisasi dengan kendala pertidaksamaan dan batas variabel.</li><li>Kondisi KKT: kelayakan primal, kelayakan dual, stasioneritas, dan komplementaritas.</li><li>Uji kendala aktif serta verifikasi solusi melalui substitusi eksak.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah $\min_{z} f(z)$ dengan kendala $g_i(z)\leq 0$, kendala ke-$i$ aktif di $z^*$ jika $g_i(z^*)=0$ dan tidak aktif jika $g_i(z^*)<0$. Pengali KKT $\lambda_i$ memenuhi $\lambda_i\geq 0$. Dengan Lagrangian $L(z,\lambda)=f(z)+\sum_i\lambda_i g_i(z)$, kondisi KKT mencakup $\nabla_z L(z^*,\lambda^*)=0$, $g_i(z^*)\leq 0$, $\lambda_i^*\geq 0$, dan $\lambda_i^*g_i(z^*)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan seluruh kendala dalam bentuk $g_i(z)\leq 0$, lalu bentuk Lagrangian dan turunkan kondisi KKT. Tentukan kandidat dengan menguji himpunan kendala aktif yang mungkin; selesaikan stasioneritas bersama persamaan kendala aktif, kemudian periksa semua kendala, tanda pengali, dan komplementaritas secara eksak. Untuk fungsi objektif konveks dan himpunan layak konveks, kandidat KKT yang memenuhi syarat kualifikasi kendala merupakan solusi global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $f(x,y)=(x-3)^2+(y-2)^2$ dengan $x+y\leq 3$, $x\geq0$, dan $y\geq0$. Tulis $g_1=x+y-3$, $g_2=-x$, dan $g_3=-y$. Pada kandidat $(2,1)$, $g_1=0$, $g_2=-2$, dan $g_3=-1$, sehingga hanya kendala pertama aktif. Dengan $\lambda_2=\lambda_3=0$, stasioneritas memberi $2(x-3)+\lambda_1=0$ dan $2(y-2)+\lambda_1=0$. Substitusi $(2,1)$ menghasilkan $\lambda_1=2$ pada kedua persamaan. Semua syarat KKT terpenuhi; karena objektif konveks dan daerah layak konveks, $(2,1)$ adalah minimizer global.</li><li>Latihan: Minimalkan $f(x,y)=(x-2)^2+(y-1)^2$ dengan $x+y\leq2$, $x\geq0$, dan $y\geq0$. Tentukan solusi, semua pengali KKT, dan kendala aktif. Kunci: $g_1=x+y-2$, $g_2=-x$, $g_3=-y$. Solusi $ (x^*,y^*)=(\frac32,\frac12)$. Kendala $g_1$ aktif, sedangkan $g_2=-\frac32$ dan $g_3=-\frac12$ tidak aktif. Pengalinya ialah $\lambda_1=1$, $\lambda_2=\lambda_3=0$. Stasioneritas terpenuhi karena $2(x^*-2)+\lambda_1=-1+1=0$ dan $2(y^*-1)+\lambda_1=-1+1=0$; kelayakan primal, kelayakan dual, dan komplementaritas juga terpenuhi. Konveksitas memastikan solusi global.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada masalah minimisasi diferensiabel dengan kendala pertidaksamaan, pemeriksaan KKT, dan identifikasi kendala aktif. Kasus kendala kesamaan tunggal dan dua kendala kesamaan dibahas pada subbab sebelumnya; pembuktian syarat kualifikasi dan algoritme numerik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 14 ke Subbab berikutnya pada Bab 14; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (latihan berkendala).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi membalik tanda kendala tanpa menyesuaikan tanda pengali, menganggap kendala aktif otomatis memiliki pengali positif, mengabaikan kendala batas variabel, serta menerima kandidat stasioner tanpa memeriksa kelayakan primal dan komplementaritas.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas pemeriksaan kandidat KKT dan identifikasi kendala aktif pada masalah minimisasi kuadratik dengan kendala pertidaksamaan eksplisit. Setiap kandidat diperiksa melalui stasioneritas, kelayakan, kelayakan pengali, dan komplementaritas.</p>
<h4>Tujuan</h4>
<p>Menentukan himpunan kendala aktif, menghitung pengali KKT secara eksak, dan memeriksa apakah kandidat memenuhi syarat optimalitas untuk masalah konveks.</p>
<h4>Poin bahasan</h4>
<ul><li>Konvensi tanda KKT untuk kendala pertidaksamaan berbentuk $g_i(x)\leq 0$.</li><li>Pengujian himpunan aktif melalui kelayakan, stasioneritas, dan komplementaritas.</li><li>Verifikasi optimalitas dengan kekonveksan fungsi tujuan dan daerah layak.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk meminimumkan $f(x)$ dengan kendala $g_i(x)\leq 0$, tetapkan $\mathcal{L}(x,\lambda)=f(x)+\sum_i\lambda_i g_i(x)$, dengan $\lambda_i\geq 0$. Kendala ke-$i$ aktif di $x^*$ jika $g_i(x^*)=0$; kendala tidak aktif jika $g_i(x^*)<0$. Syarat KKT mencakup kelayakan primal $g_i(x^*)\leq0$, kelayakan dual $\lambda_i\geq0$, stasioneritas $\nabla f(x^*)+\sum_i\lambda_i\nabla g_i(x^*)=0$, serta komplementaritas $\lambda_i g_i(x^*)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun kendala dalam bentuk $g_i\leq0$, lalu ajukan himpunan kendala aktif. Untuk kendala aktif, tetapkan $g_i=0$ dan selesaikan persamaan stasioneritas bersama kendala tersebut. Tetapkan $\lambda_i=0$ bagi kendala tidak aktif. Tolak kandidat jika melanggar kelayakan primal atau dual, stasioneritas, maupun komplementaritas. Jika $f$ konveks dan daerah layak konveks, kandidat yang memenuhi KKT adalah solusi global; jika $f$ konveks ketat, solusi globalnya tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimumkan $f(x,y)=(x-3)^2+(y-2)^2$ dengan kendala $x+y-3\leq0$, $-x\leq0$, dan $-y\leq0$. Kandidat $(2,1)$ memenuhi kendala pertama sebagai kendala aktif; dua kendala nonnegativitas tidak aktif. Gradien tujuan di kandidat ialah $(-2,-2)$. Dengan pengali kendala pertama $\lambda_1=2$ dan $\lambda_2=\lambda_3=0$, stasioneritas terpenuhi: $(-2,-2)+2(1,1)=(0,0)$. Semua kendala layak dan semua pengali nonnegatif. Hessian tujuan $2I$ positif definit, sehingga $(2,1)$ adalah minimum global tunggal.</li><li>Latihan: Minimumkan $f(x,y)=x^2+y^2-4x-2y$ dengan kendala $x+y-2\leq0$, $-x\leq0$, dan $-y\leq0$. Tentukan kendala aktif, pengali KKT, dan nilai minimum. Kunci: $(x^*,y^*)=(\frac32,\frac12)$; kendala aktif hanya $x+y-2\leq0$. Gradien tujuan di titik tersebut ialah $(-1,-1)$; pengalinya $\lambda_1=1$, $\lambda_2=\lambda_3=0$. Stasioneritas terpenuhi karena $(-1,-1)+(1,1)=(0,0)$; kendala lain bernilai $-\frac32$ dan $-\frac12$. Nilai minimum $-\frac92$. Hessian $2I$ positif definit, sehingga titik tersebut merupakan minimum global tunggal.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada masalah minimisasi dengan fungsi tujuan kuadratik konveks dan kendala pertidaksamaan eksplisit. Tidak dibahas kendala kesamaan, kondisi kualifikasi kendala secara terperinci, atau metode numerik untuk masalah berskala besar.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 14.C, yang memperkenalkan latihan KKT dan uji kendala aktif, ke Subbab 14.E, yang melanjutkan latihan pemeriksaan kendala aktif dan optimalitas. Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (latihan berkendala).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tanda pengali yang tidak konsisten dengan bentuk $g_i\leq0$; menetapkan pengali negatif; menganggap kendala aktif hanya karena hampir terpenuhi; mengabaikan komplementaritas; atau menyatakan kandidat optimal tanpa memeriksa kelayakan dan kekonveksan.</p>
</details>

<details><summary><h3>E. Uji kendala aktif pada latihan KKT</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pengujian himpunan kendala aktif, penyelesaian kondisi KKT, dan verifikasi kandidat optimum pada masalah berkendala eksplisit.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengidentifikasi kendala aktif, menyusun sistem KKT dengan tanda pengali yang konsisten, menyelesaikan kandidat secara eksak, dan memeriksa kelayakan serta kondisi optimalitasnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi kendala pertidaksamaan dalam bentuk $g_i(x)\leq 0$ dan penentuan kendala aktif melalui $g_i(x)=0$.</li><li>Kondisi KKT: kelayakan primal, kelayakan dual, stasioneritas, dan kelengkapan komplementer.</li><li>Pengujian himpunan aktif, penolakan kandidat yang tidak layak, serta verifikasi optimum untuk fungsi konveks.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk meminimumkan $f(x)$ dengan kendala $g_i(x)\leq 0$, kendala ke-$i$ aktif di $x^\ast$ jika $g_i(x^\ast)=0$ dan tidak aktif jika $g_i(x^\ast)<0$. Pengali KKT adalah $\lambda_i\geq 0$. Sistem KKT memuat $\nabla f(x^\ast)+\sum_i\lambda_i\nabla g_i(x^\ast)=0$, $g_i(x^\ast)\leq 0$, $\lambda_i\geq 0$, dan $\lambda_i g_i(x^\ast)=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan himpunan kandidat kendala aktif; untuk setiap himpunan, tetapkan $g_i(x)=0$ pada kendala yang diasumsikan aktif dan $\lambda_i=0$ pada kendala yang diasumsikan tidak aktif. Selesaikan stasioneritas bersama persamaan aktif. Tolak kandidat jika melanggar kelayakan primal atau dual, atau komplementaritas. Jika $f$ dan seluruh $g_i$ konveks serta syarat kelayakan yang sesuai dipenuhi, kandidat KKT yang layak adalah peminimum global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan $f(x,y)=(x-2)^2+(y-1)^2$ dengan $x+y-2\leq 0$, $-x\leq 0$, dan $-y\leq 0$. Kandidat interior terhadap kendala jumlah, $(2,1)$, tidak layak. Dengan kendala jumlah aktif dan dua kendala nonnegativitas tidak aktif, stasioneritas memberi $2(x-2)+\lambda=0$, $2(y-1)+\lambda=0$, dan $x+y=2$. Diperoleh $x=\frac32$, $y=\frac12$, $\lambda=1$. Kendala nonnegativitas bernilai ketat, sehingga kandidat layak dan memenuhi KKT. Karena fungsi objektif konveks dan kendalanya afin, solusi ini adalah minimum global.</li><li>Latihan: Minimalkan $x^2+y^2$ dengan $2-x-y\leq 0$, $-x\leq 0$, dan $-y\leq 0$. Tentukan kendala aktif, pengali KKT, dan solusi eksak. Kunci: Kendala $2-x-y=0$ aktif; kendala $-x\leq 0$ dan $-y\leq 0$ tidak aktif. Stasioneritas memberi $2x-\lambda=0$ dan $2y-\lambda=0$. Bersama $x+y=2$, diperoleh $(x^\ast,y^\ast)=(1,1)$ dan $\lambda=2$. Solusi memenuhi kelayakan primal, dual, dan komplementaritas; karena objektif konveks dan kendala afin, solusi tersebut adalah minimum global.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas masalah diferensiabel dengan kendala pertidaksamaan eksplisit dan pengujian kandidat KKT melalui himpunan aktif. Pembahasan tidak mencakup algoritme numerik, kendala tak halus, atau kondisi optimalitas orde lebih tinggi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 14.D, yang melatih penyusunan kondisi KKT, ke Bab 15 melalui verifikasi kendala aktif dan kelayakan kandidat sebagai dasar analisis optimasi berikutnya; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4 (latihan berkendala).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tanda pengali yang tidak konsisten dengan bentuk $g_i(x)\leq 0$; menganggap kendala aktif tanpa memeriksa nilai kendala pada kandidat; mengabaikan syarat $\lambda_i\geq 0$ atau $\lambda_i g_i(x^\ast)=0$; dan menyatakan optimum hanya dari stasioneritas tanpa menguji kelayakan.</p>
</details>

</details>

<details><summary><h2>Bab 15: Soal cerita biaya produksi melengkung</h2></summary>
<p><strong>Catatan:</strong> Bab ini meminimalkan biaya rata-rata unit dari fungsi biaya kuadratik $C(q)=F+vq+aq^2$.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Membaca model biaya rata-rata produksi, mengenali variabel dan domainnya, serta menafsirkan titik biaya rata-rata minimum pada satu dataset.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat mengidentifikasi komponen model biaya rata-rata, menentukan makna variabel dan satuannya, serta membaca nilai produksi yang meminimumkan biaya rata-rata beserta biaya totalnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Variabel produksi $q$ dan domain $q&gt;0$.</li><li>Komponen biaya rata-rata $AC(q)=800/q+20+0.5q$.</li><li>Interpretasi titik minimum: $q^*=40$, $AC^*=60$, dan $C^*=2400$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan jumlah produksi; $AC(q)$ menyatakan biaya rata-rata per unit pada tingkat produksi $q$. Biaya total dinotasikan $C(q)=qAC(q)$. Model yang digunakan ialah $AC(q)=800/q+20+0.5q$, dengan domain $q&gt;0$. Nilai $q^*$ adalah tingkat produksi yang meminimumkan biaya rata-rata, sedangkan $AC^*=AC(q^*)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membaca titik minimum, turunkan fungsi: $AC'(q)=-800/q^2+0.5$. Syarat stasioner memberi $-800/q^2+0.5=0$, sehingga $q^2=1600$ dan, karena $q&gt;0$, $q^*=40$. Substitusi menghasilkan $AC(40)=800/40+20+0.5(40)=60$. Biaya total pada tingkat tersebut ialah $C^*=q^*AC^*=40(60)=2400$. Turunan kedua $AC''(q)=1600/q^3$ bernilai positif untuk $q&gt;0$, sehingga titik stasioner itu merupakan minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada produksi $q=40$, biaya rata-rata ialah $60$ dan biaya total ialah $40(60)=2400$.</li><li>Latihan: Tentukan biaya rata-rata dan biaya total untuk $q=20$. Kunci: $AC(20)=800/20+20+0.5(20)=70$; $C(20)=20(70)=1400$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada pembacaan variabel, domain, fungsi biaya rata-rata, serta interpretasi titik minimumnya. Perbandingan strategi produksi dan pengembangan model tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 14 ke Subbab berikutnya pada Bab 15; Sumber: Winston (2004), Bab 11 (optimasi biaya produksi).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $AC(q)$ sebagai biaya total, mengabaikan syarat $q&gt;0$, atau menyebut $q^*=40$ sebagai biaya minimum alih-alih tingkat produksi yang menghasilkan biaya rata-rata minimum.</p>
</details>

<details><summary><h3>B. Menyusun model</h3></summary>
<p><strong>Brief:</strong> Menyusun model biaya rata-rata produksi dari data soal cerita, menetapkan domain produksi, dan menghubungkan biaya rata-rata dengan biaya total untuk analisis optimasi pada subbab berikutnya.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerjemahkan fungsi biaya rata-rata $AC(q)=800/q+20+0.5q$ menjadi fungsi biaya total, menentukan domain variabel produksi, serta memeriksa nilai model pada tingkat produksi $q=40$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penetapan $q$ sebagai jumlah produksi dan syarat $q&gt;0$.</li><li>Hubungan biaya rata-rata dengan biaya total melalui $AC(q)=C(q)/q$.</li><li>Penyusunan fungsi biaya total dan verifikasi biaya pada $q=40$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan jumlah produksi dalam satuan yang konsisten dan harus positif karena menjadi penyebut pada fungsi biaya rata-rata. $AC(q)$ menyatakan biaya rata-rata per unit, sedangkan $C(q)$ menyatakan biaya total. Model yang digunakan adalah $AC(q)=800/q+20+0.5q$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $AC(q)=C(q)/q$, sehingga $C(q)=qAC(q)=q(800/q+20+0.5q)=800+20q+0.5q^2$, untuk $q&gt;0$. Pada $q=40$, diperoleh $AC(40)=800/40+20+0.5(40)=60$ dan $C(40)=40(60)=2400$. Sebagai pemeriksaan model, $AC'(q)=-800/q^2+0.5$; persamaan $AC'(q)=0$ memberikan $q^2=1600$, sehingga solusi positifnya $q^*=40$. Nilai minimum yang bersesuaian adalah $AC^*=60$, dengan biaya total $C^*=2400$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dari $AC(q)=800/q+20+0.5q$, bentuk fungsi biaya total. Hasilnya $C(q)=800+20q+0.5q^2$. Pada $q=40$, biaya rata-rata adalah $60$ dan biaya total adalah $2400$.</li><li>Latihan: Hitung $AC(20)$ dan $C(20)$ dari model yang sama. Kunci: $AC(20)=70$ dan $C(20)=1400$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada pembentukan dan pemeriksaan model biaya rata-rata serta biaya total. Penentuan optimum dijelaskan sebagai verifikasi aljabar; penafsiran keputusan produksi dan pengembangan model di luar fungsi yang diberikan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 15, yang menetapkan konteks soal cerita dan data biaya, ke Subbab berikutnya pada Bab 15, yang menganalisis model untuk menentukan dan menafsirkan tingkat produksi optimal; Sumber: Winston (2004), Bab 11 (optimasi biaya produksi).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi menganggap $AC(q)$ sebagai biaya total, lupa mengalikan seluruh fungsi biaya rata-rata dengan $q$, memasukkan $q=0$ meskipun fungsi tidak terdefinisi di sana, serta menerima solusi negatif dari persamaan turunan padahal jumlah produksi harus positif.</p>
</details>

<details><summary><h3>C. Menghitung</h3></summary>
<p><strong>Brief:</strong> Menghitung keluaran yang meminimumkan biaya rata-rata produksi, nilai minimum tersebut, dan biaya total pada keluaran itu menggunakan model yang sama di seluruh Bab 15.</p>
<h4>Tujuan</h4>
<p>Peserta didik mampu menurunkan fungsi biaya rata-rata, menentukan keluaran optimal, memeriksa sifat minimum, dan menghitung biaya total yang bersesuaian.</p>
<h4>Poin bahasan</h4>
<ul><li>Domain keluaran produksi dan fungsi biaya rata-rata $AC(q)=800/q+20+0.5q$.</li><li>Penentuan titik stasioner dengan turunan pertama serta pemeriksaan minimum dengan turunan kedua.</li><li>Penghitungan biaya rata-rata minimum dan biaya total pada keluaran optimal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q>0$ menyatakan jumlah keluaran; $AC(q)$ adalah biaya rata-rata per unit. Biaya total dinyatakan dengan $C(q)=q\,AC(q)=800+20q+0.5q^2$. Keluaran optimal $q^*$ meminimumkan $AC(q)$, sedangkan $AC^*=AC(q^*)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan fungsi: $AC'(q)=-800/q^2+0.5$. Tetapkan $AC'(q)=0$, sehingga $q^2=1600$ dan, karena $q>0$, $q^*=40$. Periksa turunan kedua: $AC''(q)=1600/q^3$, maka $AC''(40)=1/40>0$ dan titik tersebut merupakan minimum. Substitusi memberi $AC^*=800/40+20+0.5(40)=60$. Biaya totalnya $C^*=C(40)=800+20(40)+0.5(40)^2=2400$, setara dengan $40(60)=2400$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $AC(q)=800/q+20+0.5q$, hasil perhitungan adalah $q^*=40$, $AC^*=60$, dan $C^*=2400$.</li><li>Latihan: Tentukan keluaran yang meminimumkan biaya rata-rata, nilai minimum, dan biaya total untuk model tersebut. Kunci: $q^*=40$, $AC^*=60$, $C^*=2400$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada penghitungan dan pemeriksaan minimum fungsi biaya rata-rata untuk model yang ditetapkan. Tidak mencakup estimasi parameter, kendala kapasitas, atau perbandingan antarmodel.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 15.B, yang menetapkan fungsi biaya rata-rata, ke Subbab 15.D, yang menafsirkan hasil optimasi dalam konteks produksi; Sumber: Winston (2004), Bab 11 (optimasi biaya produksi).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat $q>0$ saat memilih akar persamaan; menganggap $AC'(q)=0$ saja sudah membuktikan minimum; dan menyamakan biaya rata-rata minimum $60$ dengan biaya total $2400$.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menutup analisis biaya rata-rata produksi dengan merangkum titik minimum model $AC(q)=800/q+20+0.5q$ dan makna ekonominya, tanpa memperkenalkan dataset baru.</p>
<h4>Tujuan</h4>
<p>Peserta didik menyimpulkan jumlah produksi yang meminimumkan biaya rata-rata, memverifikasi nilai minimum dan total biaya terkait, serta menjelaskan batas interpretasi hasil model.</p>
<h4>Poin bahasan</h4>
<ul><li>Minimum biaya rata-rata terjadi pada $q^*=40$.</li><li>Biaya rata-rata minimum adalah $AC(40)=60$.</li><li>Total biaya pada jumlah tersebut adalah $C^*=40(60)=2400$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q>0$ menyatakan jumlah produksi, $AC(q)$ biaya rata-rata per unit, dan $C(q)=qAC(q)$ total biaya. Simbol $q^*$ menyatakan jumlah produksi yang meminimumkan $AC(q)$, sedangkan $AC^*$ adalah nilai minimum biaya rata-rata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan pertama $AC'(q)=-800/q^2+0.5$. Persamaan $AC'(q)=0$ menghasilkan $q^2=1600$, sehingga pada domain $q>0$ diperoleh $q^*=40$. Karena $AC''(q)=1600/q^3>0$, titik tersebut merupakan minimum. Substitusi memberikan $AC^*=800/40+20+0.5(40)=60$ dan $C^*=q^*AC^*=40(60)=2400$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk model yang sama, jumlah produksi $q=40$ meminimumkan biaya rata-rata sebesar $60$ per unit; total biaya pada jumlah itu adalah $2400$.</li><li>Latihan: Simpulkan hasil optimasi model dan jelaskan kaitan antara biaya rata-rata minimum dan total biaya. Kunci: $q^*=40$, $AC^*=60$, dan $C^*=2400$; total biaya diperoleh dari jumlah produksi dikalikan biaya rata-rata per unit.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk model biaya rata-rata yang diberikan pada domain kontinu $q>0$. Pembahasan tidak menambahkan kendala kapasitas, biaya lain, atau asumsi bahwa jumlah produksi harus berupa bilangan bulat.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 15.C, yang menelaah penentuan titik minimum pada dataset yang sama, ke Subbab 15.E, yang menggunakan hasil tersebut untuk menafsirkan implikasi biaya produksi; Sumber: Winston (2004), Bab 11 (optimasi biaya produksi).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $q^*=40$ sebagai biaya, bukan jumlah produksi; melaporkan $60$ sebagai total biaya, bukan biaya rata-rata per unit; atau menghitung total biaya tanpa mengalikan biaya rata-rata dengan jumlah produksi.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan format pencatatan hasil optimasi biaya rata-rata produksi dan memeriksa konsistensi nilai optimum dari dataset yang digunakan sepanjang Bab 15.</p>
<h4>Tujuan</h4>
<p>Mencatat jumlah produksi yang meminimumkan biaya rata-rata, nilai minimum tersebut, dan biaya total pada jumlah produksi optimal; memvalidasi hasil melalui substitusi ke model.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencatatan fungsi biaya rata-rata dan domain produksi positif.</li><li>Ringkasan hasil optimasi: $q^*=40$, $AC^*=60$, dan $C^*=2400$.</li><li>Pemeriksaan konsistensi antara biaya rata-rata dan biaya total.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah produksi dinyatakan dengan $q>0$. Biaya rata-rata per unit adalah $AC(q)=\frac{800}{q}+20+0.5q$, sedangkan biaya total adalah $C(q)=qAC(q)=800+20q+0.5q^2$. Simbol $q^*$ menyatakan jumlah produksi optimal, $AC^*=AC(q^*)$, dan $C^*=C(q^*)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat model dan hasilnya dalam urutan berikut: hitung $AC'(q)=-\frac{800}{q^2}+0.5$; selesaikan $AC'(q)=0$, sehingga $q^2=1600$ dan, karena $q>0$, $q^*=40$. Verifikasi minimum dengan $AC''(q)=\frac{1600}{q^3}>0$. Substitusi memberi $AC(40)=\frac{800}{40}+20+0.5(40)=60$ dan $C(40)=40(60)=2400$. Dengan demikian, catatan hasil memuat $q^*=40$, $AC^*=60$, serta $C^*=2400$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Catat hasil optimasi untuk $AC(q)=\frac{800}{q}+20+0.5q$. Hasilnya adalah $q^*=40$, $AC^*=60$, dan $C^*=2400$; pemeriksaan $q^*AC^*=40(60)=2400$ konsisten dengan fungsi biaya total.</li><li>Latihan: Untuk dataset yang sama, hitung $AC(20)$ dan $C(20)$, lalu catat keduanya. Kunci: $AC(20)=\frac{800}{20}+20+0.5(20)=70$ dan $C(20)=20(70)=1400$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada pencatatan dan verifikasi hasil model biaya rata-rata satu variabel tersebut. Pembahasan tidak memperluas model ke kendala kapasitas, biaya dengan lebih dari satu produk, atau perubahan parameter.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 15 ke Bab 16; Sumber: Winston (2004), Bab 11 (optimasi biaya produksi).</p>
<h4>Kesalahan umum</h4>
<p>Mencatat $AC^*=60$ sebagai biaya total, padahal biaya total pada $q^*=40$ adalah $C^*=2400$; menghilangkan syarat $q>0$ saat memilih akar; atau tidak memeriksa konsistensi $C^*=q^*AC^*$.</p>
</details>

</details>

<details><summary><h2>Bab 16: Menaksir titik optimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan nilai solusi eksak terhadap evaluasi titik grid di sekitarnya.</p>

<details><summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan nilai fungsi tujuan pada titik-titik kandidat dan menguji apakah kendala kapasitas kuadratik aktif. Perubahan kapasitas dihitung untuk menunjukkan pengaruhnya terhadap nilai optimum $Q^*$.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menaksir nilai fungsi pada titik layak, menentukan titik optimum untuk model kuadratik sederhana, memeriksa status kendala di optimum, dan membandingkan $Q^*$ ketika kapasitas berubah.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi fungsi tujuan pada titik interior dan titik batas daerah layak.</li><li>Uji keaktifan kendala dengan membandingkan nilai ruas kiri dan kapasitas pada solusi.</li><li>Perbandingan nilai optimum untuk dua tingkat kapasitas menggunakan model dan koefisien yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $x,y\geq 0$ menyatakan dua tingkat penggunaan sumber daya, sedangkan $Q(x,y)=3x+4y$ menyatakan keluaran. Kapasitas sumber daya dimodelkan oleh kendala kuadratik $x^2+y^2\leq B$, dengan $B>0$. Nilai optimum $Q^*(B)$ adalah nilai terbesar fungsi tujuan pada himpunan yang memenuhi kendala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menaksir nilai, substitusikan setiap titik layak ke $Q(x,y)$. Batas atas diperoleh dari pertidaksamaan Cauchy–Schwarz: $Q(x,y)=3x+4y\leq\sqrt{3^2+4^2}\sqrt{x^2+y^2}\leq5\sqrt{B}$. Kesamaan tercapai ketika $(x,y)$ searah dengan $(3,4)$ dan kendala aktif, sehingga $(x^*,y^*)=(3\sqrt{B}/5,4\sqrt{B}/5)$ dan $Q^*(B)=5\sqrt{B}$. Uji batas dengan substitusi memberi $(x^*)^2+(y^*)^2=B$; jadi kendala aktif. Untuk $B=25$, solusi $(3,4)$ menghasilkan $Q^*=25$. Jika kapasitas naik menjadi $B=36$, solusi $(18/5,24/5)$ menghasilkan $Q^*=30$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $B=25$, bandingkan titik interior $(3,3)$ dengan titik $(3,4)$. Nilainya berturut-turut $Q(3,3)=21$ dan $Q(3,4)=25$. Titik $(3,3)$ layak karena $3^2+3^2=18<25$, sedangkan $(3,4)$ layak dan berada pada batas karena $3^2+4^2=25$. Batas atas $Q\leq5\sqrt{25}=25$ membuktikan bahwa $(3,4)$ optimal dan kendalanya aktif.</li><li>Latihan: Tentukan $Q^*$ dan solusi optimal ketika $B=16$, lalu uji keaktifan kendala. Kunci: $(x^*,y^*)=(12/5,16/5)$, $Q^*=20$, dan $(12/5)^2+(16/5)^2=16$; kendala aktif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini membahas satu fungsi tujuan linear, satu kendala kapasitas kuadratik, dan syarat nonnegativitas. Perbandingan kapasitas dilakukan dengan koefisien fungsi tujuan tetap; perubahan beberapa parameter sekaligus, kendala tambahan, dan optimasi nonkonveks tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 15 ke Subbab berikutnya pada Bab 16; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (analisis sensitivitas nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik dengan nilai fungsi terbesar di antara beberapa titik uji pasti optimal tanpa membuktikan batas atas; menyebut kendala aktif hanya karena nilainya dekat dengan kapasitas; atau membandingkan nilai $Q^*$ tanpa memastikan bahwa model dan koefisiennya tetap.</p>
</details>

<details><summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kewajaran taksiran titik optimum dengan membandingkan nilai fungsi pada beberapa tingkat kapasitas dan menguji apakah kendala kuadratik membatasi solusi. Contoh menggunakan model ilustratif dengan dua keputusan produksi.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat memeriksa kelayakan dan kewajaran titik optimum, menghitung nilai fungsi pada titik tersebut, serta menaksir dampak perubahan kapasitas terhadap nilai optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemeriksaan kelayakan terhadap kendala kuadratik dan kendala nonnegativitas.</li><li>Perbandingan nilai fungsi di titik optimum dan di titik pembanding yang layak.</li><li>Penaksiran perubahan nilai optimum akibat perubahan kapasitas, disertai pemeriksaan status batas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $x$ dan $y$ menyatakan jumlah dua jenis produk, sedangkan $B$ menyatakan kapasitas gabungan yang telah dinormalisasi. Model ilustratifnya ialah memaksimumkan $Q=3x+4y$ dengan kendala $x^2+y^2\le B$, $x\ge0$, dan $y\ge0$. Nilai optimum ditulis $Q^*(B)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $B>0$, titik $(x,y)=(3\sqrt{B}/5,4\sqrt{B}/5)$ memenuhi $x^2+y^2=B$ dan memberi $Q=5\sqrt{B}$. Ketaksamaan Cauchy–Schwarz memberikan $3x+4y\le\sqrt{3^2+4^2}\sqrt{x^2+y^2}\le5\sqrt{B}$; karena batas atas itu tercapai, $Q^*(B)=5\sqrt{B}$. Pada $B=100$, diperoleh $(x^*,y^*)=(6,8)$ dan $Q^*=50$. Kendala aktif karena $(x^*)^2+(y^*)^2=36+64=100$. Sebagai uji batas, titik layak $(6,7)$ menghasilkan $Q=46<50$. Jika kapasitas naik menjadi $121$, $Q^*=55$; jika turun menjadi $81$, $Q^*=45$. Jadi perubahan kapasitas harus dinilai melalui perubahan titik optimum dan nilai fungsi, bukan dengan menganggap kenaikan kapasitas selalu menghasilkan kenaikan produksi dalam proporsi yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada model tersebut, naiknya kapasitas dari $100$ menjadi $121$ mengubah titik optimum dari $(6,8)$ menjadi $(33/5,44/5)$ dan menaikkan nilai optimum dari $50$ menjadi $55$. Pemeriksaan kendala memberi $(33/5)^2+(44/5)^2=121$, sehingga batas kapasitas tetap aktif.</li><li>Latihan: Hitung titik optimum dan nilai optimum ketika $B=144$, lalu uji apakah kendala kapasitas aktif. Kunci: $(x^*,y^*)=(36/5,48/5)$; $Q^*=60$; $(36/5)^2+(48/5)^2=144$, sehingga kendala aktif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini mengisolasi pemeriksaan kewajaran untuk fungsi tujuan linear dan kendala kapasitas kuadratik. Contoh tidak memodelkan biaya tetap, diskretisasi jumlah produksi, atau beberapa kendala sumber daya secara serentak. Pembahasan kondisi KKT yang lebih luas dan kendala eksplisit untuk Subbab 16.F berada di luar cakupan subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 16.A, yang merumuskan model dan titik kandidat, ke Subbab 16.C, yang menelaah perubahan hasil ketika parameter model berubah; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (analisis sensitivitas nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menerima titik kandidat tanpa menguji kelayakannya; menyebut kendala aktif hanya karena kendala ditulis dalam model; membandingkan nilai fungsi pada titik yang tidak layak; serta menyamakan perubahan kapasitas dengan perubahan nilai optimum secara linear.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum cara menaksir perubahan nilai optimum saat kapasitas kendala kuadratik berubah, lalu memeriksa apakah kendala pembatas benar-benar aktif.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menyimpulkan dampak perubahan kapasitas bahan baku terhadap nilai maksimum produksi, membedakan kendala aktif dan tidak aktif, serta menggunakan taksiran lokal secara tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Nilai optimum sebagai fungsi kapasitas kendala.</li><li>Uji batas untuk membuktikan status aktif kendala.</li><li>Perbandingan taksiran perubahan lokal dengan perubahan optimum yang dihitung langsung.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $t$ menyatakan jumlah bahan baku yang dipakai dan $b$ kapasitas yang tersedia. Model ilustratifnya adalah memaksimumkan $Q(t)=20t-t^2$ dengan kendala $0\leq t\leq b$. Nilai optimum ditulis $Q^*(b)$. Kendala kapasitas aktif jika solusi memenuhi $t^*=b$; kendala tidak aktif jika $t^*&lt;b$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunan pertama $Q'(t)=20-2t$ dan turunan kedua $Q''(t)=-2&lt;0$, sehingga $Q$ cekung ketat dan titik stasioner $t=10$ merupakan maksimum tanpa kendala. Dengan kendala kapasitas, $t^*(b)=\min\{b,10\}$ dan $Q^*(b)=20t^*(b)-[t^*(b)]^2$. Untuk $0&lt;b&lt;10$, uji batas memberi $Q'(b)=20-2b&gt;0$: penambahan bahan baku masih menaikkan produksi, sehingga batas $t=b$ aktif. Untuk $b\geq10$, solusi $t^*=10$ dan kapasitas tidak aktif. Pada bagian $b&lt;10$, taksiran perubahan kecil adalah $\Delta Q^*\approx Q'(b)\Delta b$; hasil ini merupakan taksiran lokal, bukan perubahan eksak untuk kenaikan besar.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk kapasitas awal $b=6$, kendala eksplisitnya $0\leq t\leq6$. Karena $Q'(6)=8&gt;0$ dan $Q''(t)=-2&lt;0$, fungsi meningkat hingga batas kapasitas, sehingga $t^*=6$ dan kendala $t\leq6$ aktif. Nilai optimum $Q^*(6)=20(6)-6^2=84$. Jika kapasitas naik menjadi $7$, maka $t^*=7$ dan $Q^*(7)=91$; kenaikan eksaknya $7$, sedangkan taksiran lokal pada $b=6$ untuk $\Delta b=1$ adalah $Q'(6)\Delta b=8$. Selisih muncul karena turunan memberi pendekatan lokal. Pada $b=10$, $Q^*(10)=100$; kapasitas di atas $10$ tidak menaikkan nilai optimum.</li><li>Latihan: Gunakan model yang sama untuk kapasitas $b=8$. Tentukan $t^*$, $Q^*(b)$, status kendala kapasitas, dan taksiran perubahan nilai optimum jika kapasitas bertambah $0{,}5$. Kunci: $t^*=8$, $Q^*(8)=96$, kendala aktif karena $Q'(8)=4&gt;0$; taksiran perubahan adalah $4(0{,}5)=2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Model ini hanya mengilustrasikan satu variabel keputusan, satu kendala kapasitas, dan fungsi kuadratik cekung. Kesimpulan tidak mencakup interaksi beberapa kendala, perubahan serentak pada koefisien fungsi tujuan, atau jaminan bahwa taksiran lokal sama dengan perubahan eksak.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 16 ke Subbab berikutnya pada Bab 16; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (analisis sensitivitas nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap kenaikan kapasitas selalu menaikkan nilai optimum; menyatakan kendala aktif hanya karena kendala dituliskan; menggunakan turunan lokal sebagai perubahan eksak untuk kenaikan kapasitas yang besar; serta mengabaikan syarat cekung saat menyimpulkan maksimum.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan cara mencatat taksiran titik optimum, nilai fungsi, status kendala kuadratik, dan perubahan hasil ketika kapasitas berubah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyajikan hasil optimasi secara dapat diperiksa: mencatat keputusan optimum, nilai fungsi, kelayakan, status kendala, serta dampak perubahan kapasitas terhadap nilai optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Format pencatatan solusi dan pemeriksaan substitusi ke fungsi tujuan serta kendala.</li><li>Uji batas kendala kuadratik dan pencatatan apakah kendala mengikat.</li><li>Perbandingan nilai optimum sebelum dan sesudah perubahan kapasitas, termasuk taksiran sensitivitas lokal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $x$ menyatakan tingkat produksi, $Q(x)=100x-x^2$ nilai fungsi yang dimaksimumkan, dan $B$ kapasitas sumber daya. Modelnya ialah memaksimumkan $Q(x)$ dengan kendala $x^2\leq B$ dan $x\geq0$. Catatan hasil memuat $x^*$, $Q^*=Q(x^*)$, sisa kapasitas $s=B-(x^*)^2$, serta pengali KKT $\lambda$ untuk kendala kapasitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kandidat optimum tanpa kendala dari $Q'(x)=100-2x=0$, sehingga $x=50$. Periksa kelayakan terhadap $x^2\leq B$; bila kandidat tidak layak, uji batas $x=\sqrt B$. Untuk kendala aktif, tulis $L=100x-x^2+\lambda(B-x^2)$, lalu gunakan $100-2x-2\lambda x=0$, $x^2=B$, dan $\lambda\geq0$. Catat $s=0$ jika kendala mengikat; jika $s&gt;0$, kendala tidak mengikat. Bandingkan nilai $Q^*$ pada kapasitas berbeda. Pada daerah kendala aktif, $x^*=\sqrt B$ dan $Q^*=100\sqrt B-B$, sehingga $\frac{dQ^*}{dB}=\frac{50}{\sqrt B}-1=\lambda$. Nilai turunan ini adalah taksiran perubahan lokal, bukan perubahan hingga.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $B=400$, kandidat bebas $x=50$ tidak layak karena $50^2&gt;400$. Batas memberi $x^*=20$, $Q^*=100(20)-20^2=1600$, dan $s=400-20^2=0$. Persamaan stasioner memberikan $\lambda=(100-2(20))/(2(20))=3/2&gt;0$, sehingga kendala mengikat. Jika kapasitas naik menjadi $B=900$, maka $x^*=30$, $Q^*=2100$, dan kendala tetap mengikat; kenaikan nilai fungsi sebesar $500$ untuk kenaikan kapasitas sebesar $500$. Taksiran sensitivitas lokal pada $B=400$ ialah $\lambda=3/2$ unit nilai fungsi per unit kapasitas.</li><li>Latihan: Catat hasil untuk $B=2500$, termasuk kelayakan kandidat bebas, nilai fungsi, sisa kapasitas, dan status kendala. Kunci: $x^*=50$, $Q^*=2500$, $s=0$; kendala mencapai batas, tetapi $\lambda=0$, sehingga perubahan kapasitas kecil tidak menaikkan nilai optimum pada titik tersebut.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pencatatan pada satu variabel keputusan dan satu kendala kapasitas kuadratik. Turunan sensitivitas berlaku lokal pada cabang solusi yang sama; perubahan besar harus dihitung ulang dengan menyelesaikan model pada kapasitas baru.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 16 ke Subbab berikutnya pada Bab 16; hasil taksiran titik optimum dari subbab sebelumnya dicatat dan diuji terhadap kendala, lalu menjadi dasar pembacaan dampak perubahan parameter pada subbab berikutnya. Sumber: Hillier &amp; Lieberman (2021), Bab 13 (analisis sensitivitas nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mencatat nilai fungsi tanpa nilai keputusan, menganggap kandidat bebas layak tanpa menguji kendala, menyamakan kendala yang mencapai batas dengan pengali positif, atau memakai turunan lokal sebagai perubahan eksak untuk kenaikan kapasitas yang besar.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemeriksaan titik kritis fungsi kuadratik dengan membandingkan titik stasioner dan batas kapasitas, lalu menaksir perubahan nilai optimum ketika kapasitas berubah.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan titik kritis, menguji kelayakannya terhadap kendala kapasitas, membandingkan nilai fungsi pada kandidat yang relevan, dan menghitung dampak perubahan kapasitas terhadap nilai optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat titik stasioner untuk fungsi kuadratik satu variabel dan pemeriksaan turunan kedua.</li><li>Perbandingan titik stasioner dengan batas kendala serta penentuan kandidat optimum yang layak.</li><li>Perubahan nilai optimum saat kapasitas anggaran atau bahan baku mengubah batas produksi efektif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $q\ge 0$ menyatakan jumlah produksi dan $Q(q)=100q-2q^2$ menyatakan nilai keluaran bersih. Kapasitas anggaran $B$ membatasi produksi melalui $q\le B/2$, sedangkan kapasitas bahan baku $R$ membatasinya melalui $q\le R/3$. Batas efektif ialah $C=\min(B/2,R/3)$, sehingga masalahnya adalah memaksimumkan $Q(q)$ pada $0\le q\le C$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $Q'(q)=100-4q$ dan selesaikan $Q'(q)=0$, yang menghasilkan titik stasioner $q_s=25$. Karena $Q''(q)=-4<0$, titik stasioner tersebut merupakan maksimum ketat bagi fungsi tanpa kendala. Untuk kendala $0\le q\le C$, periksa kandidat $q=0$, $q=C$, dan $q=25$ apabila $25$ layak. Nilai optimum diperoleh dengan membandingkan nilai $Q$ pada kandidat layak; secara ekuivalen, $q^*=\min(C,25)$. Jika $C<25$, maka $Q^*=100C-2C^2$ dan $\frac{dQ^*}{dC}=100-4C>0$. Jika $C\ge25$, maka $Q^*=1250$ dan tambahan kapasitas tidak mengubah optimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $B=40$ dan $R=90$, diperoleh batas anggaran $B/2=20$, batas bahan baku $R/3=30$, dan $C=20$. Titik stasioner $q_s=25$ tidak layak. Pemeriksaan batas memberi $Q(0)=0$ dan $Q(20)=100(20)-2(20)^2=1200$, sehingga $q^*=20$ dan $Q^*=1200$. Jika anggaran naik menjadi $B=50$ sementara $R=90$, maka $C=\min(25,30)=25$ dan $Q^*=1250$; kenaikan kapasitas efektif sebesar $5$ menaikkan nilai optimum sebesar $50$.</li><li>Latihan: Dengan $B=36$ dan $R=90$, tentukan $C$, bandingkan nilai fungsi pada kandidat layak, lalu hitung perubahan $Q^*$ jika $B$ naik menjadi $42$. Kunci: Mula-mula $C=\min(18,30)=18$, sehingga $q^*=18$ dan $Q^*=100(18)-2(18)^2=1152$. Setelah kenaikan anggaran, $C=\min(21,30)=21$, sehingga $q^*=21$ dan $Q^*=100(21)-2(21)^2=1218$. Perubahan nilai optimum adalah $1218-1152=66$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemeriksaan titik kritis dan batas untuk fungsi kuadratik satu variabel dengan kapasitas efektif yang merupakan minimum dua batas sumber daya. Pembahasan tidak mencakup optimasi multivariabel, kendala nonlinier, atau pembuktian kondisi KKT.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan penaksiran nilai fungsi yang diperkenalkan pada Subbab 16.D untuk memeriksa titik stasioner dan batas kapasitas; hasil pemeriksaan menjadi dasar pembahasan perubahan optimum pada Subbab 16.F. Sumber: Hillier &amp; Lieberman (2021), Bab 13 (analisis sensitivitas nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menerima titik stasioner sebagai optimum tanpa memeriksa kelayakannya; mengabaikan kandidat pada batas; menyamakan kenaikan kapasitas sumber daya dengan kenaikan kapasitas efektif ketika sumber daya lain tetap menjadi pembatas; dan menggunakan laju perubahan $Q^*$ di luar rentang tempat batas yang sama tetap aktif.</p>
</details>

<details><summary><h3>F. Uji kendala anggaran aktif pada sensitivitas QP</h3></summary>
<p><strong>Brief:</strong> Menguji kendala kapasitas yang aktif pada program kuadratik (QP), lalu menaksir perubahan nilai optimum ketika kapasitas anggaran berubah.</p>
<h4>Tujuan</h4>
<p>Menentukan status aktif kendala anggaran dengan syarat KKT dan menghitung sensitivitas nilai optimum terhadap perubahan kapasitas, selama solusi tetap berada pada rezim kendala yang sama.</p>
<h4>Poin bahasan</h4>
<ul><li>QP konkaf dengan kendala anggaran eksplisit dan batas nonnegativitas.</li><li>Pembuktian kendala anggaran aktif melalui solusi KKT dan pengali Lagrange positif.</li><li>Perubahan nilai optimum $Q^*$ terhadap kapasitas anggaran serta rentang berlakunya hasil sensitivitas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $x,y\geq 0$ menyatakan jumlah dua bahan baku dan $B$ kapasitas anggaran dalam satuan sumber daya. Nilai sasaran adalah $Q(x,y)=20x+16y-x^2-y^2$, yang dimaksimumkan dengan kendala $x+y\leq B$. Kendala anggaran disebut aktif jika $x+y=B$ pada optimum. Pengali $\lambda$ untuk kendala ini mengukur perubahan marginal nilai optimum terhadap $B$ saat struktur solusi tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $B=8$, tulis Lagrangian $\mathcal{L}=20x+16y-x^2-y^2+\lambda(8-x-y)+\mu_xx+\mu_yy$. Kondisi stasioner ialah $20-2x-\lambda+\mu_x=0$ dan $16-2y-\lambda+\mu_y=0$, dengan kelayakan primal-dual serta komplementaritas $\lambda(8-x-y)=0$, $\mu_xx=0$, dan $\mu_yy=0$. Kandidat $x=5$, $y=3$, $\lambda=10$, $\mu_x=\mu_y=0$ memenuhi seluruh kondisi: $x+y=8$ dan $\lambda>0$, sehingga kendala anggaran aktif. Hessian sasaran adalah $H=\begin{pmatrix}-2&0\\0&-2\end{pmatrix}$, negatif definit; karena itu sasaran strikt konkaf dan kandidat KKT merupakan maksimum global tunggal. Nilainya $Q^*=20(5)+16(3)-5^2-3^2=148$. Untuk kapasitas yang berubah, kondisi stasioner dan kendala aktif memberi $x=(B+2)/2$, $y=(B-2)/2$, dan $\lambda=18-B$. Solusi ini memenuhi $x,y\geq0$ serta $\lambda\geq0$ untuk $2\leq B\leq18$. Substitusi menghasilkan $Q^*(B)=-B^2/2+18B+36$ pada rentang tersebut, sehingga $\mathrm{d}Q^*/\mathrm{d}B=18-B=\lambda$. Di sekitar $B=8$, kenaikan kapasitas satu satuan menaksir kenaikan nilai optimum sebesar $10$; perubahan hingga kapasitas baru $B=9$ memberi nilai tepat $Q^*(9)=315/2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dengan $B=8$, solusi $x=5$, $y=3$ menghabiskan seluruh anggaran. Pengali $\lambda=10>0$ membuktikan kendala anggaran aktif, dan nilai optimum adalah $148$.</li><li>Latihan: Untuk $B=9$, tentukan solusi, status kendala, dan nilai optimum. Kunci: $x=11/2$, $y=7/2$, $\lambda=9$; kendala anggaran aktif dan $Q^*=315/2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada model kuadratik dengan koefisien tetap dan solusi interior terhadap batas $x,y\geq0$. Rumus sensitivitas berlaku untuk $2\leq B\leq18$; di luar rentang itu, status kendala atau batas nonnegativitas dapat berubah dan kasus tersebut harus diuji kembali.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 16 ke Bab 17; Sumber: Hillier &amp; Lieberman (2021), Bab 13 (analisis sensitivitas nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kendala aktif hanya karena kapasitas tercantum dalam model; mengabaikan tanda pengali KKT; menyamakan pengali dengan perubahan nilai optimum untuk perubahan kapasitas yang besar tanpa memeriksa rentang validitas; atau menggunakan rumus sensitivitas setelah kendala aktif berubah.</p>
</details>

</details>

<details><summary><h2>Bab 17: Optimasi nonlinier dan keputusan harga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menentukan harga jual dan kuantitas optimum bagi kurva permintaan linear.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Kasus penetapan harga mengubah fungsi permintaan dan biaya menjadi fungsi laba, lalu menentukan kuantitas, harga, dan laba maksimum. Perbandingan dengan kapasitas produksi menunjukkan dampak kendala pada keputusan.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat membentuk fungsi laba dari pendapatan dan biaya, mencari optimum tanpa kendala kapasitas, serta menghitung keputusan optimum ketika kapasitas membatasi produksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Menghitung pendapatan sebagai hasil kali harga dan kuantitas, lalu mengurangkan biaya untuk memperoleh laba.</li><li>Menentukan kuantitas optimum dengan syarat turunan pertama nol dan memeriksa sifat maksimum melalui turunan kedua.</li><li>Membandingkan optimum tanpa kendala dengan solusi saat kapasitas produksi membatasi kuantitas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan kuantitas produksi dan penjualan, dengan $q\geq 0$. Harga per unit mengikuti fungsi permintaan $P(q)=100-2q$. Biaya total adalah $C(q)=150+20q$. Pendapatan $R(q)=qP(q)$, sedangkan laba $\pi(q)=R(q)-C(q)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk fungsi laba dengan $\pi(q)=q(100-2q)-(150+20q)=-2q^2+80q-150$. Untuk optimum tanpa kendala kapasitas, hitung $\pi'(q)=-4q+80$ dan tetapkan $\pi'(q)=0$, sehingga $q^*=20$. Karena $\pi''(q)=-4<0$, titik tersebut memaksimumkan laba. Harga optimal $P(20)=60$ dan laba maksimum $\pi(20)=-2(20)^2+80(20)-150=650$. Dengan kapasitas $q\leq15$, fungsi laba masih meningkat pada rentang $0\leq q\leq15$ karena $\pi'(q)=-4q+80>0$. Maka solusi terkendala adalah $q=15$; kendala kapasitas aktif, harga $P(15)=70$, dan laba $\pi(15)=-2(15)^2+80(15)-150=600$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $P(q)=100-2q$ dan $C(q)=150+20q$, diperoleh $\pi(q)=-2q^2+80q-150$. Tanpa kendala kapasitas, keputusan optimal adalah $q^*=20$, $P^*=60$, dan $\pi^*=650$. Jika $q\leq15$, solusi menjadi $q=15$, $P=70$, dan $\pi=600$.</li><li>Latihan: Tentukan keputusan harga dan laba maksimum tanpa kendala kapasitas, lalu ulangi dengan kapasitas $q\leq15$. Kunci: Tanpa kendala, $q^*=20$, $P^*=60$, $\pi^*=650$. Dengan kapasitas, $q=15$, $P=70$, $\pi=600$; kendala kapasitas aktif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kasus ini mengasumsikan fungsi permintaan dan biaya deterministik serta kuantitas kontinu. Pembahasan tidak mencakup ketidakpastian permintaan, harga yang berbeda untuk segmen pelanggan, maupun biaya kapasitas tambahan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 16 ke Subbab berikutnya pada Bab 17; Sumber: Winston (2004), Bab 11 (optimasi harga dan laba).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung pendapatan sebagai $P(q)$ tanpa mengalikannya dengan $q$, mengabaikan biaya tetap saat menyusun laba, atau menyamakan harga optimal dengan kuantitas optimal. Pada kasus berkendala, menggunakan solusi tanpa kendala meskipun $q^*=20$ melampaui kapasitas $15$ juga menghasilkan keputusan yang tidak layak.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa konsistensi solusi optimasi harga dan laba dengan menelusuri turunan, nilai optimum, serta substitusi ke fungsi permintaan, biaya, dan laba.</p>
<h4>Tujuan</h4>
<p>Memvalidasi bahwa kuantitas dan harga yang diperoleh memaksimumkan laba pada model tanpa kendala kapasitas, serta membedakan pemeriksaan optimum bebas dari pemeriksaan kelayakan terhadap kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Memeriksa fungsi laba hasil pengurangan biaya dari pendapatan.</li><li>Memvalidasi titik stasioner menggunakan turunan pertama dan turunan kedua.</li><li>Menguji konsistensi kuantitas optimum, harga, dan laba melalui substitusi serta pemeriksaan kelayakan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kuantitas terjual dinyatakan dengan $q$, harga per unit dengan $P(q)$, biaya total dengan $C(q)$, dan laba dengan $\pi(q)=qP(q)-C(q)$. Dalam contoh, $P(q)=100-2q$ dan $C(q)=150+20q$, sehingga $\pi(q)=-2q^2+80q-150$. Model berlaku untuk $q\geq 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pendapatan $R(q)=qP(q)$, lalu bentuk $\pi(q)=R(q)-C(q)$. Cari titik stasioner dari $\pi'(q)=0$ dan periksa sifatnya dengan $\pi''(q)$. Untuk model ini, $\pi'(q)=-4q+80=0$ memberi $q^*=20$, sedangkan $\pi''(q)=-4<0$ memastikan maksimum. Substitusi menghasilkan $P(20)=60$, $R(20)=1200$, $C(20)=550$, dan $\pi(20)=650$. Periksa pula kelayakan terhadap domain dan kendala kapasitas bila kendala tersebut diberlakukan; optimum tanpa kendala tidak otomatis layak untuk model berkendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $P(q)=100-2q$ dan $C(q)=150+20q$, solusi tanpa kendala adalah $q^*=20$, $P^*=60$, dan $\pi^*=650$. Jika kapasitas pada model lanjutan dibatasi oleh $q\leq15$, solusi tanpa kendala tidak layak; kendala aktif pada $q=15$ dan laba yang bersesuaian adalah $\pi(15)=600$.</li><li>Latihan: Verifikasi bahwa $q=20$ memaksimumkan $\pi(q)=-2q^2+80q-150$, lalu hitung harga dan laba pada kuantitas itu. Kunci: $\pi'(q)=-4q+80$, $\pi''(q)=-4<0$, $P(20)=60$, dan $\pi(20)=650$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada pemeriksaan hasil untuk satu fungsi laba kuadratik dan pengenalan kelayakan kapasitas. Analisis lengkap optimasi dengan kendala kapasitas dibahas pada subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 17, yang membentuk model dan mencari optimum laba tanpa kendala, ke Subbab berikutnya pada Bab 17, yang memeriksa optimum ketika kapasitas produksi membatasi kuantitas; Sumber: Winston (2004), Bab 11 (optimasi harga dan laba).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pendapatan sebagai laba tanpa mengurangkan biaya; salah tanda saat membentuk $\pi(q)$; menganggap $\pi'(q)=0$ saja cukup tanpa memeriksa $\pi''(q)$; mencampuradukkan harga $P(q)$ dengan kuantitas $q$; dan menyatakan solusi tanpa kendala layak ketika kuantitasnya melampaui kapasitas.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menutup pembahasan optimasi harga dengan merangkum hubungan antara permintaan, biaya, kuantitas, harga, dan laba; hasil tanpa kendala menjadi acuan untuk analisis kapasitas produksi pada subbab berikutnya.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menafsirkan solusi maksimum laba dari model permintaan dan biaya, memeriksa konsistensi hasil, serta membedakan solusi tanpa kendala dari solusi yang dibatasi kapasitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Rantai pemodelan dari fungsi permintaan dan biaya menuju fungsi laba.</li><li>Penentuan kuantitas, harga, dan laba maksimum melalui syarat turunan pertama dan kedua.</li><li>Perubahan solusi ketika kuantitas dibatasi kapasitas produksi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan kuantitas produksi dan penjualan, $P(q)$ harga per unit yang bersesuaian dengan kuantitas tersebut, $C(q)$ biaya total, dan $\pi(q)=qP(q)-C(q)$ laba. Nilai $q^*$, $P^*$, dan $\pi^*$ masing-masing menyatakan kuantitas, harga, dan laba pada solusi tanpa kendala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $P(q)=100-2q$ dan $C(q)=150+20q$, diperoleh $\pi(q)=q(100-2q)-(150+20q)=-2q^2+80q-150$. Turunannya ialah $\pi'(q)=-4q+80$ dan $\pi''(q)=-4<0$, sehingga titik stasioner $q^*=20$ merupakan maksimum. Substitusi memberi $P^*=100-2(20)=60$ dan $\pi^*=-2(20)^2+80(20)-150=650$. Dengan kendala $q\leq15$, laba meningkat hingga $q=20$; maka maksimum layak terjadi pada batas aktif $q=15$, dengan $P(15)=70$ dan $\pi(15)=600$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Model $P(q)=100-2q$ dan $C(q)=150+20q$ menghasilkan $q^*=20$, $P^*=60$, dan $\pi^*=650$. Jika kapasitas dibatasi $q\leq15$, solusi menjadi $q=15$, $P=70$, dan $\pi=600$.</li><li>Latihan: Verifikasi bahwa laba pada $q=15$ lebih rendah daripada laba maksimum tanpa kendala, lalu jelaskan mengapa batas kapasitas aktif. Kunci: $\pi(15)=600<650$; tanpa kendala laba masih meningkat untuk $q<20$, sehingga ketika $q\leq15$, nilai terbesar yang layak adalah batas $q=15$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini merangkum model kuantitas–harga–laba dan membandingkan hasil tanpa kendala dengan satu batas kapasitas. Analisis rinci kendala, termasuk formulasi kondisi optimalitas untuk lebih banyak kendala, tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 17, yang membangun model dan metode optimasi nonlinier, ke Subbab berikutnya pada Bab 17, yang menerapkan kendala kapasitas produksi; Sumber: Winston (2004), Bab 11 (optimasi harga dan laba).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perkalian $qP(q)$ saat menyusun pendapatan, memasukkan biaya tetap $150$ dengan tanda yang keliru, menyamakan kuantitas optimal dengan harga optimal, atau memakai solusi $q=20$ ketika kapasitas membatasi produksi hingga $15$.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Mencatat solusi dasar keputusan harga dengan memisahkan kuantitas optimal, harga terkait, laba, dan asumsi model sebagai acuan sebelum kendala kapasitas dibahas.</p>
<h4>Tujuan</h4>
<p>Menyajikan hasil optimasi harga dan laba secara terverifikasi, serta menyiapkan hasil dasar untuk dibandingkan dengan solusi berkendala pada subbab berikutnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Mencatat fungsi permintaan, biaya, pendapatan, dan laba dalam satu alur perhitungan.</li><li>Memeriksa kuantitas optimal melalui syarat turunan pertama dan turunan kedua.</li><li>Melaporkan kuantitas, harga, dan laba optimal beserta asumsi yang digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q$ menyatakan jumlah produk yang dijual, $P(q)=100-2q$ harga per unit, $C(q)=150+20q$ biaya total, dan $\pi(q)$ laba. Pendapatan adalah $R(q)=qP(q)$, sehingga $\pi(q)=R(q)-C(q)$. Solusi dasar mengasumsikan $q\geq 0$ dan tidak menerapkan kendala kapasitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $R(q)=q(100-2q)=100q-2q^2$, lalu $\pi(q)=R(q)-C(q)=-2q^2+80q-150$. Syarat perlu untuk titik stasioner ialah $\pi'(q)=-4q+80=0$, sehingga $q^*=20$. Karena $\pi''(q)=-4<0$, titik tersebut memaksimumkan laba. Catat $P(20)=60$ dan $\pi(20)=-2(20)^2+80(20)-150=650$. Hasil dasar: kuantitas optimal $20$, harga optimal $60$, dan laba maksimum $650$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $q=20$, pendapatan $R(20)=20(60)=1200$ dan biaya $C(20)=150+20(20)=550$, sehingga laba tercatat $1200-550=650$.</li><li>Latihan: Catat harga, biaya, dan laba pada kuantitas optimal $q^*=20$. Kunci: $P(20)=60$, $C(20)=550$, dan $\pi(20)=650$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencatat solusi tanpa kendala kapasitas dan tidak membahas perubahan solusi akibat keterbatasan produksi. Pengujian kendala $q\leq 15$, yang aktif pada solusi berkendala, dilakukan pada Subbab 17.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 17 ke Subbab berikutnya pada Bab 17; hasil dasar $q^*=20$, $P^*=60$, dan $\pi^*=650$ menjadi acuan untuk menguji kapasitas pada Subbab 17.E. Sumber: Winston (2004), Bab 11 (optimasi harga dan laba).</p>
<h4>Kesalahan umum</h4>
<p>Mencatat harga sebagai pendapatan, mengurangi biaya tetap lebih dari sekali, atau menyatakan kuantitas optimal tanpa memeriksa tanda turunan kedua. Harga per unit adalah $P(q)$, sedangkan pendapatan adalah $qP(q)$.</p>
</details>

<details><summary><h3>E. Uji kapasitas produksi q<=15 pada model laba</h3></summary>
<p><strong>Brief:</strong> Uji dampak kapasitas produksi $q\leq 15$ terhadap keputusan harga dan laba pada model permintaan linear dan biaya linear; kendala kapasitas aktif pada optimum.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat membentuk fungsi laba dari fungsi permintaan dan biaya, membandingkan optimum tanpa kendala dengan optimum berkapasitas, serta memeriksa kondisi optimalitas dan nilai laba pada kendala aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Model permintaan $P(q)=100-2q$ dan biaya $C(q)=150+20q$ menghasilkan penerimaan $R(q)=qP(q)$ dan laba $\pi(q)=R(q)-C(q)=-2q^2+80q-150$.</li><li>Tanpa kendala kapasitas, syarat orde pertama $\pi'(q)=80-4q=0$ memberi $q^*=20$, $P^*=60$, dan $\pi(q^*)=650$.</li><li>Dengan kapasitas $q\leq15$, optimum berada pada batas $q=15$, sehingga harga $P(15)=70$ dan laba $\pi(15)=600$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$q\geq0$ menyatakan jumlah produksi dan penjualan; $P(q)$ adalah harga per unit; $C(q)$ adalah biaya total; $R(q)=qP(q)$ adalah penerimaan; dan $\pi(q)=R(q)-C(q)$ adalah laba. Kapasitas maksimum dinyatakan dengan kendala $q\leq15$. Turunan kedua $\pi''(q)=-4<0$ memastikan fungsi laba konkaf.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk laba: $\pi(q)=q(100-2q)-(150+20q)=-2q^2+80q-150$. Tanpa kendala kapasitas, selesaikan $\pi'(q)=80-4q=0$, sehingga $q^*=20$; kemudian hitung $P(20)=60$ dan $\pi(20)=650$. Dengan kendala, maksimalkan $\pi(q)$ dengan $0\leq q\leq15$. Karena $\pi'(q)=80-4q>0$ untuk $0\leq q\leq15$, laba meningkat sepanjang daerah layak dan maksimum dicapai pada $q=15$. Pemeriksaan KKT untuk kendala kapasitas memakai $\mathcal{L}(q,\lambda)=\pi(q)-\lambda(q-15)$, dengan $\lambda\geq0$. Pada $q=15$, kondisi stasioner memberi $\pi'(15)-\lambda=20-\lambda=0$, sehingga $\lambda=20$; kelayakan dan komplementaritas terpenuhi. Hasilnya $P(15)=70$ dan $\pi(15)=-2(15)^2+80(15)-150=600$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dengan kapasitas $q\leq15$, produksi optimal adalah $q=15$. Harga yang sesuai ialah $70$, laba maksimum ialah $600$, dan pengali kapasitas $\lambda=20$.</li><li>Latihan: Bandingkan laba optimum tanpa kapasitas dengan laba optimum saat $q\leq15$, lalu hitung selisih laba dan penurunan produksi. Kunci: Laba turun dari $650$ menjadi $600$, selisihnya $50$; produksi turun dari $20$ menjadi $15$, selisihnya $5$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada satu produk, permintaan linear, biaya linear, laba kuadratik, dan satu kendala kapasitas atas. Model tidak mencakup ketidakpastian permintaan, biaya bertingkat, keputusan investasi kapasitas, atau kendala produksi lain.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 17 ke Bab 18; Sumber: Winston (2004), Bab 11 (optimasi harga dan laba).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan harga sebagai variabel tanpa mengaitkannya dengan jumlah produksi; mengabaikan biaya tetap $150$ saat membentuk laba; menerapkan solusi tanpa kendala $q=20$ meskipun kapasitas hanya $15$; menyatakan kendala tidak aktif; atau menghitung harga dan laba pada kuantitas yang berbeda.</p>
</details>

</details>

<details><summary><h2>Bab 18: Kajian kasus penentuan luas gudang</h2></summary>
<p><strong>Catatan:</strong> Bab ini meminimalkan biaya dinding gudang persegi panjang seluas $800\,\mathrm{m}^2$ dengan Lagrange.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Data kajian desain gudang ekonomis dibaca dengan memisahkan variabel ukuran, kendala luas, dan fungsi biaya dinding. Model menghasilkan ukuran $L=20$ m dan $W=40$ m dengan biaya minimum $C=320$ juta.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi variabel keputusan, satuan, kendala luas, dan fungsi biaya dari uraian kasus, lalu menafsirkan hasil optimasi sebagai ukuran gudang dan biaya dinding.</p>
<h4>Poin bahasan</h4>
<ul><li>Penetapan $L$ dan $W$ sebagai panjang dan lebar gudang dalam meter, dengan syarat $L>0$ dan $W>0$.</li><li>Penerjemahan luas tetap $800$ m$^2$ menjadi kendala $LW=800$ dan biaya dinding menjadi $C=8L+4W$ juta.</li><li>Pemeriksaan hasil model: pasangan ukuran harus memenuhi kendala luas, sedangkan biaya dinyatakan dalam juta.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ menyatakan panjang gudang (m), $W$ menyatakan lebar gudang (m), dan $C$ menyatakan biaya dinding (juta). Luas gudang ditetapkan sebesar $800$ m$^2$, sehingga $LW=800$. Model memilih ukuran positif yang meminimumkan $C=8L+4W$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kendala $W=800/L$ untuk menyatakan biaya sebagai fungsi satu variabel: $C(L)=8L+3200/L$, dengan $L>0$. Turunannya ialah $C'(L)=8-3200/L^2$. Syarat stasioner memberi $8-3200/L^2=0$, sehingga $L^2=400$ dan, karena $L>0$, diperoleh $L=20$ m. Kendala luas kemudian memberi $W=800/20=40$ m. Biayanya $C=8(20)+4(40)=320$ juta. Turunan kedua $C''(L)=6400/L^3$ bernilai positif untuk $L>0$, sehingga titik stasioner tersebut merupakan minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk luas $800$ m$^2$ dan biaya $C=8L+4W$ juta, ukuran minimum-biaya ialah $L=20$ m dan $W=40$ m; biaya dindingnya $320$ juta.</li><li>Latihan: Verifikasi luas dan biaya pada ukuran tersebut. Kunci: $LW=20(40)=800$ m$^2$ dan $C=8(20)+4(40)=320$ juta.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pembacaan data dan pemeriksaan model optimasi biaya dinding untuk luas tetap. Biaya lain, batas ukuran tambahan, serta aspek konstruksi yang tidak dinyatakan dalam model tidak dianalisis.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 17 ke Subbab berikutnya pada Bab 18; Sumber: Taha (2017), Bab 20 (kajian kasus optimasi nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi menukar koefisien biaya untuk $L$ dan $W$, mengabaikan satuan, menerima ukuran negatif, serta menghitung biaya sebelum memastikan $LW=800$.</p>
</details>

<details><summary><h3>B. Menyusun model</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyusun model optimasi nonlinier untuk menentukan dimensi gudang berluas $800\ \text{m}^2$ dengan biaya dinding minimum. Model meneruskan penggunaan pemodelan matematis dari Bab 17.</p>
<h4>Tujuan</h4>
<p>Merumuskan variabel, fungsi tujuan, dan kendala luas gudang, lalu mengidentifikasi nilai kandidat dimensi yang meminimumkan biaya dinding.</p>
<h4>Poin bahasan</h4>
<ul><li>Penetapan panjang $L$ dan lebar $W$ sebagai variabel keputusan positif.</li><li>Perumusan kendala luas tetap $LW=800$ dan biaya dinding $C=8L+4W$ juta rupiah.</li><li>Reduksi model dengan substitusi kendala serta penentuan titik minimum melalui turunan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ menyatakan panjang gudang dalam meter, $W$ menyatakan lebar dalam meter, dan $C$ menyatakan biaya dinding dalam juta rupiah. Luas gudang ditetapkan sebesar $800\ \text{m}^2$. Domain variabel adalah $L>0$ dan $W>0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya adalah meminimumkan $C(L,W)=8L+4W$ dengan kendala $LW=800$, $L>0$, dan $W>0$. Dari kendala diperoleh $W=800/L$, sehingga $C(L)=8L+3200/L$. Turunan pertama ialah $C'(L)=8-3200/L^2$. Persamaan $C'(L)=0$ memberi $L^2=400$; karena $L>0$, diperoleh $L=20$ dan $W=800/20=40$. Turunan kedua $C''(L)=6400/L^3$ bernilai positif untuk $L>0$, sehingga titik tersebut merupakan minimum. Biaya minimumnya $C=8(20)+4(40)=320$ juta rupiah.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk luas tetap $800\ \text{m}^2$, model biaya menghasilkan dimensi optimal $L^*=20\ \text{m}$ dan $W^*=40\ \text{m}$, dengan biaya minimum $C^*=320$ juta rupiah.</li><li>Latihan: Verifikasi bahwa dimensi optimal memenuhi kendala luas dan hitung kembali biayanya. Kunci: $20(40)=800\ \text{m}^2$ dan $8(20)+4(40)=320$ juta rupiah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada model biaya dinding yang diberikan, luas tetap, serta dimensi positif. Model tidak memasukkan biaya atap, lantai, pintu, jendela, atau kendala teknis konstruksi lainnya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini meneruskan pembahasan pemodelan dari subbab sebelumnya pada Bab 18 dengan menetapkan variabel, fungsi tujuan, dan kendala, lalu menyiapkan model untuk dianalisis pada subbab berikutnya di Bab 18. Sumber: Taha (2017), Bab 20 (kajian kasus optimasi nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi menukar koefisien biaya untuk $L$ dan $W$, menghilangkan syarat dimensi positif saat menyelesaikan $L^2=400$, serta menyimpulkan minimum hanya dari $C'(L)=0$ tanpa memeriksa turunan kedua.</p>
</details>

<details><summary><h3>C. Menghitung</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghitung dimensi gudang berluas $800\ \text{m}^2$ yang meminimumkan biaya dinding $C=8L+4W$ juta rupiah, dengan $L$ dan $W$ dalam meter. Perhitungan meneruskan pemodelan optimasi dari Bab 17.</p>
<h4>Tujuan</h4>
<p>Menentukan dimensi gudang yang meminimumkan biaya dinding dengan kendala luas tetap, serta memeriksa bahwa hasilnya merupakan minimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Substitusi kendala luas ke fungsi biaya.</li><li>Pencarian titik stasioner dan pengujian minimum.</li><li>Verifikasi dimensi, luas, dan biaya pada solusi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$L>0$ menyatakan panjang gudang dalam meter, $W>0$ menyatakan lebar dalam meter, dan $C$ menyatakan biaya dinding dalam juta rupiah. Modelnya adalah meminimumkan $C=8L+4W$ dengan kendala $LW=800$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari kendala, $W=800/L$, sehingga fungsi biaya satu variabel ialah $C(L)=8L+3200/L$, untuk $L>0$. Turunannya $C'(L)=8-3200/L^2$. Persamaan $C'(L)=0$ memberi $L^2=400$; karena $L>0$, diperoleh $L=20$ m dan $W=800/20=40$ m. Turunan kedua $C''(L)=6400/L^3$ bernilai positif untuk $L>0$, sehingga titik stasioner tersebut merupakan minimum. Biayanya $C=8(20)+4(40)=320$ juta rupiah. Sebagai pemeriksaan, metode Lagrange untuk $g(L,W)=LW-800=0$ memberi $8=\lambda W$ dan $4=\lambda L$; akibatnya $W=2L$, yang bersama kendala menghasilkan $L=20$ dan $W=40$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk luas $800\ \text{m}^2$ dan fungsi biaya $C=8L+4W$ juta, hasil perhitungan adalah $L=20$ m, $W=40$ m, dan biaya minimum $320$ juta.</li><li>Latihan: Verifikasi luas dan biaya pada dimensi tersebut. Kunci: $20\times40=800\ \text{m}^2$ dan $8(20)+4(40)=320$ juta rupiah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Perhitungan dibatasi pada model biaya dinding dan kendala luas yang diberikan. Biaya atap, lantai, pintu, tenaga kerja, serta batas dimensi tambahan tidak dimasukkan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 18 ke Subbab berikutnya pada Bab 18; hasil dimensi dan biaya minimum menjadi dasar untuk pembahasan lanjutan. Sumber: Taha (2017), Bab 20 (kajian kasus optimasi nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $W=L$ tanpa menurunkannya dari model, mengabaikan syarat $L>0$, salah menghitung $800/L$, atau menyatakan minimum hanya berdasarkan titik stasioner tanpa memeriksa turunan kedua.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menyimpulkan kajian optimasi biaya desain gudang berdasarkan luas tetap, fungsi biaya dinding, dan ukuran optimal.</p>
<h4>Tujuan</h4>
<p>Menetapkan dimensi gudang yang meminimumkan biaya dinding untuk luas $800\ \text{m}^2$, memeriksa hasil optimasi, dan menyatakan implikasi keputusan dalam satuan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Transisi dari Bab 17: menerapkan perangkat optimasi pada kajian desain gudang ekonomis.</li><li>Perbandingan dimensi optimal dengan kendala luas dan fungsi biaya yang diberikan.</li><li>Penafsiran hasil sebagai rekomendasi ukuran dan biaya minimum.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ dan $W$ menyatakan panjang dan lebar gudang dalam meter, dengan $L>0$ dan $W>0$. Kendala luas ialah $LW=800$. Biaya dinding dinyatakan oleh $C=8L+4W$ juta rupiah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari kendala, $W=800/L$, sehingga fungsi biaya satu variabel adalah $C(L)=8L+3200/L$. Syarat stasioner memberi $C'(L)=8-3200/L^2=0$, maka $L^2=400$ dan, karena $L>0$, $L^*=20\ \text{m}$. Selanjutnya, $W^*=800/20=40\ \text{m}$. Pemeriksaan kelengkungan menghasilkan $C''(L)=6400/L^3>0$ untuk $L>0$, sehingga titik stasioner tersebut merupakan minimum. Biaya minimumnya ialah $C^*=8(20)+4(40)=320$ juta rupiah. Kesimpulan: ukuran ekonomis menurut model adalah $20\ \text{m}\times40\ \text{m}$ dengan biaya dinding $320$ juta rupiah.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk luas $800\ \text{m}^2$ dan biaya $C=8L+4W$ juta, hasil optimasi adalah $L^*=20\ \text{m}$, $W^*=40\ \text{m}$, dan $C^*=320$ juta.</li><li>Latihan: Verifikasi bahwa ukuran tersebut memenuhi kendala luas dan hitung biaya minimumnya. Kunci: $20\times40=800\ \text{m}^2$ dan $8(20)+4(40)=320$ juta rupiah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk kendala luas tepat $800\ \text{m}^2$ dan fungsi biaya dinding yang ditetapkan. Model tidak memasukkan biaya atap, lantai, pintu, instalasi, atau batas teknis tambahan atas dimensi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 18 ke Subbab berikutnya pada Bab 18; Sumber: Taha (2017), Bab 20 (kajian kasus optimasi nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Mengganti urutan koefisien biaya, mengabaikan syarat $L,W>0$, mengambil akar negatif, atau menyatakan biaya minimum tanpa memeriksa kendala $LW=800$.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum model, hasil optimasi, satuan, dan pemeriksaan solusi desain gudang ekonomis sebagai catatan hasil kajian.</p>
<h4>Tujuan</h4>
<p>Mencatat dimensi dan biaya minimum gudang secara terverifikasi, serta menyajikan hasil agar dapat ditelusuri kembali ke model dan prosedurnya. Kajian ini menerapkan pemodelan optimasi yang diperkenalkan pada Bab 17.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencatatan variabel keputusan, kendala luas, dan fungsi biaya.</li><li>Verifikasi dimensi optimum dan nilai biaya minimum.</li><li>Penyajian satuan serta pemeriksaan konsistensi hasil.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ menyatakan panjang gudang dalam meter, $W$ menyatakan lebar dalam meter, dan $C$ menyatakan biaya dinding dalam juta rupiah. Modelnya adalah $LW=800$ dan $C=8L+4W$, dengan $L&gt;0$ dan $W&gt;0$. Luas dinyatakan dalam meter persegi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusi $W=800/L$ menghasilkan $C(L)=8L+3200/L$. Syarat stasioner adalah $C'(L)=8-3200/L^2=0$, sehingga $L^2=400$ dan, karena $L&gt;0$, diperoleh $L^*=20$ m. Maka $W^*=800/20=40$ m dan $C^*=8(20)+4(40)=320$ juta rupiah. Pemeriksaan turunan kedua memberi $C''(L)=6400/L^3$ dan $C''(20)=4/5&gt;0$; titik stasioner tersebut merupakan minimum. Catatan hasil memuat model, substitusi, dimensi optimum, biaya minimum, dan satuannya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Catat hasil kajian: luas $800$ m$^2$, dimensi optimum $20$ m $\times$ $40$ m, dan biaya dinding minimum $320$ juta rupiah. Pemeriksaan kendala memberi $20(40)=800$, sedangkan pemeriksaan biaya memberi $8(20)+4(40)=320$.</li><li>Latihan: Verifikasi biaya untuk dimensi optimum dan hitung luasnya. Kunci: $C=8(20)+4(40)=320$ juta rupiah; $LW=20(40)=800$ m$^2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya mencatat dan memeriksa hasil model dengan luas tetap $800$ m$^2$ serta fungsi biaya $C=8L+4W$. Perubahan tarif, bentuk bangunan, atau kendala desain lain tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab sebelumnya pada Bab 18 ke penutup Blueprint Buku 22; Sumber: Taha (2017), Bab 20 (kajian kasus optimasi nonlinier).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi menukar koefisien biaya untuk $L$ dan $W$, mengabaikan syarat positif saat mengambil akar, mencampur satuan meter dengan meter persegi, serta tidak memeriksa kembali kendala luas dan nilai biaya.</p>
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
