<h1>Komposisi dan Invers Fungsi</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Buku ini berfokus pada komposisi fungsi, notasi dan evaluasi bertahap, sifat tidak komutatif dan asosiatif, domain komposisi, fungsi identitas, invers fungsi, syarat bijektif, pencerminan grafik, invers dari komposisi, penerapan dalam pemrograman, serta soal cerita konversi ganda (suhu dan mata uang). Sifat dasar fungsi berada pada Buku 29, teori relasi pada Buku 26–28, dan aljabar komputasi lanjut pada Rumpun 02.</p>

<p><strong>Catatan:</strong> Blueprint Buku 30 terdiri atas 18 bab dan 96 subbab (5–6 subbab per bab) sebagai panduan penulisan naskah buku ajar komposisi dan invers fungsi dalam Bahasa Indonesia baku untuk pembaca pemula hingga menengah.</p>

<ul>
  <li>Bab 1: Gagasan komposisi fungsi (6 subbab)</li>
  <li>Bab 2: Notasi komposisi (5 subbab)</li>
  <li>Bab 3: Menghitung nilai komposisi (5 subbab)</li>
  <li>Bab 4: Sifat komposisi tidak komutatif (6 subbab)</li>
  <li>Bab 5: Sifat asosiatif komposisi (5 subbab)</li>
  <li>Bab 6: Domain komposisi (5 subbab)</li>
  <li>Bab 7: Fungsi identitas pada komposisi (6 subbab)</li>
  <li>Bab 8: Invers fungsi (5 subbab)</li>
  <li>Bab 9: Menentukan rumus invers (5 subbab)</li>
  <li>Bab 10: Invers dan grafik (6 subbab)</li>
  <li>Bab 11: Komposisi dengan invers (5 subbab)</li>
  <li>Bab 12: Invers dari komposisi (5 subbab)</li>
  <li>Bab 13: Kesalahan umum komposisi (6 subbab)</li>
  <li>Bab 14: Latihan komposisi (5 subbab)</li>
  <li>Bab 15: Latihan invers (5 subbab)</li>
  <li>Bab 16: Komposisi dalam pemrograman (6 subbab)</li>
  <li>Bab 17: Soal cerita konversi ganda (5 subbab)</li>
  <li>Bab 18: Kajian kasus konversi suhu dan mata uang (5 subbab)</li>
</ul>

<details><summary><h2>Bab 1: Gagasan komposisi fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pemahaman bahwa keluaran suatu fungsi dapat menjadi masukan fungsi lain dan bahwa urutan penerapan fungsi menentukan hasilnya.</p>

<details><summary><h3>A. Dua fungsi berurutan</h3></summary>
<p><strong>Brief:</strong> Mengenali keluaran fungsi pertama sebagai masukan fungsi berikutnya.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menjelaskan komposisi sebagai penerapan dua fungsi secara berurutan. Siswa dapat menghitung nilai komposisi untuk sedikitnya dua masukan yang memenuhi domain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai keluaran fungsi pertama menjadi masukan fungsi kedua.</li>
<li>Notasi $g\circ f$ menyatakan bahwa $f$ diterapkan lebih dahulu.</li>
<li>Masukan komposisi harus berada dalam domain fungsi pertama dan menghasilkan keluaran yang termasuk domain fungsi kedua.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f:A\to B$ dan $g:B\to C$, komposisi $g\circ f:A\to C$ didefinisikan oleh $(g\circ f)(x)=g(f(x))$. Jika domain fungsi tidak cocok tepat seperti pada pemetaan tersebut, domain komposisi terdiri atas semua $x$ dalam domain $f$ yang memenuhi $f(x)\in\operatorname{Dom}(g)$; komposisi tidak mensyaratkan fungsi-fungsinya bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $(g\circ f)(a)$, hitung dahulu $f(a)$, lalu gunakan hasil itu sebagai masukan bagi $g$: $(g\circ f)(a)=g(f(a))$. Periksa bahwa $a$ berada dalam domain $f$ dan $f(a)$ berada dalam domain $g$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+1$ dan $g(x)=x^2$. Untuk $x=2$, diperoleh $f(2)=2(2)+1=5$, kemudian $g(5)=5^2=25$. Jadi, $(g\circ f)(2)=25$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x+3$ dan $g(x)=2x$. Hitung $(g\circ f)(2)$. <strong>Kunci:</strong> $f(2)=5$, lalu $g(5)=10$, sehingga $(g\circ f)(2)=10$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2$ dan $g(x)=x-4$. Hitung $(g\circ f)(3)$. <strong>Kunci:</strong> $f(3)=9$, lalu $g(9)=5$, sehingga $(g\circ f)(3)=5$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi dalam Buku 30; prasyarat sifat dasar fungsi (Buku 29), relasi (Buku 26–28), serta aljabar komputasi (Rumpun 02) hanya digunakan sejauh mendukung penghitungan.</p>
<h4>Keterkaitan</h4>
<p>Gagasan masukan-keluaran ini menjadi dasar untuk membandingkan urutan komposisi pada subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang memakai nilai awal langsung ke fungsi kedua dan melewatkan fungsi pertama. Tuliskan nilai antara $f(a)$ sebelum menghitung $g(f(a))$ agar urutannya terlihat.</p>
<p><strong>Catatan:</strong> Penulis sebaiknya menekankan bahwa keluaran pertama merupakan masukan kedua, bukan hasil akhir komposisi.</p>
</details>

<details><summary><h3>B. Urutan berpengaruh</h3></summary>
<p><strong>Brief:</strong> Membandingkan dua susunan komposisi untuk melihat bahwa hasilnya dapat berbeda.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menghitung $g(f(x))$ dan $f(g(x))$ untuk pasangan fungsi yang sama. Siswa dapat menggunakan hasil hitungan untuk menunjukkan bahwa komposisi pada umumnya tidak komutatif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>$g\circ f$ berarti menerapkan $f$ terlebih dahulu, sedangkan $f\circ g$ berarti menerapkan $g$ terlebih dahulu.</li>
<li>Kedua komposisi dapat memiliki rumus dan domain yang berbeda.</li>
<li>Kesamaan fungsi komposisi harus berlaku pada domain yang sesuai, bukan hanya pada satu nilai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f$ dan $g$, $(g\circ f)(x)=g(f(x))$ dan $(f\circ g)(x)=f(g(x))$. Kedua komposisi hanya terdefinisi pada masukan yang lolos pemeriksaan domain berurutan; umumnya $g\circ f\ne f\circ g$, dan kesamaan keduanya tidak mensyaratkan atau menyiratkan bahwa fungsi-fungsinya bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kedua susunan secara terpisah: substitusikan rumus $f(x)$ ke dalam $g$ untuk memperoleh $g(f(x))$, lalu substitusikan $g(x)$ ke dalam $f$ untuk memperoleh $f(g(x))$. Bandingkan hasilnya pada domain bersama atau, untuk membuktikan tidak selalu sama, temukan satu masukan yang menghasilkan nilai berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=x+2$ dan $g(x)=3x$. Pada $x=1$, diperoleh $(g\circ f)(1)=g(3)=9$, sedangkan $(f\circ g)(1)=f(3)=5$. Karena $9\ne5$, urutan berpengaruh untuk pasangan fungsi ini.</li>
<li><strong>Latihan 1:</strong> Ambil $f(x)=x-1$ dan $g(x)=x^2$. Hitung kedua komposisi pada $x=3$. <strong>Kunci:</strong> $(g\circ f)(3)=g(2)=4$, sedangkan $(f\circ g)(3)=f(9)=8$; hasilnya berbeda.</li>
<li><strong>Latihan 2:</strong> Ambil $f(x)=2x$ dan $g(x)=x+5$. Hitung kedua komposisi pada $x=2$. <strong>Kunci:</strong> $(g\circ f)(2)=g(4)=9$, sedangkan $(f\circ g)(2)=f(7)=14$; hasilnya berbeda.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi dalam Buku 30; sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) menjadi prasyarat pendukung, bukan pokok pembahasan.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan urutan ini menyiapkan siswa untuk menyusun fungsi dari rumus pada subbab C; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menganggap $g\circ f=f\circ g$ karena mengira tanda komposisi dapat ditukar. Hitung satu nilai untuk setiap susunan sebagai pemeriksaan awal, lalu bandingkan rumusnya jika kesamaan fungsi perlu ditentukan secara menyeluruh.</p>
<p><strong>Catatan:</strong> Penulis sebaiknya meminta siswa menandai fungsi yang dikerjakan pertama sebelum melakukan substitusi.</p>
</details>

<details><summary><h3>C. Contoh dua rumus</h3></summary>
<p><strong>Brief:</strong> Menyusun rumus komposisi dengan memasukkan seluruh rumus fungsi pertama ke fungsi kedua.</p>
<h4>Tujuan</h4>
<p>Siswa dapat membentuk rumus aljabar untuk $g\circ f$ dan $f\circ g$ dari dua fungsi yang diberikan. Siswa dapat menyatakan batas domain yang timbul dari rumus fungsi dan komposisinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi dilakukan pada setiap kemunculan variabel dalam rumus fungsi luar.</li>
<li>Rumus komposisi diperoleh dengan menyederhanakan ekspresi tanpa mengubah urutan fungsi.</li>
<li>Domain komposisi harus memenuhi domain fungsi dalam dan syarat domain fungsi luar setelah substitusi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f(x)=x+2$ dan $g(x)=x^2$, maka $(g\circ f)(x)=g(f(x))=(x+2)^2$. Domain komposisi adalah semua $x$ yang berada dalam domain $f$ dan memenuhi $f(x)\in\operatorname{Dom}(g)$; untuk rumus polinomial dengan domain real, keduanya terdefinisi untuk semua bilangan real, dan bijektivitas tidak diperlukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan $(g\circ f)(x)$, ganti setiap $x$ dalam rumus $g(x)$ dengan seluruh ekspresi $f(x)$. Untuk $(f\circ g)(x)$, ganti setiap $x$ dalam rumus $f(x)$ dengan seluruh ekspresi $g(x)$; gunakan tanda kurung sebelum menyederhanakan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+2$ dan $g(x)=x^2-1$. Maka $(g\circ f)(x)=g(x+2)=(x+2)^2-1=x^2+4x+3$. Sebaliknya, $(f\circ g)(x)=f(x^2-1)=(x^2-1)+2=x^2+1$. Kedua rumus berdomain real, tetapi tidak sama.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=2x-1$ dan $g(x)=x+5$. Tentukan $(g\circ f)(x)$. <strong>Kunci:</strong> $g(2x-1)=(2x-1)+5=2x+4$; domainnya semua bilangan real.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2$ dan $g(x)=3x+2$. Tentukan $(f\circ g)(x)$. <strong>Kunci:</strong> $f(3x+2)=(3x+2)^2=9x^2+12x+4$; domainnya semua bilangan real.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi dalam Buku 30; sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya dipakai sebagai landasan notasi, domain, serta penyederhanaan.</p>
<h4>Keterkaitan</h4>
<p>Penyusunan rumus ini menjadi bekal untuk memeriksa hasil dengan substitusi pada subbab D; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat keliru menulis $(x+2)^2$ sebagai $x^2+4$, karena suku tengah terlewat saat mengembangkan kuadrat. Pertahankan tanda kurung sampai substitusi selesai dan gunakan $(a+b)^2=a^2+2ab+b^2$.</p>
<p><strong>Catatan:</strong> Penulis sebaiknya memperlihatkan rumus komposisi sebelum dan sesudah penyederhanaan agar asal setiap suku dapat ditelusuri.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menguji rumus komposisi dengan substitusi langsung dan memeriksa apakah nilai yang diperoleh memenuhi domain.</p>
<h4>Tujuan</h4>
<p>Siswa dapat memeriksa rumus komposisi dengan menghitungnya melalui dua jalur yang setara. Siswa dapat mengenali hasil yang tidak sah karena melanggar syarat domain fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai dari rumus komposisi harus cocok dengan penerapan fungsi secara berurutan.</li>
<li>Substitusi pada satu nilai dapat mengungkap kesalahan hitung, tetapi tidak membuktikan kesamaan dua rumus untuk semua masukan.</li>
<li>Untuk akar dan penyebut, syarat real dan larangan penyebut nol harus diperiksa pada tahap yang tepat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus $h(x)$ menyatakan $g\circ f$ jika $h(x)=g(f(x))$ untuk setiap $x$ dalam domain komposisi. Domainnya mencakup hanya $x\in\operatorname{Dom}(f)$ dengan $f(x)\in\operatorname{Dom}(g)$; sebagai contoh, untuk $g(u)=1/u$, harus berlaku $f(x)\ne0$. Tidak ada syarat bijektif untuk komposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih masukan yang sah, hitung $f(a)$ lalu $g(f(a))$, dan bandingkan dengan nilai yang diperoleh dari rumus komposisi pada $a$. Untuk memastikan identitas rumus pada seluruh domain, sederhanakan kedua ekspresi secara aljabar dan pastikan domainnya juga sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+2$ dan $g(u)=1/u$. Komposisinya $(g\circ f)(x)=1/(x+2)$ dengan syarat $x\ne-2$. Pada $x=3$, hitung berurutan: $f(3)=5$, lalu $g(5)=1/5$. Rumus langsung juga memberi $1/(3+2)=1/5$, sehingga pemeriksaan cocok.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=2x-1$ dan $g(u)=u^2$. Periksa $(g\circ f)(2)$ melalui dua cara. <strong>Kunci:</strong> Berurutan, $f(2)=3$ lalu $g(3)=9$; rumus komposisinya $(2x-1)^2$, yang pada $x=2$ bernilai $9$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x-3$ dan $g(u)=\sqrt{u}$. Tentukan domain $g\circ f$ dan periksa nilainya pada $x=7$. <strong>Kunci:</strong> Diperlukan $x-3\ge0$, jadi domainnya $x\ge3$. Pada $x=7$, $f(7)=4$ dan $g(4)=2$; rumus $\sqrt{x-3}$ juga memberi $2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi dalam Buku 30; sifat dasar fungsi (Buku 29), relasi (Buku 26–28), serta aljabar komputasi (Rumpun 02) digunakan hanya untuk memvalidasi pemetaan, domain, dan kesetaraan ekspresi.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan hasil mendukung latihan mandiri menghitung komposisi pada subbab E; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menyatakan domain $\sqrt{x-3}$ sebagai semua bilangan real atau memasukkan $x=-2$ ke dalam $1/(x+2)$. Uji syarat akar $x-3\ge0$ dan syarat penyebut $x+2\ne0$ sebelum menghitung nilai.</p>
<p><strong>Catatan:</strong> Penulis sebaiknya membedakan pemeriksaan numerik, yang menguji satu masukan, dari pembuktian identitas rumus pada seluruh domain.</p>
</details>

<details><summary><h3>E. Latihan menghitung komposisi</h3></summary>
<p><strong>Brief:</strong> Melatih penerapan definisi komposisi pada fungsi polinomial serta fungsi dengan domain terbatas.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menghitung nilai komposisi dan menyusun rumusnya dari pasangan fungsi yang diberikan. Siswa dapat menolak masukan yang tidak berada dalam domain komposisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi dihitung dengan mengerjakan fungsi dalam terlebih dahulu.</li>
<li>Rumus hasil diperoleh melalui substitusi menyeluruh dan penyederhanaan yang tepat.</li>
<li>Domain setiap komposisi diperiksa secara terpisah dari domain komposisi dengan urutan terbalik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $g\circ f$ didefinisikan oleh $(g\circ f)(x)=g(f(x))$ pada himpunan masukan yang memenuhi $x\in\operatorname{Dom}(f)$ dan $f(x)\in\operatorname{Dom}(g)$. Jika $g(u)=1/u$, nilai $f(x)=0$ harus dikecualikan; komposisi tidak memerlukan bijektivitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi fungsi yang dikerjakan pertama dari notasi, substitusikan rumus fungsi itu ke fungsi luar, sederhanakan, lalu tentukan domain. Untuk nilai tertentu, hitung nilai antara sebelum memasukkannya ke fungsi kedua.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x-2$ dan $g(u)=u^2+1$. Maka $(g\circ f)(x)=(x-2)^2+1=x^2-4x+5$. Pada $x=5$, $f(5)=3$ dan $g(3)=10$; rumus juga memberi $25-20+5=10$. Domainnya semua bilangan real.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=3x+1$ dan $g(u)=u-2$. Tentukan $(g\circ f)(x)$ dan nilainya saat $x=2$. <strong>Kunci:</strong> $(g\circ f)(x)=(3x+1)-2=3x-1$; pada $x=2$, hasilnya $6-1=5$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x+1$ dan $g(u)=1/u$. Tentukan domain $(g\circ f)(x)$ dan nilainya saat $x=2$. <strong>Kunci:</strong> $(g\circ f)(x)=1/(x+1)$, dengan syarat $x+1\ne0$, sehingga domainnya $x\ne-1$. Pada $x=2$, nilainya $1/3$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi dalam Buku 30; sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) menjadi prasyarat seperlunya untuk menghitung dan menentukan domain.</p>
<h4>Keterkaitan</h4>
<p>Latihan ini menguatkan pemahaman urutan sebelum siswa menerapkan pemeriksaan sistematis pada subbab F; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mengembangkan kuadrat atau menyederhanakan pecahan sebelum menuliskan komposisi dengan benar. Tulis dahulu ekspresi lengkap dengan tanda kurung, kemudian sederhanakan dan periksa domainnya.</p>
<p><strong>Catatan:</strong> Penulis sebaiknya menyertakan variasi fungsi agar siswa tidak menganggap semua komposisi hanya melibatkan polinomial.</p>
</details>

<details><summary><h3>F. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong> Menggunakan aturan baca notasi dan nilai antara untuk memastikan fungsi diterapkan dalam susunan yang benar.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menguraikan notasi komposisi menjadi urutan tindakan yang benar sebelum menghitung. Siswa dapat menemukan letak kesalahan ketika hasil yang diperoleh berasal dari urutan terbalik atau domain yang tidak sah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada $g\circ f$, kerjakan $f$ terlebih dahulu meskipun simbol $g$ tertulis di sebelah kiri.</li>
<li>Catatan nilai antara membuat setiap langkah substitusi dapat ditelusuri.</li>
<li>Perbandingan dengan $f\circ g$ membantu mendeteksi pertukaran urutan, tetapi nilai akhir tetap harus memenuhi domain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi $(g\circ f)(x)=g(f(x))$ dibaca sebagai $g$ dari $f$ dari $x$: fungsi $f$ bekerja pada $x$ lebih dahulu, kemudian $g$ bekerja pada hasilnya. Domainnya adalah semua $x\in\operatorname{Dom}(f)$ dengan $f(x)\in\operatorname{Dom}(g)$; fungsi tidak harus bijektif, tetapi masukan terlarang pada fungsi luar tetap harus dikecualikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai fungsi dalam kurung sebagai langkah pertama, hitung keluarannya, lalu terapkan fungsi luar pada keluaran tersebut. Untuk memeriksa urutan, tulis pula komposisi kebalikannya secara terpisah dan jangan menyamakan kedua hasil tanpa verifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+4$ dan $g(u)=2u-1$. Untuk $(g\circ f)(2)$, langkah pertama ialah $f(2)=6$, lalu $g(6)=2(6)-1=11$. Sebagai pembanding, $(f\circ g)(2)$ memberi $g(2)=3$, lalu $f(3)=7$; jadi hasilnya berbeda.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x^2$ dan $g(u)=u+3$. Hitung $(g\circ f)(2)$ dengan mencatat fungsi pertama. <strong>Kunci:</strong> Fungsi pertama $f$: $f(2)=4$; lalu $g(4)=7$, sehingga hasilnya $7$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=2x+1$ dan $g(u)=u^2$. Hitung $(f\circ g)(2)$, bukan $(g\circ f)(2)$. <strong>Kunci:</strong> Fungsi pertama $g$: $g(2)=4$; lalu $f(4)=2(4)+1=9$, sehingga $(f\circ g)(2)=9$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi dalam Buku 30; sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) digunakan hanya sebagai penunjang pembacaan notasi, domain, dan operasi hitung.</p>
<h4>Keterkaitan</h4>
<p>Ketelitian membaca urutan komposisi menjadi prasyarat penting saat mempelajari hubungan komposisi dengan invers pada bab selanjutnya; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat membaca $g\circ f$ dari kiri ke kanan dan menerapkan $g$ lebih dahulu. Gunakan bentuk bertingkat $g(f(x))$ dan hitung bagian paling dalam terlebih dahulu untuk menjaga urutan.</p>
<p><strong>Catatan:</strong> Penulis sebaiknya membiasakan siswa menyebutkan fungsi pertama dengan kata-kata sebelum mulai menghitung.</p>
</details>
</details>

<details><summary><h2>Bab 2: Notasi komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menuliskan, membaca, menghitung, dan memeriksa komposisi fungsi dengan memperhatikan urutan penerapannya.</p>
<details><summary><h3>A. Lambang komposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan arti lambang $(f \circ g)(x)$ dengan menyatakan fungsi yang diterapkan lebih dahulu. Pembaca dapat menghitung nilai komposisi dua fungsi pada sedikitnya satu masukan yang termasuk domainnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lambang $f \circ g$ menyatakan komposisi fungsi $f$ dengan $g$.</li>
<li>Masukan $x$ diproses oleh $g$ terlebih dahulu, lalu hasilnya diproses oleh $f$.</li>
<li>Komposisi hanya terdefinisi untuk masukan yang berada di domain $g$ dan menghasilkan nilai yang berada di domain $f$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika fungsi $g$ memetakan dari himpunan $A$ ke himpunan $B$ dan fungsi $f$ memetakan dari $B$ ke himpunan $C$, komposisi $f \circ g$ didefinisikan oleh $(f \circ g)(x)=f(g(x))$ untuk setiap $x \in A$. Untuk fungsi real, domain komposisi terdiri atas nilai $x$ dalam domain $g$ yang memenuhi $g(x)$ berada dalam domain $f$; penyebut fungsi rasional tidak boleh nol dan argumen akar genap harus memenuhi syarat domainnya. Komposisi tidak mensyaratkan fungsi-fungsinya bijektif, tetapi fungsi yang memiliki invers sebagai fungsi harus bijektif pada domain dan kodomain yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $(f \circ g)(x)$, tulis $f(g(x))$, tentukan dahulu $g(x)$, lalu masukkan hasil itu sebagai masukan fungsi $f$. Periksa bahwa $x$ berada dalam domain $g$ dan $g(x)$ berada dalam domain $f$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+1$ dan $g(x)=x^2$, dengan domain bilangan real. Hitung $(f \circ g)(3)$. Pertama, $g(3)=3^2=9$. Kemudian, $f(9)=2(9)+1=19$. Jadi, $(f \circ g)(3)=19$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=3x-2$ dan $g(x)=x+4$. Tentukan $(f \circ g)(2)$. <strong>Kunci:</strong> $g(2)=6$, lalu $f(6)=3(6)-2=16$, sehingga $(f \circ g)(2)=16$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2+1$ dan $g(x)=2x$, dengan domain bilangan real. Tentukan $(f \circ g)(3)$. <strong>Kunci:</strong> $g(3)=6$, lalu $f(6)=6^2+1=37$, sehingga $(f \circ g)(3)=37$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Notasi ini menjadi dasar untuk membaca urutan pengerjaan pada subbab berikutnya; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <i>Precalculus</i>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa terkadang membaca $f \circ g$ seolah-olah $f$ diterapkan lebih dahulu. Untuk menghindarinya, tulis bentuk lengkap $f(g(x))$ sebelum melakukan substitusi.</p>
<p><strong>Catatan:</strong> Penulis perlu membedakan dengan jelas lambang komposisi $f \circ g$ dari perkalian biasa antara $f$ dan $g$.</p>
</details>
<details><summary><h3>B. Membaca arah pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguraikan komposisi menjadi dua penerapan fungsi dalam urutan yang benar. Pembaca dapat menunjukkan bahwa membalik urutan fungsi pada umumnya menghasilkan nilai yang berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada $(f \circ g)(x)$, fungsi yang paling dekat dengan $x$ diterapkan terlebih dahulu.</li>
<li>Hasil antara dari fungsi pertama menjadi masukan fungsi berikutnya.</li>
<li>Urutan komposisi umumnya tidak dapat ditukar tanpa mengubah hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi $(f \circ g)(x)=f(g(x))$ dibaca sebagai “$f$ komposisi $g$ pada $x$”: hitung $g(x)$, kemudian hitung $f$ pada hasil tersebut. Komposisi $g \circ f$ berarti $g(f(x))$ dan memiliki urutan berbeda. Untuk kedua komposisi, nilai antara harus termasuk domain fungsi yang diterapkan sesudahnya; syarat domain seperti penyebut tidak nol tetap berlaku. Tidak diperlukan syarat bijektif untuk membentuk komposisi, sedangkan invers sebagai fungsi memerlukan bijektivitas pada domain dan kodomain yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lingkari fungsi yang paling dekat dengan masukan $x$ dalam bentuk bertingkat, hitung nilai fungsi itu, lalu gunakan hasilnya pada fungsi luar. Untuk membandingkan urutan, hitung secara terpisah $f(g(x))$ dan $g(f(x))$ pada masukan yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+4$ dan $g(x)=3x$. Untuk $x=2$, $(f \circ g)(2)=f(g(2))=f(6)=10$. Sebaliknya, $(g \circ f)(2)=g(f(2))=g(6)=18$. Hasilnya berbeda karena urutan penerapan fungsi berubah.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=2x+1$ dan $g(x)=x-3$. Hitung $(f \circ g)(5)$. <strong>Kunci:</strong> $g(5)=2$, lalu $f(2)=2(2)+1=5$. Jadi, $(f \circ g)(5)=5$.</li>
<li><strong>Latihan 2:</strong> Dengan fungsi yang sama, hitung $(g \circ f)(5)$. <strong>Kunci:</strong> $f(5)=11$, lalu $g(11)=11-3=8$. Jadi, $(g \circ f)(5)=8$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemahaman urutan ini membantu saat menghitung komposisi secara aljabar pada subbab C; Sumber: Larson, R. (2018), <i>Precalculus</i>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat langsung memasukkan $x$ ke fungsi yang ditulis paling kiri, padahal fungsi yang paling dekat dengan $x$ bekerja lebih dahulu. Tuliskan bentuk bertingkat $f(g(x))$ dan hitung bagian dalam terlebih dahulu.</p>
<p><strong>Catatan:</strong> Penulis perlu menyertakan contoh yang membandingkan kedua urutan agar sifat tidak komutatif komposisi tampak konkret.</p>
</details>
<details><summary><h3>C. Contoh hitung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun rumus komposisi dari dua fungsi yang diberikan secara eksplisit. Pembaca dapat mengevaluasi rumus komposisi pada masukan tertentu dengan menunjukkan setiap substitusi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengganti masukan fungsi luar dengan seluruh rumus fungsi dalam.</li>
<li>Menyederhanakan hasil komposisi tanpa mengubah urutan fungsi.</li>
<li>Mengevaluasi komposisi hanya pada masukan yang memenuhi syarat domain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f$ dan $g$, rumus komposisinya diperoleh dari $(f \circ g)(x)=f(g(x))$ dengan mengganti setiap masukan $f$ oleh rumus $g(x)$. Domainnya adalah nilai $x$ dalam domain $g$ yang membuat $g(x)$ berada dalam domain $f$; jika terdapat penyebut, penyebut harus tidak nol. Bijektivitas tidak dibutuhkan untuk menghitung komposisi, tetapi diperlukan jika suatu fungsi hendak memiliki invers sebagai fungsi pada domain dan kodomain yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis $(f \circ g)(x)=f(g(x))$, substitusikan rumus $g(x)$ ke tempat masukan pada $f$, sederhanakan, lalu tentukan domain yang diizinkan. Jika diminta nilai pada $x=a$, evaluasi $g(a)$ terlebih dahulu dan kemudian hitung $f(g(a))$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x^2-1$ dan $g(x)=2x+3$, dengan domain bilangan real. Hitung $(f \circ g)(1)$. Karena $g(1)=2(1)+3=5$, diperoleh $f(g(1))=f(5)=5^2-1=24$. Jadi, $(f \circ g)(1)=24$. Rumus umumnya adalah $(f \circ g)(x)=(2x+3)^2-1=4x^2+12x+8$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x^2+2$ dan $g(x)=x-1$. Tentukan rumus $(f \circ g)(x)$. <strong>Kunci:</strong> $(f \circ g)(x)=f(x-1)=(x-1)^2+2=x^2-2x+3$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=3x+2$ dan $g(x)=x^2$. Hitung $(g \circ f)(2)$. <strong>Kunci:</strong> $f(2)=3(2)+2=8$, lalu $g(8)=8^2=64$. Jadi, $(g \circ f)(2)=64$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penghitungan bertahap ini menjadi bekal untuk memeriksa nilai komposisi dengan substitusi langsung pada subbab D; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <i>Precalculus</i>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat hanya mengalikan $f(x)$ dan $g(x)$, bukan menyusun $f(g(x))$. Ganti masukan fungsi luar dengan tanda kurung yang memuat seluruh rumus fungsi dalam sebelum mengembangkan bentuk aljabarnya.</p>
<p><strong>Catatan:</strong> Penulis perlu mempertahankan tanda kurung selama substitusi agar setiap suku fungsi dalam ikut dikuadratkan jika diperlukan.</p>
</details>
<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa nilai komposisi dengan menghitungnya dalam dua tahap dan membandingkannya dengan hasil substitusi pada rumus komposisi. Pembaca dapat mengenali masukan yang tidak termasuk domain komposisi karena melanggar syarat fungsi dalam atau fungsi luar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menguji hasil melalui perhitungan fungsi dalam, lalu fungsi luar.</li>
<li>Membandingkan evaluasi bertahap dengan substitusi langsung pada rumus komposisi.</li>
<li>Memeriksa syarat domain, termasuk nilai yang membuat penyebut nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil $(f \circ g)(a)$ benar apabila perhitungan bertahap $f(g(a))$ memberikan nilai yang sama dengan evaluasi rumus komposisi pada $a$. Nilai $a$ harus berada dalam domain $g$, dan nilai $g(a)$ harus berada dalam domain $f$; misalnya, penyebut pada $g(a)$ maupun pada perhitungan $f(g(a))$ tidak boleh nol. Fungsi tidak harus bijektif untuk diperiksa komposisinya, tetapi invers fungsi hanya ada sebagai fungsi jika pemetaan yang ditetapkan bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung nilai fungsi dalam pada masukan yang diuji, gunakan hasilnya pada fungsi luar, lalu ulangi dengan rumus komposisi yang telah disusun. Samakan kedua hasil dan periksa setiap syarat domain sebelum menyatakan nilai komposisi terdefinisi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=3x-2$ dan $g(x)=x+5$. Periksa $(f \circ g)(4)$. Secara bertahap, $g(4)=9$ dan $f(9)=3(9)-2=25$. Secara langsung, $(f \circ g)(x)=3(x+5)-2=3x+13$, sehingga $(f \circ g)(4)=3(4)+13=25$. Kedua cara memberi hasil yang sama.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=1/x$ dengan domain $x \ne 0$ dan $g(x)=x-2$. Tentukan apakah $(f \circ g)(2)$ terdefinisi. <strong>Kunci:</strong> $g(2)=0$, tetapi $f(0)$ tidak terdefinisi karena penyebutnya nol. Jadi, $(f \circ g)(2)$ tidak terdefinisi.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2+1$ dan $g(x)=2x-1$. Periksa nilai $(f \circ g)(3)$. <strong>Kunci:</strong> Bertahap, $g(3)=5$ dan $f(5)=25+1=26$. Rumus langsungnya $(2x-1)^2+1$; pada $x=3$ hasilnya $5^2+1=26$. Jadi, nilai tersebut benar.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan domain dan hasil menjadi prasyarat untuk membandingkan dua urutan komposisi pada subbab E; Sumber: Epp, S. S. (2020), <i>Discrete Mathematics with Applications</i>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat memperoleh hasil numerik tanpa memeriksa apakah nilai antara sah sebagai masukan fungsi luar. Periksa domain pada setiap tahap, terutama jika fungsi memuat pecahan atau akar.</p>
<p><strong>Catatan:</strong> Penulis perlu menampilkan pemeriksaan bertahap dan substitusi langsung sebagai dua cara yang saling menguatkan.</p>
</details>
<details><summary><h3>E. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan urutan pengerjaan yang benar untuk $f \circ g$ dan $g \circ f$ dari notasinya. Pembaca dapat menguji dengan contoh numerik apakah pertukaran urutan mengubah hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membaca fungsi yang diterapkan pertama kali dari posisi masukan pada notasi komposisi.</li>
<li>Membandingkan $f \circ g$ dengan $g \circ f$ pada masukan yang sama.</li>
<li>Membedakan ketidakkomutatifan komposisi dari sifat asosiatifnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi mengikuti aturan $(f \circ g)(x)=f(g(x))$, sehingga $g$ bekerja lebih dahulu; sementara $(g \circ f)(x)=g(f(x))$, sehingga $f$ bekerja lebih dahulu. Kedua bentuk dapat memiliki domain berbeda dan hanya terdefinisi ketika setiap nilai antara berada dalam domain fungsi berikutnya. Komposisi pada umumnya tidak komutatif, yaitu $f \circ g$ tidak selalu sama dengan $g \circ f$; bijektivitas tidak menjadi syarat komposisi, tetapi diperlukan bagi fungsi yang mempunyai invers sebagai fungsi pada domain dan kodomain yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa urutan, tulis ulang $f \circ g$ sebagai $f(g(x))$ dan $g \circ f$ sebagai $g(f(x))$. Evaluasi keduanya pada masukan yang sama, pastikan domain masing-masing terpenuhi, lalu bandingkan hasilnya; satu contoh dengan hasil berbeda cukup menunjukkan bahwa kedua komposisi tidak selalu sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+2$ dan $g(x)=2x-1$, dengan domain bilangan real. Pada $x=5$, $(f \circ g)(5)=f(2(5)-1)=f(9)=11$, sedangkan $(g \circ f)(5)=g(5+2)=g(7)=2(7)-1=13$. Jadi, urutan pengerjaan menghasilkan nilai yang berbeda.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x^2$ dan $g(x)=x+1$. Hitung $(f \circ g)(2)$ dan $(g \circ f)(2)$. <strong>Kunci:</strong> $(f \circ g)(2)=f(3)=9$, sedangkan $(g \circ f)(2)=g(4)=5$. Nilainya berbeda.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=3x$ dan $g(x)=x-4$. Hitung kedua komposisi pada $x=6$. <strong>Kunci:</strong> $(f \circ g)(6)=f(2)=6$, sedangkan $(g \circ f)(6)=g(18)=14$. Jadi, pertukaran urutan mengubah hasil.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Perbandingan urutan ini menegaskan bahwa urutan komposisi perlu diperhatikan saat menyusun fungsi gabungan; Sumber: Rosen, K. H. (2019), <i>Discrete Mathematics and Its Applications</i>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menganggap $f \circ g$ selalu sama dengan $g \circ f$ karena kedua notasi memuat fungsi yang sama. Hitung keduanya dengan urutan yang tertulis dan bandingkan hasil pada masukan yang sama.</p>
<p><strong>Catatan:</strong> Penulis perlu menegaskan bahwa satu pasangan fungsi dengan hasil berbeda membantah anggapan bahwa komposisi selalu dapat dipertukarkan.</p>
</details>
</details>

<details><summary><h2>Bab 3: Menghitung nilai komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menghitung nilai komposisi dengan menerapkan fungsi bagian dalam terlebih dahulu, lalu memeriksa hasilnya melalui substitusi langsung.</p>
<details><summary><h3>A. Substitusi bertahap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan nilai fungsi komposisi pada suatu input dengan menghitung nilai fungsi bagian dalam terlebih dahulu. Pembaca dapat menuliskan setiap tahap substitusi secara runtut dan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arti urutan operasi dalam notasi $(f\circ g)(x)=f(g(x))$.</li>
<li>Perhitungan nilai $g(x)$ sebelum nilai tersebut dimasukkan ke fungsi $f$.</li>
<li>Pemeriksaan bahwa keluaran fungsi bagian dalam termasuk domain fungsi bagian luar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $g:A\to B$ dan $f:B\to C$, komposisi $f\circ g:A\to C$ didefinisikan oleh $(f\circ g)(x)=f(g(x))$. Untuk menghitungnya, $x$ harus berada dalam domain $g$ dan $g(x)$ harus berada dalam domain $f$; invers tidak diperlukan, sedangkan fungsi memiliki invers dua sisi jika bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $u=g(x)$ terlebih dahulu, lalu hitung $f(u)$. Dengan demikian, $(f\circ g)(x)=f(g(x))$; jangan menukar urutan menjadi $g(f(x))$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(t)=2t+3$ dan $g(x)=x^2$. Untuk $x=2$, diperoleh $g(2)=2^2=4$, kemudian $f(4)=2(4)+3=11$. Jadi, $(f\circ g)(2)=11$.</li>
<li><strong>Latihan 1:</strong> Jika $f(t)=3t-1$ dan $g(x)=x+4$, tentukan $(f\circ g)(2)$. <strong>Kunci:</strong> $g(2)=6$, lalu $f(6)=18-1=17$.</li>
<li><strong>Latihan 2:</strong> Jika $f(t)=t^2+2$ dan $g(x)=2x$, tentukan $(f\circ g)(3)$. <strong>Kunci:</strong> $g(3)=6$, lalu $f(6)=36+2=38$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Substitusi bertahap menjadi dasar untuk menghitung nilai pada subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering memasukkan $x$ langsung ke $f$ dan mengabaikan $g(x)$. Tuliskan nilai keluaran $g$ terlebih dahulu sebelum melanjutkan ke $f$.</p>
<p><strong>Catatan:</strong> Gunakan tanda kurung saat memasukkan keluaran fungsi bagian dalam agar urutan operasi terlihat jelas.</p>
</details>
<details><summary><h3>B. Contoh bilangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung komposisi dua fungsi pada input numerik dengan mengevaluasi fungsi bagian dalam secara tepat. Pembaca dapat membedakan hasil komposisi dari hasil fungsi yang urutannya dibalik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menentukan nilai fungsi linear pada bilangan tertentu.</li>
<li>Menggunakan keluaran fungsi pertama sebagai input fungsi berikutnya.</li>
<li>Membandingkan dua urutan komposisi pada input yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f$ dan $g$, nilai $(f\circ g)(a)$ adalah $f(g(a))$, sedangkan $(g\circ f)(a)$ adalah $g(f(a))$. Setiap tahap harus terdefinisi: $a$ berada dalam domain fungsi yang diterapkan pertama dan keluarannya berada dalam domain fungsi berikutnya; komposisi tidak mensyaratkan adanya invers.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperoleh $(f\circ g)(a)$, substitusikan $a$ ke $g$, sederhanakan hasilnya, lalu substitusikan nilai tersebut ke $f$. Jika urutannya dibalik, hitung kembali dari awal sebagai $g(f(a))$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(t)=3t-4$ dan $g(x)=x+5$. Pada $x=2$, diperoleh $g(2)=7$ dan $f(7)=3(7)-4=17$. Jadi, $(f\circ g)(2)=17$. Sebaliknya, $f(2)=2$ dan $g(2)=7$, sehingga $(g\circ f)(2)=7$.</li>
<li><strong>Latihan 1:</strong> Jika $f(t)=2t+1$ dan $g(x)=x-3$, tentukan $(f\circ g)(8)$. <strong>Kunci:</strong> $g(8)=5$, lalu $f(5)=2(5)+1=11$.</li>
<li><strong>Latihan 2:</strong> Jika $f(t)=t+6$ dan $g(x)=4x$, tentukan $(g\circ f)(2)$. <strong>Kunci:</strong> $f(2)=8$, lalu $g(8)=4(8)=32$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Contoh numerik memperjelas pentingnya urutan yang telah diperkenalkan pada subbab A; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menganggap $(f\circ g)(a)$ sama dengan $(g\circ f)(a)$ karena menggunakan fungsi yang sama. Hitung kedua urutan secara terpisah dan bandingkan hasilnya.</p>
<p><strong>Catatan:</strong> Pilih bilangan input yang membuat setiap tahap mudah diperiksa tanpa mengubah urutan fungsi.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa nilai komposisi dengan menghitung keluaran fungsi bagian dalam dan luar secara terpisah. Pembaca dapat mencocokkan hasil numerik dengan bentuk komposisi yang dievaluasi langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan nilai antara sebelum menghitung keluaran akhir.</li>
<li>Penggunaan bentuk aljabar komposisi untuk menguji hasil numerik.</li>
<li>Pengecekan domain pada setiap tahap evaluasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesamaan $(f\circ g)(a)=f(g(a))$ memungkinkan pemeriksaan nilai melalui dua cara yang setara: evaluasi bertahap atau evaluasi bentuk komposisi yang telah disederhanakan. Nilai hanya sah jika $a$ berada dalam domain $g$ dan $g(a)$ berada dalam domain $f$; penyebut fungsi rasional tidak boleh nol, dan invers tidak diperlukan untuk pemeriksaan ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $u=g(a)$, lalu $v=f(u)$. Sebagai pemeriksaan, sederhanakan $f(g(x))$ terlebih dahulu jika memungkinkan, kemudian masukkan $x=a$ dan pastikan hasilnya sama dengan $v$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(t)=t^2-1$ dan $g(x)=2x+1$. Untuk $x=3$, $g(3)=7$, sehingga $f(7)=7^2-1=48$. Pemeriksaan aljabar memberi $f(g(x))=(2x+1)^2-1$; pada $x=3$, nilainya $7^2-1=48$. Kedua cara cocok.</li>
<li><strong>Latihan 1:</strong> Untuk $f(t)=5t+2$ dan $g(x)=x-1$, hitung serta periksa $(f\circ g)(4)$. <strong>Kunci:</strong> Bertahap: $g(4)=3$, lalu $f(3)=17$. Bentuk komposisinya $5(x-1)+2=5x-3$; pada $x=4$ hasilnya $17$.</li>
<li><strong>Latihan 2:</strong> Untuk $f(t)=t^2+1$ dan $g(x)=3x$, hitung serta periksa $(f\circ g)(2)$. <strong>Kunci:</strong> Bertahap: $g(2)=6$, lalu $f(6)=37$. Bentuk komposisinya $(3x)^2+1=9x^2+1$; pada $x=2$ hasilnya $37$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan hasil memanfaatkan substitusi bertahap dari subbab A dan membantu menguji rumus pada subbab E; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang hanya mengulang perhitungan yang sama sehingga kesalahan awal tidak terdeteksi. Bandingkan evaluasi bertahap dengan bentuk komposisi yang disederhanakan, lalu cek nilai antara dan domainnya.</p>
<p><strong>Catatan:</strong> Pemeriksaan independen lebih berguna daripada sekadar menyalin kembali baris hitungan sebelumnya.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan hasil komposisi dengan mencantumkan nilai input dan keluaran akhirnya secara tepat. Pembaca dapat menjelaskan dari urutan fungsi mana hasil tersebut diperoleh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Merangkum nilai antara dan nilai akhir setelah evaluasi.</li>
<li>Menghubungkan notasi $f\circ g$ dengan tindakan menerapkan $g$ lebih dahulu.</li>
<li>Membedakan kesimpulan untuk $f\circ g$ dan $g\circ f$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika perhitungan menghasilkan $g(a)=b$ dan $f(b)=c$, kesimpulan yang tepat adalah $(f\circ g)(a)=c$. Pernyataan ini sah jika $a$ termasuk domain $g$ dan $b$ termasuk domain $f$; bijektivitas hanya diperlukan untuk menjamin adanya invers dua sisi, bukan untuk menyimpulkan nilai komposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun kesimpulan dengan urutan: nyatakan nilai fungsi bagian dalam, nyatakan penerapan fungsi luar pada nilai itu, lalu tulis hasil dalam notasi komposisi. Untuk membandingkan urutan, ulangi langkah tersebut secara terpisah untuk komposisi yang dibalik.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(t)=t+2$ dan $g(x)=3x$. Pada $x=4$, $g(4)=12$ dan $f(12)=14$, sehingga $(f\circ g)(4)=14$. Dalam urutan sebaliknya, $f(4)=6$ dan $g(6)=18$, sehingga $(g\circ f)(4)=18$; kedua kesimpulan berbeda.</li>
<li><strong>Latihan 1:</strong> Jika $f(t)=2t$ dan $g(x)=x+3$, simpulkan nilai $(f\circ g)(5)$. <strong>Kunci:</strong> $g(5)=8$, lalu $f(8)=16$, jadi $(f\circ g)(5)=16$.</li>
<li><strong>Latihan 2:</strong> Jika $f(t)=t-4$ dan $g(x)=2x+1$, simpulkan nilai $(g\circ f)(7)$. <strong>Kunci:</strong> $f(7)=3$, lalu $g(3)=7$, jadi $(g\circ f)(7)=7$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Kesimpulan yang menyebutkan urutan fungsi menyiapkan pembaca untuk menuliskan bentuk umum komposisi pada subbab E; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menuliskan hasil akhir tanpa menyatakan urutan fungsi yang digunakan. Cantumkan notasi komposisi dan nilai input agar kesimpulan tidak ambigu.</p>
<p><strong>Catatan:</strong> Sebutkan nilai antara saat diperlukan untuk memperlihatkan alasan di balik hasil akhir.</p>
</details>
<details><summary><h3>E. Menuliskan rumus akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun rumus fungsi komposisi dari dua rumus fungsi yang diberikan. Pembaca dapat menentukan domain komposisi dengan mempertimbangkan domain kedua fungsi yang terlibat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengganti variabel input fungsi luar dengan seluruh rumus fungsi dalam.</li>
<li>Menyederhanakan bentuk aljabar hasil substitusi tanpa mengubah nilainya.</li>
<li>Menentukan syarat domain komposisi dari domain fungsi dalam dan luar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f(t)$ dan $g(x)$ adalah rumus dua fungsi, rumus komposisinya diperoleh dengan menuliskan $(f\circ g)(x)=f(g(x))$. Domain komposisi terdiri atas semua $x$ dalam domain $g$ yang memenuhi $g(x)$ berada dalam domain $f$; untuk fungsi rasional, penyebut pada setiap tahap tidak boleh nol, sedangkan keberadaan invers memerlukan syarat tersendiri dan tidak diperlukan untuk menyusun komposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti setiap kemunculan input pada rumus $f$ dengan seluruh ekspresi $g(x)$, beri tanda kurung jika diperlukan, lalu sederhanakan. Periksa kembali batas domain yang berasal dari $g$ dan dari syarat agar keluaran $g(x)$ dapat dimasukkan ke $f$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(t)=2t-1$ dan $g(x)=x^2+3$, dengan domain keduanya bilangan real. Substitusi memberikan $(f\circ g)(x)=2(x^2+3)-1=2x^2+5$. Karena kedua fungsi terdefinisi untuk semua bilangan real, domain komposisi juga $\mathbb{R}$.</li>
<li><strong>Latihan 1:</strong> Jika $f(t)=4t+3$ dan $g(x)=x^2-2$, tuliskan rumus $(f\circ g)(x)$. <strong>Kunci:</strong> $f(g(x))=4(x^2-2)+3=4x^2-5$; domainnya $\mathbb{R}$.</li>
<li><strong>Latihan 2:</strong> Jika $f(t)=\frac{1}{t-1}$ dan $g(x)=x+2$, tentukan rumus dan domain $(f\circ g)(x)$. <strong>Kunci:</strong> $f(g(x))=\frac{1}{(x+2)-1}=\frac{1}{x+1}$. Syarat penyebut tidak nol memberi $x\ne -1$, sehingga domainnya $\mathbb{R}\setminus\{-1\}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Rumus komposisi merangkum evaluasi bertahap pada subbab A dan dapat digunakan untuk pemeriksaan pada subbab C; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering hanya mengganti sebagian rumus fungsi luar atau menghilangkan tanda kurung sehingga tanda operasi berubah. Masukkan seluruh ekspresi fungsi dalam ke setiap input fungsi luar, lalu sederhanakan baris demi baris.</p>
<p><strong>Catatan:</strong> Tulis domain akhir bersama rumus, terutama jika terdapat penyebut atau syarat input tertentu.</p>
</details>
</details>

<details><summary><h2>Bab 4: Sifat komposisi tidak komutatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan melalui perhitungan bahwa menukar urutan dua fungsi dapat mengubah hasil komposisinya.</p>

<details><summary><h3>A. Contoh dua urutan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai $(f \circ g)(x)$ dan $(g \circ f)(x)$ untuk dua fungsi yang diberikan. Pembaca dapat menunjukkan dengan satu nilai masukan apakah kedua urutan menghasilkan nilai yang berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna urutan penerapan fungsi pada komposisi.</li>
<li>Perhitungan komposisi untuk fungsi linear sederhana.</li>
<li>Contoh numerik yang membuktikan bahwa urutan dapat mengubah hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f$ dan $g$, komposisi $(f \circ g)(x)=f(g(x))$ berarti $g$ diterapkan lebih dahulu, kemudian hasilnya menjadi masukan bagi $f$. Komposisi terdefinisi pada masukan $x$ jika $x$ berada dalam domain $g$ dan $g(x)$ berada dalam domain $f$; jika keduanya fungsi dari $\mathbb{R}$ ke $\mathbb{R}$, syarat ini berlaku untuk setiap $x \in \mathbb{R}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan dua urutan, hitung $(f \circ g)(x)=f(g(x))$ dan $(g \circ f)(x)=g(f(x))$ secara terpisah. Substitusikan hasil fungsi bagian dalam ke fungsi bagian luar, lalu bandingkan hasil pada masukan yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+3$ dan $g(x)=x-4$. Untuk $x=11$, diperoleh $(f \circ g)(11)=f(11-4)=f(7)=2(7)+3=17$, sedangkan $(g \circ f)(11)=g(2(11)+3)=g(25)=25-4=21$. Karena $17 \ne 21$, kedua urutan memberikan hasil berbeda.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=3x-2$ dan $g(x)=x+5$. Hitung kedua komposisi pada $x=4$. <strong>Kunci:</strong> $(f \circ g)(4)=f(9)=27-2=25$ dan $(g \circ f)(4)=g(10)=15$; hasilnya berbeda.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x+7$ dan $g(x)=2x$. Hitung kedua komposisi pada $x=6$. <strong>Kunci:</strong> $(f \circ g)(6)=f(12)=19$ dan $(g \circ f)(6)=g(13)=26$; hasilnya berbeda.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Contoh dua urutan menjadi dasar untuk menilai kesamaan fungsi pada subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang membaca $(f \circ g)(x)$ sebagai menerapkan $f$ lebih dahulu. Tulis ekspansi $f(g(x))$ sebelum menghitung agar urutan penerapan terlihat jelas.</p>
<p><strong>Catatan:</strong> Gunakan masukan yang sama saat membandingkan dua urutan agar perbedaan hasil dapat ditelusuri pada urutan fungsi.</p>
</details>

<details><summary><h3>B. Membandingkan hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun bentuk aljabar $(f \circ g)(x)$ dan $(g \circ f)(x)$ untuk fungsi linear yang diberikan. Pembaca dapat menentukan apakah keduanya sama pada seluruh domain dengan membandingkan bentuk hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengembangkan komposisi dua fungsi linear secara simbolis.</li>
<li>Membandingkan koefisien dan konstanta pada dua hasil.</li>
<li>Membedakan kesamaan pada satu masukan dari kesamaan sebagai fungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua fungsi $F$ dan $G$ sama jika memiliki domain yang sama dan $F(x)=G(x)$ untuk setiap masukan dalam domain tersebut. Jika $f(x)=ax+b$ dan $g(x)=cx+d$ pada $\mathbb{R}$, maka $(f \circ g)(x)=acx+ad+b$ dan $(g \circ f)(x)=acx+bc+d$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan $g(x)$ ke rumus $f$ untuk memperoleh $f(g(x))$, lalu substitusikan $f(x)$ ke rumus $g$ untuk memperoleh $g(f(x))$. Sederhanakan masing-masing bentuk dan bandingkan koefisien serta konstantanya; jika berbeda, kedua fungsi komposisi tidak sama pada seluruh domain.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=3x+2$ dan $g(x)=2x-1$. Diperoleh $(f \circ g)(x)=3(2x-1)+2=6x-1$, sedangkan $(g \circ f)(x)=2(3x+2)-1=6x+3$. Kedua bentuk berbeda pada konstanta, sehingga komposisinya tidak sama. Sebagai pemeriksaan, pada $x=5$ hasilnya masing-masing $29$ dan $33$.</li>
<li><strong>Latihan 1:</strong> Ambil $f(x)=4x-3$ dan $g(x)=x+2$. Tentukan kedua bentuk komposisi. <strong>Kunci:</strong> $(f \circ g)(x)=4(x+2)-3=4x+5$; $(g \circ f)(x)=(4x-3)+2=4x-1$. Bentuknya berbeda.</li>
<li><strong>Latihan 2:</strong> Ambil $f(x)=2x+1$ dan $g(x)=3x+4$. Tentukan kedua bentuk komposisi. <strong>Kunci:</strong> $(f \circ g)(x)=2(3x+4)+1=6x+9$; $(g \circ f)(x)=3(2x+1)+4=6x+7$. Bentuknya berbeda.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Perbandingan bentuk simbolis memperkuat pemeriksaan nilai numerik pada subbab A; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menyimpulkan dua fungsi sama hanya karena nilainya cocok pada satu masukan. Periksa bentuk pada seluruh domain, bukan hanya satu nilai uji.</p>
<p><strong>Catatan:</strong> Perbandingan koefisien dan konstanta memberi bukti langsung ketika kedua komposisi berupa fungsi linear.</p>
</details>

<details><summary><h3>C. Memeriksa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa hasil komposisi dengan substitusi balik dan satu nilai uji yang berada dalam domain. Pembaca dapat membedakan kesalahan urutan pengerjaan dari kesalahan hitung aritmetika.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan komposisi menggunakan bentuk fungsi bagian dalam.</li>
<li>Pengujian hasil pada masukan yang sama.</li>
<li>Penggunaan domain untuk memastikan substitusi sah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f$ dan $g$ terdefinisi pada domain yang sesuai, maka $f(g(x))$ hanya sah apabila $x \in \operatorname{Dom}(g)$ dan $g(x) \in \operatorname{Dom}(f)$. Nilai uji dapat menemukan ketidaksesuaian hasil, tetapi untuk membuktikan dua fungsi sama, kesamaan perlu berlaku pada setiap masukan dalam domain bersama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa hasil dengan dua cara: susun dahulu bentuk simbolis $f(g(x))$ dan substitusikan nilai uji sesudahnya; kemudian hitung langsung dari dalam ke luar, yaitu $g(x)$ lalu $f(g(x))$. Bandingkan kedua hasil dan pastikan setiap masukan memenuhi syarat domain.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x^2+1$ dan $g(x)=x-3$, keduanya berdomain $\mathbb{R}$. Secara simbolis, $(f \circ g)(x)=(x-3)^2+1$. Untuk $x=5$, bentuk ini memberi $(5-3)^2+1=4+1=5$. Pemeriksaan langsung memberi $g(5)=2$, lalu $f(2)=2^2+1=5$, sehingga hasilnya cocok.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=2x^2$ dan $g(x)=x+1$, keduanya berdomain $\mathbb{R}$. Periksa $(f \circ g)(3)$. <strong>Kunci:</strong> $(f \circ g)(x)=2(x+1)^2$, sehingga $(f \circ g)(3)=2(4)^2=32$. Langsung: $g(3)=4$ dan $f(4)=2(16)=32$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x+6$ dan $g(x)=x^2$, keduanya berdomain $\mathbb{R}$. Periksa $(g \circ f)(2)$. <strong>Kunci:</strong> $(g \circ f)(x)=(x+6)^2$, sehingga $(g \circ f)(2)=8^2=64$. Langsung: $f(2)=8$ dan $g(8)=64$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan dengan substitusi dan nilai uji membantu menguji perhitungan sebelum menarik kesimpulan pada subbab D; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat memperoleh hasil komposisi yang tidak terdefinisi karena mengabaikan domain fungsi bagian luar. Sebelum menghitung, pastikan keluaran fungsi bagian dalam termasuk domain fungsi berikutnya.</p>
<p><strong>Catatan:</strong> Pemeriksaan langsung dari dalam ke luar merupakan cara cepat untuk menemukan kesalahan substitusi.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyimpulkan bahwa komposisi fungsi pada umumnya tidak komutatif dengan memberikan pasangan fungsi dan hasil yang berbeda. Pembaca dapat menyebutkan syarat yang diperlukan untuk menyatakan komutativitas bagi pasangan fungsi tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna pernyataan umum bahwa komposisi tidak selalu komutatif.</li>
<li>Peran contoh tandingan dalam membantah klaim universal.</li>
<li>Kemungkinan khusus ketika dua urutan kebetulan menghasilkan fungsi yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi bersifat komutatif untuk pasangan $f$ dan $g$ pada domain yang ditinjau jika $f \circ g=g \circ f$, yakni nilai keduanya sama untuk setiap masukan yang sah. Secara umum, kesamaan itu tidak dijamin; fungsi dan domain harus diperiksa, dan komposisi pada kedua urutan harus terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membantah klaim bahwa $f \circ g=g \circ f$ selalu berlaku, berikan satu pasangan fungsi serta satu masukan sah $x$ sehingga $f(g(x)) \ne g(f(x))$. Untuk memastikan komutativitas bagi pasangan tertentu, buktikan kesamaan kedua komposisi untuk setiap masukan dalam domain bersama yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=x+1$ dan $g(x)=2x$, dengan domain $\mathbb{R}$. Untuk setiap $x$, $(f \circ g)(x)=f(2x)=2x+1$, sedangkan $(g \circ f)(x)=g(x+1)=2x+2$. Pada $x=11$, hasilnya $23$ dan $24$. Satu masukan ini cukup menjadi contoh tandingan terhadap klaim bahwa komposisi selalu komutatif.</li>
<li><strong>Latihan 1:</strong> Gunakan $f(x)=x-2$ dan $g(x)=3x$ pada $\mathbb{R}$ untuk membantah klaim bahwa kedua urutan selalu sama. <strong>Kunci:</strong> Pada $x=4$, $(f \circ g)(4)=f(12)=10$, sedangkan $(g \circ f)(4)=g(2)=6$. Karena $10 \ne 6$, pasangan ini tidak komutatif.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x+5$ dan $g(x)=x$ pada $\mathbb{R}$. Tentukan apakah kedua urutan komposisi sama. <strong>Kunci:</strong> $(f \circ g)(x)=f(x)=x+5$ dan $(g \circ f)(x)=g(x+5)=x+5$. Jadi, kedua fungsi komposisi sama untuk setiap $x \in \mathbb{R}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Contoh tandingan merangkum perhitungan dua urutan pada subbab A dan B; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mengubah pernyataan “tidak selalu komutatif” menjadi “tidak pernah komutatif”. Periksa pasangan fungsi yang diberikan karena fungsi tertentu, seperti fungsi identitas pada contoh latihan, dapat menghasilkan komposisi yang sama.</p>
<p><strong>Catatan:</strong> Nyatakan kesimpulan dengan tepat: urutan komposisi tidak dapat ditukar secara umum, tetapi pasangan tertentu bisa saja komutatif.</p>
</details>

<details><summary><h3>E. Latihan menghitung komposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung dua bentuk komposisi dari pasangan fungsi yang diberikan dan menyederhanakan hasilnya. Pembaca dapat menentukan domain hasil komposisi ketika salah satu fungsi memiliki penyebut yang dapat bernilai nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi fungsi bagian dalam ke fungsi bagian luar.</li>
<li>Penyederhanaan hasil komposisi dengan memperhatikan urutan.</li>
<li>Pengecekan domain, termasuk larangan pembagian dengan nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $(f \circ g)(x)=f(g(x))$ memiliki domain berupa semua $x$ dalam domain $g$ yang memenuhi $g(x) \in \operatorname{Dom}(f)$. Jika suatu rumus fungsi memiliki penyebut, semua masukan yang membuat penyebut nol harus dikeluarkan dari domain fungsi tersebut dan diperhitungkan dalam domain komposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperoleh $f \circ g$, ganti setiap kemunculan variabel pada $f$ dengan seluruh ekspresi $g(x)$, lalu sederhanakan. Tentukan domain dengan menerapkan syarat domain $g$ terlebih dahulu, kemudian pastikan keluaran $g(x)$ memenuhi syarat domain $f$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=\dfrac{1}{x-2}$ dengan domain $\mathbb{R}\setminus\{2\}$ dan $g(x)=x+3$ dengan domain $\mathbb{R}$. Maka $(f \circ g)(x)=\dfrac{1}{(x+3)-2}=\dfrac{1}{x+1}$. Syaratnya $g(x) \ne 2$, sehingga $x+3 \ne 2$ atau $x \ne -1$; domain $f \circ g$ adalah $\mathbb{R}\setminus\{-1\}$. Untuk $x=1$, nilainya $1/(1+1)=1/2$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x^2-1$ dan $g(x)=x+2$, keduanya berdomain $\mathbb{R}$. Tentukan $(f \circ g)(x)$ dan nilainya pada $x=3$. <strong>Kunci:</strong> $(f \circ g)(x)=(x+2)^2-1=x^2+4x+3$. Pada $x=3$, nilainya $9+12+3=24$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=\dfrac{1}{x}$ dengan domain $\mathbb{R}\setminus\{0\}$ dan $g(x)=x-4$ dengan domain $\mathbb{R}$. Tentukan $(f \circ g)(x)$ beserta domainnya. <strong>Kunci:</strong> $(f \circ g)(x)=\dfrac{1}{x-4}$. Syarat $g(x)\ne0$ memberi $x\ne4$, sehingga domainnya $\mathbb{R}\setminus\{4\}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Latihan ini menerapkan definisi komposisi sekaligus syarat domain yang diperlukan sebelum membandingkan urutan; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menyederhanakan pecahan lalu melupakan nilai masukan yang membuat penyebut awal nol. Catat syarat penyebut sebelum menyederhanakan rumus komposisi.</p>
<p><strong>Catatan:</strong> Domain komposisi ditentukan oleh syarat fungsi yang diterapkan pada setiap tahap, bukan hanya oleh bentuk akhir yang telah disederhanakan.</p>
</details>

<details><summary><h3>F. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali fungsi yang harus diterapkan lebih dahulu dari notasi komposisi dan menyusun langkah hitung yang tepat. Pembaca dapat menemukan serta memperbaiki kesalahan ketika urutan fungsi tertukar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi di sebelah kanan notasi komposisi diterapkan lebih dahulu.</li>
<li>Perbedaan antara $(f \circ g)(x)$ dan $(g \circ f)(x)$.</li>
<li>Pemeriksaan hasil dengan urutan kerja dari dalam ke luar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam $(f \circ g)(x)=f(g(x))$, fungsi $g$ bekerja lebih dahulu karena menjadi masukan bagi $f$. Bentuk $(g \circ f)(x)=g(f(x))$ membalik urutan itu; kedua ekspresi memerlukan masukan yang sah pada fungsi bagian dalam dan keluaran yang termasuk domain fungsi bagian luar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis ulang komposisi dengan tanda kurung, misalnya $(f \circ g)(x)=f(g(x))$. Hitung bagian terdalam terlebih dahulu, masukkan hasilnya ke fungsi berikutnya, lalu substitusikan nilai tertentu sebagai pemeriksaan tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+4$ dan $g(x)=3x-2$, dengan domain $\mathbb{R}$. Untuk $(f \circ g)(6)$, kerjakan $g$ dahulu: $g(6)=18-2=16$, lalu $f(16)=20$. Untuk $(g \circ f)(6)$, kerjakan $f$ dahulu: $f(6)=10$, lalu $g(10)=30-2=28$. Urutan yang berbeda menghasilkan $20$ dan $28$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=2x-1$ dan $g(x)=x+8$, keduanya berdomain $\mathbb{R}$. Hitung $(f \circ g)(3)$. <strong>Kunci:</strong> Kerjakan $g$ dahulu: $g(3)=11$. Lalu $f(11)=2(11)-1=21$.</li>
<li><strong>Latihan 2:</strong> Dengan fungsi yang sama, hitung $(g \circ f)(3)$. <strong>Kunci:</strong> Kerjakan $f$ dahulu: $f(3)=5$. Lalu $g(5)=5+8=13$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan urutan ini menguatkan cara membaca notasi komposisi yang digunakan dalam seluruh bab; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.9.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering memulai dari fungsi yang tertulis di sebelah kiri tanda komposisi, sehingga menghasilkan komposisi dengan urutan terbalik. Ubah notasi menjadi bentuk bertanda kurung, seperti $f(g(x))$, sebelum melakukan substitusi.</p>
<p><strong>Catatan:</strong> Membaca dari fungsi paling dalam ke fungsi paling luar membantu menjaga urutan hitung tetap konsisten.</p>
</details>
</details>

<details><summary><h2>Bab 5: Sifat asosiatif komposisi</h2></summary>
<p><strong>Catatan:</strong> Sifat asosiatif memungkinkan pengelompokan tiga fungsi diubah tanpa mengubah urutan fungsi maupun hasil komposisinya.</p>
<details><summary><h3>A. Tiga fungsi</h3></summary>
<p><strong>Brief:</strong> Memahami syarat dan arti pengelompokan komposisi tiga fungsi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan komposisi tiga fungsi dengan notasi yang tepat. Pembaca dapat menjelaskan kesamaan hasil antara dua pengelompokan komposisi jika domain dan kodomainnya sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna komposisi tiga fungsi sebagai penerapan fungsi secara berurutan.</li>
<li>Perbedaan tanda kurung pada \((f\circ g)\circ h\) dan \(f\circ(g\circ h)\).</li>
<li>Syarat kompatibilitas domain dan kodomain agar komposisi terdefinisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi \(f\circ g\) didefinisikan dengan \((f\circ g)(x)=f(g(x))\) untuk setiap \(x\) yang berada di domain \(g\) dan memenuhi \(g(x)\in\operatorname{Dom}(f)\). Jika \(h:X\to Y\), \(g:Y\to Z\), dan \(f:Z\to W\), maka \((f\circ g)\circ h\) dan \(f\circ(g\circ h)\) sama-sama terdefinisi pada \(X\); tidak diperlukan syarat bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung dari fungsi yang paling dekat dengan masukan: \((f\circ g)\circ h\) pada \(x\) berarti menghitung \(h(x)\), lalu \(g(h(x))\), kemudian \(f(g(h(x)))\). Untuk \(f\circ(g\circ h)\), urutan penerapan fungsi pada \(x\) tetap sama, yaitu \(h\), lalu \(g\), lalu \(f\).</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan \(h(x)=x^2\), \(g(x)=x-3\), dan \(f(x)=2x+1\), semuanya berdomain dan berkodomain \(\mathbb{R}\). Maka \((g\circ h)(x)=x^2-3\), sehingga \((f\circ(g\circ h))(x)=2(x^2-3)+1=2x^2-5\). Di sisi lain, \((f\circ g)(u)=2(u-3)+1=2u-5\), sehingga \(((f\circ g)\circ h)(x)=2x^2-5\); kedua pengelompokan menghasilkan fungsi yang sama.</li>
<li><strong>Latihan 1:</strong> Untuk \(h(x)=x+2\), \(g(x)=3x\), dan \(f(x)=x-4\), hitung kedua pengelompokan. <strong>Kunci:</strong> \(g(h(x))=3x+6\), lalu \(f(g(h(x)))=3x+2\). Sementara itu, \((f\circ g)(u)=3u-4\), sehingga \(((f\circ g)\circ h)(x)=3(x+2)-4=3x+2\).</li>
<li><strong>Latihan 2:</strong> Untuk \(h(x)=x-1\), \(g(x)=x^2\), dan \(f(x)=x+5\), tentukan fungsi hasil komposisi. <strong>Kunci:</strong> \(f(g(h(x)))=f((x-1)^2)=(x-1)^2+5=x^2-2x+6\); pengelompokan \((f\circ g)\circ h\) memberikan hasil yang sama.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Konsep ini menjadi dasar untuk menghitung dan memeriksa komposisi pada subbab B dan C; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang membaca \(f\circ g\) sebagai “kerjakan \(f\), lalu \(g\)”, padahal \(g\) diterapkan lebih dahulu pada masukan. Tuliskan nilai antara \(h(x)\), \(g(h(x))\), dan \(f(g(h(x)))\) untuk menjaga urutan tersebut.</p>
<p><strong>Catatan:</strong> Gunakan fungsi dengan domain dan kodomain yang jelas saat memperkenalkan sifat asosiatif.</p>
</details>
<details><summary><h3>B. Contoh hitung</h3></summary>
<p><strong>Brief:</strong> Mengembangkan komposisi tiga fungsi melalui substitusi yang dapat ditelusuri.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung \((f\circ g)\circ h\) dan \(f\circ(g\circ h)\) untuk fungsi polinomial sederhana. Pembaca dapat menunjukkan bahwa kedua hasil identik dengan menuliskan langkah substitusi secara lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi keluaran satu fungsi ke dalam fungsi berikutnya.</li>
<li>Penggunaan variabel sementara untuk menghitung \(f\circ g\).</li>
<li>Penyederhanaan hasil tanpa mengubah urutan penerapan fungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi \(h:X\to Y\), \(g:Y\to Z\), dan \(f:Z\to W\), berlaku \(((f\circ g)\circ h)(x)=f(g(h(x)))\) dan \((f\circ(g\circ h))(x)=f(g(h(x)))\). Jika fungsi berupa polinomial dengan domain \(\mathbb{R}\), semua masukan riil diperbolehkan dan tidak ada penyebut yang perlu diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pengelompokan kiri, cari dahulu \((f\circ g)(u)=f(g(u))\), lalu ganti \(u\) dengan \(h(x)\). Untuk pengelompokan kanan, cari \(g(h(x))\), lalu substitusikan hasilnya ke \(f\); sederhanakan kedua bentuk untuk membandingkannya.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil \(h(x)=x+4\), \(g(x)=x^2+1\), dan \(f(x)=3x-2\), dengan domain \(\mathbb{R}\). Pengelompokan kanan memberi \(g(h(x))=(x+4)^2+1\), sehingga \(f(g(h(x)))=3((x+4)^2+1)-2=3(x+4)^2+1\). Pengelompokan kiri memberi \((f\circ g)(u)=3(u^2+1)-2=3u^2+1\), sehingga \(((f\circ g)\circ h)(x)=3(x+4)^2+1\). Untuk \(x=1\), kedua bentuk bernilai \(3(5)^2+1=76\).</li>
<li><strong>Latihan 1:</strong> Ambil \(h(x)=x-2\), \(g(x)=2x+1\), dan \(f(x)=x^2\). Hitung komposisi tiga fungsi. <strong>Kunci:</strong> \(g(h(x))=2(x-2)+1=2x-3\), maka \(f(g(h(x)))=(2x-3)^2=4x^2-12x+9\); pengelompokan kiri memberi hasil yang sama.</li>
<li><strong>Latihan 2:</strong> Ambil \(h(x)=2x\), \(g(x)=x+3\), dan \(f(x)=x^2-1\). Tentukan hasil komposisi. <strong>Kunci:</strong> \(g(h(x))=2x+3\), sehingga \(f(g(h(x)))=(2x+3)^2-1=4x^2+12x+8\); menghitung \(f\circ g\) lebih dahulu lalu memasukkan \(2x\) juga menghasilkan bentuk tersebut.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Perhitungan eksplisit ini menerapkan notasi tiga fungsi dari subbab A dan menyiapkan pemeriksaan hasil di subbab C; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat keliru dengan hanya mengganti \(x\) pada fungsi terluar tanpa mempertahankan seluruh ekspresi fungsi dalam. Gunakan tanda kurung saat memasukkan keluaran fungsi, terutama ketika keluaran itu berupa kuadrat atau ekspresi majemuk.</p>
<p><strong>Catatan:</strong> Contoh dengan polinomial memudahkan fokus pada urutan substitusi tanpa kendala domain tambahan.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa kesamaan dua bentuk komposisi melalui identitas fungsi dan uji nilai.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa kesamaan hasil komposisi dengan menyederhanakan kedua bentuk aljabar. Pembaca dapat menggunakan nilai masukan tertentu sebagai pemeriksaan hitung, sekaligus menjelaskan mengapa satu uji nilai saja belum membuktikan kesamaan fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membandingkan bentuk \(f(g(h(x)))\) dari kedua pengelompokan.</li>
<li>Menguji hasil pada masukan yang memenuhi domain.</li>
<li>Membedakan pemeriksaan numerik dari pembuktian kesamaan fungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua fungsi \(F\) dan \(G\) sama jika domainnya sama dan \(F(x)=G(x)\) untuk setiap \(x\) pada domain tersebut. Kesamaan \((f\circ g)\circ h=f\circ(g\circ h)\) diperiksa dengan menunjukkan bahwa keduanya bernilai \(f(g(h(x)))\) untuk setiap \(x\) yang diperbolehkan; uji beberapa nilai hanya membantu menemukan kesalahan hitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kedua pengelompokan sebagai ekspresi fungsi dari \(x\), sederhanakan, lalu bandingkan domain dan hasilnya. Sebagai pemeriksaan tambahan, substitusikan satu atau lebih nilai domain ke kedua bentuk dan pastikan nilainya cocok.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan \(h(x)=x-1\), \(g(x)=2x+3\), dan \(f(x)=x^2\), semuanya berdomain \(\mathbb{R}\). Dari pengelompokan kanan, \(g(h(x))=2(x-1)+3=2x+1\), sehingga \(f(g(h(x)))=(2x+1)^2=4x^2+4x+1\). Dari pengelompokan kiri, \((f\circ g)(u)=(2u+3)^2\), sehingga \(((f\circ g)\circ h)(x)=(2(x-1)+3)^2=(2x+1)^2\). Pada \(x=2\), kedua bentuk bernilai \(25\); kesamaan untuk semua \(x\) dibuktikan oleh penyederhanaan, bukan oleh uji nilai itu saja.</li>
<li><strong>Latihan 1:</strong> Untuk \(h(x)=x+1\), \(g(x)=x-2\), dan \(f(x)=3x\), periksa kedua pengelompokan. <strong>Kunci:</strong> \(f(g(h(x)))=3((x+1)-2)=3x-3\). Pengelompokan kiri menghasilkan \((f\circ g)(u)=3(u-2)\), lalu \(3((x+1)-2)=3x-3\); pada \(x=4\), keduanya bernilai \(9\).</li>
<li><strong>Latihan 2:</strong> Untuk \(h(x)=x^2\), \(g(x)=x+1\), dan \(f(x)=2x-5\), periksa hasil serta nilainya pada \(x=3\). <strong>Kunci:</strong> \(f(g(h(x)))=2(x^2+1)-5=2x^2-3\). Pengelompokan kiri memberi \((f\circ g)(u)=2(u+1)-5=2u-3\), lalu \(2x^2-3\); pada \(x=3\), nilainya \(15\) pada kedua bentuk.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan identitas fungsi menguatkan perhitungan pada subbab B dan mendukung simpulan umum pada subbab D; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menganggap hasil yang cocok pada satu nilai sudah membuktikan dua fungsi sama. Sederhanakan ekspresi untuk semua \(x\) pada domain, lalu gunakan uji nilai hanya sebagai pemeriksaan tambahan.</p>
<p><strong>Catatan:</strong> Pemeriksaan domain harus dilakukan sebelum menyatakan dua fungsi memiliki hasil yang sama.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merumuskan sifat asosiatif sebagai kesamaan fungsi dengan syarat keterdefinisian yang tepat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan sifat asosiatif komposisi menggunakan notasi simbolik yang benar. Pembaca dapat menjelaskan bahwa perubahan pengelompokan tidak mengubah urutan penerapan fungsi dan tidak memerlukan fungsi-fungsi tersebut bijektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan \((f\circ g)\circ h=f\circ(g\circ h)\).</li>
<li>Kesamaan keluaran untuk setiap masukan pada domain bersama.</li>
<li>Perbedaan sifat asosiatif dari pertukaran urutan fungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi bersifat asosiatif: untuk fungsi yang komposisinya terdefinisi, \((f\circ g)\circ h=f\circ(g\circ h)\). Jika \(h:X\to Y\), \(g:Y\to Z\), dan \(f:Z\to W\), kedua sisi merupakan fungsi dari \(X\) ke \(W\), dan pada setiap \(x\in X\) nilainya \(f(g(h(x)))\); tidak ada syarat bijektif maupun penyebut yang perlu diperiksa kecuali fungsi yang dipilih memang melibatkan pembagian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyimpulkan sifat tersebut, ambil sembarang \(x\) pada domain bersama, lalu hitung \(((f\circ g)\circ h)(x)= (f\circ g)(h(x))=f(g(h(x)))\) dan \((f\circ(g\circ h))(x)=f((g\circ h)(x))=f(g(h(x)))\). Karena hasilnya sama untuk setiap \(x\), kedua fungsi sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan \(h(x)=x+2\), \(g(x)=x^2\), dan \(f(x)=x-1\), semuanya berdomain \(\mathbb{R}\). Untuk setiap \(x\), \(((f\circ g)\circ h)(x)=(f\circ g)(x+2)=(x+2)^2-1=x^2+4x+3\). Sementara itu, \((f\circ(g\circ h))(x)=f((x+2)^2)=(x+2)^2-1=x^2+4x+3\), sehingga kedua fungsi sama pada seluruh \(\mathbb{R}\).</li>
<li><strong>Latihan 1:</strong> Nyatakan dan periksa sifat asosiatif untuk \(h(x)=2x\), \(g(x)=x+1\), dan \(f(x)=x^2\). <strong>Kunci:</strong> Kedua pengelompokan bernilai \(f(g(h(x)))=(2x+1)^2=4x^2+4x+1\) untuk setiap \(x\in\mathbb{R}\), jadi hasilnya sama.</li>
<li><strong>Latihan 2:</strong> Untuk \(h(x)=x-3\), \(g(x)=x^2\), dan \(f(x)=2x+4\), tentukan hasil komposisi dan simpulkan kesamaannya. <strong>Kunci:</strong> Kedua pengelompokan bernilai \(2(x-3)^2+4=2x^2-12x+22\) untuk setiap \(x\in\mathbb{R}\), sehingga kedua fungsi sama.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Simpulan formal ini merangkum verifikasi di subbab C dan menjadi landasan untuk membahas urutan pengerjaan pada subbab E; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat mengira sifat asosiatif berarti \(f\circ g=g\circ f\), padahal sifat ini hanya mengubah pengelompokan tiga fungsi. Pertahankan urutan \(h\), \(g\), lalu \(f\) saat menulis kedua sisi.</p>
<p><strong>Catatan:</strong> Tekankan kesamaan fungsi pada semua masukan yang sah, bukan sekadar kesamaan satu nilai.</p>
</details>
<details><summary><h3>E. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong> Memastikan bahwa sifat asosiatif tidak mengizinkan perubahan urutan fungsi dalam komposisi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan perubahan pengelompokan dari perubahan urutan fungsi. Pembaca dapat menghitung \(f\circ g\) dan \(g\circ f\) untuk menunjukkan bahwa keduanya umumnya tidak sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan penerapan fungsi dari masukan ke keluaran.</li>
<li>Perbedaan komposisi asosiatif dan komutatif.</li>
<li>Pemeriksaan domain saat membandingkan dua urutan fungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi \(f\circ g\) berarti \(f(g(x))\), sehingga \(g\) diterapkan lebih dahulu dan \(f\) sesudahnya. Sifat asosiatif menyatakan \((f\circ g)\circ h=f\circ(g\circ h)\), bukan \(f\circ g=g\circ f\); kesetaraan dua urutan terakhir hanya berlaku pada kasus tertentu, dan domain keduanya harus diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa urutan, hitung \((f\circ g)(x)=f(g(x))\) dan \((g\circ f)(x)=g(f(x))\) secara terpisah. Jangan menukar \(f\) dan \(g\) saat mengubah tanda kurung pada komposisi tiga fungsi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil \(f(x)=x+2\) dan \(g(x)=3x\), dengan domain \(\mathbb{R}\). Maka \((f\circ g)(x)=f(3x)=3x+2\), sedangkan \((g\circ f)(x)=g(x+2)=3x+6\). Pada \(x=14\), hasilnya berturut-turut \(44\) dan \(48\), jadi pertukaran urutan mengubah hasil.</li>
<li><strong>Latihan 1:</strong> Untuk \(f(x)=x^2\) dan \(g(x)=x+1\), bandingkan kedua urutan. <strong>Kunci:</strong> \((f\circ g)(x)=(x+1)^2=x^2+2x+1\), sedangkan \((g\circ f)(x)=x^2+1\); keduanya tidak sama, misalnya pada \(x=1\) nilainya \(4\) dan \(2\).</li>
<li><strong>Latihan 2:</strong> Untuk \(f(x)=2x-1\) dan \(g(x)=x+4\), bandingkan kedua komposisi. <strong>Kunci:</strong> \((f\circ g)(x)=2(x+4)-1=2x+7\), sedangkan \((g\circ f)(x)=(2x-1)+4=2x+3\); pada \(x=0\), nilainya \(7\) dan \(3\).</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pembedaan urutan ini melengkapi sifat asosiatif yang disimpulkan pada subbab D dan mencegah kekeliruan dalam komposisi bertingkat; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat memindahkan fungsi dari satu sisi komposisi ke sisi lain ketika mengubah tanda kurung. Pertahankan susunan fungsi yang sama dan evaluasi dari fungsi yang paling dekat dengan masukan.</p>
<p><strong>Catatan:</strong> Contoh dua fungsi yang hasilnya berbeda memperjelas bahwa asosiatif tidak berarti komutatif.</p>
</details>
</details>

<details><summary><h2>Bab 6: Domain komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan bahwa domain komposisi ditentukan oleh nilai masukan yang membuat kedua fungsi dapat diterapkan secara berurutan.</p>
<details><summary><h3>A. Syarat keluaran masuk domain kedua</h3></summary>
<p><strong>Brief:</strong> Menentukan syarat pada keluaran fungsi pertama sebelum keluaran itu dimasukkan ke fungsi kedua.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan syarat domain bagi komposisi $(f\circ g)(x)$ menggunakan domain $f$ dan rumus $g$. Pembaca dapat menentukan himpunan nilai $x$ yang memenuhi syarat tersebut dalam sedikitnya satu contoh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan penerapan komposisi: hitung $g(x)$ terlebih dahulu, lalu gunakan hasilnya sebagai masukan bagi $f$.</li>
<li>Syarat inti komposisi, yaitu $x\in\operatorname{Dom}(g)$ dan $g(x)\in\operatorname{Dom}(f)$.</li>
<li>Pengubahan syarat domain fungsi kedua menjadi pertidaksamaan atau larangan nilai pada variabel awal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $f\circ g$ didefinisikan oleh $(f\circ g)(x)=f(g(x))$ untuk setiap $x$ yang memenuhi $x\in\operatorname{Dom}(g)$ dan $g(x)\in\operatorname{Dom}(f)$. Dengan demikian, $\operatorname{Dom}(f\circ g)=\{x\in\operatorname{Dom}(g):g(x)\in\operatorname{Dom}(f)\}$; syarat penyebut tak nol, radikan akar genap tak negatif, atau syarat lain pada $f$ harus diterapkan pada nilai $g(x)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan dahulu domain $g$, lalu tuliskan syarat agar $g(x)$ berada di domain $f$. Irisan kedua syarat itu adalah domain komposisi; jika $f$ atau $g$ memiliki penyebut, pastikan setiap penyebut terkait tidak bernilai nol.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $g(x)=25-x^2$ dan $f(u)=\sqrt{u-9}$. Domain $g$ adalah semua bilangan real, sedangkan $\operatorname{Dom}(f)=[9,\infty)$. Syaratnya $25-x^2\ge 9$, sehingga $x^2\le 16$ dan $-4\le x\le 4$. Jadi, $\operatorname{Dom}(f\circ g)=[-4,4]$ dan $(f\circ g)(x)=\sqrt{16-x^2}$.</li>
<li><strong>Latihan 1:</strong> Misalkan $g(x)=x+3$ dan $f(u)=\sqrt{u-17}$. Tentukan domain $f\circ g$. <strong>Kunci:</strong> Syarat $x+3\ge17$ memberi $x\ge14$. Domainnya $[14,\infty)$.</li>
<li><strong>Latihan 2:</strong> Misalkan $g(x)=32-x$ dan $f(u)=1/(u-25)$. Tentukan domain $f\circ g$. <strong>Kunci:</strong> Domain $g$ semua real dan syarat $32-x\ne25$ memberi $x\ne7$. Domainnya $\mathbb{R}\setminus\{7\}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Syarat masukan dan keluaran ini memakai pengertian domain fungsi yang dipelajari sebelum komposisi; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering hanya memeriksa domain $g$ dan melupakan bahwa $g(x)$ harus berada di domain $f$. Hindari kesalahan itu dengan menulis kedua syarat secara terpisah sebelum menyelesaikan pertidaksamaan.</p>
<p><strong>Catatan:</strong> Tunjukkan bahwa domain fungsi kedua diperiksa pada keluaran $g$, bukan langsung pada $x$.</p>
</details>
<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menerapkan syarat domain pada fungsi yang memuat akar dan penyebut sekaligus.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguraikan domain fungsi pertama dan syarat domain fungsi kedua pada sebuah komposisi. Pembaca dapat menggabungkan syarat tersebut menjadi interval atau gabungan interval yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menentukan domain fungsi dalam sebelum memasukkannya ke fungsi luar.</li>
<li>Menerjemahkan penyebut fungsi luar yang tidak boleh nol menjadi larangan nilai untuk masukan fungsi dalam.</li>
<li>Menggabungkan syarat akar dan penyebut dengan operasi irisan himpunan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $(f\circ g)(x)=f(g(x))$, fungsi $g$ disebut fungsi dalam dan $f$ disebut fungsi luar. Domain komposisi adalah bagian domain $g$ yang hasilnya memenuhi semua syarat agar $f(g(x))$ terdefinisi; syarat penyebut tidak nol berlaku setelah substitusi $u=g(x)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis syarat $x\in\operatorname{Dom}(g)$, kemudian substitusikan rumus $g(x)$ ke syarat $u\in\operatorname{Dom}(f)$. Selesaikan semua persamaan atau pertidaksamaan, lalu ambil irisan himpunan penyelesaiannya.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $g(x)=\sqrt{x-1}$ dan $f(u)=1/(u-2)$. Agar $g(x)$ terdefinisi, diperlukan $x\ge1$. Agar $f(g(x))$ terdefinisi, diperlukan $\sqrt{x-1}\ne2$, yaitu $x-1\ne4$ atau $x\ne5$. Maka $(f\circ g)(x)=1/(\sqrt{x-1}-2)$ dengan domain $[1,5)\cup(5,\infty)$.</li>
<li><strong>Latihan 1:</strong> Misalkan $g(x)=\sqrt{x+7}$ dan $f(u)=1/(u-3)$. Tentukan domain komposisi. <strong>Kunci:</strong> Syarat akar memberi $x\ge-7$, sedangkan $\sqrt{x+7}\ne3$ memberi $x\ne2$. Domainnya $[-7,2)\cup(2,\infty)$.</li>
<li><strong>Latihan 2:</strong> Misalkan $g(x)=x^2+1$ dan $f(u)=\sqrt{u-17}$. Tentukan domain komposisi. <strong>Kunci:</strong> Syarat fungsi luar ialah $x^2+1-17\ge0$, sehingga $x^2\ge16$. Domainnya $(-\infty,-4]\cup[4,\infty)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Kasus ini memperlihatkan penerapan komposisi pada fungsi akar dan rasional yang domainnya dibatasi; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat mengubah $\sqrt{x-1}\ne2$ menjadi $x\ne2$, padahal penyelesaian yang benar adalah $x\ne5$. Substitusikan nilai terlarang pada masukan $f$ kembali ke rumus $g$ sebelum menentukan larangan pada $x$.</p>
<p><strong>Catatan:</strong> Gunakan contoh ini untuk menegaskan bahwa domain komposisi dapat berlubang pada satu titik meskipun fungsi dalam terdefinisi di titik tersebut.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memvalidasi kandidat domain dengan menguji syarat asal dan mengecek titik batas serta nilai terlarang.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa setiap batas interval terhadap syarat domain yang menghasilkan batas tersebut. Pembaca dapat menemukan nilai yang keliru dimasukkan atau dikeluarkan dari domain komposisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menguji titik di dalam dan di luar interval kandidat menggunakan syarat sebelum penyederhanaan.</li>
<li>Memastikan tanda sama dengan disertakan untuk akar yang bernilai nol, tetapi dikecualikan untuk penyebut nol.</li>
<li>Menggunakan substitusi balik untuk memastikan nilai terlarang benar-benar membuat fungsi luar tidak terdefinisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil domain benar jika setiap anggotanya memenuhi $x\in\operatorname{Dom}(g)$ dan $g(x)\in\operatorname{Dom}(f)$, serta setiap nilai di luar himpunan itu gagal memenuhi setidaknya satu syarat. Uji titik batas harus mengikuti jenis syaratnya: $h(x)\ge0$ mengizinkan kesamaan, sedangkan penyebut $q(x)$ mensyaratkan $q(x)\ne0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil kandidat domain yang telah diperoleh, lalu uji titik batas dan titik terlarang pada bentuk komposisi sebelum penyederhanaan. Uji pula satu nilai pada tiap interval kandidat; apabila ada pertentangan, tinjau kembali irisan syarat domain.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $g(x)=x+1$ dan $f(u)=\sqrt{32-u}$. Syaratnya $32-(x+1)\ge0$, sehingga $x\le31$. Periksa batas: saat $x=31$, diperoleh $g(31)=32$ dan $f(32)=0$, yang terdefinisi. Saat $x=32$, diperoleh $f(g(32))=\sqrt{-1}$, yang tidak terdefinisi. Jadi domainnya $(-\infty,31]$.</li>
<li><strong>Latihan 1:</strong> Misalkan $g(x)=x-2$ dan $f(u)=1/(u+17)$. Periksa domain komposisi. <strong>Kunci:</strong> Penyebut menjadi $x-2+17=x+15$, sehingga $x\ne-15$. Domain $\mathbb{R}\setminus\{-15\}$; substitusi $x=-15$ menghasilkan penyebut nol.</li>
<li><strong>Latihan 2:</strong> Misalkan $g(x)=25-x$ dan $f(u)=\sqrt{u-9}$. Periksa apakah $x=16$ dan $x=17$ termasuk domain. <strong>Kunci:</strong> Syarat $25-x-9\ge0$ memberi $x\le16$. Jadi $16$ termasuk karena radikannya nol, sedangkan $17$ tidak karena radikannya $-1$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini mengubah hasil aljabar menjadi verifikasi pernyataan tentang setiap anggota domain; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mengeluarkan titik batas akar karena menganggap semua batas harus terbuka, atau justru memasukkan titik yang membuat penyebut nol. Periksa nilai fungsi pada batas dan bedakan syarat $\ge0$ dari syarat $\ne0$.</p>
<p><strong>Catatan:</strong> Pemeriksaan substitusi pada batas lebih meyakinkan daripada mengandalkan tampilan interval semata.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum syarat-syarat komposisi sebagai himpunan masukan yang memenuhi seluruh ketentuan secara bersamaan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan domain komposisi sebagai irisan domain fungsi dalam dan prapeta domain fungsi luar. Pembaca dapat menjelaskan mengapa domain komposisi tidak selalu sama dengan domain fungsi dalam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan domain komposisi dengan domain fungsi dalam.</li>
<li>Makna prapeta, yaitu himpunan masukan yang dikirim oleh $g$ ke domain $f$.</li>
<li>Kesimpulan bahwa komposisi dapat memiliki domain kosong jika tidak ada keluaran $g$ yang memenuhi syarat $f$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan $A$, prapeta oleh $g$ ditulis $g^{-1}(A)=\{x\in\operatorname{Dom}(g):g(x)\in A\}$; notasi ini menyatakan prapeta himpunan dan tidak mensyaratkan $g$ memiliki fungsi invers. Karena itu, $\operatorname{Dom}(f\circ g)=\operatorname{Dom}(g)\cap g^{-1}(\operatorname{Dom}(f))$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan domain fungsi dalam, tentukan prapeta domain fungsi luar melalui syarat $g(x)\in\operatorname{Dom}(f)$, lalu ambil irisannya. Tulis kesimpulan dalam notasi interval atau notasi himpunan, dan sertakan semua titik yang dikecualikan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $g(x)=x^2+1$ dan $f(u)=\sqrt{u-25}$. Domain $g$ adalah $\mathbb{R}$ dan domain $f$ adalah $[25,\infty)$. Prapeta domain $f$ oleh $g$ memenuhi $x^2+1\ge25$, atau $x^2\ge24$. Maka $\operatorname{Dom}(f\circ g)=(-\infty,-2\sqrt6]\cup[2\sqrt6,\infty)$.</li>
<li><strong>Latihan 1:</strong> Misalkan $g(x)=x^2$ dan $f(u)=\sqrt{u-17}$. Tuliskan domain sebagai irisan syarat. <strong>Kunci:</strong> $x\in\mathbb{R}$ dan $x^2\ge17$, sehingga domainnya $(-\infty,-\sqrt{17}]\cup[\sqrt{17},\infty)$.</li>
<li><strong>Latihan 2:</strong> Misalkan $g(x)=x^2+1$ dan $f(u)=1/(u+25)$. Tentukan domain komposisi. <strong>Kunci:</strong> Syarat $x^2+1+25\ne0$ selalu terpenuhi karena $x^2+26>0$ untuk semua real $x$. Domainnya $\mathbb{R}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Notasi prapeta membantu membedakan domain komposisi dari penggunaan fungsi invers; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kerap menganggap simbol $g^{-1}$ pada prapeta berarti fungsi invers, padahal prapeta himpunan tetap dapat dibentuk tanpa invers. Tegaskan definisi prapeta dengan kondisi $g(x)\in A$ agar maknanya tidak tertukar.</p>
<p><strong>Catatan:</strong> Simpulkan domain sebagai himpunan masukan yang lolos semua syarat, bukan sekadar hasil menyederhanakan rumus komposisi.</p>
</details>
<details><summary><h3>E. Menuliskan rumus akhir</h3></summary>
<p><strong>Brief:</strong> Menyajikan rumus komposisi bersama domainnya agar aturan fungsi dan batas penggunaannya terbaca lengkap.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan rumus $f(g(x))$ dengan menyertakan domain komposisi yang telah ditentukan. Pembaca dapat membedakan penyederhanaan aljabar rumus dari perubahan domain asal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi rumus fungsi dalam ke fungsi luar dengan tanda kurung yang tepat.</li>
<li>Pencantuman domain di samping rumus akhir, termasuk pengecualian penyebut nol.</li>
<li>Pengakuan bahwa penyederhanaan aljabar tidak otomatis menghapus pembatas domain dari bentuk asal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus akhir komposisi terdiri atas aturan $(f\circ g)(x)=f(g(x))$ dan domain $\{x\in\operatorname{Dom}(g):g(x)\in\operatorname{Dom}(f)\}$. Jika penyederhanaan menghasilkan bentuk yang tampak terdefinisi pada titik tertentu, titik itu tetap dikeluarkan apabila bentuk komposisi semula tidak terdefinisi di sana; komposisi juga tidak mensyaratkan fungsi-fungsinya bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti setiap kemunculan variabel masukan $u$ pada $f(u)$ dengan seluruh ekspresi $g(x)$, lalu sederhanakan tanpa menghilangkan tanda kurung. Tentukan domain dari fungsi-fungsi asal, bukan hanya dari rumus yang telah disederhanakan, kemudian tuliskan aturan dan domain sebagai satu kesimpulan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $g(x)=(x^2-25)/(x-5)$ dan $f(u)=1/u$. Domain $g$ adalah $x\ne5$. Untuk komposisi diperlukan juga $g(x)\ne0$. Pada domain asal, $g(x)=x+5$, sehingga syarat tambahan ialah $x\ne-5$. Maka $(f\circ g)(x)=1/((x^2-25)/(x-5))=1/(x+5)$ dengan domain $\mathbb{R}\setminus\{-5,5\}$. Titik $x=5$ tetap dikecualikan meskipun bentuk sederhana $1/(x+5)$ terdefinisi di sana.</li>
<li><strong>Latihan 1:</strong> Misalkan $g(x)=(x^2-9)/(x-3)$ dan $f(u)=1/u$. Tuliskan rumus dan domain komposisi. <strong>Kunci:</strong> Domain $g$ mensyaratkan $x\ne3$. Pada domain itu $g(x)=x+3$, sehingga syarat $g(x)\ne0$ memberi $x\ne-3$. Jadi $(f\circ g)(x)=1/(x+3)$ dengan domain $\mathbb{R}\setminus\{-3,3\}$.</li>
<li><strong>Latihan 2:</strong> Misalkan $g(x)=(x^2-16)/(x-4)$ dan $f(u)=\sqrt{u+17}$. Tuliskan rumus dan domain komposisi. <strong>Kunci:</strong> Domain $g$ mensyaratkan $x\ne4$. Pada domain itu $g(x)=x+4$, dan syarat akar $x+4+17\ge0$ memberi $x\ge-21$. Jadi $(f\circ g)(x)=\sqrt{x+21}$ dengan domain $[-21,4)\cup(4,\infty)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penulisan rumus dan domain secara bersamaan menjadi dasar saat fungsi komposisi digunakan dalam pembahasan invers; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mencoret faktor lalu memasukkan kembali nilai yang membuat penyebut bentuk asal nol. Pertahankan pembatas dari fungsi asal setelah penyederhanaan dan nyatakan domain secara eksplisit pada hasil akhir.</p>
<p><strong>Catatan:</strong> Penilaian rumus akhir perlu memeriksa ketepatan substitusi sekaligus kelengkapan domainnya.</p>
</details>
</details>

<details><summary><h2>Bab 7: Fungsi identitas pada komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa fungsi identitas mempertahankan keluaran fungsi lain ketika ditempatkan pada sisi komposisi yang sesuai.</p>
<details><summary><h3>A. Tidak mengubah hasil</h3></summary>
<p><strong>Brief:</strong> Mengenali fungsi identitas sebagai unsur yang mempertahankan nilai fungsi dalam komposisi yang terdefinisi.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menjelaskan sifat komposisi identitas di kiri dan di kanan dengan domain yang sesuai. Siswa dapat menghitung sedikitnya dua komposisi yang melibatkan fungsi identitas dan memeriksa kesamaan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi identitas pada himpunan mempertahankan setiap anggota himpunan tersebut.</li>
<li>Komposisi identitas di kiri mempertahankan fungsi yang keluarannya berada pada himpunan identitas itu.</li>
<li>Komposisi identitas di kanan mempertahankan fungsi yang masukannya berasal dari himpunan identitas itu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan $A$, fungsi identitas pada $A$ ditulis $\operatorname{id}_A:A\to A$ dan didefinisikan oleh $\operatorname{id}_A(x)=x$ untuk setiap $x\in A$. Jika $f:A\to B$, maka $\operatorname{id}_B\circ f=f$ dan $f\circ\operatorname{id}_A=f$; kedua komposisi terdefinisi karena kodomain dan domain fungsi yang berurutan cocok. Sifat ini tidak mensyaratkan $f$ bijektif ataupun memiliki invers.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $\operatorname{id}_B\circ f$, hitung $f(x)$ terlebih dahulu, lalu gunakan $\operatorname{id}_B(f(x))=f(x)$. Untuk menghitung $f\circ\operatorname{id}_A$, ganti masukan $f$ dengan $\operatorname{id}_A(x)=x$, sehingga $f(\operatorname{id}_A(x))=f(x)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=3x-4$ pada domain $\mathbb{R}$ dan $\operatorname{id}_{\mathbb{R}}(x)=x$. Untuk $x=9$, diperoleh $f(9)=3(9)-4=23$. Selanjutnya, $(\operatorname{id}_{\mathbb{R}}\circ f)(9)=\operatorname{id}_{\mathbb{R}}(23)=23$ dan $(f\circ\operatorname{id}_{\mathbb{R}})(9)=f(9)=23$.</li>
<li><strong>Latihan 1:</strong> Jika $g(x)=2x+5$, hitung $(\operatorname{id}_{\mathbb{R}}\circ g)(8)$. <strong>Kunci:</strong> $g(8)=2(8)+5=21$, sehingga $\operatorname{id}_{\mathbb{R}}(21)=21$.</li>
<li><strong>Latihan 2:</strong> Jika $h(x)=x^2-1$, hitung $(h\circ\operatorname{id}_{\mathbb{R}})(6)$. <strong>Kunci:</strong> $\operatorname{id}_{\mathbb{R}}(6)=6$, lalu $h(6)=6^2-1=35$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Sifat identitas menjadi dasar untuk memeriksa komposisi sebelum mempelajari invers fungsi; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menulis $\operatorname{id}_B\circ f$ tanpa memastikan keluaran $f$ berada di $B$. Periksa dahulu kodomain $f$ dan domain fungsi identitas sebelum menyatakan komposisi terdefinisi.</p>
<p><strong>Catatan:</strong> Tekankan bahwa identitas mempertahankan nilai, bukan mengubahnya menjadi bilangan tertentu.</p>
</details>
<details><summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Brief:</strong> Membandingkan fungsi identitas dengan fungsi konstan agar perbedaan perilaku keduanya terlihat pada komposisi.</p>
<h4>Tujuan</h4>
<p>Siswa dapat membedakan fungsi identitas dari fungsi konstan berdasarkan nilai keluaran pada setiap masukan. Siswa dapat membandingkan hasil dua komposisi yang menggunakan fungsi identitas dan fungsi konstan pada domain yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi identitas menghasilkan kembali masukan, sedangkan fungsi konstan menghasilkan nilai tetap.</li>
<li>Komposisi dengan fungsi identitas mempertahankan nilai fungsi yang dikomposisikan.</li>
<li>Komposisi dengan fungsi konstan dapat menghasilkan nilai yang berbeda dari fungsi semula.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada himpunan $A$, $\operatorname{id}_A(x)=x$. Fungsi konstan $c:A\to B$ bernilai $c(x)=k$ untuk suatu nilai tetap $k\in B$ dan setiap $x\in A$. Jika $f:A\to B$, maka $\operatorname{id}_B\circ f=f$; sebaliknya, $c\circ f$ bernilai tetap $k$ apabila $f$ memetakan setiap masukan ke domain $c$. Tidak diperlukan syarat bijektif untuk kedua perbandingan ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih masukan $x$, hitung $f(x)$, lalu bandingkan $\operatorname{id}_B(f(x))=f(x)$ dengan $c(f(x))=k$. Untuk memastikan perbedaan berlaku pada seluruh domain, gunakan definisi fungsi, bukan hanya satu nilai uji.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=x+2$ pada $\mathbb{R}$, identitas $\operatorname{id}_{\mathbb{R}}(x)=x$, dan fungsi konstan $c(x)=7$. Untuk $x=5$, $f(5)=7$. Maka $(\operatorname{id}_{\mathbb{R}}\circ f)(5)=7$, sedangkan $(c\circ f)(5)=c(7)=7$. Untuk melihat perbedaan pada masukan lain, ambil $x=9$: $f(9)=11$, $(\operatorname{id}_{\mathbb{R}}\circ f)(9)=11$, tetapi $(c\circ f)(9)=c(11)=7$.</li>
<li><strong>Latihan 1:</strong> Untuk $f(x)=2x-1$ dan $c(x)=4$, bandingkan $(\operatorname{id}_{\mathbb{R}}\circ f)(6)$ dengan $(c\circ f)(6)$. <strong>Kunci:</strong> $f(6)=11$, sehingga hasil pertama $11$ dan hasil kedua $c(11)=4$.</li>
<li><strong>Latihan 2:</strong> Untuk $g(x)=x^2$ dan $c(x)=3$, hitung $(g\circ\operatorname{id}_{\mathbb{R}})(4)$ dan $(g\circ c)(4)$. <strong>Kunci:</strong> Hasil pertama $g(4)=16$. Hasil kedua $g(c(4))=g(3)=9$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan ini memperjelas sifat fungsi dalam komposisi yang dibahas pada subbab sebelumnya; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menganggap fungsi konstan sama dengan identitas karena keduanya mungkin menghasilkan nilai sama pada satu masukan. Uji lebih dari satu masukan dan periksa apakah keluaran selalu sama dengan masukan atau selalu berupa nilai tetap.</p>
<p><strong>Catatan:</strong> Gunakan nilai masukan yang menghasilkan keluaran fungsi berbeda dari nilai konstannya agar perbandingan tampak jelas.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memverifikasi bahwa hasil komposisi identitas sama dengan fungsi asal melalui perhitungan simbolis dan substitusi nilai.</p>
<h4>Tujuan</h4>
<p>Siswa dapat memeriksa kesamaan $\operatorname{id}_B\circ f=f$ atau $f\circ\operatorname{id}_A=f$ dengan substitusi langsung. Siswa dapat mengenali ketidakcocokan domain dan kodomain yang membuat suatu komposisi tidak terdefinisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Memeriksa komposisi dengan menyusun urutan evaluasi dari fungsi yang bekerja lebih dahulu.</li>
<li>Membandingkan rumus komposisi dengan rumus fungsi asal.</li>
<li>Memastikan nilai antara termasuk domain fungsi yang diterapkan berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $f:A\to B$, kesamaan fungsi $\operatorname{id}_B\circ f=f$ berarti kedua fungsi memiliki domain $A$ yang sama dan menghasilkan nilai yang sama untuk setiap $x\in A$. Komposisi $g\circ f$ terdefinisi jika keluaran $f$ berada dalam domain $g$ untuk setiap masukan yang dipakai. Fungsi identitas tidak perlu bijektif; syarat bijektif baru diperlukan jika fungsi tertentu hendak memiliki invers dua sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan $(\operatorname{id}_B\circ f)(x)=\operatorname{id}_B(f(x))$, lalu sederhanakan dengan definisi identitas menjadi $f(x)$. Periksa pula bahwa $f(x)\in B$. Jika domain dibatasi, pastikan nilai masukan dan keluaran memenuhi pembatas tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f:[0,\infty)\to[0,\infty)$ didefinisikan oleh $f(x)=x+3$, dan $\operatorname{id}_{[0,\infty)}(y)=y$. Untuk setiap $x\geq 0$, $f(x)=x+3\geq 3$, sehingga keluaran $f$ berada di domain identitas. Maka $(\operatorname{id}_{[0,\infty)}\circ f)(x)=\operatorname{id}_{[0,\infty)}(x+3)=x+3=f(x)$. Sebagai pemeriksaan numerik, untuk $x=20$ kedua hasil bernilai $23$.</li>
<li><strong>Latihan 1:</strong> Misalkan $p(x)=x^2$ pada $\mathbb{R}$ dan identitas pada $\mathbb{R}$. Periksa $(\operatorname{id}_{\mathbb{R}}\circ p)(-5)$. <strong>Kunci:</strong> $p(-5)=25$ dan $\operatorname{id}_{\mathbb{R}}(25)=25$, sama dengan $p(-5)$.</li>
<li><strong>Latihan 2:</strong> Misalkan $q:[1,\infty)\to[1,\infty)$ dengan $q(x)=x+2$. Hitung $(q\circ\operatorname{id}_{[1,\infty)})(29)$. <strong>Kunci:</strong> Identitas mengembalikan $29$, lalu $q(29)=31$; hasilnya sama dengan $q(29)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan domain dan kesamaan keluaran mendukung pembuktian sifat fungsi pada komposisi; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menyamakan hasil pada satu masukan dengan kesamaan dua fungsi. Untuk membuktikan kesamaan fungsi, tunjukkan rumusnya sama untuk setiap masukan dalam domain yang ditentukan.</p>
<p><strong>Catatan:</strong> Minta siswa menyebutkan himpunan tempat nilai antara berada sebelum menyimpulkan komposisi terdefinisi.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merumuskan kesimpulan umum tentang peran identitas dalam komposisi beserta syarat kesesuaian himpunannya.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menyatakan dua hukum identitas dalam komposisi menggunakan notasi fungsi dan himpunan yang benar. Siswa dapat menjelaskan mengapa identitas di kiri dan identitas di kanan menggunakan himpunan yang berbeda untuk $f:A\to B$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identitas di kiri bekerja pada kodomain fungsi yang mendahuluinya.</li>
<li>Identitas di kanan bekerja pada domain fungsi yang mengikutinya.</li>
<li>Hukum identitas menyatakan kesamaan fungsi pada seluruh domain, bukan sekadar kesamaan satu nilai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$, hukum identitas komposisi adalah $\operatorname{id}_B\circ f=f$ dan $f\circ\operatorname{id}_A=f$. Hukum pertama mengikuti $\operatorname{id}_B(f(x))=f(x)$, sedangkan hukum kedua mengikuti $f(\operatorname{id}_A(x))=f(x)$ untuk setiap $x\in A$. Keduanya tidak mensyaratkan $f$ injektif, surjektif, atau bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyimpulkan hasil, identifikasi dahulu fungsi $f:A\to B$, kemudian pasangkan $\operatorname{id}_B$ di kiri atau $\operatorname{id}_A$ di kanan. Terapkan definisi identitas pada nilai fungsi di bagian dalam dan nyatakan kesamaan berlaku untuk semua $x\in A$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $r:\mathbb{R}\to\mathbb{R}$ dengan $r(x)=x^2+1$. Untuk setiap $x\in\mathbb{R}$, $(\operatorname{id}_{\mathbb{R}}\circ r)(x)=\operatorname{id}_{\mathbb{R}}(x^2+1)=x^2+1=r(x)$ dan $(r\circ\operatorname{id}_{\mathbb{R}})(x)=r(x)=x^2+1$. Jadi kedua komposisi sama dengan $r$.</li>
<li><strong>Latihan 1:</strong> Nyatakan hasil $s\circ\operatorname{id}_A$ jika $s:A\to C$. <strong>Kunci:</strong> $s\circ\operatorname{id}_A=s$, sebab untuk setiap $x\in A$, $s(\operatorname{id}_A(x))=s(x)$.</li>
<li><strong>Latihan 2:</strong> Nyatakan hasil $\operatorname{id}_D\circ t$ jika $t:C\to D$. <strong>Kunci:</strong> $\operatorname{id}_D\circ t=t$, sebab untuk setiap $x\in C$, $\operatorname{id}_D(t(x))=t(x)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Hukum identitas komposisi memberi landasan untuk memahami komposisi yang menghasilkan fungsi invers; Sumber: Hammack, R. (2018), <em>Book of Proof</em>, Bab 12.4.</p>
<h4>Kesalahan umum</h4>
<p>Siswa terkadang menukar subskrip identitas dan menuliskan $\operatorname{id}_A\circ f$ untuk $f:A\to B$ tanpa alasan bahwa keluaran $f$ berada di $A$. Ikuti tipe fungsi: identitas di kiri memakai himpunan keluaran, sedangkan identitas di kanan memakai himpunan masukan.</p>
<p><strong>Catatan:</strong> Arah panah pada $f:A\to B$ dapat digunakan sebagai petunjuk cepat untuk memilih identitas yang tepat.</p>
</details>
<details><summary><h3>E. Latihan menghitung komposisi</h3></summary>
<p><strong>Brief:</strong> Melatih penghitungan nilai komposisi dengan identitas melalui substitusi angka dan penyederhanaan rumus.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menghitung nilai komposisi identitas untuk sedikitnya dua fungsi yang diberikan. Siswa dapat menunjukkan langkah substitusi yang membuktikan bahwa hasil komposisi sama dengan fungsi asal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghitung fungsi bagian dalam sebelum fungsi bagian luar.</li>
<li>Mengganti masukan fungsi identitas dengan nilai yang sama.</li>
<li>Menggunakan hasil aljabar untuk memeriksa sifat identitas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f:A\to B$, berlaku $(\operatorname{id}_B\circ f)(x)=\operatorname{id}_B(f(x))=f(x)$ dan $(f\circ\operatorname{id}_A)(x)=f(\operatorname{id}_A(x))=f(x)$. Setiap komposisi hanya dihitung untuk masukan yang berada pada domainnya dan dengan keluaran fungsi pertama berada di domain fungsi berikutnya. Syarat bijektif tidak diperlukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk komposisi pada nilai tertentu, hitung fungsi yang paling dekat dengan masukan terlebih dahulu, lalu terapkan fungsi berikutnya. Jika salah satu fungsi adalah identitas pada himpunan yang sesuai, nilai masukan identitas tetap sama sehingga perhitungan berlanjut tanpa perubahan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $u(x)=x^2-3$ pada $\mathbb{R}$. Untuk $x=6$, $(u\circ\operatorname{id}_{\mathbb{R}})(6)=u(\operatorname{id}_{\mathbb{R}}(6))=u(6)=6^2-3=33$. Di sisi lain, $(\operatorname{id}_{\mathbb{R}}\circ u)(6)=\operatorname{id}_{\mathbb{R}}(33)=33$.</li>
<li><strong>Latihan 1:</strong> Jika $v(x)=4x+1$, hitung $(\operatorname{id}_{\mathbb{R}}\circ v)(7)$. <strong>Kunci:</strong> $v(7)=4(7)+1=29$, lalu identitas mempertahankan $29$.</li>
<li><strong>Latihan 2:</strong> Jika $w(x)=x^2+2x$, hitung $(w\circ\operatorname{id}_{\mathbb{R}})(5)$. <strong>Kunci:</strong> $\operatorname{id}_{\mathbb{R}}(5)=5$, lalu $w(5)=5^2+2(5)=35$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Latihan substitusi ini menguatkan penggunaan rumus komposisi fungsi sebelum penerapan invers; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menghitung fungsi bagian luar lebih dahulu atau menghilangkan tanda kurung pada fungsi bagian dalam. Ikuti urutan dari masukan ke luar dan tuliskan nilai antara sebelum melanjutkan.</p>
<p><strong>Catatan:</strong> Biasakan siswa menulis satu baris untuk setiap tahap evaluasi agar kesalahan substitusi mudah ditemukan.</p>
</details>
<details><summary><h3>F. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong> Menentukan fungsi yang bekerja lebih dahulu dalam komposisi dan memeriksa posisi identitas berdasarkan domain serta kodomain.</p>
<h4>Tujuan</h4>
<p>Siswa dapat mengidentifikasi fungsi yang diterapkan lebih dahulu pada komposisi $g\circ f$. Siswa dapat membedakan komposisi yang mempertahankan fungsi karena identitas dari komposisi berurutan yang hasilnya dapat berbeda jika urutannya ditukar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam $g\circ f$, fungsi $f$ bekerja terlebih dahulu, lalu hasilnya menjadi masukan bagi $g$.</li>
<li>Identitas di kiri atau kanan menghapus pengaruhnya hanya jika himpunannya sesuai.</li>
<li>Komposisi fungsi pada umumnya tidak komutatif, meskipun komposisi identitas mempertahankan fungsi yang cocok.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $(g\circ f)(x)=g(f(x))$ berarti $f$ diterapkan lebih dahulu. Jika $f:A\to B$, maka $\operatorname{id}_B\circ f=f$ dan $f\circ\operatorname{id}_A=f$; urutan tersebut mengikuti kecocokan kodomain dan domain. Komposisi $f\circ g$ tidak otomatis sama dengan $g\circ f$, dan tidak ada syarat bijektif untuk hukum identitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Baca notasi komposisi dari kanan ke kiri: tentukan masukan, hitung fungsi paling kanan, lalu gunakan hasilnya sebagai masukan fungsi di sebelah kiri. Untuk memeriksa identitas, pastikan identitas berada pada himpunan keluaran atau masukan yang tepat dan bandingkan hasilnya dengan fungsi asal.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $a(x)=x+2$ dan $b(x)=3x$ pada $\mathbb{R}$. Untuk $x=4$, $(b\circ a)(4)=b(a(4))=b(6)=18$, sedangkan $(a\circ b)(4)=a(b(4))=a(12)=14$. Namun, $(\operatorname{id}_{\mathbb{R}}\circ a)(4)=a(4)=6$. Contoh ini menunjukkan bahwa urutan umum dapat mengubah hasil, sedangkan identitas pada himpunan yang tepat tidak mengubahnya.</li>
<li><strong>Latihan 1:</strong> Untuk $p(x)=x-3$, hitung $(p\circ\operatorname{id}_{\mathbb{R}})(10)$ dan sebutkan fungsi yang bekerja lebih dahulu. <strong>Kunci:</strong> Identitas bekerja lebih dahulu, menghasilkan $10$; lalu $p(10)=7$. Jadi nilainya $7$.</li>
<li><strong>Latihan 2:</strong> Untuk $q(x)=2x+1$, hitung $(\operatorname{id}_{\mathbb{R}}\circ q)(20)$ dan sebutkan fungsi yang bekerja lebih dahulu. <strong>Kunci:</strong> $q$ bekerja lebih dahulu, menghasilkan $2(20)+1=41$; identitas mempertahankan $41$. Jadi nilainya $41$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Pemahaman urutan komposisi diperlukan saat memeriksa apakah dua komposisi menjadi identitas dalam pembahasan invers; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering membaca $g\circ f$ sebagai penerapan $g$ terlebih dahulu karena $g$ tertulis di kiri. Baca bentuk evaluasinya, $g(f(x))$, dan hitung fungsi yang berada paling dekat dengan $x$ terlebih dahulu.</p>
<p><strong>Catatan:</strong> Perkuat kebiasaan mengubah notasi komposisi menjadi bentuk bertingkat sebelum melakukan substitusi.</p>
</details>
</details>

<details><summary><h2>Bab 8: Invers fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membalik pemetaan dan menentukan kapan pembalikan tersebut menghasilkan fungsi invers yang sah.</p>
<details><summary><h3>A. Membalik pasangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menukar komponen setiap pasangan berurutan untuk membentuk relasi invers. Siswa dapat menentukan apakah relasi hasil pembalikan tetap merupakan fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi sebagai himpunan pasangan berurutan.</li>
<li>Pembalikan pasangan dengan aturan $(x,y)\mapsto(y,x)$.</li>
<li>Perbedaan relasi invers dan fungsi invers.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika relasi $R$ memuat pasangan $(x,y)$, relasi inversnya adalah $R^{-1}=\{(y,x)\mid(x,y)\in R\}$. Pembalikan ini menukar domain dan kodomain; $R^{-1}$ belum tentu merupakan fungsi, karena suatu nilai keluaran semula dapat berpasangan dengan lebih dari satu nilai masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis setiap pasangan dalam $R$, tukar posisi komponen pertama dan kedua, lalu periksa komponen pertama pada pasangan baru. Relasi hasilnya merupakan fungsi tepat ketika setiap komponen pertama muncul paling banyak sekali.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $R=\{(2,23),(5,33),(8,42)\}$. Tukar komponen tiap pasangan: $R^{-1}=\{(23,2),(33,5),(42,8)\}$. Komponen pertama pada pasangan baru berbeda-beda, sehingga $R^{-1}$ merupakan fungsi.</li>
<li><strong>Latihan 1:</strong> Tentukan relasi invers dari $S=\{(1,4),(3,4),(6,9)\}$ dan nyatakan apakah relasi invers itu fungsi. <strong>Kunci:</strong> $S^{-1}=\{(4,1),(4,3),(9,6)\}$. Relasi ini bukan fungsi karena masukan $4$ berpasangan dengan dua keluaran, yaitu $1$ dan $3$.</li>
<li><strong>Latihan 2:</strong> Untuk $T=\{(-2,7),(0,8),(4,10)\}$, tentukan $T^{-1}$ dan periksa apakah hasilnya fungsi. <strong>Kunci:</strong> $T^{-1}=\{(7,-2),(8,0),(10,4)\}$. Hasilnya merupakan fungsi karena setiap komponen pertama berbeda.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pembalikan pasangan menjadi dasar untuk memahami fungsi invers pada subbab berikutnya; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menukar urutan pasangan tanpa memeriksa apakah hasilnya fungsi. Periksa apakah ada komponen pertama yang berulang dengan keluaran berbeda.</p>
<p><strong>Catatan:</strong> Gunakan pasangan dengan komponen keluaran berulang untuk menegaskan bahwa relasi invers tidak selalu merupakan fungsi.</p>
</details>
<details><summary><h3>B. Syarat bijektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat membedakan sifat injektif dan surjektif pada fungsi dengan domain serta kodomain yang dinyatakan. Siswa dapat memutuskan apakah fungsi memiliki invers yang juga merupakan fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Injektif berarti masukan berbeda memiliki keluaran berbeda.</li>
<li>Surjektif berarti setiap anggota kodomain menjadi keluaran.</li>
<li>Bijektif berarti injektif sekaligus surjektif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi $f:A\to B$ bersifat injektif jika $f(a_1)=f(a_2)$ mengakibatkan $a_1=a_2$, dan surjektif jika untuk setiap $b\in B$ terdapat $a\in A$ dengan $f(a)=b$. Fungsi memiliki invers $f^{-1}:B\to A$ yang merupakan fungsi tepat ketika $f$ bijektif; domain dan kodomain harus diperhatikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji injektivitas dengan menyamakan $f(a_1)$ dan $f(a_2)$ lalu menunjukkan $a_1=a_2$. Uji surjektivitas dengan mengambil sembarang $b$ di kodomain dan mencari $a$ di domain yang memenuhi $f(a)=b$; jika keduanya terpenuhi, fungsi bijektif.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f:\{1,2,3\}\to\{4,5,6\}$ dengan $f(1)=4$, $f(2)=5$, dan $f(3)=6$. Semua keluaran berbeda, jadi $f$ injektif; seluruh anggota kodomain muncul, jadi $f$ surjektif. Maka $f$ bijektif dan $f^{-1}=\{(4,1),(5,2),(6,3)\}$.</li>
<li><strong>Latihan 1:</strong> Apakah $g:\mathbb{R}\to\mathbb{R}$, $g(x)=x^2$, bijektif? <strong>Kunci:</strong> Tidak. Fungsi tidak injektif karena $g(2)=g(-2)=4$, dan tidak surjektif ke $\mathbb{R}$ karena tidak menghasilkan bilangan negatif.</li>
<li><strong>Latihan 2:</strong> Tentukan apakah $h:\mathbb{R}\to\mathbb{R}$, $h(x)=5x+2$, bijektif. <strong>Kunci:</strong> Ya. Jika $5x_1+2=5x_2+2$, maka $x_1=x_2$, sehingga injektif. Untuk setiap $y\in\mathbb{R}$, $x=(y-2)/5$ memenuhi $h(x)=y$, sehingga surjektif.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Syarat bijektif menjelaskan kapan hasil pembalikan pasangan menjadi fungsi invers, yang digunakan pada subbab C; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menyimpulkan fungsi bijektif hanya karena setiap masukan memiliki satu keluaran. Periksa injektivitas dan surjektivitas terhadap kodomain yang benar-benar diberikan.</p>
<p><strong>Catatan:</strong> Tekankan bahwa perubahan kodomain dapat mengubah status surjektif suatu fungsi tanpa mengubah rumusnya.</p>
</details>
<details><summary><h3>C. Contoh fungsi linear</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan rumus invers fungsi linear dengan koefisien gradien tidak nol. Siswa dapat menyatakan domain dan kodomain fungsi invers berdasarkan domain dan kodomain fungsi asal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi linear $f(x)=ax+b$ dengan $a\ne0$ bersifat bijektif dari $\mathbb{R}$ ke $\mathbb{R}$.</li>
<li>Menukar $x$ dan $y$ dalam persamaan untuk memperoleh rumus invers.</li>
<li>Domain dan kodomain fungsi invers bertukar posisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $f:\mathbb{R}\to\mathbb{R}$ dengan $f(x)=ax+b$ dan $a\ne0$, fungsi inversnya adalah $f^{-1}(x)=(x-b)/a$. Syarat $a\ne0$ diperlukan agar setiap keluaran berasal dari tepat satu masukan; jika $a=0$, fungsi konstan tidak memiliki invers sebagai fungsi $\mathbb{R}\to\mathbb{R}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis $y=ax+b$, lalu selesaikan untuk $x$: $x=(y-b)/a$. Tukar nama variabel keluaran dan masukan sehingga diperoleh $f^{-1}(x)=(x-b)/a$, dengan $a\ne0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk $f(x)=3x-23$, tetapkan $y=3x-23$. Maka $x=(y+23)/3$ dan diperoleh $f^{-1}(x)=(x+23)/3$. Pemeriksaan nilai: $f^{-1}(7)=10$, lalu $f(10)=30-23=7$.</li>
<li><strong>Latihan 1:</strong> Tentukan invers $g(x)=4x+33$, dengan domain dan kodomain $\mathbb{R}$. <strong>Kunci:</strong> $y=4x+33$ memberi $x=(y-33)/4$, sehingga $g^{-1}(x)=(x-33)/4$; domain dan kodomain invers adalah $\mathbb{R}$.</li>
<li><strong>Latihan 2:</strong> Tentukan invers $h(x)=-2x+42$. <strong>Kunci:</strong> Dari $y=-2x+42$ diperoleh $x=(42-y)/2$, sehingga $h^{-1}(x)=(42-x)/2=21-x$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Rumus invers linear dapat diuji dengan komposisi pada subbab D; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering hanya mengganti $x$ dengan $y$ tanpa menyelesaikan persamaan untuk variabel masukan. Isolasi variabel tersebut terlebih dahulu dan pastikan koefisien gradien tidak nol.</p>
<p><strong>Catatan:</strong> Minta siswa menyertakan domain dan kodomain saat menyatakan invers, bukan hanya menuliskan rumusnya.</p>
</details>
<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat memeriksa rumus kandidat invers dengan menghitung komposisi fungsi pada domain yang sesuai. Siswa dapat mengenali pembatasan domain yang diperlukan agar invers menjadi fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identitas $f(f^{-1}(x))=x$ dan $f^{-1}(f(x))=x$.</li>
<li>Substitusi fungsi secara berurutan dan penyederhanaan aljabar.</li>
<li>Pentingnya domain yang membuat fungsi asal bijektif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ bijektif dan $f^{-1}:B\to A$, maka $f\circ f^{-1}$ adalah identitas pada $B$ dan $f^{-1}\circ f$ adalah identitas pada $A$. Kesamaan tersebut harus dibaca pada domain yang sesuai; rumus kandidat saja tidak membuktikan invers sah jika fungsi asal tidak bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan $f^{-1}(x)$ ke dalam $f$ dan sederhanakan untuk memeriksa apakah hasilnya $x$. Lakukan pemeriksaan kedua dengan memasukkan $f(x)$ ke dalam $f^{-1}$, sambil memastikan nilai yang disubstitusikan berada dalam domain fungsi terkait.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=x^2$ dengan domain $[0,\infty)$ dan kodomain $[0,\infty)$. Kandidat inversnya $f^{-1}(x)=\sqrt{x}$ untuk $x\ge0$. Pemeriksaan pertama memberi $f(f^{-1}(x))=(\sqrt{x})^2=x$ untuk $x\ge0$; pemeriksaan kedua memberi $f^{-1}(f(x))=\sqrt{x^2}=x$ karena $x\ge0$.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $g(x)=(x-5)/2$ merupakan invers dari $f(x)=2x+5$ pada $\mathbb{R}$. <strong>Kunci:</strong> $f(g(x))=2((x-5)/2)+5=x$ dan $g(f(x))=((2x+5)-5)/2=x$, sehingga keduanya saling invers.</li>
<li><strong>Latihan 2:</strong> Apakah $\sqrt{x}$ merupakan invers fungsi $q(x)=x^2$ jika domain $q$ adalah seluruh $\mathbb{R}$ dan kodomainnya $[0,\infty)$? <strong>Kunci:</strong> Tidak. $q$ tidak injektif pada $\mathbb{R}$ karena $q(3)=q(-3)=9$; selain itu $\sqrt{q(x)}=|x|$, yang tidak sama dengan $x$ untuk $x&lt;0$. Pembatasan domain $q$ menjadi $[0,\infty)$ membuat inversnya $\sqrt{x}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan dengan dua komposisi memanfaatkan urutan operasi fungsi yang dibahas pada subbab E; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.9.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering memakai $\sqrt{x^2}=x$ tanpa memperhatikan tanda $x$, padahal hasil umumnya $|x|$. Nyatakan pembatasan domain sebelum memakai rumus akar sebagai invers.</p>
<p><strong>Catatan:</strong> Sertakan kedua arah komposisi agar pemeriksaan tidak hanya mengandalkan satu identitas.</p>
</details>
<details><summary><h3>E. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan urutan komposisi fungsi invers untuk membatalkan fungsi majemuk. Siswa dapat menggunakan aturan $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ ketika kedua fungsi penyusunnya bijektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi $(f\circ g)(x)=f(g(x))$ mengerjakan $g$ lebih dahulu.</li>
<li>Invers membatalkan tahapan dalam urutan terbalik.</li>
<li>Identitas komposisi memeriksa bahwa urutan invers sudah benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi bijektif $f$ dan $g$, invers komposisinya memenuhi $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$. Domain dan kodomain harus cocok agar setiap komposisi terdefinisi; urutan terbalik diperlukan karena tahap terakhir pada fungsi asal harus dibatalkan terlebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uraikan komposisi sebagai tahapan berurutan, lalu tulis invers setiap fungsi penyusun dengan urutan terbalik. Verifikasi kandidat dengan menghitung $(f\circ g)\circ(g^{-1}\circ f^{-1})$ dan memastikan hasilnya identitas pada domain yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $g(x)=2x+3$ dan $f(u)=u-4$, sehingga $(f\circ g)(x)=2x-1$. Invers penyusunnya adalah $g^{-1}(x)=(x-3)/2$ dan $f^{-1}(x)=x+4$, maka $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$, yaitu $((x+4)-3)/2=(x+1)/2$. Pemeriksaan: $(f\circ g)((x+1)/2)=2((x+1)/2)-1=x$.</li>
<li><strong>Latihan 1:</strong> Jika $g(x)=3x-2$ dan $f(u)=u+5$, tentukan $(f\circ g)^{-1}$. <strong>Kunci:</strong> $g^{-1}(x)=(x+2)/3$ dan $f^{-1}(x)=x-5$. Maka $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$, sehingga $(x-5+2)/3=(x-3)/3$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x-7$ dan $g(u)=4u$. Tentukan invers $g\circ f$. <strong>Kunci:</strong> $f^{-1}(x)=x+7$ dan $g^{-1}(x)=x/4$. Maka $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$, sehingga $(x/4)+7=x/4+7$. Pemeriksaan: $(g\circ f)(x/4+7)=4((x/4+7)-7)=x$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Aturan pembalikan urutan ini memperluas pemeriksaan komposisi pada subbab D; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menulis $(f\circ g)^{-1}=f^{-1}\circ g^{-1}$ dengan mempertahankan urutan semula. Ingat bahwa invers membatalkan tahapan terakhir terlebih dahulu, lalu uji hasilnya melalui komposisi.</p>
<p><strong>Catatan:</strong> Tampilkan setiap fungsi penyusun sebagai satu tahap agar pembalikan urutan terlihat jelas.</p>
</details>
</details>

<details><summary><h2>Bab 9: Menentukan rumus invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memperoleh rumus invers dengan menukar variabel, menyelesaikan persamaan, lalu memeriksa bahwa komposisi fungsi menghasilkan identitas.</p>
<details><summary><h3>A. Menukar lalu menyelesaikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menukar posisi $x$ dan $y$ pada persamaan fungsi yang memiliki invers. Siswa dapat menyelesaikan persamaan hasil pertukaran tersebut untuk memperoleh rumus invers dengan benar pada dua soal latihan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menuliskan persamaan fungsi sebagai $y=f(x)$ sebelum menukar variabel.</li>
<li>Menukar $x$ dan $y$ untuk menyatakan hubungan masukan dan keluaran secara terbalik.</li>
<li>Menyelesaikan persamaan baru terhadap $y$ dan mengenali hasilnya sebagai $f^{-1}(x)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi $f:A\to B$ mempunyai invers $f^{-1}:B\to A$ jika setiap unsur di $B$ merupakan citra tepat satu unsur di $A$, atau dengan kata lain $f$ bijektif. Notasi $f^{-1}(x)$ menyatakan nilai fungsi invers, bukan $\frac{1}{f(x)}$; pertukaran variabel harus diikuti penyelesaian persamaan, dan pembagian hanya boleh dilakukan dengan penyebut yang tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis $y=f(x)$, tukar $x$ dan $y$ sehingga diperoleh $x=f(y)$, lalu selesaikan persamaan itu untuk $y$. Ganti $y$ dengan $f^{-1}(x)$; pastikan domain dan kodomain yang dipilih membuat fungsi asal bijektif.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tentukan invers $f(x)=3x-26$ dengan domain dan kodomain $\mathbb{R$. Tulis $y=3x-26$, tukar variabel menjadi $x=3y-26$, lalu peroleh $3y=x+26$ dan $y=\frac{x+26}{3}$. Jadi, $f^{-1}(x)=\frac{x+26}{3}$; karena koefisien $x$ pada fungsi asal tidak nol, fungsi linear ini bijektif pada $\mathbb{R}$.</li>
<li><strong>Latihan 1:</strong> Tentukan invers $g(x)=5x-37$ pada $\mathbb{R}$. <strong>Kunci:</strong> $y=5x-37$ menjadi $x=5y-37$, sehingga $5y=x+37$ dan $g^{-1}(x)=\frac{x+37}{5}$.</li>
<li><strong>Latihan 2:</strong> Tentukan invers $h(x)=\frac{x-47}{2}$ pada $\mathbb{R}$. <strong>Kunci:</strong> $y=\frac{x-47}{2}$ menjadi $x=\frac{y-47}{2}$; maka $2x=y-47$, sehingga $h^{-1}(x)=2x+47$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Langkah menukar variabel menghubungkan penentuan invers dengan definisi fungsi invers sebagai pemetaan balik; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menukar $x$ dan $y$ lalu berhenti tanpa mengisolasi $y$. Selesaikan persamaan baru hingga $y$ berdiri sendiri, kemudian nyatakan hasilnya sebagai $f^{-1}(x)$.</p>
<p><strong>Catatan:</strong> Tekankan bahwa pertukaran variabel adalah langkah awal, bukan rumus invers yang sudah selesai.</p>
</details>
<details><summary><h3>B. Contoh fungsi linear</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan rumus invers fungsi linear $f(x)=ax+b$ dengan syarat $a\ne 0$. Siswa dapat mengidentifikasi domain dan kodomain inversnya ketika fungsi asal diberikan pada bilangan real.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koefisien arah $a$ yang tidak nol menjamin fungsi linear mempunyai invers pada $\mathbb{R}$.</li>
<li>Pertukaran variabel pada $y=ax+b$ menghasilkan persamaan $x=ay+b$.</li>
<li>Rumus umum invers fungsi linear adalah $f^{-1}(x)=\frac{x-b}{a}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $f:\mathbb{R}\to\mathbb{R}$ dengan $f(x)=ax+b$ dan $a\ne0$, fungsi tersebut bijektif dan inversnya terdefinisi dari $\mathbb{R}$ ke $\mathbb{R}$. Rumus $f^{-1}(x)=\frac{x-b}{a}$ hanya menggunakan pembagian dengan $a$ yang tidak nol; jika $a=0$, fungsi konstan tidak bijektif pada $\mathbb{R}$ dan tidak mempunyai invers sebagai fungsi dari $\mathbb{R}$ ke $\mathbb{R}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dengan $y=ax+b$, tukar variabel menjadi $x=ay+b$, kurangi kedua ruas dengan $b$, lalu bagi dengan $a$. Hasilnya $y=\frac{x-b}{a}$, sehingga $f^{-1}(x)=\frac{x-b}{a}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tentukan invers $f(x)=4x+37$ pada $\mathbb{R}$. Dari $y=4x+37$, pertukaran variabel memberi $x=4y+37$. Maka $4y=x-37$ dan $y=\frac{x-37}{4}$, sehingga $f^{-1}(x)=\frac{x-37}{4}$. Koefisien $4$ tidak nol, jadi fungsi asal bijektif pada $\mathbb{R}$.</li>
<li><strong>Latihan 1:</strong> Tentukan invers $g(x)=7x-26$ pada $\mathbb{R}$. <strong>Kunci:</strong> $x=7y-26$ menghasilkan $7y=x+26$, sehingga $g^{-1}(x)=\frac{x+26}{7}$.</li>
<li><strong>Latihan 2:</strong> Tentukan invers $h(x)=3x+47$ pada $\mathbb{R}$. <strong>Kunci:</strong> $x=3y+47$ menghasilkan $3y=x-47$, sehingga $h^{-1}(x)=\frac{x-47}{3}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Rumus invers fungsi linear menjadi penerapan langsung dari prosedur pertukaran variabel pada subbab A; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menulis $\frac{x+b}{a}$ karena keliru memindahkan konstanta. Kurangi kedua ruas dengan $b$ pada persamaan $x=ay+b$ agar tanda konstanta pada rumus invers tetap benar.</p>
<p><strong>Catatan:</strong> Tunjukkan bahwa syarat $a\ne0$ diperlukan baik untuk membagi persamaan maupun untuk menjamin fungsi linear bijektif.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat memeriksa calon invers dengan menghitung komposisi fungsi pada kedua urutan. Siswa dapat menyimpulkan bahwa pasangan fungsi merupakan invers apabila kedua komposisinya menghasilkan fungsi identitas pada domain yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menguji apakah $f(f^{-1}(x))=x$ pada domain $f^{-1}$.</li>
<li>Menguji apakah $f^{-1}(f(x))=x$ pada domain $f$.</li>
<li>Membedakan pemeriksaan komposisi dari sekadar memasukkan satu nilai uji.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi identitas pada himpunan $A$ ditulis $I_A(x)=x$. Fungsi $g:B\to A$ merupakan invers dari $f:A\to B$ jika $f\circ g=I_B$ dan $g\circ f=I_A$; kesetaraan ini harus berlaku untuk semua unsur dalam domain yang dinyatakan, bukan hanya satu nilai pilihan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan calon invers ke dalam fungsi asal untuk menghitung $f(g(x))$, lalu substitusikan fungsi asal ke dalam calon invers untuk menghitung $g(f(x))$. Sederhanakan masing-masing bentuk dan pastikan hasilnya $x$ pada domain yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Periksa apakah $g(x)=3x+26$ merupakan invers dari $f(x)=\frac{x-26}{3}$ pada $\mathbb{R}$. Komposisi pertama adalah $f(g(x))=\frac{(3x+26)-26}{3}=\frac{3x}{3}=x$. Komposisi kedua adalah $g(f(x))=3\left(\frac{x-26}{3}\right)+26=x-26+26=x$. Kedua komposisi merupakan identitas pada $\mathbb{R}$, jadi $g=f^{-1}$.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $g(x)=2x-37$ merupakan invers dari $f(x)=\frac{x+37}{2}$ pada $\mathbb{R}$. <strong>Kunci:</strong> $f(g(x))=\frac{2x-37+37}{2}=x$ dan $g(f(x))=2\left(\frac{x+37}{2}\right)-37=x$; jadi keduanya saling invers.</li>
<li><strong>Latihan 2:</strong> Periksa apakah $g(x)=\frac{x-47}{5}$ merupakan invers dari $f(x)=5x+47$ pada $\mathbb{R}$. <strong>Kunci:</strong> $f(g(x))=5\left(\frac{x-47}{5}\right)+47=x$ dan $g(f(x))=\frac{5x+47-47}{5}=x$; jadi keduanya saling invers.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan dua komposisi menggunakan gagasan fungsi identitas yang menjadi pasangan bagi fungsi dan inversnya; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa terkadang hanya memeriksa $f(g(x))=x$ pada satu nilai sehingga belum membuktikan kesetaraan fungsi. Periksa kedua komposisi secara aljabar untuk semua nilai pada domain yang relevan.</p>
<p><strong>Catatan:</strong> Minta siswa menuliskan domain setiap komposisi sebelum menyatakan hasil pemeriksaan.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menjelaskan hubungan antara keberadaan invers dan sifat bijektif dengan menggunakan istilah injektif serta surjektif secara tepat. Siswa dapat menentukan apakah fungsi linear $f(x)=ax+b$ mempunyai invers pada $\mathbb{R}$ berdasarkan nilai $a$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Invers sebagai fungsi memerlukan setiap keluaran yang dituju berasal dari tepat satu masukan.</li>
<li>Fungsi bijektif mempunyai invers dari kodomain kembali ke domain.</li>
<li>Fungsi konstan pada $\mathbb{R}$ tidak injektif dan tidak mempunyai invers pada kodomain $\mathbb{R}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi $f:A\to B$ injektif jika $f(x_1)=f(x_2)$ mengakibatkan $x_1=x_2$, dan surjektif jika setiap unsur $B$ merupakan citra suatu unsur $A$. Fungsi mempunyai invers $f^{-1}:B\to A$ tepat ketika bijektif; untuk $f(x)=ax+b$ dengan domain dan kodomain $\mathbb{R}$, syaratnya $a\ne0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah fungsi injektif dan surjektif terhadap domain serta kodomain yang ditetapkan. Untuk fungsi linear pada $\mathbb{R}$, jika $a\ne0$, simpulkan fungsi bijektif dan gunakan $f^{-1}(x)=\frac{x-b}{a}$; jika $a=0$, simpulkan tidak ada invers sebagai fungsi $\mathbb{R}\to\mathbb{R}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tentukan apakah $f(x)=5x-47$ mempunyai invers pada $\mathbb{R}$ dan tuliskan rumusnya. Koefisien $5$ tidak nol, sehingga untuk setiap $y\in\mathbb{R}$ persamaan $y=5x-47$ mempunyai tepat satu solusi $x=\frac{y+47}{5}$. Jadi, fungsi ini bijektif pada $\mathbb{R}$ dan $f^{-1}(x)=\frac{x+47}{5}$.</li>
<li><strong>Latihan 1:</strong> Tentukan apakah $g(x)=26$ mempunyai invers sebagai fungsi $\mathbb{R}\to\mathbb{R}$. <strong>Kunci:</strong> Tidak. Fungsi konstan tidak injektif, dan citranya hanya $\{26\}$, sehingga tidak surjektif ke $\mathbb{R}$.</li>
<li><strong>Latihan 2:</strong> Tentukan apakah $h(x)=-2x+37$ mempunyai invers pada $\mathbb{R$ dan tuliskan rumusnya. <strong>Kunci:</strong> Koefisien $-2\ne0$, maka $h$ bijektif; dari $x=-2y+37$ diperoleh $y=\frac{37-x}{2}$, sehingga $h^{-1}(x)=\frac{37-x}{2}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Kesimpulan tentang bijektivitas menjelaskan syarat agar prosedur mencari invers pada subbab A dan B menghasilkan fungsi; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat mengira setiap fungsi memiliki invers hanya karena persamaan hasil pertukaran dapat diselesaikan. Periksa sifat bijektif terhadap domain dan kodomain yang diberikan sebelum menyatakan bahwa invers merupakan fungsi.</p>
<p><strong>Catatan:</strong> Pastikan kesimpulan tentang invers selalu menyebut domain dan kodomain yang digunakan.</p>
</details>
<details><summary><h3>E. Menuliskan rumus akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menyajikan rumus invers dalam notasi fungsi yang benar setelah menyelesaikan persamaan hasil pertukaran variabel. Siswa dapat mencantumkan domain dan kodomain invers yang sesuai serta membedakan simbol $f^{-1}$ dari kebalikan nilai $f(x)$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menuliskan hasil akhir dalam bentuk $f^{-1}(x)=\dots$.</li>
<li>Menyatakan domain invers sebagai kodomain fungsi asal dan kodomain invers sebagai domain fungsi asal.</li>
<li>Menggunakan tanda kurung untuk memperjelas pembilang atau penyebut dalam rumus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ bijektif, maka $f^{-1}:B\to A$ memenuhi $f^{-1}(f(x))=x$ untuk semua $x\in A$ dan $f(f^{-1}(y))=y$ untuk semua $y\in B$. Pada fungsi linear $f(x)=ax+b$ dengan domain dan kodomain $\mathbb{R}$ serta $a\ne0$, rumus akhir invers ialah $f^{-1}(x)=\frac{x-b}{a}$ dengan domain dan kodomain invers juga $\mathbb{R}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis hasil penyelesaian persamaan yang telah ditukar sebagai $y=\dots$, lalu ganti $y$ dengan $f^{-1}(x)$. Cantumkan domain dan kodomain invers bila diperlukan, dan periksa bahwa penyebut rumus tidak nol serta komposisi dengan fungsi asal menghasilkan identitas.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tentukan dan tuliskan rumus akhir invers $f(x)=\frac{2x-26}{3}$ pada $\mathbb{R}$. Mulai dari $y=\frac{2x-26}{3}$, tukar variabel menjadi $x=\frac{2y-26}{3}$, lalu $3x=2y-26$, $2y=3x+26$, dan $y=\frac{3x+26}{2}$. Jadi, rumus akhir beserta pemetaannya adalah $f^{-1}:\mathbb{R}\to\mathbb{R}$ dengan $f^{-1}(x)=\frac{3x+26}{2}$; koefisien arah fungsi asal adalah $\frac{2}{3}\ne0$.</li>
<li><strong>Latihan 1:</strong> Tentukan rumus akhir invers $g(x)=\frac{3x+37}{2}$ pada $\mathbb{R}$. <strong>Kunci:</strong> $y=\frac{3x+37}{2}$ menjadi $x=\frac{3y+37}{2}$, sehingga $2x=3y+37$ dan $y=\frac{2x-37}{3}$. Jadi, $g^{-1}(x)=\frac{2x-37}{3}$, dengan domain dan kodomain $\mathbb{R}$.</li>
<li><strong>Latihan 2:</strong> Tentukan rumus akhir invers $h(x)=\frac{x-26}{5}$ pada $\mathbb{R}$. <strong>Kunci:</strong> $y=\frac{x-26}{5}$ menjadi $x=\frac{y-26}{5}$, sehingga $5x=y-26$ dan $y=5x+26$. Jadi, $h^{-1}(x)=5x+26$, dengan domain dan kodomain $\mathbb{R}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penulisan rumus akhir merangkum prosedur invers dan pemeriksaan komposisi yang telah dibahas pada subbab sebelumnya; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menulis $f^{-1}$ tanpa argumen atau menganggapnya sebagai $\frac{1}{f(x)}$. Tuliskan $f^{-1}(x)$ secara utuh dan sertakan domain yang sesuai agar notasi serta pemetaan inversnya jelas.</p>
<p><strong>Catatan:</strong> Minta siswa menutup penyelesaian dengan satu baris yang memuat rumus, domain, dan kodomain invers.</p>
</details>
</details>

<details><summary><h2>Bab 10: Invers dan grafik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan invers fungsi dengan pencerminan grafik dan menggunakan komposisi untuk memeriksa hasil serta urutan pengerjaan.</p>

<details><summary><h3>A. Pencerminan terhadap garis diagonal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan hubungan grafik fungsi dan inversnya melalui pencerminan terhadap garis $y=x$. Pembaca dapat menentukan pasangan titik pada kedua grafik dan memeriksa syarat agar invers merupakan fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koordinat $(a,b)$ pada grafik $y=f(x)$ bertukar menjadi $(b,a)$ pada grafik invers.</li>
<li>Grafik fungsi dan invers saling mencerminkan terhadap garis diagonal $y=x$.</li>
<li>Fungsi harus satu-satu pada domain yang digunakan agar inversnya berupa fungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ bijektif, inversnya adalah fungsi $f^{-1}:B\to A$ yang memenuhi $f^{-1}(f(x))=x$ untuk setiap $x\in A$ dan $f(f^{-1}(y))=y$ untuk setiap $y\in B$. Secara grafik, pertukaran koordinat $(x,y)$ menjadi $(y,x)$ merepresentasikan pencerminan terhadap $y=x$; invers tidak terbentuk sebagai fungsi pada seluruh kodomain jika $f$ tidak satu-satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menggambar invers, ambil titik-titik $(x,f(x))$, tukar setiap pasangan menjadi $(f(x),x)$, lalu plot titik baru. Sebelum menyatakan grafik tersebut sebagai grafik $f^{-1}$, pastikan setiap garis horizontal memotong grafik $f$ paling banyak satu kali pada domain yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x-5$ dengan domain dan kodomain $\mathbb{R}$. Titik $(3,1)$ berada pada grafik karena $f(3)=2(3)-5=1$. Setelah dicerminkan, titiknya menjadi $(1,3)$. Dari $y=2x-5$, tukar $x$ dan $y$ sehingga $x=2y-5$, lalu peroleh $y=(x+5)/2$. Jadi, $f^{-1}(x)=(x+5)/2$, dan titik $(1,3)$ memang berada pada grafik invers.</li>
<li><strong>Latihan 1:</strong> Untuk $f(x)=3x+2$ pada $\mathbb{R}$, tentukan bayangan titik grafik $(4,14)$ terhadap garis $y=x$. <strong>Kunci:</strong> Tukar koordinatnya, sehingga diperoleh $(14,4)$; benar karena $f^{-1}(x)=(x-2)/3$ dan $f^{-1}(14)=4$.</li>
<li><strong>Latihan 2:</strong> Apakah $f(x)=x^2$ pada domain $\mathbb{R}$ memiliki invers yang berupa fungsi pada seluruh hasilnya? <strong>Kunci:</strong> Tidak, sebab $f(2)=f(-2)=4$, sehingga fungsi tidak satu-satu; pembatasan domain, misalnya menjadi $x\geq 0$, diperlukan agar inversnya berupa fungsi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pencerminan grafik membantu memvisualisasikan definisi invers yang dibahas pada subbab C; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang mengira setiap fungsi memiliki invers yang juga berupa fungsi tanpa memeriksa sifat satu-satu. Periksa garis horizontal pada grafik atau bandingkan keluaran untuk masukan yang berbeda sebelum menentukan invers.</p>
<p><strong>Catatan:</strong> Gunakan beberapa pasangan titik yang mudah dihitung agar arah pertukaran koordinat terlihat jelas.</p>
</details>

<details><summary><h3>B. Contoh grafik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan domain dan range fungsi yang diperlukan agar inversnya terdefinisi sebagai fungsi. Pembaca dapat menuliskan aturan invers dan menjelaskan pencerminan grafik untuk fungsi kuadrat yang dibatasi domainnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi kuadrat pada seluruh bilangan real umumnya tidak satu-satu.</li>
<li>Pembatasan domain pada satu cabang membuat fungsi kuadrat menjadi satu-satu.</li>
<li>Domain dan range invers bertukar peran dengan domain dan range fungsi asal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi bijektif $f:A\to B$, domain $f^{-1}$ adalah $B$ dan range $f^{-1}$ adalah $A$. Pada $f(x)=(x-1)^2+2$ dengan domain $x\geq 1$, range-nya adalah $y\geq 2$; pembatasan tersebut membuat fungsi satu-satu dan memungkinkan invers sebagai fungsi dari $[2,\infty)$ ke $[1,\infty)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis $y=f(x)$, tukar $x$ dan $y$, lalu selesaikan persamaan baru untuk $y$. Pilih cabang akar yang sesuai dengan domain asal; setelah itu nyatakan domain invers sebagai range fungsi asal dan range invers sebagai domain fungsi asal.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=(x-1)^2+2$ untuk $x\geq 1$. Karena $x-1\geq 0$, fungsi meningkat pada domain tersebut dan range-nya $y\geq 2$. Dari $y=(x-1)^2+2$, tukar variabel menjadi $x=(y-1)^2+2$. Maka $x-2=(y-1)^2$ dan, karena $y\geq 1$, diperoleh $y=1+\sqrt{x-2}$. Jadi, $f^{-1}(x)=1+\sqrt{x-2}$ untuk $x\geq 2$. Grafik kedua fungsi saling mencerminkan terhadap $y=x$.</li>
<li><strong>Latihan 1:</strong> Tentukan invers $f(x)=x^2+3$ dengan domain $x\geq 0$. <strong>Kunci:</strong> Range fungsi adalah $[3,\infty)$. Dari $y=x^2+3$, tukar variabel dan selesaikan dengan akar nonnegatif: $f^{-1}(x)=\sqrt{x-3}$ untuk $x\geq 3$.</li>
<li><strong>Latihan 2:</strong> Tentukan invers $g(x)=(x+2)^2$ dengan domain $x\leq -2$. <strong>Kunci:</strong> Range-nya $[0,\infty)$. Dari $y=(x+2)^2$, cabang yang memenuhi $x\leq -2$ adalah $x=-2-\sqrt{y}$, sehingga $g^{-1}(x)=-2-\sqrt{x}$ untuk $x\geq 0$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pembatasan domain menjadikan fungsi kuadrat satu-satu sehingga dapat dihubungkan dengan pemeriksaan identitas invers pada subbab C; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.9.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mengambil akar positif tanpa memeriksa cabang domain asal, padahal domain $x\leq -2$ mengharuskan akar negatif setelah variabel ditukar. Catat domain asal sebelum memilih tanda akar dan nyatakan domain invers secara terpisah.</p>
<p><strong>Catatan:</strong> Tampilkan garis $y=x$ pada sketsa agar pertukaran domain dan range tampak pada kedua grafik.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji calon invers dengan dua komposisi fungsi pada domain yang sesuai. Pembaca dapat mengidentifikasi kesalahan invers melalui substitusi dan pemeriksaan identitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi $f^{-1}\circ f$ harus menghasilkan identitas pada domain $f$.</li>
<li>Komposisi $f\circ f^{-1}$ harus menghasilkan identitas pada domain $f^{-1}$.</li>
<li>Domain komposisi ditentukan oleh keluaran fungsi yang menjadi masukan fungsi berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ bijektif dan $f^{-1}:B\to A$, maka $f^{-1}(f(x))=x$ untuk $x\in A$, sedangkan $f(f^{-1}(y))=y$ untuk $y\in B$. Kesamaan ini harus berlaku pada domain yang relevan, bukan hanya untuk satu nilai uji.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan calon $f^{-1}$ dengan menukar variabel dan menyelesaikan persamaan. Substitusikan hasil itu ke dalam $f^{-1}(f(x))$ dan $f(f^{-1}(x))$, lalu sederhanakan serta pastikan setiap masukan berada dalam domain fungsi yang digunakan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk $f(x)=3x+4$ pada $\mathbb{R}$, calon inversnya diperoleh dari $y=3x+4$, sehingga setelah pertukaran variabel didapat $f^{-1}(x)=(x-4)/3$. Pemeriksaan pertama: $f^{-1}(f(x))=((3x+4)-4)/3=x$. Pemeriksaan kedua: $f(f^{-1}(x))=3((x-4)/3)+4=x-4+4=x$. Kedua identitas berlaku untuk semua bilangan real.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $g^{-1}(x)=x/5+2$ merupakan invers dari $g(x)=5x-10$ pada $\mathbb{R}$. <strong>Kunci:</strong> $g^{-1}(g(x))=(5x-10)/5+2=x-2+2=x$ dan $g(g^{-1}(x))=5(x/5+2)-10=x+10-10=x$; ya, rumus tersebut merupakan invers.</li>
<li><strong>Latihan 2:</strong> Periksa apakah $h^{-1}(x)=x+3$ merupakan invers dari $h(x)=x-3$ pada $\mathbb{R}$. <strong>Kunci:</strong> $h^{-1}(h(x))=(x-3)+3=x$ dan $h(h^{-1}(x))=(x+3)-3=x$; ya, kedua komposisi menghasilkan identitas.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan dengan komposisi menerapkan definisi invers dan melengkapi pembacaan grafik pada subbab A; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa terkadang memeriksa hanya satu komposisi atau menyederhanakan substitusi dengan tanda yang keliru. Kerjakan kedua komposisi secara terpisah dan gunakan tanda kurung untuk setiap substitusi.</p>
<p><strong>Catatan:</strong> Minta pembaca mencantumkan domain di samping hasil pemeriksaan agar identitas tidak diterapkan di luar jangkauannya.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merangkum hubungan antara invers, domain-range, dan pencerminan grafik dalam satu argumen yang benar. Pembaca dapat menentukan apakah sebuah fungsi memiliki invers sebagai fungsi berdasarkan sifat satu-satu dan bijektifnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Invers membalik pemetaan fungsi dan menukar domain dengan range.</li>
<li>Grafik invers diperoleh dengan menukar koordinat setiap titik pada grafik asal.</li>
<li>Bijeksi pada domain dan kodomain yang dinyatakan menjamin invers sebagai fungsi dengan kodomain asal sebagai domain invers.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi $f:A\to B$ memiliki invers $f^{-1}:B\to A$ jika pemetaan tersebut bijektif. Identitas $f^{-1}(f(x))=x$ pada $A$ dan $f(f^{-1}(y))=y$ pada $B$ menyatakan bahwa invers membalik pemetaan tanpa mengubah nilai masukan semula.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyimpulkan adanya invers, tetapkan domain dan kodomain, periksa bahwa fungsi satu-satu dan onto pada kodomain tersebut, lalu tentukan aturan invers dengan menukar variabel. Verifikasi hasil melalui kedua komposisi dan cocokkan domain-range dengan pencerminan terhadap $y=x$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=(2x+1)/3$ dengan domain dan kodomain $\mathbb{R}$. Dari $y=(2x+1)/3$, diperoleh $3y=2x+1$, sehingga $x=(3y-1)/2$ dan $f^{-1}(x)=(3x-1)/2$. Pemeriksaan memberi $f^{-1}(f(x))=(3((2x+1)/3)-1)/2=(2x+1-1)/2=x$ dan $f(f^{-1}(x))=(2((3x-1)/2)+1)/3=(3x-1+1)/3=x$. Jadi, fungsi memiliki invers pada $\mathbb{R}$ dan titik $(2,5/3)$ pada grafik $f$ berpasangan dengan $(5/3,2)$ pada grafik invers.</li>
<li><strong>Latihan 1:</strong> Tentukan invers $g(x)=4x-7$ pada $\mathbb{R}$ dan nyatakan domain inversnya. <strong>Kunci:</strong> Dari $y=4x-7$, diperoleh $x=(y+7)/4$, sehingga $g^{-1}(x)=(x+7)/4$ dengan domain $\mathbb{R}$; fungsi linear ini bijektif pada $\mathbb{R}$.</li>
<li><strong>Latihan 2:</strong> Apakah $h(x)=x^2$ memiliki invers sebagai fungsi dari $\mathbb{R}$ ke $[0,\infty)$? <strong>Kunci:</strong> Tidak, sebab $h(1)=h(-1)=1$ sehingga tidak satu-satu; membatasi domain menjadi $[0,\infty)$ menghasilkan invers $h^{-1}(x)=\sqrt{x}$ untuk $x\geq 0$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Kesimpulan tentang dua identitas komposisi mengantar pembaca ke latihan menghitung komposisi pada subbab E; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menyebut fungsi kuadrat sebagai bijeksi tanpa menetapkan domain yang dibatasi. Nyatakan domain dan kodomain sebelum menarik kesimpulan tentang keberadaan invers.</p>
<p><strong>Catatan:</strong> Akhiri rangkuman dengan meminta pembaca menyebutkan satu alasan aljabar dan satu alasan grafik untuk mengenali invers.</p>
</details>

<details><summary><h3>E. Latihan menghitung komposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung komposisi dua fungsi dengan menyubstitusikan seluruh ekspresi fungsi bagian dalam. Pembaca dapat menentukan domain komposisi dengan memeriksa bahwa keluaran fungsi pertama yang dikerjakan menjadi masukan yang sah bagi fungsi berikutnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Notasi $(f\circ g)(x)$ berarti menghitung $g(x)$ terlebih dahulu, kemudian menerapkan $f$.</li>
<li>Komposisi bergantung pada urutan dan umumnya tidak komutatif.</li>
<li>Domain komposisi mencakup masukan yang berada di domain fungsi bagian dalam dan menghasilkan nilai dalam domain fungsi bagian luar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $g:A\to B$ dan $f:B\to C$, komposisi $f\circ g:A\to C$ didefinisikan oleh $(f\circ g)(x)=f(g(x))$. Jika domainnya tidak dinyatakan sebagai pemetaan berantai, domain komposisi harus memuat nilai $x$ yang berada di domain $g$ serta memenuhi $g(x)$ berada di domain $f$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $(f\circ g)(x)$, tulis dahulu $f(g(x))$, ganti setiap kemunculan masukan $f$ dengan seluruh ekspresi $g(x)$, lalu sederhanakan. Untuk $(g\circ f)(x)$, tukar urutan substitusinya; periksa domain sebelum menyatakan hasil akhir.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x-1$ dan $g(x)=x^2+3$, keduanya berdomain $\mathbb{R}$. Maka $(f\circ g)(x)=f(x^2+3)=2(x^2+3)-1=2x^2+5$. Sebaliknya, $(g\circ f)(x)=g(2x-1)=(2x-1)^2+3=4x^2-4x+4$. Kedua komposisi berdomain $\mathbb{R}$ dan hasilnya berbeda.</li>
<li><strong>Latihan 1:</strong> Jika $p(x)=x+5$ dan $q(x)=2x^2$, hitung $(p\circ q)(x)$. <strong>Kunci:</strong> $p(q(x))=p(2x^2)=2x^2+5$, dengan domain $\mathbb{R}$.</li>
<li><strong>Latihan 2:</strong> Jika $r(x)=3x-2$ dan $s(x)=x^2+1$, hitung $(s\circ r)(x)$. <strong>Kunci:</strong> $s(r(x))=(3x-2)^2+1=9x^2-12x+5$, dengan domain $\mathbb{R}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Perbedaan $f\circ g$ dan $g\circ f$ mempersiapkan pembahasan urutan pengerjaan pada subbab F; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menghitung $f(g(x))$ seolah-olah berarti $g(f(x))$ atau hanya mengganti satu bagian dari ekspresi. Tulis fungsi bagian dalam secara lengkap di dalam setiap tempat masukan fungsi bagian luar.</p>
<p><strong>Catatan:</strong> Bandingkan hasil kedua urutan menggunakan fungsi yang sama agar sifat tidak komutatif terlihat melalui perhitungan.</p>
</details>

<details><summary><h3>F. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan fungsi yang dikerjakan lebih dahulu dari notasi komposisi dan memeriksa hasil dengan masukan uji. Pembaca dapat menerapkan aturan urutan invers komposisi serta memperhatikan syarat domainnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada $(f\circ g)(x)$, fungsi $g$ diterapkan lebih dahulu daripada $f$.</li>
<li>Komposisi dengan urutan berbeda dapat menghasilkan fungsi yang berbeda.</li>
<li>Jika fungsi-fungsi yang terlibat bijektif dan komposisinya terdefinisi, $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi ditulis $(f\circ g)(x)=f(g(x))$, sehingga urutan pembacaan dari dalam ke luar adalah $g$ lalu $f$. Untuk fungsi bijektif dengan domain dan kodomain yang cocok, invers komposisi memenuhi $(f\circ g)^{-1}(y)=g^{-1}(f^{-1}(y))$ pada domain hasil komposisi; urutan invers berbalik agar pemetaan dibatalkan satu per satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lingkari fungsi di dalam tanda kurung komposisi untuk menentukan langkah pertama, lalu substitusikan keluarannya ke fungsi berikutnya. Untuk memeriksa urutan, hitung kedua komposisi secara terpisah atau uji keduanya pada masukan yang sama; untuk invers komposisi, terapkan invers fungsi luar terlebih dahulu, lalu invers fungsi dalam.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=x+4$ dan $g(x)=3x$ pada $\mathbb{R}$. Untuk $(f\circ g)(x)$, kerjakan $g$ lebih dahulu: $f(g(x))=f(3x)=3x+4$. Untuk $(g\circ f)(x)$, kerjakan $f$ lebih dahulu: $g(f(x))=g(x+4)=3x+12$. Pada $x=2$, hasilnya masing-masing $10$ dan $18$, sehingga urutan memang memengaruhi hasil. Selain itu, $f^{-1}(x)=x-4$ dan $g^{-1}(x)=x/3$, maka $(f\circ g)^{-1}(x)=g^{-1}(f^{-1}(x))=(x-4)/3$, sesuai dengan invers dari $3x+4$.</li>
<li><strong>Latihan 1:</strong> Diberikan $p(x)=x-2$ dan $q(x)=5x$. Hitung $(p\circ q)(x)$ dan $(q\circ p)(x)$. <strong>Kunci:</strong> $(p\circ q)(x)=p(5x)=5x-2$, sedangkan $(q\circ p)(x)=q(x-2)=5x-10$; urutan pengerjaan menghasilkan aturan berbeda.</li>
<li><strong>Latihan 2:</strong> Jika $u(x)=2x+1$ dan $v(x)=x-3$, tentukan $(u\circ v)^{-1}(x)$. <strong>Kunci:</strong> $(u\circ v)(x)=u(x-3)=2x-5$, sehingga inversnya diperoleh dari $y=2x-5$, yaitu $(u\circ v)^{-1}(x)=(x+5)/2$. Aturan komposisi invers juga memberi $v^{-1}(u^{-1}(x))=(x-1)/2+3=(x+5)/2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Aturan membalik urutan pada invers komposisi menggunakan definisi invers yang diperiksa pada subbab C; Sumber: Hammack, R. (2018), <em>Book of Proof</em>, Bab 12.5.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering membaca $(f\circ g)(x)$ dengan menerapkan $f$ lebih dahulu karena nama $f$ tertulis pertama. Bacalah ekspresi dari dalam ke luar dan uji hasil dengan satu nilai masukan untuk mendeteksi urutan yang tertukar.</p>
<p><strong>Catatan:</strong> Bedakan urutan dalam komposisi fungsi dari urutan saat menuliskan nama fungsi pada notasi komposisi invers.</p>
</details>
</details>

<details><summary><h2>Bab 11: Komposisi dengan invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntun pembaca menggunakan komposisi untuk menguji invers sekaligus memahami mengapa urutan fungsi berbalik saat invers komposisi dibentuk.</p>
<details><summary><h3>A. Hasil fungsi identitas</h3></summary>
<p><strong>Brief:</strong> Mengenali fungsi identitas sebagai hasil komposisi suatu fungsi dengan inversnya pada domain dan kodomain yang sesuai.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung $f^{-1}(f(x))$ dan $f(f^{-1}(x))$ untuk fungsi bijektif sederhana pada himpunan yang dinyatakan. Pembaca dapat menjelaskan mengapa kedua komposisi tersebut menghasilkan fungsi identitas pada himpunan yang berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi identitas $I_A$ memetakan setiap anggota himpunan $A$ ke dirinya sendiri.</li>
<li>Komposisi $f^{-1}\circ f$ mengembalikan masukan dari domain $f$.</li>
<li>Komposisi $f\circ f^{-1}$ mengembalikan masukan dari kodomain $f$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi bijektif $f:A\to B$, inversnya $f^{-1}:B\to A$ memenuhi $f^{-1}(f(a))=a$ untuk setiap $a\in A$ dan $f(f^{-1}(b))=b$ untuk setiap $b\in B$. Dengan demikian, $f^{-1}\circ f=I_A$ dan $f\circ f^{-1}=I_B$; komposisi pertama berdomain $A$, sedangkan komposisi kedua berdomain $B$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan invers $f^{-1}$, lalu substitusikan $f(x)$ ke dalam rumus invers untuk memeriksa $f^{-1}(f(x))=x$. Secara terpisah, substitusikan $f^{-1}(x)$ ke dalam $f$ untuk memeriksa $f(f^{-1}(x))=x$, sambil memastikan bahwa setiap masukan berada pada domain komposisinya.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f:\mathbb{R}\to\mathbb{R}$ dengan $f(x)=3x-7$. Karena koefisien $x$ tidak nol, $f$ bijektif dan $f^{-1}(x)=\frac{x+7}{3}$. Maka $(f^{-1}\circ f)(x)=\frac{(3x-7)+7}{3}=x$ dan $(f\circ f^{-1})(x)=3\left(\frac{x+7}{3}\right)-7=x$; keduanya merupakan fungsi identitas pada $\mathbb{R}$.</li>
<li><strong>Latihan 1:</strong> Untuk $g:\mathbb{R}\to\mathbb{R}$, $g(x)=5x+2$, tentukan $g^{-1}$ dan hitung kedua komposisi. <strong>Kunci:</strong> $g^{-1}(x)=\frac{x-2}{5}$. Diperoleh $g^{-1}(g(x))=\frac{5x+2-2}{5}=x$ dan $g(g^{-1}(x))=5\left(\frac{x-2}{5}\right)+2=x$.</li>
<li><strong>Latihan 2:</strong> Untuk $h:\mathbb{R}\to\mathbb{R}$, $h(x)=\frac{x}{4}-6$, tentukan $h^{-1}$ dan periksa kedua komposisi. <strong>Kunci:</strong> $h^{-1}(x)=4(x+6)$. Maka $h^{-1}(h(x))=4\left(\frac{x}{4}-6+6\right)=x$ dan $h(h^{-1}(x))=\frac{4(x+6)}{4}-6=x$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Identitas komposisi menjadi dasar untuk memeriksa kandidat invers pada Subbab C; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kerap menyatakan kedua komposisi sama dengan identitas tanpa membedakan himpunan tempat identitas itu bekerja. Cantumkan domain masing-masing komposisi dan periksa bahwa fungsi yang dimasukkan sesuai dengan domainnya.</p>
<p><strong>Catatan:</strong> Tekankan bahwa simbol $I_A$ dan $I_B$ dapat mewakili fungsi identitas yang berbeda jika himpunan $A$ dan $B$ berbeda.</p>
</details>
<details><summary><h3>B. Contoh dua arah</h3></summary>
<p><strong>Brief:</strong> Menguji hubungan invers dengan menghitung kedua arah komposisi, bukan hanya satu.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa pasangan fungsi sebagai kandidat invers dengan menghitung kedua komposisi secara simbolis. Pembaca dapat membedakan hasil yang membuktikan kedua fungsi saling invers dari hasil yang hanya memeriksa satu arah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengujian arah pertama adalah $g(f(x))$ pada domain $f$.</li>
<li>Pengujian arah kedua adalah $f(g(x))$ pada domain $g$.</li>
<li>Kedua hasil harus berupa identitas pada domain yang bersangkutan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f:A\to B$ dan $g:B\to A$, fungsi $g$ merupakan invers $f$ jika $g\circ f=I_A$ dan $f\circ g=I_B$. Syarat bijektif pada $f$ menjamin inversnya terdefinisi sebagai fungsi $B\to A$; perhitungan harus mengikuti domain dan kodomain tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji pasangan $f$ dan $g$, hitung $g(f(x))$ dengan $x\in A$, lalu hitung $f(g(y))$ dengan $y\in B$. Sederhanakan masing-masing hasil dan pastikan keduanya sama dengan masukan awal pada himpunan yang tepat.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f:\mathbb{R}\to\mathbb{R}$, $f(x)=2x+5$, dan $g:\mathbb{R}\to\mathbb{R}$, $g(x)=\frac{x-5}{2}$. Arah pertama: $g(f(x))=\frac{(2x+5)-5}{2}=x$. Arah kedua: $f(g(x))=2\left(\frac{x-5}{2}\right)+5=x-5+5=x$. Jadi, $g=f^{-1}$ dan kedua fungsi tersebut bijektif.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $p(x)=3x-4$ dan $q(x)=\frac{x+4}{3}$ saling invers pada $\mathbb{R}$. <strong>Kunci:</strong> $q(p(x))=\frac{3x-4+4}{3}=x$ dan $p(q(x))=3\left(\frac{x+4}{3}\right)-4=x$; ya, keduanya saling invers.</li>
<li><strong>Latihan 2:</strong> Periksa apakah $r(x)=x+2$ dan $s(x)=x-1$ saling invers pada $\mathbb{R}$. <strong>Kunci:</strong> $s(r(x))=x+1\ne x$, sehingga keduanya bukan pasangan invers; pemeriksaan satu arah ini sudah cukup untuk menolak klaim.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan untuk menetapkan pemetaan serta menyederhanakan hasil.</p>
<h4>Keterkaitan</h4>
<p>Pengujian dua arah menerapkan identitas yang dibahas pada Subbab A dan menjadi cara langsung memeriksa hasil pada Subbab C; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang berhenti setelah satu komposisi menghasilkan $x$, padahal contoh pasangan yang tidak cocok dapat lolos dari pemeriksaan sepihak. Hitung kedua komposisi, kecuali tujuan soal hanya menolak suatu pasangan dan satu kegagalan sudah ditemukan.</p>
<p><strong>Catatan:</strong> Gunakan nama variabel masukan yang berbeda jika domain dan kodomain sedang dibandingkan.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memvalidasi hasil invers dengan substitusi dan pemeriksaan domain, termasuk untuk fungsi yang domainnya dibatasi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi rumus invers dengan menghitung dua komposisi pada domain yang dinyatakan. Pembaca dapat menjelaskan mengapa pembatasan domain diperlukan ketika fungsi asal tidak injektif pada seluruh domain alaminya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi langsung dapat mengonfirmasi atau membantah rumus invers yang diajukan.</li>
<li>Fungsi kuadrat perlu dibatasi domainnya agar menjadi bijektif pada kodomain yang sesuai.</li>
<li>Domain invers sama dengan kodomain fungsi asal, sedangkan kodomain invers sama dengan domain fungsi asal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ bijektif, kandidat $g:B\to A$ terverifikasi sebagai $f^{-1}$ ketika $g(f(a))=a$ untuk setiap $a\in A$ dan $f(g(b))=b$ untuk setiap $b\in B$. Misalnya, $f(x)=x^2$ tidak injektif pada $\mathbb{R}$, tetapi pembatasan $f:[0,\infty)\to[0,\infty)$ bijektif dengan invers $f^{-1}(x)=\sqrt{x}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat domain dan kodomain fungsi asal; substitusikan masukan ke kandidat invers dan kandidat invers ke fungsi asal. Sederhanakan kedua hasil, lalu pastikan bahwa akar, penyebut, dan setiap masukan yang digunakan memenuhi syarat domain, termasuk syarat nonnegatif untuk $\sqrt{x}$ pada bilangan real.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f:[0,\infty)\to[0,\infty)$ dengan $f(x)=x^2+1$. Fungsi ini bijektif pada himpunan yang dinyatakan dan kandidat inversnya $g(x)=\sqrt{x-1}$ dengan domain $[1,\infty)$. Untuk $x\ge0$, $g(f(x))=\sqrt{x^2+1-1}=\sqrt{x^2}=x$. Untuk $y\ge1$, $f(g(y))=(\sqrt{y-1})^2+1=y$. Jadi, $f^{-1}(x)=\sqrt{x-1}$ untuk $x\ge1$.</li>
<li><strong>Latihan 1:</strong> Verifikasi invers $f(x)=x^2-4$ untuk $f:[0,\infty)\to[-4,\infty)$. <strong>Kunci:</strong> Kandidatnya $g(y)=\sqrt{y+4}$ untuk $y\ge-4$. Diperoleh $g(f(x))=\sqrt{x^2}=x$ karena $x\ge0$, dan $f(g(y))=(\sqrt{y+4})^2-4=y$.</li>
<li><strong>Latihan 2:</strong> Periksa apakah $g(x)=\sqrt{x}$ merupakan invers $f(x)=x^2$ jika $f:\mathbb{R}\to[0,\infty)$. <strong>Kunci:</strong> Tidak, sebab $f$ tidak injektif pada $\mathbb{R}$; misalnya $f(3)=f(-3)=9$. Bahkan $g(f(x))=\sqrt{x^2}=|x|$, bukan $x$ untuk semua $x\in\mathbb{R}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya menjadi prasyarat untuk memeriksa pemetaan dan substitusi.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan domain pada fungsi kuadrat memperjelas syarat bijektif yang mendasari pengujian dua arah di Subbab B; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.9.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menulis $\sqrt{x^2}=x$ tanpa memperhatikan bahwa secara umum $\sqrt{x^2}=|x|$. Nyatakan pembatasan $x\ge0$ terlebih dahulu atau gunakan nilai mutlak ketika domain mencakup bilangan negatif.</p>
<p><strong>Catatan:</strong> Tuliskan domain invers setelah memperoleh rumusnya agar pembatasan domain tidak hilang saat pemeriksaan.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menarik kesimpulan logis tentang keberadaan invers dari hasil komposisi dan sifat bijektif fungsi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyimpulkan bahwa dua komposisi identitas menunjukkan sepasang fungsi saling invers pada domain dan kodomain yang sesuai. Pembaca dapat membedakan bukti keberadaan invers dari pemeriksaan satu komposisi yang belum cukup untuk menyimpulkan kedua arah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua identitas komposisi mengonfirmasi pasangan fungsi sebagai invers satu sama lain.</li>
<li>Keberadaan invers sebagai fungsi pada seluruh kodomain mensyaratkan fungsi asal bijektif.</li>
<li>Kesimpulan harus menyebutkan domain dan kodomain yang sedang diperiksa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $f:A\to B$ dan $g:B\to A$, apabila $g\circ f=I_A$ dan $f\circ g=I_B$, maka $g=f^{-1}$ dan $f=g^{-1}$. Secara ekuivalen, $f$ bijektif dan memiliki invers $f^{-1}:B\to A$; identitas komposisi tidak boleh dibaca tanpa memperhatikan himpunan asal dan tujuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun kesimpulan setelah kedua komposisi diperiksa: sebutkan hasil $g(f(x))=x$ untuk $x\in A$ dan $f(g(y))=y$ untuk $y\in B$, lalu simpulkan $g=f^{-1}$. Jika salah satu arah gagal, simpulkan bahwa pasangan tersebut bukan invers dengan menunjukkan masukan yang membuat identitas gagal.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f:\mathbb{R}\to\mathbb{R}$, $f(x)=4x+1$, dan $g:\mathbb{R}\to\mathbb{R}$, $g(x)=\frac{x-1}{4}$. Karena $g(f(x))=\frac{4x+1-1}{4}=x$ dan $f(g(y))=4\left(\frac{y-1}{4}\right)+1=y$, dapat disimpulkan bahwa $f$ dan $g$ saling invers; jadi $f^{-1}=g$.</li>
<li><strong>Latihan 1:</strong> Untuk $f(x)=2x-3$ dan $g(x)=\frac{x+3}{2}$ pada $\mathbb{R}$, nyatakan kesimpulan setelah memeriksa kedua komposisi. <strong>Kunci:</strong> $g(f(x))=\frac{2x-3+3}{2}=x$ dan $f(g(y))=2\left(\frac{y+3}{2}\right)-3=y$; maka $g=f^{-1}$.</li>
<li><strong>Latihan 2:</strong> Untuk $f(x)=x+7$ dan $g(x)=x-5$ pada $\mathbb{R}$, tentukan apakah keduanya saling invers. <strong>Kunci:</strong> $g(f(x))=x+2\ne x$, sehingga keduanya bukan invers; kegagalan identitas ini cukup untuk menolak klaim.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) berperan sebagai dasar pembacaan domain, kodomain, serta penyederhanaan.</p>
<h4>Keterkaitan</h4>
<p>Kesimpulan tentang pasangan invers merangkum identitas di Subbab A dan pengujian di Subbab B; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menyimpulkan bahwa fungsi tidak memiliki invers sama sekali hanya karena tidak memiliki invers pada domain asal yang terlalu luas. Periksa apakah pembatasan domain yang wajar dapat membuat fungsi menjadi bijektif sebelum menarik kesimpulan.</p>
<p><strong>Catatan:</strong> Minta pembaca menyertakan alasan dan himpunan yang terlibat dalam kalimat kesimpulan, bukan hanya menuliskan simbol $g=f^{-1}$.</p>
</details>
<details><summary><h3>E. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong> Memahami bahwa invers dari komposisi membalik urutan fungsi yang dikerjakan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan identitas $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ untuk fungsi-fungsi bijektif dengan domain dan kodomain yang cocok. Pembaca dapat memverifikasi rumus tersebut melalui komposisi identitas dan menghitung invers komposisi pada contoh konkret.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam $f\circ g$, fungsi $g$ dikerjakan lebih dahulu dan $f$ sesudahnya.</li>
<li>Untuk membalik hasilnya, terapkan $f^{-1}$ terlebih dahulu, lalu $g^{-1}$.</li>
<li>Identitas invers komposisi berlaku jika kedua fungsi bijektif dan komposisinya terdefinisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $g:A\to B$ dan $f:B\to C$ keduanya bijektif, maka $f\circ g:A\to C$ bijektif serta $(f\circ g)^{-1}=g^{-1}\circ f^{-1}:C\to A$. Urutan fungsi di ruas kanan berbalik karena invers pertama-tama mengembalikan keluaran $f$ ke masukannya, kemudian mengembalikan keluaran $g$ ke masukan awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan komposisi yang diberikan dan urutan penerapannya, lalu cari invers setiap fungsi. Susun invers dalam urutan terbalik, $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$, dan verifikasi dengan menghitung $(g^{-1}\circ f^{-1})\circ(f\circ g)=I_A$ serta $(f\circ g)\circ(g^{-1}\circ f^{-1})=I_C$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $g:\mathbb{R}\to\mathbb{R}$, $g(x)=2x+3$, dan $f:\mathbb{R}\to\mathbb{R}$, $f(x)=x-5$. Maka $(f\circ g)(x)=f(2x+3)=2x-2$, sehingga invers langsungnya adalah $\frac{x+2}{2}$. Di sisi lain, $f^{-1}(x)=x+5$ dan $g^{-1}(x)=\frac{x-3}{2}$, jadi $(g^{-1}\circ f^{-1})(x)=\frac{(x+5)-3}{2}=\frac{x+2}{2}$. Hasilnya cocok dan urutan invers memang terbalik.</li>
<li><strong>Latihan 1:</strong> Jika $g(x)=3x-2$ dan $f(x)=x+4$ pada $\mathbb{R}$, tentukan $(f\circ g)^{-1}$ dengan membalik urutan. <strong>Kunci:</strong> $f^{-1}(x)=x-4$ dan $g^{-1}(x)=\frac{x+2}{3}$. Maka $(f\circ g)^{-1}(x)=g^{-1}(f^{-1}(x))=\frac{(x-4)+2}{3}=\frac{x-2}{3}$; memang $(f\circ g)(x)=3x+2$.</li>
<li><strong>Latihan 2:</strong> Jika $g(x)=x-6$ dan $f(x)=5x+1$ pada $\mathbb{R}$, tentukan $(f\circ g)^{-1}$. <strong>Kunci:</strong> $f^{-1}(x)=\frac{x-1}{5}$ dan $g^{-1}(x)=x+6$. Maka $(f\circ g)^{-1}(x)=g^{-1}(f^{-1}(x))=\frac{x-1}{5}+6=\frac{x+29}{5}$; komposisi asalnya adalah $5x-29$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya mendukung kecocokan pemetaan dan perhitungan invers.</p>
<h4>Keterkaitan</h4>
<p>Aturan pembalikan urutan memperluas pengujian komposisi dua arah dari subbab sebelumnya ke komposisi beberapa tahap; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menulis $(f\circ g)^{-1}=f^{-1}\circ g^{-1}$ karena menyalin urutan semula. Ingat bahwa fungsi bagian dalam dikerjakan lebih dahulu, sehingga proses membalik komposisi harus dimulai dengan membatalkan fungsi bagian luar.</p>
<p><strong>Catatan:</strong> Gunakan contoh komposisi tiga tahap secara lisan untuk menegaskan bahwa pembalikan urutan berlaku untuk setiap banyak tahap yang terdefinisi.</p>
</details>
</details>

<details><summary><h2>Bab 12: Invers dari komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri mengapa invers komposisi bekerja dengan membatalkan fungsi-fungsi penyusunnya dalam urutan terbalik.</p>
<details><summary><h3>A. Urutan dibalik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menyatakan hubungan antara invers komposisi dan invers fungsi-fungsi penyusunnya dengan urutan yang benar. Siswa dapat menentukan invers komposisi dua fungsi bijektif dan memeriksa syarat keberlakuannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi $f\circ g$ menjalankan $g$ terlebih dahulu, lalu $f$.</li>
<li>Untuk membatalkan $f\circ g$, invers $f$ bekerja lebih dahulu, kemudian invers $g$.</li>
<li>Rumus $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ berlaku jika kedua fungsi bijektif pada domain dan kodomain yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $f\circ g$ didefinisikan oleh $(f\circ g)(x)=f(g(x))$ untuk setiap $x$ yang berada di domain $g$ dan hasil $g(x)$ berada di domain $f$. Jika $f:A\to B$ dan $g:C\to A$ keduanya bijektif, maka $f\circ g:C\to B$ bijektif dan inversnya adalah $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$; tidak ada penyebut yang perlu diperiksa kecuali rumus fungsi tertentu memperkenalkannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis komposisi sebagai $f(g(x))$, lalu balik urutan pembatalannya: terapkan $f^{-1}$ terlebih dahulu dan $g^{-1}$ sesudahnya. Dengan demikian, $(f\circ g)^{-1}(y)=g^{-1}(f^{-1}(y))$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=3x-5$ dan $g(x)=2x+7$, keduanya bijektif pada $\mathbb{R}$. Diperoleh $f(g(x))=3(2x+7)-5=6x+16$. Invers masing-masing ialah $f^{-1}(y)=(y+5)/3$ dan $g^{-1}(y)=(y-7)/2$. Maka $(f\circ g)^{-1}(y)=g^{-1}(f^{-1}(y))=((y+5)/3-7)/2=(y-16)/6$. Sebagai pemeriksaan, $(f\circ g)(35)=226$ dan $(f\circ g)^{-1}(226)=35$.</li>
<li><strong>Latihan 1:</strong> Jika $f(x)=x+4$ dan $g(x)=5x-2$ pada $\mathbb{R}$, tentukan $(f\circ g)^{-1}$. <strong>Kunci:</strong> $f(g(x))=5x+2$, sehingga inversnya $(y-2)/5$. Dengan urutan terbalik, $g^{-1}(f^{-1}(y))=((y-4)+2)/5=(y-2)/5$.</li>
<li><strong>Latihan 2:</strong> Jika $f(x)=2x+1$ dan $g(x)=x-6$ pada $\mathbb{R}$, tentukan $(f\circ g)^{-1}$. <strong>Kunci:</strong> $f(g(x))=2x-11$, jadi inversnya $(y+11)/2$. Urutan terbalik memberi $g^{-1}(f^{-1}(y))=( (y-1)/2)+6=(y+11)/2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Urutan pembatalan ini menjadi dasar pemeriksaan dua arah pada subbab C; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kerap menulis $(f\circ g)^{-1}=f^{-1}\circ g^{-1}$ dengan menyalin urutan fungsi semula. Hindari kesalahan itu dengan menguji pembatalan: setelah $g$ dan $f$ bekerja, pembalikan harus dimulai dari $f$.</p>
<p><strong>Catatan:</strong> Tekankan urutan pelaksanaan fungsi sebelum siswa menghafal rumus invers komposisi.</p>
</details>
<details><summary><h3>B. Contoh dua fungsi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menghitung komposisi dua fungsi yang domainnya dibatasi dan menentukan inversnya pada kodomain yang tepat. Siswa dapat menjelaskan mengapa pembatasan domain diperlukan agar fungsi yang terlibat bijektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi kuadrat $x^2$ tidak satu-satu pada seluruh bilangan real, tetapi menjadi bijektif jika domainnya dibatasi menjadi $[0,\infty)$.</li>
<li>Domain komposisi ditentukan dengan memastikan keluaran fungsi dalam berada pada domain fungsi luar.</li>
<li>Invers komposisi dapat diperoleh dengan rumus pembalikan urutan atau dengan menyelesaikan persamaan keluaran terhadap masukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambil $g:[0,\infty)\to[1,\infty)$ dengan $g(x)=2x+1$ dan $f:[1,\infty)\to[1,\infty)$ dengan $f(u)=\sqrt{u}$. Keduanya bijektif pada domain dan kodomain tersebut; karena keluaran $g$ selalu sedikitnya $1$, $f\circ g$ terdefinisi untuk semua $x\geq0$ dan bernilai dalam $[1,\infty)$. Inversnya adalah $g^{-1}(u)=(u-1)/2$ dan $f^{-1}(v)=v^2$ untuk $u,v\geq1$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $(f\circ g)(x)=\sqrt{2x+1}$. Terapkan invers dalam urutan terbalik: $(f\circ g)^{-1}(y)=g^{-1}(f^{-1}(y))=g^{-1}(y^2)=(y^2-1)/2$, dengan domain invers $y\in[1,\infty)$ dan hasil dalam $[0,\infty)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk $x=35$, diperoleh $g(35)=71$ dan $f(71)=\sqrt{71}$, sehingga $(f\circ g)(35)=\sqrt{71}$. Memasukkan hasil itu ke invers memberi $((\sqrt{71})^2-1)/2=(71-1)/2=35$. Jadi hasil komposisi dibatalkan dengan rumus invers yang telah ditentukan.</li>
<li><strong>Latihan 1:</strong> Misalkan $g(x)=3x+1$ untuk $x\geq0$ dan $f(u)=\sqrt{u}$ untuk $u\geq1$. Tentukan invers $f\circ g$. <strong>Kunci:</strong> $(f\circ g)(x)=\sqrt{3x+1}$; inversnya $g^{-1}(f^{-1}(y))=(y^2-1)/3$, dengan $y\geq1$.</li>
<li><strong>Latihan 2:</strong> Misalkan $g(x)=x+2$ untuk $x\geq0$ dan $f(u)=u^2$ untuk $u\geq2$. Tentukan invers $f\circ g$. <strong>Kunci:</strong> $(f\circ g)(x)=(x+2)^2$ dan bernilai pada $[4,\infty)$. Karena $f^{-1}(y)=\sqrt{y}$ untuk $y\geq4$ serta $g^{-1}(u)=u-2$, inversnya ialah $\sqrt{y}-2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pembatasan domain pada fungsi kuadrat memperjelas syarat bijektif yang diperlukan dalam rumus subbab A; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.9.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat memakai akar kuadrat tanpa memperhatikan bahwa domain inversnya adalah $[1,\infty)$ pada contoh ini. Tuliskan domain dan kodomain setiap fungsi sebelum menyusun komposisi agar akar, keluaran, dan inversnya tetap sesuai.</p>
<p><strong>Catatan:</strong> Gunakan contoh ini untuk memperlihatkan bahwa syarat domain bukan sekadar formalitas, melainkan menentukan apakah invers fungsi benar-benar ada.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat memeriksa kandidat invers dengan menyusun kedua komposisi dan memperoleh fungsi identitas pada domain yang sesuai. Siswa dapat menggunakan substitusi numerik sebagai pemeriksaan tambahan tanpa menggantikan bukti identitas fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Invers $h^{-1}$ harus memenuhi $h^{-1}(h(x))=x$ pada domain $h$.</li>
<li>Komposisi sebaliknya, $h(h^{-1}(y))=y$, harus berlaku pada domain $h^{-1}$.</li>
<li>Pemeriksaan numerik dapat menemukan kesalahan hitung, tetapi tidak membuktikan rumus benar untuk semua masukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi identitas pada himpunan $A$ ditulis $\operatorname{id}_A$ dan memenuhi $\operatorname{id}_A(x)=x$. Untuk fungsi bijektif $h:A\to B$, berlaku $h^{-1}\circ h=\operatorname{id}_A$ dan $h\circ h^{-1}=\operatorname{id}_B$; kedua persamaan diperiksa pada himpunan masing-masing, bukan pada domain yang tertukar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setelah memperoleh kandidat $k$ untuk invers $h$, hitung $k(h(x))$ dan $h(k(y))$ secara aljabar. Pastikan hasilnya berturut-turut $x$ dan $y$ pada domain yang benar, lalu substitusikan satu nilai yang sesuai sebagai pemeriksaan hitung tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x-4$ dan $g(x)=3x$, keduanya pada $\mathbb{R}$. Maka $h(x)=(f\circ g)(x)=3x-4$ dan kandidat inversnya $k(y)=(y+4)/3$. Pemeriksaan pertama: $k(h(x))=((3x-4)+4)/3=x$. Pemeriksaan kedua: $h(k(y))=3((y+4)/3)-4=y$. Untuk $x=62$, $h(62)=182$ dan $k(182)=62$.</li>
<li><strong>Latihan 1:</strong> Periksa apakah $k(y)=(y-3)/2$ merupakan invers dari $h(x)=2x+3$ pada $\mathbb{R}$. <strong>Kunci:</strong> Ya. $k(h(x))=((2x+3)-3)/2=x$ dan $h(k(y))=2((y-3)/2)+3=y$.</li>
<li><strong>Latihan 2:</strong> Periksa apakah $k(y)=(y+5)/4$ merupakan invers dari $h(x)=4x-5$ pada $\mathbb{R}$. <strong>Kunci:</strong> Ya. $k(h(x))=((4x-5)+5)/4=x$ dan $h(k(y))=4((y+5)/4)-5=y$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan identitas ini menguatkan rumus pembalikan urutan pada subbab A; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa terkadang hanya memeriksa satu komposisi atau satu nilai numerik lalu menyimpulkan bahwa kandidat pasti invers. Periksa kedua komposisi secara simbolis pada domain dan kodomain yang tepat, kemudian gunakan substitusi hanya untuk menguji ketelitian hitung.</p>
<p><strong>Catatan:</strong> Minta siswa menandai variabel masukan dan keluaran agar pemeriksaan kedua komposisi tidak tertukar.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat merangkum syarat dan alasan berlakunya rumus invers komposisi untuk dua fungsi bijektif. Siswa dapat membedakan kesimpulan yang sah dari penerapan rumus yang mengabaikan domain atau keterbalikan fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus invers komposisi berasal dari pembatalan fungsi paling luar terlebih dahulu.</li>
<li>Kebijektifan setiap fungsi memastikan invers tersedia dan komposisi memiliki pasangan invers.</li>
<li>Tanpa pembatasan domain yang sesuai, fungsi seperti kuadrat pada $\mathbb{R}$ tidak memiliki invers fungsi pada seluruh kodomain hasilnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $g:C\to A$ dan $f:A\to B$ bijektif, maka $h=f\circ g:C\to B$ juga bijektif. Invers $h$ adalah fungsi $h^{-1}:B\to C$ yang memenuhi $h^{-1}(h(x))=x$ untuk $x\in C$ dan $h(h^{-1}(y))=y$ untuk $y\in B$; secara khusus, $h^{-1}=g^{-1}\circ f^{-1}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyimpulkan rumus, mulai dari $y=f(g(x))$. Terapkan $f^{-1}$ pada kedua sisi sehingga $f^{-1}(y)=g(x)$, lalu terapkan $g^{-1}$ sehingga $x=g^{-1}(f^{-1}(y))$; hasil ini menunjukkan $(f\circ g)^{-1}(y)=g^{-1}(f^{-1}(y))$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Ambil $f(x)=5x+2$ dan $g(x)=x/4$ pada $\mathbb{R}$. Keduanya bijektif, dengan $f^{-1}(y)=(y-2)/5$ dan $g^{-1}(u)=4u$. Komposisinya $(f\circ g)(x)=5(x/4)+2=5x/4+2$, sehingga inversnya $g^{-1}(f^{-1}(y))=4((y-2)/5)=(4y-8)/5$. Untuk $x=49$, hasil komposisi ialah $269/4$ dan inversnya mengembalikan $49$.</li>
<li><strong>Latihan 1:</strong> Untuk $f(x)=2x-1$ dan $g(x)=3x+4$ pada $\mathbb{R}$, tentukan invers $f\circ g$. <strong>Kunci:</strong> $f(g(x))=6x+7$, jadi inversnya $(y-7)/6$. Rumus berurutan memberi $g^{-1}(f^{-1}(y))=((y+1)/2-4)/3=(y-7)/6$.</li>
<li><strong>Latihan 2:</strong> Untuk $f(x)=x+6$ dan $g(x)=4x-3$ pada $\mathbb{R}$, tentukan invers $f\circ g$. <strong>Kunci:</strong> $f(g(x))=4x+3$, sehingga inversnya $(y-3)/4$. Dengan urutan terbalik, $g^{-1}(f^{-1}(y))=((y-6)+3)/4=(y-3)/4$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Kesimpulan tentang syarat bijektif menyiapkan penulisan rumus umum pada subbab E; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menganggap setiap fungsi memiliki invers, termasuk fungsi yang tidak satu-satu pada domainnya. Periksa kebijektifan atau batasi domain secara sah sebelum menerapkan rumus invers komposisi.</p>
<p><strong>Catatan:</strong> Arahkan siswa menjelaskan alasan urutan terbalik dengan operasi pembatalan, bukan hanya mengulang rumus.</p>
</details>
<details><summary><h3>E. Menuliskan rumus akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menuliskan rumus akhir invers komposisi dengan tanda kurung dan urutan fungsi yang tepat. Siswa dapat menyertakan syarat bijektif serta domain dan kodomain yang diperlukan dalam pernyataan rumus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus umum dua fungsi adalah $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$, bukan $f^{-1}\circ g^{-1}$.</li>
<li>Penulisan evaluasi rumus perlu mempertahankan pengelompokan $g^{-1}(f^{-1}(y))$.</li>
<li>Untuk tiga fungsi bijektif, invers komposisi membalik urutan ketiga inversnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi bijektif $g:C\to A$ dan $f:A\to B$, komposisi $f\circ g:C\to B$ memiliki invers $(f\circ g)^{-1}:B\to C$. Notasi lengkapnya ialah $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$, atau $(f\circ g)^{-1}(y)=g^{-1}(f^{-1}(y))$ untuk $y\in B$; domain antara harus sesuai agar setiap komposisi terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan fungsi komposisi di dalam tanda kurung sebelum memberi pangkat invers, yaitu $(f\circ g)^{-1}$. Balik urutan fungsi menjadi $g^{-1}\circ f^{-1}$, kemudian sebutkan syarat bahwa $f$ dan $g$ bijektif; untuk $f\circ g\circ h$, hasilnya $h^{-1}\circ g^{-1}\circ f^{-1}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+5$ dan $g(x)=3x-1$ pada $\mathbb{R}$. Inversnya ialah $f^{-1}(y)=(y-5)/2$ dan $g^{-1}(u)=(u+1)/3$. Maka rumus akhir ditulis $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$, sehingga $(f\circ g)^{-1}(y)=g^{-1}((y-5)/2)=(((y-5)/2)+1)/3=(y-3)/6$. Ini sesuai dengan $f(g(x))=6x+3$.</li>
<li><strong>Latihan 1:</strong> Tuliskan rumus akhir invers komposisi untuk $f(x)=4x+1$ dan $g(x)=2x-7$ pada $\mathbb{R}$. <strong>Kunci:</strong> $f^{-1}(y)=(y-1)/4$ dan $g^{-1}(u)=(u+7)/2$. Jadi $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ dan $(f\circ g)^{-1}(y)=((y-1)/4+7)/2=(y+27)/8$.</li>
<li><strong>Latihan 2:</strong> Jika $h$, $g$, dan $f$ bijektif serta komposisinya $f\circ g\circ h$, tuliskan inversnya. <strong>Kunci:</strong> $(f\circ g\circ h)^{-1}=h^{-1}\circ g^{-1}\circ f^{-1}$; urutan dibalik karena $f$ bekerja paling akhir pada komposisi asal sehingga dibatalkan paling awal.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penulisan rumus umum ini merangkum alasan pembalikan yang dibuktikan pada subbab D; Sumber: Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 5.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menulis $f^{-1}\circ g^{-1}$ atau menghilangkan tanda kurung sehingga urutan evaluasi kabur. Tulis komposisi asal dalam tanda kurung, balik urutan faktornya, lalu nyatakan fungsi paling kanan sebagai fungsi yang diterapkan lebih dahulu.</p>
<p><strong>Catatan:</strong> Pastikan rumus akhir selalu disertai syarat bijektif dan domain yang membuat setiap invers terdefinisi.</p>
</details>
</details>

<details><summary><h2>Bab 13: Kesalahan umum komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti cara mengenali dan memperbaiki kekeliruan urutan, domain, serta perhitungan saat menyusun fungsi.</p>
<details><summary><h3>A. Salah urutan</h3></summary>
<p><strong>Brief:</strong> Bedakan urutan fungsi yang disusun dengan menghitung hasil komposisi secara bertahap.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menuliskan arti $ (f\circ g)(x) $ sebagai $ f(g(x)) $ dengan benar pada sedikitnya dua contoh. Siswa dapat membandingkan $ f\circ g $ dan $ g\circ f $ menggunakan nilai fungsi yang dihitung dengan tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam $ (f\circ g)(x) $, fungsi $g$ dikerjakan lebih dahulu, lalu hasilnya dimasukkan ke fungsi $f$.</li>
<li>Notasi komposisi dibaca dari luar ke dalam, sedangkan urutan pengerjaan bergerak dari fungsi paling dalam ke paling luar.</li>
<li>Membalik urutan fungsi umumnya mengubah hasil komposisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $f\circ g$ didefinisikan dengan $(f\circ g)(x)=f(g(x))$ untuk setiap $x$ dalam domain $g$ yang hasilnya berada di domain $f$. Komposisi ini tidak mensyaratkan fungsi-fungsi tersebut bijektif; syarat utamanya adalah keluaran fungsi pertama yang dikerjakan, yaitu $g(x)$, dapat menjadi masukan bagi $f$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $(f\circ g)(a)$, hitung dahulu $g(a)$, kemudian substitusikan nilai itu ke $f$. Untuk membandingkan dengan $(g\circ f)(a)$, hitung secara terpisah $f(a)$ lalu $g(f(a))$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+3$ dan $g(x)=x^2$. Untuk $x=2$, diperoleh $(f\circ g)(2)=f(g(2))=f(4)=2(4)+3=11$, sedangkan $(g\circ f)(2)=g(f(2))=g(7)=7^2=49$. Hasilnya berbeda karena urutan pengerjaannya berbeda.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x+5$ dan $g(x)=3x$. Hitung $(f\circ g)(2)$. <strong>Kunci:</strong> $g(2)=6$, lalu $f(6)=11$, jadi $(f\circ g)(2)=11$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2$ dan $g(x)=x-1$. Hitung $(g\circ f)(4)$. <strong>Kunci:</strong> $f(4)=16$, lalu $g(16)=15$, jadi $(g\circ f)(4)=15$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemahaman urutan komposisi menjadi dasar untuk menentukan domain fungsi komposit pada subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menghitung $f(x)$ lebih dahulu hanya karena $f$ tertulis pertama pada $f\circ g$. Tulis bentuk $f(g(x))$ sebelum substitusi agar fungsi yang dikerjakan lebih dahulu terlihat jelas.</p>
<p><strong>Catatan:</strong> Tekankan bahwa posisi fungsi dalam notasi tidak sama dengan urutan pengerjaannya.</p>
</details>
<details><summary><h3>B. Lupa domain</h3></summary>
<p><strong>Brief:</strong> Tentukan masukan yang membuat setiap tahap komposisi terdefinisi, bukan hanya menghitung rumus hasilnya.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan domain komposisi dengan memeriksa domain fungsi bagian dalam dan syarat masukan bagi fungsi bagian luar. Siswa dapat menuliskan domain akhir dalam notasi himpunan atau interval secara tepat pada sedikitnya dua soal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masukan $x$ harus berada dalam domain $g$.</li>
<li>Nilai $g(x)$ harus berada dalam domain $f$.</li>
<li>Penyederhanaan rumus hasil komposisi tidak menghapus larangan domain yang berasal dari fungsi-fungsi asal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Domain $f\circ g$ adalah himpunan semua $x\in\operatorname{Dom}(g)$ yang memenuhi $g(x)\in\operatorname{Dom}(f)$. Jika fungsi memuat penyebut, penyebutnya tidak boleh nol; jika memuat akar kuadrat real, radikannya harus tidak negatif. Syarat bijektif tidak diperlukan untuk komposisi, tetapi relevan ketika membahas keberadaan invers suatu fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan $(f\circ g)(x)=f(g(x))$, kemudian kumpulkan syarat domain $g$ dan syarat bahwa $g(x)$ memenuhi domain $f$. Selesaikan gabungan syarat tersebut dan nyatakan domain hasilnya; jangan hanya mengandalkan rumus yang telah disederhanakan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=\sqrt{x}$ dan $g(x)=x-4$. Maka $(f\circ g)(x)=\sqrt{x-4}$. Domain $g$ adalah semua bilangan real, sedangkan syarat fungsi akar adalah $x-4\geq 0$. Jadi domain komposisi ialah $x\geq 4$, atau $[4,\infty)$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=\frac{1}{x}$ dan $g(x)=x+2$. Tentukan domain $f\circ g$. <strong>Kunci:</strong> $(f\circ g)(x)=\frac{1}{x+2}$, sehingga $x+2\ne 0$; domainnya $\mathbb{R}\setminus\{-2\}$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=\sqrt{x-1}$ dan $g(x)=2x$. Tentukan domain $f\circ g$. <strong>Kunci:</strong> $(f\circ g)(x)=\sqrt{2x-1}$; syarat $2x-1\geq 0$ memberi $x\geq \frac12$, sehingga domainnya $[\frac12,\infty)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan domain komposisi melanjutkan pemahaman urutan fungsi dari subbab A; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menganggap domain komposisi selalu sama dengan domain fungsi bagian dalam. Periksa juga apakah keluaran fungsi bagian dalam memenuhi syarat domain fungsi bagian luar.</p>
<p><strong>Catatan:</strong> Pada fungsi yang memuat akar atau penyebut, catat syarat domain sebelum melakukan penyederhanaan.</p>
</details>
<details><summary><h3>C. Menganggap selalu komutatif</h3></summary>
<p><strong>Brief:</strong> Gunakan perhitungan untuk menunjukkan bahwa pertukaran posisi fungsi umumnya mengubah komposisi.</p>
<h4>Tujuan</h4>
<p>Siswa dapat membedakan komposisi $f\circ g$ dari $g\circ f$ melalui substitusi yang benar. Siswa dapat menyatakan dengan contoh bahwa komposisi fungsi tidak selalu komutatif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sifat komutatif berarti pertukaran urutan tidak mengubah hasil, tetapi sifat ini bukan aturan umum untuk komposisi fungsi.</li>
<li>Untuk menguji kesamaan dua komposisi, bandingkan rumus atau nilainya pada masukan yang sah.</li>
<li>Kesamaan pada satu masukan saja tidak membuktikan bahwa dua fungsi komposit sama untuk semua masukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi fungsi disebut komutatif untuk pasangan tertentu apabila $f\circ g=g\circ f$ pada domain yang sesuai. Secara umum, $(f\circ g)(x)=f(g(x))$ tidak harus sama dengan $(g\circ f)(x)=g(f(x))$. Kesamaan ini tidak mensyaratkan bijektivitas, tetapi domain kedua komposisi harus diperhatikan saat membandingkannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $f(g(x))$ dan $g(f(x))$ secara terpisah. Sederhanakan kedua rumus, lalu bandingkan pada domain bersama; satu nilai masukan yang memberikan hasil berbeda sudah cukup untuk menunjukkan bahwa keduanya tidak sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=3x+1$ dan $g(x)=x-2$. Diperoleh $(f\circ g)(x)=3(x-2)+1=3x-5$, sedangkan $(g\circ f)(x)=(3x+1)-2=3x-1$. Pada $x=0$, nilainya berturut-turut $-5$ dan $-1$, jadi komposisi tersebut tidak komutatif.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x+4$ dan $g(x)=2x$. Bandingkan kedua komposisi. <strong>Kunci:</strong> $(f\circ g)(x)=2x+4$, sedangkan $(g\circ f)(x)=2(x+4)=2x+8$; keduanya tidak sama.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2$ dan $g(x)=x+1$. Hitung kedua komposisi pada $x=2$. <strong>Kunci:</strong> $(f\circ g)(2)=f(3)=9$, sedangkan $(g\circ f)(2)=g(4)=5$; hasilnya berbeda.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan definisi komposisi dari subbab A untuk menguji apakah pertukaran urutan mempertahankan hasil; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menerapkan sifat komutatif penjumlahan pada komposisi fungsi tanpa menguji kedua urutannya. Hitung $f(g(x))$ dan $g(f(x))$ secara terpisah sebelum menyimpulkan keduanya sama.</p>
<p><strong>Catatan:</strong> Contoh tandingan pada satu nilai masukan dapat membantah klaim bahwa dua komposisi selalu sama.</p>
</details>
<details><summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Brief:</strong> Terapkan urutan pemeriksaan yang konsisten untuk menemukan dan membetulkan kesalahan komposisi.</p>
<h4>Tujuan</h4>
<p>Siswa dapat mengidentifikasi kesalahan substitusi atau domain pada penyelesaian komposisi dan menuliskan perbaikannya. Siswa dapat memeriksa hasil akhir dengan substitusi nilai yang memenuhi domain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tulis fungsi bagian dalam secara eksplisit di dalam fungsi bagian luar sebelum menyederhanakan.</li>
<li>Catat syarat domain dari setiap fungsi sebelum menyatakan himpunan masukan akhir.</li>
<li>Uji kembali rumus dengan nilai masukan yang sah dan hitung langsung melalui tahapan fungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $f\circ g$, bentuk yang harus dihitung adalah $f(g(x))$, dengan $x\in\operatorname{Dom}(g)$ dan $g(x)\in\operatorname{Dom}(f)$. Perbaikan yang benar mempertahankan kedua syarat itu meskipun rumus komposit dapat disederhanakan. Invers hanya dapat dibentuk sebagai fungsi pada domain dan kodomain yang sesuai apabila fungsi terkait bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah perbaikan: tulis komposisi dalam bentuk substitusi, tentukan syarat domain, sederhanakan aljabarnya, lalu uji hasil pada satu atau lebih masukan yang sah. Jika ada invers dalam soal, periksa pula bahwa komposisi dengan invers menghasilkan identitas pada domain yang dimaksud.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=\sqrt{x}$ dan $g(x)=x^2-4$. Maka $(f\circ g)(x)=\sqrt{x^2-4}$, bukan $\sqrt{x^2}-4$. Syarat domainnya $x^2-4\geq 0$, sehingga $x\leq -2$ atau $x\geq 2$. Sebagai pemeriksaan, untuk $x=3$, $g(3)=5$ dan $f(5)=\sqrt5$, sesuai dengan $\sqrt{3^2-4}=\sqrt5$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=\frac{1}{x}$ dan $g(x)=x-3$. Tentukan komposisi dan domainnya. <strong>Kunci:</strong> $(f\circ g)(x)=\frac{1}{x-3}$; penyebut tidak boleh nol, jadi domainnya $\mathbb{R}\setminus\{3\}$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=2x+1$ dan $g(x)=x^2$. Hitung $(f\circ g)(-2)$ dengan langkah yang benar. <strong>Kunci:</strong> $g(-2)=4$, lalu $f(4)=9$, jadi $(f\circ g)(-2)=9$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Daftar pemeriksaan dalam subbab ini membantu menghindari kekeliruan urutan pada subbab A dan kekeliruan domain pada subbab B; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering membetulkan hasil aljabar tetapi lupa mengembalikan syarat domain yang telah hilang saat penyederhanaan. Simpan catatan domain dari fungsi asal dan cocokkan hasil dengan substitusi langsung.</p>
<p><strong>Catatan:</strong> Minta siswa menunjukkan baris substitusi sebelum menerima bentuk akhir yang telah disederhanakan.</p>
</details>
<details><summary><h3>E. Latihan menghitung komposisi</h3></summary>
<p><strong>Brief:</strong> Latih perhitungan komposisi dari definisi hingga evaluasi nilai fungsi komposit.</p>
<h4>Tujuan</h4>
<p>Siswa dapat membentuk rumus komposisi dari dua fungsi dengan substitusi yang tepat. Siswa dapat menghitung nilai komposisi pada masukan tertentu dan mempertahankan syarat domainnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ganti setiap kemunculan variabel pada fungsi luar dengan seluruh rumus fungsi dalam.</li>
<li>Gunakan tanda kurung untuk menjaga urutan operasi saat melakukan substitusi.</li>
<li>Evaluasi fungsi komposit hanya pada masukan yang termasuk domainnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f$ dan $g$, rumus komposisi diperoleh dari $(f\circ g)(x)=f(g(x))$. Domain komposisi terdiri atas masukan yang sah bagi $g$ dan yang menghasilkan keluaran sah bagi $f$; komposisi tidak memerlukan fungsi bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan rumus $g(x)$ ke setiap masukan $x$ pada rumus $f(x)$, gunakan tanda kurung, lalu sederhanakan. Untuk menghitung $(f\circ g)(a)$, hitung $g(a)$ terlebih dahulu dan masukkan hasilnya ke $f$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x^2+1$ dan $g(x)=2x-3$. Maka $(f\circ g)(x)=(2x-3)^2+1=4x^2-12x+10$. Untuk $x=5$, diperoleh $g(5)=7$ dan $f(7)=7^2+1=50$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=3x-2$ dan $g(x)=x+4$. Tentukan $(f\circ g)(x)$. <strong>Kunci:</strong> $f(g(x))=3(x+4)-2=3x+10$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2-1$ dan $g(x)=x-2$. Hitung $(f\circ g)(3)$. <strong>Kunci:</strong> $g(3)=1$, lalu $f(1)=1^2-1=0$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Latihan substitusi ini menerapkan urutan pengerjaan yang dibahas pada subbab A; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat mengembangkan kuadrat tanpa mengalikan suku tengah dengan benar atau menghilangkan tanda kurung saat substitusi. Pertahankan tanda kurung sampai seluruh rumus fungsi dalam telah disubstitusikan.</p>
<p><strong>Catatan:</strong> Periksa hasil pengembangan dengan menghitung nilai komposisi secara bertahap pada satu masukan.</p>
</details>
<details><summary><h3>F. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong> Baca komposisi bertingkat dari fungsi terdalam ke fungsi terluar sebelum mulai menghitung.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menguraikan komposisi tiga fungsi menjadi tahapan pengerjaan yang benar. Siswa dapat menghitung nilai komposisi bertingkat dengan mencatat hasil antara pada setiap tahap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada $f\circ g\circ h$, fungsi yang dikerjakan pertama ialah $h$.</li>
<li>Catatan hasil antara mencegah fungsi diterapkan pada nilai yang salah.</li>
<li>Setiap keluaran antara harus memenuhi domain fungsi yang diterapkan pada tahap berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi bertingkat $(f\circ g\circ h)(x)$ berarti $f(g(h(x)))$, sehingga tahap pengerjaannya dimulai dari $h$. Masukan harus berada dalam domain $h$, keluaran $h(x)$ harus berada dalam domain $g$, dan keluaran $g(h(x))$ harus berada dalam domain $f$. Fungsi-fungsi itu tidak harus bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $(f\circ g\circ h)(a)$, tentukan berurutan $h(a)$, kemudian $g(h(a))$, lalu $f(g(h(a)))$. Periksa domain pada setiap tahap dan jangan menukar urutan fungsi tanpa menuliskan komposisi yang baru.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+1$, $g(x)=x^2$, dan $h(x)=x-3$. Hitung $(f\circ g\circ h)(4)$. Pertama, $h(4)=1$; berikutnya, $g(1)=1$; terakhir, $f(1)=3$. Jadi $(f\circ g\circ h)(4)=3$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x+2$, $g(x)=3x$, dan $h(x)=x-1$. Hitung $(f\circ g\circ h)(5)$. <strong>Kunci:</strong> $h(5)=4$, $g(4)=12$, lalu $f(12)=14$; hasilnya $14$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2$, $g(x)=x+1$, dan $h(x)=2x$. Hitung $(f\circ g\circ h)(2)$. <strong>Kunci:</strong> $h(2)=4$, $g(4)=5$, lalu $f(5)=25$; hasilnya $25$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan tahap demi tahap memperluas prosedur menghitung komposisi pada subbab E ke tiga fungsi; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering membaca $f\circ g\circ h$ sebagai pengerjaan $f$ lebih dahulu karena $f$ tertulis paling kiri. Tulis bentuk lengkap $f(g(h(x)))$ untuk melihat urutan fungsi dari bagian terdalam.</p>
<p><strong>Catatan:</strong> Dorong siswa menuliskan keluaran antara agar kesalahan urutan mudah ditemukan.</p>
</details>
</details>

<details><summary><h2>Bab 14: Latihan komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan, penghitungan, dan pemeriksaan urutan komposisi fungsi melalui soal bertahap.</p>
<details><summary><h3>A. Soal dua fungsi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan rumus komposisi dua fungsi dengan benar pada sedikitnya tiga soal. Pembaca dapat menyatakan syarat domain komposisi berdasarkan keluaran fungsi yang dikerjakan lebih dahulu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menafsirkan $(f\circ g)(x)$ sebagai $f(g(x))$.</li>
<li>Mengganti masukan fungsi luar dengan seluruh rumus fungsi dalam.</li>
<li>Memeriksa apakah keluaran fungsi dalam termasuk domain fungsi luar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $f\circ g$ didefinisikan oleh $(f\circ g)(x)=f(g(x))$ untuk setiap $x$ dalam domain $g$ yang hasilnya termasuk domain $f$. Jika fungsi dinyatakan pada bilangan real, syarat tersebut membatasi domain komposisi; komposisi tidak mensyaratkan kedua fungsi bijektif, tetapi invers komposisi hanya dapat dibahas sebagai fungsi invers jika komposisinya bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan $f\circ g$, tulis $f(g(x))$, substitusikan rumus $g(x)$ ke setiap masukan $f$, sederhanakan, lalu tentukan nilai $x$ yang memenuhi domain $g$ dan membuat $g(x)$ berada dalam domain $f$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+3$ dan $g(x)=x^2-1$, keduanya berdomain real. Maka $(f\circ g)(x)=f(x^2-1)=2(x^2-1)+3=2x^2+1$. Untuk $x=4$, diperoleh $g(4)=15$ dan $f(15)=33$, sesuai dengan $2(4^2)+1=33$; domain komposisi adalah semua bilangan real.</li>
<li><strong>Latihan 1:</strong> Jika $f(x)=3x-5$ dan $g(x)=x+2$, tentukan $(f\circ g)(x)$. <strong>Kunci:</strong> $f(g(x))=3(x+2)-5=3x+1$; domainnya semua bilangan real.</li>
<li><strong>Latihan 2:</strong> Jika $f(x)=\sqrt{x}$ dengan domain $x\geq 0$ dan $g(x)=x-7$, tentukan $(f\circ g)(x)$ beserta domainnya. <strong>Kunci:</strong> $(f\circ g)(x)=\sqrt{x-7}$; syarat $x-7\geq 0$ memberi domain $x\geq 7$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Komposisi dua fungsi menjadi dasar untuk menyusun komposisi berlapis pada subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <i>Precalculus</i>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kerap menulis $f(g(x))$ sebagai $f(x)g(x)$, padahal notasi itu berarti fungsi diterapkan secara berurutan, bukan dikalikan. Tulis substitusi lengkap sebelum menyederhanakan agar urutan dan domainnya dapat diperiksa.</p>
<p><strong>Catatan:</strong> Pastikan nilai fungsi dalam memenuhi syarat masukan fungsi luar sebelum menyatakan domain komposisi.</p>
</details>
<details><summary><h3>B. Soal tiga fungsi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun komposisi tiga fungsi dengan urutan yang dinyatakan secara tepat. Pembaca dapat menghitung rumus komposisi dan memeriksa syarat domain pada setiap tahap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membaca $f\circ g\circ h$ sebagai $f(g(h(x)))$.</li>
<li>Menerapkan fungsi dari bagian paling kanan menuju bagian paling kiri.</li>
<li>Memeriksa keluaran setiap tahap terhadap domain fungsi berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi tiga fungsi ditulis $(f\circ g\circ h)(x)=f(g(h(x)))$. Domainnya terdiri atas nilai $x$ yang berada dalam domain $h$, menghasilkan $h(x)$ dalam domain $g$, dan menghasilkan $g(h(x))$ dalam domain $f$; bijektivitas tidak diperlukan untuk membentuk komposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulailah dengan menghitung $h(x)$, masukkan hasilnya ke $g$, lalu masukkan $g(h(x))$ ke $f$. Tulis tanda kurung pada setiap substitusi dan gabungkan seluruh syarat domain dari ketiga tahap.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=3x-2$, $g(x)=x^2+1$, dan $h(x)=2x$, dengan domain real. Maka $(f\circ g\circ h)(x)=f(g(2x))=f((2x)^2+1)=f(4x^2+1)=3(4x^2+1)-2=12x^2+1$. Semua fungsi terdefinisi untuk setiap bilangan real, sehingga domain komposisi adalah real.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x+4$, $g(x)=2x$, dan $h(x)=x^2$, semuanya berdomain real. Tentukan $(f\circ g\circ h)(x)$. <strong>Kunci:</strong> $f(g(h(x)))=f(2x^2)=2x^2+4$; domainnya semua bilangan real.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=\sqrt{x}$, $g(x)=x-1$, dan $h(x)=x+3$, dengan domain alami masing-masing. Tentukan rumus dan domain $(f\circ g\circ h)(x)$. <strong>Kunci:</strong> $f(g(h(x)))=\sqrt{(x+3)-1}=\sqrt{x+2}$; syarat $x+2\geq 0$ memberi domain $x\geq -2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penyusunan tiga fungsi memperluas keterampilan komposisi dua fungsi dari subbab A; Sumber: Rosen, K. H. (2019), <i>Discrete Mathematics and Its Applications</i>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang mulai dari fungsi paling kiri, sehingga menghitung $h(g(f(x)))$ alih-alih $f(g(h(x)))$. Ikuti urutan dari kanan ke kiri dan periksa hasil setiap tahap sebelum melanjutkan.</p>
<p><strong>Catatan:</strong> Bentuk tanda kurung berlapis membantu menjaga agar hasil satu fungsi masuk ke fungsi yang benar.</p>
</details>
<details><summary><h3>C. Soal nilai komposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai komposisi pada masukan tertentu tanpa harus selalu menyederhanakan rumus komposisi terlebih dahulu. Pembaca dapat menunjukkan nilai antara yang dipakai pada setiap tahap penghitungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghitung fungsi yang dikerjakan lebih dahulu pada nilai masukan yang diberikan.</li>
<li>Menggunakan keluaran tersebut sebagai masukan fungsi berikutnya.</li>
<li>Memastikan semua nilai antara berada dalam domain fungsi terkait.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai komposisi pada $a$ adalah $(f\circ g)(a)=f(g(a))$, dengan syarat $a$ berada dalam domain $g$ dan $g(a)$ berada dalam domain $f$. Untuk komposisi tiga fungsi, setiap hasil antara harus memenuhi domain fungsi yang menerima hasil tersebut; tidak diperlukan syarat bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan nilai yang diberikan ke fungsi paling kanan, hitung hasilnya, lalu teruskan hasil itu ke fungsi berikutnya. Sebagai pemeriksaan, hitung pula rumus komposisi terlebih dahulu jika rumusnya sudah diketahui.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+4$ dan $g(x)=3x-1$. Untuk mencari $(f\circ g)(5)$, hitung $g(5)=3(5)-1=14$, kemudian $f(14)=14+4=18$. Jadi, $(f\circ g)(5)=18$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=2x^2$ dan $g(x)=x-3$. Tentukan $(f\circ g)(4)$. <strong>Kunci:</strong> $g(4)=1$, lalu $f(1)=2(1)^2=2$, sehingga $(f\circ g)(4)=2$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=\sqrt{x}$ dan $g(x)=x+5$. Tentukan $(f\circ g)(4)$. <strong>Kunci:</strong> $g(4)=9$, lalu $f(9)=\sqrt{9}=3$, sehingga $(f\circ g)(4)=3$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penghitungan nilai komposisi menerapkan substitusi bertahap yang menjadi dasar pembahasan solusi pada subbab D; Sumber: Larson, R. (2018), <i>Precalculus</i>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering memasukkan $a$ langsung ke fungsi luar dan mengabaikan nilai fungsi dalam. Catat nilai antara, misalnya $g(a)$, sebelum menghitung $f(g(a))$.</p>
<p><strong>Catatan:</strong> Memeriksa hasil antara merupakan cara cepat menemukan kesalahan hitung atau pelanggaran domain.</p>
</details>
<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyajikan pembahasan komposisi dengan urutan substitusi dan alasan domain yang jelas. Pembaca dapat menguji hasil rumus melalui satu nilai masukan yang memenuhi domain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengembangkan bentuk komposisi dari notasi ke rumus eksplisit.</li>
<li>Mencatat syarat domain sebelum dan sesudah substitusi.</li>
<li>Menguji kesesuaian rumus komposisi dengan perhitungan langsung.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembahasan komposisi menjelaskan kesetaraan $(f\circ g)(x)=f(g(x))$ beserta domain tempat kedua ruas terdefinisi. Jika terdapat penyebut, penyebut tidak boleh nol; jika terdapat akar kuadrat real, radikannya harus tidak negatif. Syarat bijektif tidak dibutuhkan untuk komposisi, tetapi diperlukan agar suatu fungsi memiliki invers yang terdefinisi pada seluruh kodomainnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan komposisi sebagai substitusi, sederhanakan secara bertahap, lalu selesaikan semua syarat domain. Verifikasi rumus dengan memilih nilai yang memenuhi domain dan membandingkan hasil substitusi langsung dengan hasil rumus akhir.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(u)=\frac{1}{u-2}$ dengan domain $u\neq 2$, dan $g(x)=x+1$ dengan domain real. Maka $(f\circ g)(x)=f(x+1)=\frac{1}{(x+1)-2}=\frac{1}{x-1}$. Syaratnya $x+1\neq 2$, jadi domain komposisi $x\neq 1$. Untuk memeriksa, saat $x=3$, $g(3)=4$ dan $f(4)=\frac{1}{2}$; rumus akhir juga memberi $\frac{1}{3-1}=\frac{1}{2}$.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(u)=\frac{2}{u+1}$ dengan domain $u\neq -1$ dan $g(x)=x-4$. Tentukan $(f\circ g)(x)$ dan domainnya. <strong>Kunci:</strong> $(f\circ g)(x)=\frac{2}{(x-4)+1}=\frac{2}{x-3}$; syarat $x-3\neq 0$ memberi domain $x\neq 3$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(u)=\sqrt{u}$ dan $g(x)=2x-6$. Tentukan $(f\circ g)(x)$ dan domainnya. <strong>Kunci:</strong> $(f\circ g)(x)=\sqrt{2x-6}$; syarat $2x-6\geq 0$ memberi domain $x\geq 3$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan domain dalam pembahasan ini menyiapkan pembaca untuk menguji urutan fungsi pada subbab E; Sumber: Epp, S. S. (2020), <i>Discrete Mathematics with Applications</i>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menyederhanakan pecahan lalu lupa mempertahankan nilai yang membuat penyebut asal nol. Tuliskan larangan pada penyebut sebelum menyederhanakan dan bawa syarat itu sampai jawaban akhir.</p>
<p><strong>Catatan:</strong> Sertakan satu pemeriksaan nilai agar pembahasan menunjukkan bahwa rumus dan proses langsung menghasilkan jawaban yang sama.</p>
</details>
<details><summary><h3>E. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan $f\circ g$ dari $g\circ f$ melalui rumus atau nilai tertentu. Pembaca dapat menjelaskan urutan pengerjaan dan memeriksa apakah kedua komposisi memiliki domain yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengidentifikasi fungsi yang dikerjakan lebih dahulu dari notasi komposisi.</li>
<li>Membandingkan rumus $f(g(x))$ dengan $g(f(x))$.</li>
<li>Memeriksa domain masing-masing komposisi sebelum membandingkan hasilnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi $f\circ g$ berarti $f(g(x))$, sehingga $g$ dikerjakan lebih dahulu; sedangkan $g\circ f$ berarti $g(f(x))$. Secara umum, komposisi tidak komutatif, jadi $f\circ g$ tidak selalu sama dengan $g\circ f$. Domain setiap komposisi ditentukan oleh domain fungsi dalam dan syarat domain fungsi luar; bijektivitas tidak diperlukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis setiap urutan sebagai substitusi lengkap, hitung rumusnya secara terpisah, lalu bandingkan rumus serta domain. Untuk memeriksa bahwa keduanya berbeda, cukup temukan satu nilai yang termasuk dalam kedua domain dan menghasilkan nilai komposisi yang berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+2$ dan $g(x)=3x$, keduanya berdomain real. Komposisi pertama adalah $(f\circ g)(x)=f(3x)=3x+2$, sedangkan komposisi kedua adalah $(g\circ f)(x)=g(x+2)=3(x+2)=3x+6$. Pada $x=1$, nilainya masing-masing $5$ dan $9$, sehingga urutan pengerjaan mengubah hasil.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x-1$ dan $g(x)=x^2$, keduanya berdomain real. Tentukan dan bandingkan $f\circ g$ dan $g\circ f$. <strong>Kunci:</strong> $(f\circ g)(x)=x^2-1$, sedangkan $(g\circ f)(x)=(x-1)^2=x^2-2x+1$; pada $x=0$, nilainya $-1$ dan $1$, jadi komposisinya berbeda.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=\frac{1}{x}$ dengan domain $x\neq 0$ dan $g(x)=x+1$. Tentukan domain $f\circ g$ dan $g\circ f$. <strong>Kunci:</strong> $(f\circ g)(x)=\frac{1}{x+1}$, sehingga domainnya $x\neq -1$; $(g\circ f)(x)=\frac{1}{x}+1$, sehingga domainnya $x\neq 0$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan urutan menggabungkan notasi dan perhitungan dari subbab A sampai D; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <i>Precalculus</i>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mengira komposisi boleh ditukar karena penjumlahan fungsi memiliki sifat komutatif. Tulis kedua substitusi secara terpisah dan bandingkan, termasuk domainnya, sebelum menyimpulkan keduanya sama atau berbeda.</p>
<p><strong>Catatan:</strong> Satu contoh nilai yang berbeda sudah cukup untuk membuktikan bahwa dua komposisi tidak sama.</p>
</details>
</details>

<details><summary><h2>Bab 15: Latihan invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pemilihan strategi untuk menentukan dan memeriksa invers fungsi dalam soal linear, komposisi, dan campuran.</p>

<details><summary><h3>A. Soal fungsi linear</h3></summary>
<p><strong>Brief:</strong> Latihan berfokus pada penentuan invers fungsi linear dan pemeriksaan hasilnya melalui komposisi.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan rumus invers dari fungsi linear berbentuk $f(x)=ax+b$ dengan $a\ne 0$ dalam sedikitnya tiga soal. Siswa dapat memeriksa hasil invers dengan menunjukkan bahwa komposisi kedua fungsi menghasilkan $x$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menukar peran masukan dan keluaran dengan menulis $y=f(x)$ lalu menyelesaikan persamaan untuk $x$.</li>
<li>Menggunakan syarat koefisien $a\ne 0$ agar fungsi linear memiliki invers pada domain dan kodomain $\mathbb{R}$.</li>
<li>Menguji rumus invers melalui $f^{-1}(f(x))=x$ dan $f(f^{-1}(x))=x$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi $f:A\to B$ memiliki invers $f^{-1}:B\to A$ jika pemetaan tersebut bijektif, yakni injektif dan surjektif. Untuk $f(x)=ax+b$ dengan domain dan kodomain $\mathbb{R}$, invers ada jika dan hanya jika $a\ne 0$; rumusnya $f^{-1}(x)=\frac{x-b}{a}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis $y=ax+b$, tukar $x$ dan $y$ sehingga $x=ay+b$, lalu isolasi $y$ untuk memperoleh $f^{-1}(x)=\frac{x-b}{a}$. Periksa dengan substitusi ke kedua komposisi; penyebut $a$ tidak boleh nol.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tentukan invers $f(x)=3x-44$. Misalkan $y=3x-44$, tukar variabel menjadi $x=3y-44$, sehingga $3y=x+44$ dan $y=\frac{x+44}{3}$. Jadi, $f^{-1}(x)=\frac{x+44}{3}$. Pemeriksaan: $f(f^{-1}(x))=3\left(\frac{x+44}{3}\right)-44=x$.</li>
<li><strong>Latihan 1:</strong> Tentukan invers $g(x)=5x+61$. <strong>Kunci:</strong> $y=5x+61$ memberi $x=5y+61$, sehingga $g^{-1}(x)=\frac{x-61}{5}$; koefisien $5\ne0$.</li>
<li><strong>Latihan 2:</strong> Tentukan invers $h(x)=77-2x$. <strong>Kunci:</strong> $y=77-2x$ memberi $x=77-2y$, sehingga $2y=77-x$ dan $h^{-1}(x)=\frac{77-x}{2}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Rumus invers linear menjadi bekal untuk menyelesaikan komposisi pada subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <i>Precalculus</i>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kerap mengubah tanda konstanta tanpa menukar variabel atau membagi dengan koefisien yang benar. Tulis persamaan hasil pertukaran variabel terlebih dahulu, lalu periksa komposisinya.</p>
<p><strong>Catatan:</strong> Pastikan domain dan kodomain dinyatakan sebelum menyimpulkan bahwa invers ada.</p>
</details>

<details><summary><h3>B. Soal komposisi invers</h3></summary>
<p><strong>Brief:</strong> Latihan ini membedakan invers suatu fungsi dari komposisi beberapa fungsi serta menerapkan urutan operasi dengan tepat.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan invers komposisi dua fungsi bijektif dengan membalik urutan inversnya. Siswa dapat menyelesaikan sedikitnya dua soal komposisi dan memeriksa hasil dengan identitas komposisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menerapkan identitas $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ untuk fungsi bijektif.</li>
<li>Menentukan urutan penerapan fungsi dari notasi komposisi, dengan fungsi di sebelah kanan bekerja lebih dahulu.</li>
<li>Menguji jawaban dengan mengomposisikan fungsi asal dan invers pada domain yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $f\circ g$ didefinisikan oleh $(f\circ g)(x)=f(g(x))$ untuk setiap $x$ yang berada di domain $g$ dan menghasilkan nilai dalam domain $f$. Jika $f$ dan $g$ bijektif pada domain dan kodomain yang cocok, maka $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$; urutannya berbalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan dahulu $f^{-1}$ dan $g^{-1}$, lalu gunakan $(f\circ g)^{-1}(x)=g^{-1}(f^{-1}(x))$. Substitusikan $f^{-1}(x)$ ke dalam $g^{-1}$, bukan sebaliknya, kemudian verifikasi dengan komposisi fungsi asal.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+7$ dan $g(x)=x-4$, keduanya dari $\mathbb{R}$ ke $\mathbb{R}$. Diperoleh $f^{-1}(x)=\frac{x-7}{2}$ dan $g^{-1}(x)=x+4$. Maka $(f\circ g)^{-1}(x)=g^{-1}(f^{-1}(x))=\frac{x-7}{2}+4=\frac{x+1}{2}$. Pemeriksaan: $(f\circ g)(x)=2(x-4)+7=2x-1$, yang inversnya memang $\frac{x+1}{2}$.</li>
<li><strong>Latihan 1:</strong> Untuk $p(x)=3x-2$ dan $q(x)=x+5$, tentukan $(p\circ q)^{-1}(x)$. <strong>Kunci:</strong> $p^{-1}(x)=\frac{x+2}{3}$ dan $q^{-1}(x)=x-5$, sehingga $(p\circ q)^{-1}(x)=q^{-1}(p^{-1}(x))=\frac{x+2}{3}-5=\frac{x-13}{3}$.</li>
<li><strong>Latihan 2:</strong> Untuk $r(x)=4x+1$ dan $s(x)=2x-3$, tentukan $(r\circ s)^{-1}(x)$. <strong>Kunci:</strong> $r^{-1}(x)=\frac{x-1}{4}$ dan $s^{-1}(x)=\frac{x+3}{2}$, sehingga $(r\circ s)^{-1}(x)=s^{-1}(r^{-1}(x))=\frac{(x-1)/4+3}{2}=\frac{x+11}{8}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Urutan invers komposisi memperluas perhitungan fungsi linear pada subbab A; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <i>Precalculus</i>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mempertahankan urutan komposisi saat mengambil invers, padahal urutannya harus dibalik. Tuliskan identitas $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ sebelum memasukkan rumus.</p>
<p><strong>Catatan:</strong> Pastikan keluaran setiap fungsi masih berada dalam domain fungsi yang diterapkan sesudahnya.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Soal campuran mengharuskan siswa mengenali batas domain serta menggabungkan invers dengan komposisi secara tertib.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan invers fungsi kuadrat yang dibatasi pada domain monoton dan menyebutkan kodomain hasilnya. Siswa dapat menyelesaikan soal yang memuat komposisi dan invers dengan memeriksa domain setiap tahap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menggunakan pembatasan domain agar fungsi kuadrat menjadi satu-satu dan memiliki invers.</li>
<li>Mengidentifikasi cabang akar yang sesuai dengan domain asal fungsi.</li>
<li>Menyelesaikan komposisi fungsi sambil memastikan nilai antara memenuhi syarat domain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Invers fungsi hanya ada sebagai fungsi jika pemetaan asal bijektif terhadap kodomainnya. Fungsi $f(x)=(x-2)^2+1$ pada domain $[2,\infty)$ memiliki kodomain hasil $[1,\infty)$ dan bersifat bijektif; karena itu $f^{-1}(x)=2+\sqrt{x-1}$ untuk $x\ge1$. Akar kuadrat utama bernilai tidak negatif, sesuai syarat $x-2\ge0$ pada domain asal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk fungsi kuadrat berbentuk $f(x)=(x-h)^2+k$ dengan domain $[h,\infty)$, tulis $y=(x-h)^2+k$, lalu peroleh $x=h+\sqrt{y-k}$ dan tukar variabel. Untuk komposisi, hitung nilai fungsi bagian dalam dahulu dan pastikan masukan akar memenuhi syarat tidak negatif.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tentukan invers $f(x)=(x-3)^2+4$ dengan domain $[3,\infty)$ dan kodomain $[4,\infty)$. Dari $y=(x-3)^2+4$ diperoleh $y-4=(x-3)^2$. Karena $x\ge3$, maka $x-3=\sqrt{y-4}$, sehingga $f^{-1}(x)=3+\sqrt{x-4}$ untuk $x\ge4$. Misalnya $f^{-1}(13)=3+\sqrt9=6$, dan $f(6)=13$.</li>
<li><strong>Latihan 1:</strong> Tentukan invers $g(x)=(x+2)^2-1$ dengan domain $[-2,\infty)$ dan kodomain $[-1,\infty)$. <strong>Kunci:</strong> $y+1=(x+2)^2$; karena $x+2\ge0$, diperoleh $g^{-1}(x)=-2+\sqrt{x+1}$ untuk $x\ge-1$.</li>
<li><strong>Latihan 2:</strong> Misalkan $p(x)=2x+1$ dan $q(x)=x^2$ dengan domain $[0,\infty)$. Tentukan $(q\circ p)^{-1}(x)$. <strong>Kunci:</strong> $(q\circ p)(x)=(2x+1)^2$ untuk $x\ge0$, dengan nilai keluaran minimal $1$. Maka $(q\circ p)^{-1}(x)=\frac{\sqrt{x}-1}{2}$ untuk $x\ge1$; akar utama dipilih karena $2x+1\ge1$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Pembatasan domain pada fungsi kuadrat menjadi dasar pemeriksaan invers dalam pembahasan subbab D; Sumber: Larson, R. (2018), <i>Precalculus</i>, Bab 1.9.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering mengambil akar dengan tanda positif dan negatif sekaligus sehingga memperoleh dua keluaran untuk satu masukan invers. Periksa domain asal untuk menentukan cabang akar yang benar serta nyatakan domain invers.</p>
<p><strong>Catatan:</strong> Kodomain fungsi asal harus disesuaikan dengan himpunan nilai yang benar-benar dicapai.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Bagian ini mencontohkan cara menyajikan alasan, hitungan, dan pemeriksaan jawaban secara lengkap.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menguraikan penyelesaian soal invers atau komposisi dalam langkah yang dapat diperiksa. Siswa dapat menemukan kesalahan rumus dengan menguji jawaban melalui substitusi dan syarat domain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Memisahkan langkah penentuan invers dari langkah pemeriksaan.</li>
<li>Menuliskan pembalikan urutan fungsi pada invers komposisi.</li>
<li>Memberikan domain hasil agar rumus invers berlaku tepat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ bijektif, maka untuk setiap $x\in A$ berlaku $f^{-1}(f(x))=x$ dan untuk setiap $y\in B$ berlaku $f(f^{-1}(y))=y$. Dua identitas ini menguji bahwa invers mengembalikan masukan asal dan bahwa kodomain invers sesuai dengan domain fungsi asal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membahas soal, nyatakan domain dan kodomain, tentukan bentuk invers atau komposisi, sederhanakan aljabar, lalu verifikasi dengan substitusi. Pada komposisi invers gunakan urutan terbalik; pada fungsi berakar, pertahankan syarat radikand tidak negatif.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Bahas invers $F(x)=\frac{2x-5}{3}$ dari $\mathbb{R}$ ke $\mathbb{R}$. Tulis $y=\frac{2x-5}{3}$, sehingga $3y=2x-5$, $2x=3y+5$, dan $x=\frac{3y+5}{2}$. Jadi $F^{-1}(x)=\frac{3x+5}{2}$. Pemeriksaan: $F(F^{-1}(x))=\frac{2((3x+5)/2)-5}{3}=\frac{3x}{3}=x$.</li>
<li><strong>Latihan 1:</strong> Bahas invers $G(x)=\frac{x+8}{4}$. <strong>Kunci:</strong> $y=(x+8)/4$ memberi $4y=x+8$, jadi $G^{-1}(x)=4x-8$. Pemeriksaan: $G(4x-8)=((4x-8)+8)/4=x$.</li>
<li><strong>Latihan 2:</strong> Untuk $u(x)=2x-1$ dan $v(x)=x+6$, tentukan dan periksa $(u\circ v)^{-1}(x)$. <strong>Kunci:</strong> $(u\circ v)(x)=2(x+6)-1=2x+11$, jadi inversnya $\frac{x-11}{2}$. Pemeriksaan: $(u\circ v)((x-11)/2)=2((x-11)/2)+11=x$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan melalui dua komposisi menghubungkan latihan invers linear dengan konsep fungsi invers; Sumber: Epp, S. S. (2020), <i>Discrete Mathematics with Applications</i>, Bab 7.3.</p>
<h4>Kesalahan umum</h4>
<p>Jawaban yang hanya menampilkan rumus akhir sulit diperiksa dan dapat menyembunyikan kesalahan tanda. Tampilkan transformasi aljabar serta satu pemeriksaan komposisi yang relevan.</p>
<p><strong>Catatan:</strong> Pemeriksaan substitusi melengkapi, bukan menggantikan, penjelasan tentang domain dan keberadaan invers.</p>
</details>

<details><summary><h3>E. Menuliskan rumus akhir</h3></summary>
<p><strong>Brief:</strong> Bagian ini melatih penulisan hasil akhir yang ringkas, lengkap dengan syarat berlakunya.</p>
<h4>Tujuan</h4>
<p>Siswa dapat menuliskan rumus invers disertai domain dan kodomain yang sesuai pada sedikitnya dua bentuk fungsi. Siswa dapat menyajikan rumus invers komposisi dengan urutan yang benar dan notasi yang tidak ambigu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menyertakan syarat koefisien atau domain yang menjamin invers ada.</li>
<li>Menyatakan domain fungsi invers sebagai kodomain fungsi asal.</li>
<li>Menggunakan notasi $f^{-1}$ untuk invers, bukan untuk kebalikan nilai $1/f$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi $f^{-1}$ menyatakan fungsi invers, sedangkan $\frac{1}{f(x)}$ menyatakan kebalikan nilai fungsi dan keduanya tidak sama secara umum. Jika $f:A\to B$ bijektif, maka $f^{-1}:B\to A$; untuk $f(x)=ax+b$ pada $\mathbb{R}$, rumusnya $f^{-1}(x)=\frac{x-b}{a}$ dengan syarat $a\ne0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan nama fungsi invers, rumus, domain, dan syarat keberadaannya dalam satu pernyataan. Untuk komposisi, tuliskan $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$, lalu cantumkan pembatasan domain yang diperlukan oleh fungsi-fungsi penyusunnya.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tuliskan rumus akhir untuk $H(x)=\frac{x-9}{2}$ dengan domain dan kodomain $\mathbb{R}$. Dari $y=(x-9)/2$ diperoleh $2y=x-9$, sehingga $x=2y+9$. Maka $H^{-1}:\mathbb{R}\to\mathbb{R}$, $H^{-1}(x)=2x+9$. Pemeriksaan: $H(2x+9)=((2x+9)-9)/2=x$.</li>
<li><strong>Latihan 1:</strong> Tuliskan rumus akhir invers $J(x)=7-3x$ pada $\mathbb{R}$. <strong>Kunci:</strong> $y=7-3x$ memberi $x=(7-y)/3$, sehingga $J^{-1}:\mathbb{R}\to\mathbb{R}$ dengan $J^{-1}(x)=\frac{7-x}{3}$; koefisien $-3\ne0$.</li>
<li><strong>Latihan 2:</strong> Tuliskan rumus akhir invers $K(x)=(x-1)^2$ dengan domain $[1,\infty)$ dan kodomain $[0,\infty)$. <strong>Kunci:</strong> $y=(x-1)^2$ dan $x\ge1$ memberi $x=1+\sqrt y$, sehingga $K^{-1}:[0,\infty)\to[1,\infty)$ dengan $K^{-1}(x)=1+\sqrt{x}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Penulisan rumus akhir merangkum syarat bijektif dan notasi yang digunakan sejak subbab A; Sumber: Rosen, K. H. (2019), <i>Discrete Mathematics and Its Applications</i>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menulis $f^{-1}(x)$ tanpa menyebut domain atau menganggapnya sama dengan $1/f(x)$. Sertakan pemetaan domain-kodomain dan gunakan simbol pecahan hanya untuk kebalikan nilai.</p>
<p><strong>Catatan:</strong> Rumus akhir yang baik tetap menyatakan batas berlakunya, bukan hanya bentuk aljabarnya.</p>
</details>
</details>

<details><summary><h2>Bab 16: Komposisi dalam pemrograman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara memodelkan rangkaian operasi program sebagai komposisi fungsi, lalu memeriksa urutan dan hasilnya.</p>
<details><summary><h3>A. Fungsi bertingkat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menyatakan dua fungsi berurutan sebagai satu komposisi dengan notasi yang tepat. Siswa dapat menentukan keluaran rangkaian tersebut untuk sedikitnya dua masukan yang memenuhi domain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi pertama mengubah masukan menjadi nilai antara yang menjadi masukan fungsi kedua.</li>
<li>Komposisi $g \circ f$ berarti menerapkan $f$ terlebih dahulu, kemudian $g$.</li>
<li>Nilai antara dapat dicatat untuk menelusuri alur perhitungan program.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ dan $g:B\to C$, komposisi $g\circ f:A\to C$ didefinisikan oleh $(g\circ f)(x)=g(f(x))$. Komposisi terdefinisi untuk masukan $x$ apabila $x$ berada dalam domain $f$ dan $f(x)$ berada dalam domain $g$; tidak diperlukan syarat bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $g(f(x))$, tentukan dahulu $u=f(x)$, lalu masukkan nilai $u$ ke fungsi $g$ dan hitung $g(u)$. Periksa bahwa keluaran tahap pertama termasuk domain tahap kedua.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x+3$ dan $g(u)=u^2$. Untuk $x=2$, diperoleh $f(2)=2(2)+3=7$, lalu $g(7)=7^2=49$. Jadi, $(g\circ f)(2)=49$.</li>
<li><strong>Latihan 1:</strong> Jika $f(x)=x+4$ dan $g(u)=3u$, hitung $(g\circ f)(5)$. <strong>Kunci:</strong> $f(5)=9$, lalu $g(9)=27$, sehingga hasilnya $27$.</li>
<li><strong>Latihan 2:</strong> Jika $f(x)=x^2$ dan $g(u)=u-6$, hitung $(g\circ f)(4)$. <strong>Kunci:</strong> $f(4)=16$, lalu $g(16)=10$, sehingga hasilnya $10$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Gagasan fungsi sebagai pemetaan menjadi dasar untuk memahami rangkaian fungsi pada subbab ini; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering membaca $g\circ f$ sebagai pengerjaan $g$ lebih dahulu; hindari kesalahan ini dengan menuliskan $g(f(x))$ dan menghitung nilai dalam kurung terlebih dahulu.</p>
<p><strong>Catatan:</strong> Gunakan tabel dua kolom untuk mencatat keluaran fungsi pertama dan hasil akhir saat menelusuri program.</p>
</details>
<details><summary><h3>B. Contoh dua langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menerjemahkan proses dua langkah menjadi dua fungsi yang tersusun. Siswa dapat menghitung hasil akhir dengan memperlihatkan nilai antara pada satu masukan yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap langkah program direpresentasikan oleh fungsi tersendiri.</li>
<li>Keluaran langkah pertama menjadi masukan langkah kedua.</li>
<li>Nilai antara membantu menemukan tahap yang menyebabkan kesalahan hitung.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f:A\to B$ dan $g:B\to C$, hasil proses “terapkan $f$, kemudian $g$” ditulis $(g\circ f)(x)=g(f(x))$. Domain komposisi terdiri atas masukan $x\in A$ yang memenuhi $f(x)\in\operatorname{Dom}(g)$; fungsi tidak harus bijektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis aturan tahap pertama sebagai $u=f(x)$, kemudian aturan tahap kedua sebagai $y=g(u)$. Substitusikan nilai masukan pada tahap pertama sebelum menghitung tahap kedua.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Sebuah program menambah 17 pada masukan, lalu menggandakan hasilnya. Dengan $f(x)=x+17$ dan $g(u)=2u$, untuk masukan $65$ diperoleh $f(65)=82$ dan $g(82)=164$. Jadi, $(g\circ f)(65)=164$.</li>
<li><strong>Latihan 1:</strong> Program mengurangi 8 dari masukan, lalu mengalikan hasilnya dengan 5. Hitung keluaran untuk masukan $47$. <strong>Kunci:</strong> $f(47)=47-8=39$, lalu $g(39)=5(39)=195$.</li>
<li><strong>Latihan 2:</strong> Program membagi masukan dengan 4, lalu menambahkan 6. Hitung keluaran untuk masukan $82$. <strong>Kunci:</strong> $f(82)=82/4=20{,}5$, lalu $g(20{,}5)=26{,}5$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Penerapan fungsi berurutan dalam perhitungan berkaitan dengan komposisi fungsi pada materi prakalkulus; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat keliru memasukkan nilai awal ke fungsi kedua, bukan nilai antara; tuliskan hasil fungsi pertama secara eksplisit sebelum melanjutkan.</p>
<p><strong>Catatan:</strong> Contoh pembagian memperlihatkan bahwa nilai antara boleh berupa bilangan desimal jika konteks program mengizinkannya.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat memeriksa hasil komposisi dengan menghitung setiap tahap secara terpisah. Siswa dapat mengidentifikasi apakah suatu masukan memenuhi domain kedua fungsi yang digunakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hitung nilai antara dan keluaran akhir secara terpisah.</li>
<li>Substitusi balik ke aturan fungsi untuk menguji konsistensi hasil.</li>
<li>Periksa domain, khususnya jika tahap berikutnya melibatkan pembagian atau akar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $g\circ f$, nilai yang harus diperiksa adalah $f(x)$ dan kemudian $g(f(x))$. Domain komposisi ialah $\{x\in\operatorname{Dom}(f)\mid f(x)\in\operatorname{Dom}(g)\}$; jika penyebut fungsi kedua nol pada nilai antara, komposisi tidak terdefinisi di masukan itu, dan bijektivitas tidak disyaratkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $u=f(x)$, pastikan $u$ berada dalam domain $g$, lalu hitung $y=g(u)$. Periksa dengan memasukkan kembali $u$ ke aturan $f$ dan $y$ ke aturan $g$ untuk memastikan kedua persamaan tahap benar.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x^2-1$ dan $g(u)=u/2$. Untuk $x=9$, diperoleh $f(9)=9^2-1=80$ dan $g(80)=80/2=40$. Pemeriksaan: $9^2-1=80$ dan $80/2=40$, jadi $(g\circ f)(9)=40$.</li>
<li><strong>Latihan 1:</strong> Jika $f(x)=3x+2$ dan $g(u)=u-7$, hitung serta periksa $(g\circ f)(4)$. <strong>Kunci:</strong> $f(4)=14$, $g(14)=7$; pemeriksaan $3(4)+2=14$ dan $14-7=7$.</li>
<li><strong>Latihan 2:</strong> Jika $f(x)=x-5$ dan $g(u)=1/u$, tentukan apakah $(g\circ f)(5)$ terdefinisi. <strong>Kunci:</strong> $f(5)=0$, sedangkan $g(0)=1/0$ tidak terdefinisi; komposisi tidak terdefinisi pada $x=5$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan definisi dan syarat fungsi mendukung penalaran tentang pemetaan yang dibahas dalam matematika diskret; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menyatakan komposisi terdefinisi hanya karena masukan awal memenuhi domain $f$; periksa juga apakah nilai $f(x)$ memenuhi domain $g$.</p>
<p><strong>Catatan:</strong> Biasakan menandai nilai antara yang menjadi penyebut agar pembagian dengan nol segera terdeteksi.</p>
</details>
<details><summary><h3>D. Menilai kegunaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menjelaskan kapan rangkaian dua fungsi berguna untuk memodelkan proses komputasi sederhana. Siswa dapat membedakan hasil dua urutan operasi dengan menghitungnya pada masukan yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi merangkum rangkaian langkah menjadi satu aturan keluaran.</li>
<li>Model fungsi berguna jika aturan dan domain tiap langkah dapat dinyatakan dengan jelas.</li>
<li>Dua urutan fungsi dapat menghasilkan keluaran berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $g\circ f$ adalah fungsi yang memetakan $x$ ke $g(f(x))$, selama $x$ berada dalam domain $f$ dan $f(x)$ berada dalam domain $g$. Komposisi dapat digunakan untuk memodelkan proses tanpa mensyaratkan fungsi-fungsinya bijektif; invers hanya ada sebagai fungsi pada domain dan kodomain yang sesuai jika pemetaan yang dibalik memenuhi syarat satu-ke-satu dan onto.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi makna setiap tahap, nyatakan tahap pertama sebagai $f$ dan tahap berikutnya sebagai $g$, lalu hitung $g(f(x))$. Untuk menilai kecocokan model, periksa domain, satuan atau makna keluaran, dan apakah langkah yang dimodelkan memang berlangsung dalam urutan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Suatu alat menambah 12 satuan pada nilai, lalu mengalikan hasilnya dengan 3. Dengan $f(x)=x+12$ dan $g(u)=3u$, masukan $47$ menghasilkan $f(47)=59$ dan $g(59)=177$. Model dua langkah ini berguna untuk menghitung hasil sesuai urutan yang dinyatakan.</li>
<li><strong>Latihan 1:</strong> Proses mengalikan nilai dengan 4, lalu mengurangi 9. Tentukan keluaran untuk masukan $20$. <strong>Kunci:</strong> $f(20)=80$, lalu $g(80)=80-9=71$.</li>
<li><strong>Latihan 2:</strong> Biaya sebesar $x$ dinaikkan 10 satuan, lalu dikalikan 2. Tuliskan komposisinya dan hitung untuk $x=15$. <strong>Kunci:</strong> $f(x)=x+10$, $g(u)=2u$, sehingga $(g\circ f)(15)=2(15+10)=50$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Memodelkan dua aturan berurutan berkaitan dengan penggunaan komposisi fungsi dalam prakalkulus; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menganggap komposisi selalu berguna tanpa memeriksa apakah keluaran tahap pertama bermakna sebagai masukan tahap kedua; cocokkan domain dan konteks sebelum menerima model.</p>
<p><strong>Catatan:</strong> Dalam pemrograman, manfaat komposisi terletak pada kejelasan alur, bukan pada penghapusan pemeriksaan masukan.</p>
</details>
<details><summary><h3>E. Latihan menghitung komposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menghitung nilai komposisi dengan substitusi bertahap untuk fungsi linear dan kuadrat. Siswa dapat menyatakan hasil komposisi hanya pada masukan yang termasuk domainnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kerjakan fungsi yang berada di dalam tanda kurung terlebih dahulu.</li>
<li>Masukkan hasil tahap pertama ke aturan fungsi berikutnya.</li>
<li>Gunakan domain untuk menolak masukan yang membuat ekspresi tidak terdefinisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f$ dan $g$, $(g\circ f)(x)=g(f(x))$, sedangkan $(f\circ g)(x)=f(g(x))$. Domain masing-masing komposisi adalah himpunan masukan yang membuat fungsi dalam terdefinisi dan hasilnya termasuk domain fungsi luar; tidak ada syarat bijektif untuk menghitung komposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $(g\circ f)(a)$, cari $f(a)$ dahulu, lalu hitung $g(f(a))$. Jika diminta aturan komposisi, ganti variabel fungsi luar dengan seluruh ekspresi fungsi dalam, gunakan tanda kurung, dan sederhanakan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=2x-7$ dan $g(u)=u^2+1$. Untuk $x=5$, $f(5)=2(5)-7=3$, kemudian $g(3)=3^2+1=10$. Jadi, $(g\circ f)(5)=10$.</li>
<li><strong>Latihan 1:</strong> Jika $f(x)=3x+1$ dan $g(u)=u-4$, hitung $(g\circ f)(6)$. <strong>Kunci:</strong> $f(6)=19$, lalu $g(19)=19-4=15$.</li>
<li><strong>Latihan 2:</strong> Jika $f(x)=x^2+2$ dan $g(u)=2u$, hitung $(g\circ f)(4)$. <strong>Kunci:</strong> $f(4)=16+2=18$, lalu $g(18)=36$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Notasi dan perhitungan komposisi dapat diperkuat melalui pembahasan fungsi dalam prakalkulus; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menghilangkan tanda kurung saat memasukkan ekspresi fungsi dalam, sehingga tanda operasi dapat berubah; pertahankan kurung sampai seluruh substitusi selesai.</p>
<p><strong>Catatan:</strong> Penulisan nilai antara membuat perhitungan fungsi kuadrat lebih mudah diperiksa daripada substitusi langsung sekaligus.</p>
</details>
<details><summary><h3>F. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan fungsi yang harus dikerjakan lebih dahulu dari notasi komposisi. Siswa dapat membandingkan $g\circ f$ dan $f\circ g$ pada masukan yang sama serta menjelaskan perbedaan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam $g\circ f$, fungsi $f$ dikerjakan sebelum fungsi $g$.</li>
<li>Komposisi fungsi pada umumnya tidak komutatif, sehingga $g\circ f$ belum tentu sama dengan $f\circ g$.</li>
<li>Perbandingan urutan harus memakai domain yang sah untuk kedua proses yang diuji.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi didefinisikan oleh $(g\circ f)(x)=g(f(x))$ dan $(f\circ g)(x)=f(g(x))$, jika masing-masing ekspresi terdefinisi. Domain setiap komposisi mensyaratkan masukan fungsi dalam berada pada domainnya dan keluarannya berada pada domain fungsi luar; kesamaan kedua komposisi tidak dijamin dan bijektivitas tidak diperlukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai fungsi yang berada paling dekat dengan variabel sebagai langkah pertama. Hitung satu urutan sampai selesai, kemudian hitung urutan sebaliknya secara terpisah dengan masukan awal yang sama, dan bandingkan hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f(x)=x+4$ dan $g(u)=3u$. Untuk $x=82$, $(g\circ f)(82)=g(86)=3(86)=258$. Sebaliknya, $(f\circ g)(82)=f(246)=246+4=250$, sehingga urutan pengerjaan menghasilkan nilai berbeda.</li>
<li><strong>Latihan 1:</strong> Misalkan $f(x)=x-2$ dan $g(u)=2u$. Hitung kedua urutan untuk $x=10$. <strong>Kunci:</strong> $(g\circ f)(10)=g(8)=16$, sedangkan $(f\circ g)(10)=f(20)=18$.</li>
<li><strong>Latihan 2:</strong> Misalkan $f(x)=x^2$ dan $g(u)=u+3$. Hitung $(g\circ f)(2)$ dan $(f\circ g)(2)$. <strong>Kunci:</strong> $(g\circ f)(2)=g(4)=7$, sedangkan $(f\circ g)(2)=f(5)=25$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), dan aljabar komputasi (Rumpun 02) hanya digunakan sebagai prasyarat.</p>
<h4>Keterkaitan</h4>
<p>Memahami urutan komposisi memperjelas cara membaca notasi fungsi dan operasi pada fungsi; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang menghitung fungsi yang namanya muncul pertama kali dalam notasi sebagai langkah pertama; baca ekspresi dari variabel ke arah luar dan tuliskan substitusi untuk memastikan urutan.</p>
<p><strong>Catatan:</strong> Menguji dua urutan pada satu masukan yang sama merupakan cara cepat untuk menunjukkan bahwa komposisi tidak selalu dapat ditukar.</p>
</details>
</details>

<details><summary><h2>Bab 17: Soal cerita konversi ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menerjemahkan dua aturan konversi dalam cerita menjadi komposisi fungsi, lalu memeriksa makna dan urutan hasilnya.</p>
<details><summary><h3>A. Membaca dua aturan konversi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat mengenali besaran masukan dan keluaran pada dua aturan konversi yang disajikan dalam soal cerita. Siswa dapat menuliskan masing-masing aturan sebagai fungsi beserta satuan dan domain yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menandai besaran awal, besaran antara, dan besaran akhir dalam cerita.</li>
<li>Membedakan aturan pertama dari aturan kedua berdasarkan satuan keluarannya.</li>
<li>Menentukan domain berdasarkan nilai yang masuk akal dalam konteks soal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi konversi $f:A\to B$ memasangkan setiap masukan $x$ dalam domain $A$ dengan tepat satu keluaran $f(x)$ dalam kodomain $B$. Jika aturan kedua adalah $g:B\to C$, keluaran $f(x)$ harus termasuk domain $g$ agar $g(f(x))$ terdefinisi; satuan keluaran $f$ harus cocok dengan satuan masukan $g$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis setiap aturan dalam bentuk fungsi dan beri nama satuan pada variabelnya. Contohnya, jika setiap dolar ditukar menjadi 3 kupon dan mendapat tambahan 2 kupon promosi, aturan pertama ialah $f(x)=3x+2$ kupon untuk $x$ dolar; jika setiap kupon bernilai 4 poin, aturan kedua ialah $g(y)=4y$ poin untuk $y$ kupon.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Sebuah kios memberi 3 kupon untuk setiap dolar yang dibelanjakan, ditambah 2 kupon promosi. Setiap kupon dapat ditukar dengan 4 poin. Untuk belanja $x=10$ dolar, aturan pertama memberi $f(10)=3(10)+2=32$ kupon, lalu aturan kedua memberi $g(32)=4(32)=128$ poin. Satuan antara cocok karena keluaran aturan pertama berupa kupon dan masukan aturan kedua juga berupa kupon.</li>
<li><strong>Latihan 1:</strong> Setiap tiket masuk berharga Rp17.000, lalu setiap tiket menghasilkan 5 poin loyalitas. Berapa poin dari pembelian 4 tiket? <strong>Kunci:</strong> Banyak tiket menjadi masukan aturan kedua: $5(4)=20$ poin. Harga totalnya Rp68.000, tetapi tidak diperlukan untuk menghitung poin.</li>
<li><strong>Latihan 2:</strong> Sebuah layanan mengubah $x$ kilogram bahan menjadi $2x+1$ paket, lalu setiap paket berisi 6 unit. Tentukan banyak unit untuk 8 kilogram. <strong>Kunci:</strong> Jumlah paket $2(8)+1=17$, sehingga banyak unit $6(17)=102$ unit.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pencocokan keluaran satu fungsi dengan masukan fungsi berikutnya menjadi dasar menyusun komposisi pada subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa kadang mencampur satuan, misalnya memasukkan jumlah dolar langsung ke aturan yang menerima kupon; tuliskan satuan pada setiap variabel untuk mencegahnya. Siswa juga dapat mengabaikan batas nilai masukan yang ditetapkan cerita, sehingga domain perlu dicatat sebelum menghitung.</p>
<p><strong>Catatan:</strong> Pastikan pembaca dapat menunjuk satuan keluaran aturan pertama sebelum memakai aturan kedua.</p>
</details>
<details><summary><h3>B. Menyusun komposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat mengubah dua aturan berurutan dalam cerita menjadi notasi komposisi yang urutannya tepat. Siswa dapat menghitung nilai komposisi untuk sedikitnya satu masukan yang memenuhi domain kedua fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menetapkan fungsi pertama sebagai aturan yang dikerjakan lebih dahulu.</li>
<li>Menuliskan komposisi $g\circ f$ ketika $f$ diterapkan sebelum $g$.</li>
<li>Menghitung keluaran akhir dengan mempertahankan satuan pada setiap tahap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fungsi $f:A\to B$ dan $g:B\to C$, komposisi $g\circ f:A\to C$ didefinisikan oleh $(g\circ f)(x)=g(f(x))$ pada semua $x\in A$ dengan $f(x)$ berada dalam domain $g$. Notasi ini berarti $f$ dikerjakan lebih dahulu, bukan $g$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan fungsi yang mengubah besaran awal menjadi besaran antara, lalu fungsi yang mengubah besaran antara menjadi besaran akhir. Substitusikan seluruh keluaran pertama ke fungsi kedua; jika $f(x)=3x+2$ dan $g(y)=4y$, maka $(g\circ f)(x)=4(3x+2)=12x+8$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Sebuah permainan memberi $f(x)=2x+3$ token untuk $x$ misi yang diselesaikan. Setiap token kemudian ditukar menjadi 5 bintang, sehingga $g(y)=5y$. Untuk 7 misi, $f(7)=2(7)+3=17$ token dan $g(17)=5(17)=85$ bintang. Jadi $(g\circ f)(7)=g(f(7))=85$ bintang.</li>
<li><strong>Latihan 1:</strong> Sebuah mesin mengubah $x$ liter menjadi $f(x)=3x$ botol, lalu setiap botol diberi label seharga Rp2.000. Berapa nilai label untuk 8 liter? <strong>Kunci:</strong> $f(8)=24$ botol; nilai label $g(24)=2.000(24)=\text{Rp48.000}$.</li>
<li><strong>Latihan 2:</strong> Setiap peserta mengumpulkan $f(x)=x+4$ stempel, lalu setiap stempel bernilai 6 poin. Tentukan poin untuk 9 peserta jika $x$ menyatakan jumlah peserta dan seluruh stempel digabung. <strong>Kunci:</strong> $f(9)=9+4=13$ stempel; $g(13)=6(13)=78$ poin.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Komposisi yang telah disusun dapat diuji dengan memasukkan nilai ke tahap-tahap asal seperti pada subbab C; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering menulis $f(g(x))$ walaupun cerita menyuruh menerapkan $f$ terlebih dahulu; ikuti urutan perubahan besaran dari cerita. Kesalahan lain ialah hanya menghitung keluaran pertama dan lupa menerapkan aturan kedua.</p>
<p><strong>Catatan:</strong> Gunakan nama variabel berbeda untuk besaran antara agar substitusi tidak membingungkan.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat memeriksa nilai komposisi dengan menghitungnya melalui dua cara yang setara. Siswa dapat mengidentifikasi hasil yang tidak sesuai satuan atau domain pada masalah konversi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membandingkan hasil substitusi berurutan dengan hasil memakai rumus komposisi.</li>
<li>Memeriksa apakah keluaran tahap pertama dapat diterima oleh fungsi kedua.</li>
<li>Menggunakan satuan dan kisaran nilai sebagai pemeriksaan kewajaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai $g(f(x))$ terdefinisi jika $x$ berada dalam domain $f$ dan $f(x)$ berada dalam domain $g$. Pemeriksaan hasil dapat dilakukan dengan menghitung $f(x)$ lalu $g(f(x))$, kemudian membandingkannya dengan evaluasi rumus komposisi yang telah disederhanakan; kedua nilai harus sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tahap pertama, catat nilai dan satuannya, lalu hitung tahap kedua. Secara terpisah, substitusikan fungsi pertama ke fungsi kedua dan masukkan nilai awal; cocokkan kedua hasil serta pastikan satuan akhir sesuai pertanyaan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Suhu $x$ derajat Celsius diubah menjadi Fahrenheit dengan $f(x)=\frac{9}{5}x+32$, lalu angka Fahrenheit ditambah 4 untuk koreksi tampilan, yaitu $g(y)=y+4$. Untuk $x=20$, cara berurutan memberi $f(20)=36+32=68$ dan $g(68)=72$. Rumus komposisinya $g(f(x))=\frac{9}{5}x+36$, sehingga $g(f(20))=36+36=72$; kedua cara cocok.</li>
<li><strong>Latihan 1:</strong> Aturan pertama menghasilkan $f(x)=2x+1$ kemasan dari $x$ bahan, lalu aturan kedua menghasilkan $g(y)=3y$ produk. Periksa hasil untuk $x=6$. <strong>Kunci:</strong> Berurutan: $f(6)=13$, lalu $g(13)=39$. Komposisi $g(f(x))=3(2x+1)=6x+3$, sehingga $6(6)+3=39$ produk.</li>
<li><strong>Latihan 2:</strong> Suatu alat mengubah $x$ menit menjadi $f(x)=60x$ detik, lalu mengelompokkan setiap 5 detik menjadi satu unit penuh dengan aturan $g(y)=y/5$. Periksa hasil untuk 7 menit. <strong>Kunci:</strong> $f(7)=420$ detik dan $g(420)=84$ unit; komposisi $(g\circ f)(x)=60x/5=12x$, sehingga $12(7)=84$ unit.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan dua cara mendukung penarikan kesimpulan tentang arti keluaran komposisi pada subbab D; Sumber: Larson, R. (2018), <em>Precalculus</em>, Bab 1.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat memperoleh angka yang benar tetapi menyebut satuan yang salah, misalnya detik alih-alih unit; cantumkan satuan pada setiap tahap. Siswa juga kadang menyederhanakan rumus dengan keliru, sehingga hasil rumus perlu dibandingkan dengan perhitungan bertahap.</p>
<p><strong>Catatan:</strong> Pemeriksaan substitusi langsung paling bermanfaat ketika rumus komposisi mengandung beberapa operasi.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menyatakan hasil komposisi dalam kalimat yang menjawab pertanyaan cerita secara langsung. Siswa dapat membedakan nilai keluaran akhir dari besaran antara serta menyebutkan satuan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghubungkan nilai komposisi dengan pertanyaan yang diajukan.</li>
<li>Menyertakan satuan dan makna besaran akhir dalam kesimpulan.</li>
<li>Menghindari klaim yang melampaui domain atau informasi cerita.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $f:A\to B$ dan $g:B\to C$, nilai $(g\circ f)(x)$ adalah keluaran akhir di $C$ setelah $x\in A$ diubah terlebih dahulu menjadi $f(x)\in B$. Kesimpulan kontekstual harus menyebut masukan yang digunakan, keluaran akhir, serta satuan yang sesuai dengan $C$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan nilai masukan yang ditanyakan, hitung $(g\circ f)(x)$, lalu tulis satu kalimat yang menyatakan arti hasil dan satuannya. Jangan menyimpulkan nilai besaran antara sebagai jawaban jika cerita menanyakan besaran akhir.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Sebuah toko memberi $f(x)=2x+1$ kupon untuk pembelian $x$ barang. Setiap kupon mengurangi tagihan sebesar Rp3.000, sehingga penghematan untuk $y$ kupon adalah $g(y)=3.000y$ rupiah. Untuk 20 barang, $f(20)=2(20)+1=41$ kupon dan $g(41)=3.000(41)=\text{Rp123.000}$. Kesimpulannya, pembelian 20 barang menghasilkan penghematan Rp123.000.</li>
<li><strong>Latihan 1:</strong> Sebuah kelompok mengemas $f(x)=4x$ bibit ke dalam kotak, lalu setiap kotak memuat 6 bibit. Berapa kotak yang diperlukan untuk 30 bibit? <strong>Kunci:</strong> Jika aturan pertama mengubah banyak bibit menjadi jumlah kelompok berisi 4, maka $f(30)=30/4=7{,}5$ kelompok, sehingga konteks kotak utuh tidak cocok. Dengan syarat kotak harus utuh, 30 bibit memerlukan 8 kotak berkapasitas 4 bibit, dan 2 tempat tersisa.</li>
<li><strong>Latihan 2:</strong> Sebuah perjalanan menempuh $f(x)=50x$ kilometer dalam $x$ jam, lalu biaya bahan bakar dihitung sebesar Rp200 per kilometer. Tentukan kesimpulan untuk perjalanan 3 jam. <strong>Kunci:</strong> Jaraknya $f(3)=150$ km dan biaya $g(150)=200(150)=\text{Rp30.000}$. Kesimpulannya, perjalanan 3 jam menempuh 150 km dan biaya bahan bakarnya Rp30.000.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penafsiran keluaran akhir menjadi lebih kuat setelah urutan penerapan fungsi diuji pada subbab E; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat berhenti pada besaran antara, seperti jumlah kupon, padahal pertanyaan meminta nilai penghematan; baca kembali besaran yang diminta. Siswa juga dapat menuliskan angka tanpa satuan, sehingga makna jawaban menjadi tidak jelas.</p>
<p><strong>Catatan:</strong> Kesimpulan sebaiknya menjawab pertanyaan cerita dengan satuan, bukan sekadar mengulang rumus.</p>
</details>
<details><summary><h3>E. Memeriksa urutan pengerjaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Siswa dapat menentukan urutan fungsi berdasarkan alur perubahan besaran dalam cerita. Siswa dapat membandingkan dua komposisi dan menjelaskan mengapa pertukaran urutan umumnya mengubah hasil atau membuat komposisi tidak terdefinisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menggunakan kecocokan satuan untuk menetapkan fungsi yang dikerjakan lebih dahulu.</li>
<li>Membedakan $g\circ f$ dari $f\circ g$ melalui evaluasi dan makna konteks.</li>
<li>Memeriksa domain kedua urutan sebelum menyatakan komposisi dapat dihitung.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi $g\circ f$ berarti $f$ diterapkan terlebih dahulu, kemudian $g$. Komposisi $f\circ g$ memiliki urutan sebaliknya dan domainnya mensyaratkan keluaran $g$ masuk ke domain $f$; pada umumnya $g(f(x))\ne f(g(x))$, dan salah satu komposisi dapat tidak terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ikuti alur cerita dari besaran awal hingga akhir untuk memilih urutan fungsi. Untuk menguji apakah urutan dapat ditukar, hitung kedua bentuk $g(f(x))$ dan $f(g(x))$ jika domainnya memungkinkan, lalu bandingkan nilai, satuan, serta interpretasinya.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tarif layanan mula-mula ditambah biaya tetap Rp5.000, yaitu $f(x)=x+5.000$, lalu dikenai pajak 10%, yaitu $g(y)=1{,}1y$. Untuk tagihan awal Rp50.000, urutan cerita memberi $f(50.000)=55.000$ lalu $g(55.000)=60.500$ rupiah. Jika urutannya ditukar, $g(50.000)=55.000$ lalu $f(55.000)=60.000$ rupiah. Hasilnya berbeda; urutan yang sesuai cerita menghasilkan Rp60.500.</li>
<li><strong>Latihan 1:</strong> Jumlah barang $x$ mula-mula dikurangi 2, kemudian hasilnya dikalikan 3. Gunakan $f(x)=x-2$ dan $g(y)=3y$ untuk membandingkan kedua urutan saat $x=10$. <strong>Kunci:</strong> $g(f(10))=3(10-2)=24$, sedangkan $f(g(10))=3(10)-2=28$. Urutan pertama menghasilkan 24 dan urutan terbalik menghasilkan 28.</li>
<li><strong>Latihan 2:</strong> Suhu Celsius diubah ke Fahrenheit dengan $f(x)=\frac{9}{5}x+32$, lalu dinaikkan 5 derajat Fahrenheit dengan $g(y)=y+5$. Bandingkan kedua urutan untuk $x=10$. <strong>Kunci:</strong> $g(f(10))=g(50)=55$ derajat Fahrenheit. Sebaliknya, $f(g(10))=f(15)=\frac{9}{5}(15)+32=59$; urutan terbalik juga mengubah masukan sebelum konversi Celsius, sehingga maknanya berbeda.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Perbedaan urutan memperjelas bahwa komposisi mengikuti arah perubahan besaran yang telah dibaca pada subbab A; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa sering membaca $g\circ f$ dari kiri ke kanan dan mengerjakan $g$ lebih dahulu; gunakan penulisan $g(f(x))$ untuk melihat fungsi bagian dalam yang dikerjakan lebih dahulu. Siswa juga menganggap pertukaran urutan selalu aman, padahal nilai dan makna komposisi dapat berubah.</p>
<p><strong>Catatan:</strong> Dalam soal cerita, alur satuan biasanya menjadi petunjuk paling cepat untuk menemukan urutan yang benar.</p>
</details>
</details>

<details><summary><h2>Bab 18: Kajian kasus konversi suhu dan mata uang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji cara menyusun, menguji, dan menuliskan komposisi fungsi pada konversi suhu dan mata uang dengan memperhatikan satuan serta domainnya.</p>
<details><summary><h3>A. Menyusun dua fungsi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan dua fungsi berurutan untuk mengonversi dolar Amerika Serikat ke euro, lalu euro ke rupiah Indonesia. Pembaca dapat menentukan domain dan kodomain yang sesuai dengan satuan setiap fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi pertama mengubah nilai dalam USD menjadi nilai dalam EUR menggunakan kurs yang ditetapkan.</li>
<li>Fungsi kedua mengubah nilai dalam EUR menjadi nilai dalam IDR menggunakan kurs yang ditetapkan.</li>
<li>Kodomain fungsi pertama harus cocok dengan domain fungsi kedua agar keduanya dapat disusun.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan kurs tetap yang digunakan adalah 1 USD = 0,92 EUR dan 1 EUR = 17.200 IDR. Definisikan \(f:\mathbb{R}_{\ge 0}\to\mathbb{R}_{\ge 0}\) dengan \(f(x)=0{,}92x\), yang mengubah \(x\) USD menjadi EUR, serta \(g:\mathbb{R}_{\ge 0}\to\mathbb{R}_{\ge 0}\) dengan \(g(y)=17.200y\), yang mengubah \(y\) EUR menjadi IDR; kedua fungsi bijektif pada domain dan kodomain tersebut karena pengalinya positif, sedangkan kurs dalam kenyataan dapat berubah dan biaya transaksi belum diperhitungkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan satuan masukan dan keluaran setiap fungsi, tuliskan kurs sebagai faktor pengali, lalu pastikan keluaran \(f\) berunit EUR sehingga dapat menjadi masukan \(g\). Dengan definisi di atas, \(f(x)=0{,}92x\) EUR dan \(g(y)=17.200y\) IDR.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tukarkan 53 USD ke EUR dengan \(f\). Substitusikan \(x=53\): \(f(53)=0{,}92(53)=48{,}76\), jadi 53 USD setara dengan 48,76 EUR menurut kurs yang ditetapkan.</li>
<li><strong>Latihan 1:</strong> Berapa EUR yang diperoleh dari 73 USD? <strong>Kunci:</strong> \(f(73)=0{,}92(73)=67{,}16\), jadi hasilnya 67,16 EUR.</li>
<li><strong>Latihan 2:</strong> Berapa IDR untuk 2,5 EUR menurut fungsi \(g\)? <strong>Kunci:</strong> \(g(2{,}5)=17.200(2{,}5)=43.000\), jadi hasilnya 43.000 IDR.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Penyusunan fungsi ini menjadi dasar untuk mengomposisikan konversi USD ke EUR dan EUR ke IDR pada Subbab B; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat membalik kurs dengan mengalikan USD langsung dengan 17.200, padahal kurs itu menyatakan IDR per EUR. Tuliskan satuan pada setiap tahap agar faktor kurs yang digunakan cocok dengan satuan masukan.</p>
<p><strong>Catatan:</strong> Kurs pada contoh merupakan asumsi tetap untuk keperluan pembelajaran, bukan kuotasi pasar saat ini.</p>
</details>
<details><summary><h3>B. Menyusun komposisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk komposisi \(g\circ f\) dari fungsi konversi USD ke EUR dan EUR ke IDR. Pembaca dapat menghitung nilai komposisi untuk masukan tertentu serta menyatakan satuan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan \(g\circ f\) berarti menerapkan \(f\) terlebih dahulu, kemudian \(g\).</li>
<li>Komposisi menghasilkan konversi langsung dari USD ke IDR berdasarkan dua kurs yang diberikan.</li>
<li>Urutan \(f\circ g\) tidak sesuai untuk masukan dalam USD karena keluaran \(g\) berupa IDR, bukan USD.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk \(f(x)=0{,}92x\) EUR dari \(x\) USD dan \(g(y)=17.200y\) IDR dari \(y\) EUR, komposisi didefinisikan sebagai \((g\circ f)(x)=g(f(x))\). Domainnya \(\mathbb{R}_{\ge 0}\) USD dan kodomainnya \(\mathbb{R}_{\ge 0}\) IDR; komposisi terdefinisi karena keluaran \(f\) berada dalam domain \(g\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan rumus \(f(x)\) ke dalam \(g\): \((g\circ f)(x)=17.200(0{,}92x)=15.824x\). Jadi, berdasarkan kurs asumsi, setiap \(x\) USD menjadi \(15.824x\) IDR; susun fungsi dari satuan awal ke satuan akhir, bukan sekadar mengikuti urutan nama secara terbalik.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Konversikan 92 USD ke IDR melalui EUR. Pertama, \(f(92)=0{,}92(92)=84{,}64\) EUR. Berikutnya, \(g(84{,}64)=17.200(84{,}64)=1.455.808\) IDR. Dengan rumus komposisi, \(15.824(92)=1.455.808\) IDR, hasil yang sama.</li>
<li><strong>Latihan 1:</strong> Hitung hasil komposisi untuk 53 USD. <strong>Kunci:</strong> \((g\circ f)(53)=15.824(53)=838.672\) IDR.</li>
<li><strong>Latihan 2:</strong> Hitung hasil komposisi untuk 73 USD. <strong>Kunci:</strong> \((g\circ f)(73)=15.824(73)=1.155.152\) IDR.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Komposisi pada subbab ini menggunakan dua fungsi yang disusun di Subbab A dan akan diuji melalui perhitungan berurutan pada Subbab C; Sumber: Epp, S. S. (2020), <em>Discrete Mathematics with Applications</em>, Bab 7.2.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat membaca \(g\circ f\) seolah-olah \(g\) dikerjakan lebih dahulu. Tulis bentuk \(g(f(x))\) dan periksa satuan keluaran setiap langkah untuk memastikan urutannya benar.</p>
<p><strong>Catatan:</strong> Penyederhanaan menjadi satu pengali hanya berlaku karena kedua kurs dianggap tetap.</p>
</details>
<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi hasil komposisi konversi mata uang dengan dua cara, yaitu menghitung bertahap dan menggunakan rumus langsung. Pembaca dapat memeriksa kesesuaian satuan dan kewajaran nilai akhir terhadap kurs yang digunakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perhitungan bertahap harus menghasilkan nilai yang sama dengan penerapan rumus komposisi.</li>
<li>Besaran pengali komposisi dapat diperiksa dengan mengalikan kedua faktor kurs.</li>
<li>Satuan hasil harus IDR jika masukan awal dinyatakan dalam USD.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai komposisi adalah \((g\circ f)(x)=g(f(x))\), sedangkan pemeriksaan dapat dilakukan dengan membandingkan \(g(f(x))\) dan \(15.824x\). Untuk \(x\ge 0\), kedua bentuk terdefinisi dan bernilai dalam IDR; kesamaan keduanya mengikuti \(17.200\times0{,}92=15.824\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih nilai \(x\), hitung \(f(x)\) dalam EUR, lalu hitung \(g(f(x))\) dalam IDR. Secara terpisah, hitung \(15.824x\); pastikan kedua hasil sama dan catat bahwa faktor satuan EUR saling menjadi satuan perantara.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Periksa konversi 73 USD. Cara bertahap: \(f(73)=67{,}16\) EUR, lalu \(g(67{,}16)=17.200(67{,}16)=1.154. +\) . Perhitungan tepatnya \(67{,}16(17.200)=1.155.152\) IDR. Cara langsung: \(15.824(73)=1.155.152\) IDR. Kedua cara memberi hasil sama.</li>
<li><strong>Latihan 1:</strong> Periksa hasil konversi 53 USD dengan kedua cara. <strong>Kunci:</strong> Bertahap, \(f(53)=48{,}76\) EUR dan \(g(48{,}76)=838.672\) IDR; langsung, \(15.824(53)=838.672\) IDR.</li>
<li><strong>Latihan 2:</strong> Periksa hasil konversi 92 USD dengan kedua cara. <strong>Kunci:</strong> Bertahap, \(f(92)=84{,}64\) EUR dan \(g(84{,}64)=1.455.808\) IDR; langsung, \(15.824(92)=1.455.808\) IDR.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan dua cara ini menguji rumus komposisi pada Subbab B dan mendukung penarikan kesimpulan pada Subbab D; Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em>, Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan aritmetika dapat luput jika siswa hanya mengandalkan rumus langsung tanpa memeriksa tahap perantara. Hitung nilai EUR terlebih dahulu dan bandingkan hasil akhir dengan perkalian pengali gabungan.</p>
<p><strong>Catatan:</strong> Penulisan pemisah ribuan dan desimal harus konsisten agar nilai konversi tidak terbaca keliru.</p>
</details>
<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merangkum alasan komposisi USD ke EUR ke IDR terdefinisi dengan benar. Pembaca dapat membedakan konversi berurutan yang sejenis dari upaya menggabungkan konversi suhu dan mata uang tanpa hubungan bermakna.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesesuaian domain dan kodomain menentukan apakah dua fungsi dapat disusun.</li>
<li>Nilai komposisi mata uang bergantung pada kedua kurs dan urutan konversinya.</li>
<li>Konversi Celsius ke Fahrenheit dan konversi mata uang tidak dapat langsung dikomposisikan karena satuan serta makna keluarannya berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi \(g\circ f\) terdefinisi apabila keluaran \(f\) termasuk domain \(g\). Untuk contoh mata uang, keluaran \(f\) berunit EUR dan domain \(g\) menerima EUR, sehingga \(g\circ f\) sah; fungsi suhu \(T(C)=\frac{9}{5}C+32\) menghasilkan angka Fahrenheit, yang bukan masukan bermakna bagi fungsi kurs mata uang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa unit keluaran fungsi pertama dan unit masukan fungsi kedua, lalu nilai apakah fungsi kedua menerima besaran tersebut secara matematis dan kontekstual. Pada contoh ini, USD \(\xrightarrow{f}\) EUR \(\xrightarrow{g}\) IDR menghasilkan \((g\circ f)(x)=15.824x\), sedangkan angka hasil konversi suhu tidak boleh diperlakukan sebagai nilai EUR tanpa definisi fungsi tambahan yang relevan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk 53 USD, \(f(53)=48{,}76\) EUR dan \(g(48{,}76)=838.672\) IDR. Karena EUR merupakan masukan yang sesuai untuk \(g\), komposisinya sah dan hasil akhirnya tetap menyatakan nilai uang dalam IDR.</li>
<li><strong>Latihan 1:</strong> Apakah \(g\circ f\) terdefinisi untuk fungsi mata uang pada bab ini, dan apa satuan hasilnya untuk 73 USD? <strong>Kunci:</strong> Terdefinisi karena \(f\) menghasilkan EUR dan \(g\) menerima EUR; hasilnya \((g\circ f)(73)=1.155.152\) IDR.</li>
<li><strong>Latihan 2:</strong> Dapatkah fungsi \(T(C)=\frac{9}{5}C+32\) langsung menjadi fungsi pertama dalam komposisi dengan \(g\), yang menerima EUR? <strong>Kunci:</strong> Tidak, sebab keluaran \(T\) berunit °F, sedangkan domain bermakna \(g\) adalah EUR; diperlukan fungsi tambahan yang mendefinisikan hubungan antara besaran tersebut.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Kesimpulan ini menghubungkan syarat domain pada Subbab A dengan pemeriksaan hasil pada Subbab C; Sumber: Hammack, R. (2018), <em>Book of Proof</em>, Bab 12.4.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat menganggap semua keluaran numerik dapat menjadi masukan bagi fungsi berikutnya. Periksa satuan dan makna besaran, bukan hanya bentuk angka yang tampak sama.</p>
<p><strong>Catatan:</strong> Contoh suhu menunjukkan pentingnya kesesuaian makna fungsi, bukan sekadar kemampuan melakukan operasi pada angka.</p>
</details>
<details><summary><h3>E. Menuliskan rumus akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan rumus akhir konversi USD ke IDR sebagai komposisi dua fungsi dan sebagai satu fungsi langsung. Pembaca dapat menentukan invers komposisi untuk mengembalikan nilai IDR ke USD pada domain yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus akhir komposisi diperoleh dengan menyubstitusikan rumus fungsi pertama ke fungsi kedua.</li>
<li>Invers komposisi dapat dihitung dengan membalik urutan fungsi dan menggunakan invers masing-masing.</li>
<li>Domain nonnegatif sesuai untuk nilai uang dalam model ini, dan rumus invers mengembalikan IDR ke USD.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Definisikan \(h=g\circ f\), sehingga \(h(x)=15.824x\) untuk \(x\ge0\), dengan \(x\) dalam USD dan \(h(x)\) dalam IDR. Karena pengali \(15.824\) positif, \(h\) bijektif dari \(\mathbb{R}_{\ge0}\) USD ke \(\mathbb{R}_{\ge0}\) IDR, dan inversnya \(h^{-1}(z)=\frac{z}{15.824}\); pada tingkat fungsi, \(h^{-1}=f^{-1}\circ g^{-1}\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Komposisikan fungsi: \(h(x)=g(f(x))=17.200(0{,}92x)=15.824x\). Untuk membaliknya, selesaikan \(z=15.824x\) terhadap \(x\), sehingga \(x=\frac{z}{15.824}\); urutan invers juga terlihat dari \(g^{-1}(z)=\frac{z}{17.200}\) EUR, kemudian \(f^{-1}(y)=\frac{y}{0{,}92}\) USD.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Tuliskan rumus akhir untuk 92 USD dan periksa inversnya. \(h(92)=15.824(92)=1.455.808\) IDR. Menggunakan invers, \(h^{-1}(1.455.808)=\frac{1.455.808}{15.824}=92\) USD, sehingga nilai awal diperoleh kembali.</li>
<li><strong>Latihan 1:</strong> Tentukan hasil akhir untuk 53 USD dan kembalikan hasilnya dengan invers. <strong>Kunci:</strong> \(h(53)=15.824(53)=838.672\) IDR; \(h^{-1}(838.672)=\frac{838.672}{15.824}=53\) USD.</li>
<li><strong>Latihan 2:</strong> Jika hasil konversi adalah 1.155.152 IDR, berapa nilai awal dalam USD? <strong>Kunci:</strong> \(h^{-1}(1.155.152)=\frac{1.155.152}{15.824}=73\) USD.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus: komposisi dan invers fungsi (Buku 30); sifat dasar fungsi (Buku 29), relasi (Buku 26–28), aljabar komputasi (Rumpun 02).</p>
<h4>Keterkaitan</h4>
<p>Rumus akhir merangkum komposisi pada Subbab B dan pemeriksaan pada Subbab C sekaligus menunjukkan cara membalik konversi; Sumber: Stewart, J., Redlin, L., &amp; Watson, S. (2016), <em>Precalculus</em>, Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Siswa dapat membalik \(h(x)=15.824x\) dengan mengalikan, bukan membagi, nilai IDR. Periksa invers dengan memasukkan hasilnya kembali ke \(h\) dan pastikan nilai USD semula diperoleh.</p>
<p><strong>Catatan:</strong> Rumus invers ini berlaku untuk model kurs tetap tanpa biaya, pembulatan, atau batas transaksi.</p>
</details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (5th ed.). Cengage Learning.</li>
  <li>Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (7th ed.). Cengage Learning.</li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (3rd ed.). Richard Hammack (Open Textbook).</li>
  <li>Velleman, D. J. (2019). <em>How to Prove It: A Structured Approach</em> (3rd ed.). Cambridge University Press.</li>
  <li>Larson, R. (2018). <em>Precalculus</em> (10th ed.). Cengage Learning.</li>
</ul>
