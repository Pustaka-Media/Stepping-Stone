<h1>Metode Turun-Tak-Hingga dan Persamaan Fermat</h1>

<h2>Identitas dan Ruang Lingkup Buku 23</h2>

<p><strong>Bidang:</strong> 01. MATEMATIKA &nbsp;|&nbsp; <strong>Cabang:</strong> 12. Teori Bilangan &nbsp;|&nbsp; <strong>Rumpun:</strong> 05. Persamaan Diophantine &nbsp;|&nbsp; <strong>Berkas:</strong> Blueprint Buku 23.md</p>

<p><strong>Deskripsi Singkat:</strong> Cetak biru buku ini merancang pembelajaran sistematis mengenai metode turun-tak-hingga (<em>method of infinite descent</em>) karya Pierre de Fermat, mulai dari fondasi prinsip keterurutan baik, bukti klasik ketakrasionalan akar, jembatan menuju teorema jumlah dua kuadrat, pembuktian ketiadaan solusi untuk persamaan Fermat pangkat empat ($x^4 + y^4 = z^2$ dan $x^4 + y^4 = z^4$) serta pangkat tiga ringan ($x^3 + y^3 = z^3$ melalui bentuk $a^2 + 3b^2$), hingga persamaan Diophantine eksponensial elementer, pengantar Catalan/Mordell, dan peta lanjut menuju Teorema Terakhir Fermat.</p>

<p><strong>Batas Cakupan:</strong> Fokus buku ini adalah teknik pembuktian turun-tak-hingga, persamaan Fermat pangkat rendah, persamaan kuartik/kubik terkait, dan persamaan eksponensial elementer tingkat sarjana awal. Pembahasan persamaan linear parametrik menjadi milik Buku 20, tripel Pythagoras dasar menjadi milik Buku 21, teori jumlah dua/tiga/empat kuadrat penuh menjadi milik Buku 22, sedangkan pembuktian modularitas Wiles (1994), teori Galois, dan geometri aritmetika lanjutan hanya dirujuk secara konseptual pada Bab 19.</p>

<p><strong>Daftar Pustaka &amp; Rujukan Utama:</strong></p>
<ul>
  <li><strong>Hardy, G. H., &amp; Wright, E. M. (1979).</strong> <em>An Introduction to the Theory of Numbers</em> (5th ed.). Oxford University Press. <a href="https://www.researchgate.net/publication/375309694_An_Introduction_To_The_Theory_Of_Numbers">Tautan Rujukan</a></li>
  <li><strong>Ireland, K., &amp; Rosen, M. (1990).</strong> <em>A Classical Introduction to Modern Number Theory</em> (2nd ed.). Springer-Verlag New York. DOI: 10.1007/978-1-4757-2103-4. <a href="https://unina2.on-line.it/sebina/repository/catalogazione/documenti/A%20Classical%20Introduction%20to%20Modern%20Number%20Theory.pdf">Tautan PDF</a></li>
  <li><strong>Jaggia, A. (2013).</strong> <em>On Fermat's Method of Infinite Descent</em>. McGill University. <a href="https://www.math.mcgill.ca/darmon/courses/12-13/nt/projects/Akash-Jaggia.pdf">Tautan PDF</a></li>
  <li><strong>Su, F. E., et al.</strong> <em>Irrationality by Infinite Descent</em>. Math Fun Facts, Harvey Mudd College. <a href="https://math.hmc.edu/funfacts/irrationality-by-infinite-descent/">Tautan Rujukan</a></li>
  <li><strong>TUM Elementary Number Theory Lecture Notes (2025).</strong> <em>Elementary Number Theory</em>. Technische Universität München. <a href="https://home.cit.tum.de/~wvi/NT.pdf">Tautan PDF</a></li>
</ul>

<h2>Daftar Bab Buku 23</h2>


<details>
<summary><h2>Bab 1: Prinsip Keterurutan Baik dan Logika Turun-Tak-Hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun dasar logis metode turun-tak-hingga dari sifat keterurutan baik bilangan asli, lalu menunjukkan cara mengubah keberadaan objek menjadi pilihan objek minimal. Pembahasan dibatasi pada logika dan syarat penggunaan ukuran bilangan asli; penerapannya pada persamaan Fermat dan teorema teori bilangan tertentu dibahas pada bab-bab berikutnya.</p>

  <details>
  <summary><h3>A. Aksioma keterurutan baik pada himpunan bilangan asli</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan sifat yang menjamin setiap kumpulan bilangan asli tak kosong memiliki anggota terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterurutan baik sebagai prinsip dasar yang memungkinkan pemilihan bilangan asli minimal dalam pembuktian, serta membedakannya dari sekadar pernyataan bahwa bilangan asli memiliki urutan.</p>
  <h4>Poin bahasan</h4><p>Dalam konvensi bab ini, $\mathbb{N}=\{1,2,3,\ldots\}$ dan $\mathbb{N}_0=\{0,1,2,\ldots\}$. Aksioma keterurutan baik menyatakan bahwa setiap himpunan bagian tak kosong dari $\mathbb{N}$ mempunyai elemen terkecil. Pernyataan yang sama berlaku untuk himpunan bagian tak kosong $\mathbb{N}_0$, sebab jika himpunan itu memuat 0, maka 0 adalah elemen terkecil; jika tidak, himpunan tersebut merupakan bagian tak kosong dari $\mathbb{N}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $S\subseteq\mathbb{N}$, elemen $m\in S$ disebut minimum apabila $m\leq s$ untuk setiap $s\in S$, dan ditulis $m=\min S$. Keterurutan baik menyatakan $\forall S\subseteq\mathbb{N}$, jika $S\neq\varnothing$, maka $\exists m\in S$ sehingga $\forall s\in S,\ m\leq s$. Perhatikan bahwa minimum harus menjadi anggota himpunan; batas bawah yang tidak termasuk dalam himpunan bukanlah minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memakai aksioma ini, tentukan dahulu himpunan kandidat $S$ dan pastikan $S\subseteq\mathbb{N}$ serta $S\neq\varnothing$. Lalu pilih $m=\min S$ dan gunakan sifatnya: tidak ada anggota $S$ yang lebih kecil daripada $m$. Jika klaim yang hendak dibuktikan menyatakan “tidak ada contoh buruk”, ambil himpunan semua contoh buruk; apabila himpunan itu tak kosong, keterurutan baik menyediakan contoh buruk minimal yang dapat dianalisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $S=\{n\in\mathbb{N}: n\text{ genap dan }n\geq 8\}=\{8,10,12,\ldots\}$. Karena $8\in S$ dan setiap anggota $S$ berbentuk $8+2k$ dengan $k\in\mathbb{N}_0$, berlaku $8+2k\geq 8$; jadi $\min S=8$. Sebagai pemeriksaan, untuk $S'=\{n\in\mathbb{N}:n^2\geq 30\}$, kita hitung $5^2=25&lt;30$ dan $6^2=36\geq30$. Karena kuadrat meningkat pada bilangan asli, hasil akhirnya adalah $\min S'=6$.</p>
  <h4>Batas Cakupan</h4><p>Aksioma ini tidak menyatakan bahwa setiap himpunan bilangan rasional atau bilangan real memiliki minimum. Kesimpulan minimum hanya sah setelah domain kandidat diketahui sebagai bagian dari bilangan asli atau himpunan lain yang memang terbukti terurut baik.</p>
  <h4>Keterkaitan</h4><p>Keterurutan baik sejalan secara logis dengan prinsip induksi matematika pada bilangan asli. Dalam metode turun-tak-hingga, bentuk yang paling langsung dipakai ialah memilih anggota minimal dari himpunan solusi atau kegagalan yang diasumsikan ada. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyebut suatu bilangan sebagai minimum tanpa membuktikan bahwa bilangan itu anggota himpunan, atau memakai sifat ini pada himpunan yang bukan bagian dari $\mathbb{N}$. Selain itu, “ada elemen terkecil” tidak berarti himpunan tersebut memiliki banyak elemen terbatas.</p>
  </details>

  <details>
  <summary><h3>B. Formulasi kontradiksi dari barisan turun tegas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerjemahkan dugaan penurunan ukuran berulang menjadi kontradiksi dengan keterurutan baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa barisan bilangan asli yang turun tegas tidak dapat berlanjut tanpa akhir, serta menyusun kontradiksi secara eksplisit ketika suatu konstruksi menghasilkan ukuran yang selalu lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Andaikan terdapat barisan $a_0,a_1,a_2,\ldots$ dengan setiap $a_i\in\mathbb{N}$ dan $a_{i+1}&lt;a_i$. Semua suku barisan membentuk himpunan tak kosong $T=\{a_i:i\geq0\}$, sehingga ada minimum $m=a_j$ di $T$. Akan tetapi, suku berikutnya $a_{j+1}$ juga berada di $T$ dan lebih kecil daripada $m$. Pertentangan ini menunjukkan bahwa barisan semacam itu mustahil.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan disebut turun tegas apabila $a_{i+1}&lt;a_i$ untuk setiap indeks yang berurutan. Kata “tegas” penting: barisan tak naik, yang hanya memenuhi $a_{i+1}\leq a_i$, dapat menetap, misalnya $4,4,4,\ldots$. Pada argumen ini semua suku wajib berada dalam domain yang terurut baik, biasanya $\mathbb{N}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangka pembuktiannya ialah: (1) anggap proses dapat diulang tanpa akhir; (2) catat ukuran asli positif $a_i$ pada setiap tahap; (3) buktikan bahwa tahap berikutnya memenuhi $a_{i+1}&lt;a_i$; (4) bentuk himpunan semua ukuran; dan (5) bandingkan suku setelah indeks minimum dengan nilai minimum itu sendiri. Kontradiksi muncul karena minimum tidak mungkin memiliki anggota himpunan yang lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan suatu aturan hipotetis menghasilkan ukuran awal $a_0=11$ dan mengharuskan setiap langkah mengurangi ukuran sedikitnya 2, sehingga $a_{i+1}\leq a_i-2$. Jika aturan diterapkan, batas atas berturut-turut ialah $11,9,7,5,3,1$, lalu pada langkah berikutnya ukuran harus memenuhi $a_6\leq-1$. Ini bertentangan dengan syarat $a_6\in\mathbb{N}$. Hasil akhir eksak dari hitungan batas tersebut adalah $11-2\cdot6=-1$; jadi proses tidak dapat menghasilkan enam langkah penurunan yang semuanya tetap berupa bilangan asli.</p>
  <h4>Batas Cakupan</h4><p>Kontradiksi ini tidak berlaku hanya karena nilai tampak mengecil; penurunan harus tegas pada setiap iterasi dan nilai-nilainya harus tetap berada di himpunan terurut baik. Penurunan pada bilangan real positif, misalnya, dapat berlangsung tanpa suku terakhir: $1,\frac12,\frac14,\ldots$.</p>
  <h4>Keterkaitan</h4><p>Formulasi barisan merupakan inti metode turun-tak-hingga. Dalam pembuktian bilangan, satu tahap biasanya berupa pembentukan solusi atau objek baru yang ukurannya lebih kecil daripada objek sebelumnya, bukan pengurangan angka secara langsung. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan kontradiksi dari penurunan yang hanya terjadi sesekali, atau dari ukuran yang dapat bernilai nol maupun negatif padahal klaim keterurutan baik diterapkan pada bilangan asli positif. Pastikan pula ukuran baru benar-benar lebih kecil, bukan sekadar berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah pernyataan eksistensi menjadi klaim minimal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan bagaimana asumsi “ada objek” diubah menjadi objek pilihan yang memiliki sifat minimal dan dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun strategi bukti dengan memilih solusi atau contoh penyangkal minimal, sehingga struktur minimalitas memberi batas yang dapat dimanfaatkan untuk memperoleh kontradiksi.</p>
  <h4>Poin bahasan</h4><p>Misalkan sebuah pernyataan universal hendak dibuktikan, tetapi untuk sementara diasumsikan salah. Negasinya menyatakan bahwa ada contoh penyangkal. Jika setiap contoh dapat diberi ukuran dalam $\mathbb{N}$, himpunan ukuran contoh penyangkal tak kosong dan memiliki minimum. Contoh yang mencapai ukuran itu disebut penyangkal minimal. Langkah penting setelah pemilihan ialah menunjukkan bahwa struktur contoh tersebut memaksa hadirnya penyangkal lain yang ukurannya lebih kecil, atau bahwa minimalitas melarang salah satu bagian tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk objek $x$ dalam kelas kandidat $C$, tuliskan $\mu(x)\in\mathbb{N}$ sebagai ukuran. Jika $B\subseteq C$ adalah kumpulan objek yang melanggar klaim, syarat minimum yang dibutuhkan ialah $B\neq\varnothing$ dan $\mu(B)=\{\mu(x):x\in B\}\subseteq\mathbb{N}$. Pilih $x_0\in B$ dengan $\mu(x_0)=\min\mu(B)$. Ukuran dapat berupa bilangan, jumlah komponen, atau parameter diskret lain, selama nilainya benar-benar bilangan asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja yang aman: nyatakan klaim dan negasinya; definisikan kelas semua penyangkal; tetapkan ukuran yang terdefinisi untuk setiap penyangkal; buktikan kelas itu tak kosong berdasarkan asumsi; pilih penyangkal berukuran minimum; kemudian gunakan definisi penyangkal dan sifat objek untuk menyederhanakan atau mengganti objek tersebut. Penutup harus menghasilkan pelanggaran terhadap klaim atau penyangkal dengan ukuran lebih kecil—tanpa langkah itu, pemilihan minimum saja belum membuktikan apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan klaim bahwa setiap bilangan bulat $n\geq2$ memiliki faktor prima. Jika klaim salah, ada bilangan bulat $n\geq2$ yang bukan prima dan tidak memiliki faktor prima. Pilih yang terkecil. Karena bilangan itu bukan prima, ia komposit, sehingga $n=ab$ untuk bilangan bulat $1&lt;a&lt;n$ dan $1&lt;b&lt;n$. Dengan menerapkan minimalitas pada faktor $a$, bilangan $a$ memiliki faktor prima $p$; maka $p\mid a$ dan $a\mid n$, sehingga $p\mid n$. Ini bertentangan dengan pilihan $n$. Pemeriksaan numerik sederhana: $12=3\cdot4$, dan $3$ adalah prima serta $3\mid12$; hasil faktorisasi prima eksaknya ialah $12=2^2\cdot3$.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan minimal tidak otomatis menghasilkan konstruksi yang lebih kecil. Ukuran perlu dipilih agar keberadaan objek minimal sah dan struktur objek memungkinkan penggunaan sifat minimalitas. Jika ukuran bernilai bilangan rasional positif tanpa minimum, strategi yang sama mungkin gagal.</p>
  <h4>Keterkaitan</h4><p>Teknik ini dikenal sebagai metode penyangkal terkecil dan merupakan bentuk praktis keterurutan baik. Ia sering menjadi jembatan antara pernyataan eksistensi dan argumen turun-tak-hingga: penyangkal minimal dipakai untuk menemukan penyangkal yang lebih kecil. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih “penyangkal terkecil” sebelum membuktikan bahwa ukuran penyangkal berasal dari himpunan terurut baik. Kekeliruan lain ialah memilih ukuran yang tidak menangkap perubahan penting, atau berhenti setelah menyatakan minimalitas tanpa menunjukkan pertentangan yang dihasilkan.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan turun-tak-hingga dengan pembuktian langsung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan alur kontradiksi berbasis ukuran dengan pembuktian yang menurunkan kesimpulan langsung dari hipotesis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran logis metode turun-tak-hingga dari pembuktian langsung, serta menentukan kapan argumen minimalitas memberi keuntungan dalam menyusun pembuktian.</p>
  <h4>Poin bahasan</h4><p>Pembuktian langsung berangkat dari asumsi yang diberikan dan menurunkan kesimpulan melalui rangkaian implikasi. Sebaliknya, metode turun-tak-hingga biasanya mengandaikan klaim gagal, memilih contoh kegagalan yang minimal, lalu menunjukkan bahwa contoh tersebut mengarah pada kegagalan yang lebih kecil. Keduanya dapat membuktikan teorema yang sama; perbedaannya terletak pada strategi dan titik kontradiksi, bukan pada standar ketelitian.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk implikasi $P\Rightarrow Q$, bukti langsung menunjukkan bahwa dari $P$ dapat disimpulkan $Q$. Bukti dengan kontradiksi dapat mengasumsikan $P\land\neg Q$ lalu memperoleh kemustahilan. Turun-tak-hingga adalah pola khusus yang menggunakan ukuran $\mu$ bernilai dalam himpunan terurut baik dan memaksa penurunan tegas $\mu(x_1)&lt;\mu(x_0)$ di antara objek yang sama-sama memenuhi kondisi terlarang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam bukti langsung, periksa setiap implikasi dari hipotesis menuju hasil. Dalam bukti turun-tak-hingga, periksa empat hal terpisah: asumsi adanya objek terlarang, definisi ukuran asli, keberadaan objek minimal, dan konstruksi objek terlarang baru yang ukurannya lebih kecil. Jika konstruksi hanya menghasilkan objek lain tanpa penurunan ukuran, argumen turun belum lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menunjukkan bahwa jumlah dua bilangan genap adalah genap, gunakan bukti langsung: tulis $a=2r$ dan $b=2s$ dengan $r,s\in\mathbb{Z}$, sehingga $a+b=2(r+s)$. Misalnya, $14+22=2(7+11)=36$, dan $36=2\cdot18$ adalah genap. Tidak perlu memilih objek minimal karena representasi aljabar segera memberikan kesimpulan. Sebaliknya, pada klaim tentang faktor prima di subbab C, pemilihan bilangan terkecil yang melanggar klaim berguna karena faktorisasi komposit menghasilkan faktor yang lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Metode turun-tak-hingga bukan pengganti wajib bagi bukti langsung, dan bukti langsung tidak selalu lebih sederhana. Klasifikasi ditentukan oleh bentuk argumen: adanya ukuran yang turun tegas dan kontradiksi dengan keterurutan baik menandai penggunaan prinsip turun, meskipun sebagian langkahnya berupa manipulasi langsung.</p>
  <h4>Keterkaitan</h4><p>Dalam teori bilangan, bukti langsung sering cocok untuk identitas dan sifat keterbagian elementer, sedangkan pemilihan solusi minimal berguna ketika objek dapat difaktorkan atau direduksi. Kedua pendekatan dapat pula digabungkan, misalnya saat bukti langsung menunjukkan faktor baru yang kemudian dibandingkan dengan solusi minimal. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap bukti kontradiksi sebagai turun-tak-hingga tidak tepat. Argumen turun memerlukan ukuran yang terurut baik dan penurunan tegas; kontradiksi yang diperoleh dari paritas atau ketidaksamaan tanpa ukuran menurun belum tentu memakai prinsip tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji himpunan mana yang menerima argumen turun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji apakah suatu domain memiliki minimum yang cukup untuk menutup proses penurunan tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dengan alasan yang tepat kapan kontradiksi barisan turun dapat digunakan, dengan membandingkan bilangan asli, bilangan bulat, bilangan rasional, dan himpunan bagian tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk menggunakan argumen tersebut, domain nilai ukuran harus terurut baik terhadap urutan yang dipakai. $\mathbb{N}$ memenuhi syarat, tetapi seluruh bilangan bulat tidak memiliki elemen terkecil. Bilangan rasional positif juga tidak memiliki elemen terkecil: untuk setiap $q&gt;0$, terdapat bilangan rasional positif yang lebih kecil, misalnya $q/2$. Sebaliknya, setiap himpunan bagian tak kosong dari $\mathbb{N}$, termasuk himpunan berhingga maupun tak berhingga, memiliki minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu domain $D$ menerima argumen minimum standar apabila setiap bagian tak kosong $S\subseteq D$ memiliki elemen terkecil. Untuk menyanggah sifat ini, cukup berikan satu bagian tak kosong tanpa minimum. Jika ukuran mengambil nilai pada domain yang tidak terurut baik, argumen masih mungkin diselamatkan dengan menunjukkan bahwa nilai yang benar-benar muncul berada pada subhimpunan terurut baik, tetapi fakta tambahan itu harus dibuktikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sebuah domain dengan pertanyaan berikut: apakah setiap kumpulan ukuran yang mungkin mempunyai minimum? Jika tidak, dapatkah konstruksi menghasilkan barisan turun tegas di dalam domain itu? Contoh yang pertama menghalangi pemilihan minimum; contoh yang kedua menunjukkan secara nyata mengapa penurunan tanpa akhir tidak mustahil pada domain tersebut. Bedakan pula urutan biasa dari urutan lain, sebab keterurutan baik selalu bergantung pada relasi yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: klasifikasikan $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}_{&gt;0}$, dan $S=\{4,9,15\}$ untuk argumen turun berdasarkan urutan biasa. Jawaban: $\mathbb{N}$ menerima argumen karena terurut baik; $\mathbb{Z}$ tidak, sebab $0,-1,-2,\ldots$ turun tegas tanpa batas bawah; $\mathbb{Q}_{&gt;0}$ tidak, sebab $1,\frac12,\frac14,\ldots$ turun tegas dan seluruh sukunya positif rasional; sedangkan $S$ menerima argumen karena berhingga dan tak kosong, dengan $\min S=4$. Pemeriksaan numerik pada barisan rasional: suku keempat adalah $\frac18$, dan suku berikutnya $\frac1{16}&lt;\frac18$; semua suku tetap positif sehingga tidak ada suku minimum dalam kumpulan $\{2^{-k}:k\in\mathbb{N}_0\}$.</p>
  <h4>Batas Cakupan</h4><p>Contoh tersebut membahas urutan biasa dan ukuran yang nilainya tepat berada pada domain masing-masing. Sebuah pembuktian dapat menggunakan nilai rasional atau objek lain apabila ukuran alternatif—misalnya penyebut atau jumlah komponen—terbukti berupa bilangan asli dan turun tegas.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan domain ini melengkapi metode penyangkal minimal: sebelum memilih penyangkal terkecil, pastikan ukuran yang dipakai memang memiliki minimum. Dalam pembuktian persamaan Diophantine, parameter bilangan bulat biasanya diubah menjadi ukuran asli, seperti nilai absolut positif atau jumlah beberapa bilangan asli. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan utama ialah menganggap semua himpunan yang “memiliki batas bawah” otomatis mempunyai minimum; bilangan rasional positif terbatas di bawah oleh 0, tetapi tidak memiliki elemen terkecil. Jangan pula mengabaikan bahwa $0$ bukan anggota $\mathbb{N}$ menurut konvensi bab ini; jika ukuran dapat bernilai nol, gunakan $\mathbb{N}_0$ atau ubah definisi ukuran dengan pembenaran yang sesuai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur Argumen Fermat dan Pilihan Ukuran Minimal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kerangka logis metode turun-tak-hingga: memilih ukuran solusi, membangun solusi baru, lalu membuktikan ukurannya turun secara tegas. Pembahasan berfokus pada syarat yang membuat argumen minimal benar-benar menghasilkan kontradiksi; bab ini bukan pembuktian lengkap untuk persamaan Fermat tertentu dan tidak menganggap setiap transformasi solusi otomatis sah.</p>
  <details>
  <summary><h3>A. Menetapkan parameter skalar positif sebagai ukuran solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ukuran yang sekadar dapat dihitung dari ukuran yang cocok untuk membuktikan bahwa tidak mungkin ada solusi minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan fungsi ukuran bernilai bilangan bulat positif pada himpunan solusi, sehingga prinsip keterurutan bilangan bulat positif dapat diterapkan. Fungsi itu harus terdefinisi pada setiap solusi yang sedang dikaji dan nilainya harus cukup peka untuk mencatat kemajuan transformasi turun.</p>
  <h4>Poin bahasan</h4><p>Jika solusi berupa tupel $(x_1,\ldots,x_r)$, ukuran dapat dipilih dari salah satu koordinat, jumlah koordinat, nilai maksimum, atau parameter lain yang dikendalikan oleh identitas persamaan. Ukuran tidak harus mengukur besar semua koordinat secara seimbang; yang penting, setiap solusi yang dihasilkan oleh konstruksi tetap berada dalam kelas yang sama dan memiliki nilai ukuran lebih kecil. Pemilihan ukuran biasanya mengikuti bentuk konstruksi, bukan dilakukan setelah ketaksamaan yang diinginkan diasumsikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $S$ adalah himpunan solusi yang memenuhi seluruh syarat persoalan, termasuk syarat tanda, keutuhan, dan keprimitifan bila diperlukan. Fungsi $\mu:S\to\mathbb Z_{>0}$ disebut ukuran solusi. Jika $S$ tidak kosong, prinsip bilangan bulat positif menyatakan bahwa himpunan $\{\mu(s):s\in S\}$ memiliki elemen terkecil, yakni terdapat $s_0\in S$ dengan $\mu(s_0)\leq\mu(s)$ untuk setiap $s\in S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih terlebih dahulu kelas $S$ secara presisi, lalu tentukan $\mu$ dan periksa bahwa $\mu(s)\in\mathbb Z_{>0}$ untuk semua $s\in S$. Ambil solusi $s_0$ yang meminimalkan $\mu$. Sesudah itu, jika konstruksi menghasilkan $s_1$, dua pemeriksaan terpisah diperlukan: $s_1\in S$ dan $\mu(s_1)<\mu(s_0)$. Tanpa pemeriksaan pertama, minimalitas dalam $S$ tidak dapat dipakai; tanpa pemeriksaan kedua, belum ada kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi ukuran, untuk tupel positif $(x,y,z)=(7,4,9)$, pilihan $\mu(x,y,z)=z$ memberi $\mu=9$, sedangkan pilihan $\nu(x,y,z)=x+y+z$ memberi $\nu=20$. Keduanya bilangan bulat positif, tetapi mengukur aspek yang berbeda. Untuk latihan, hitung juga $\max(x,y,z)=9$ dan verifikasi hasilnya. Tupel ini hanya contoh perhitungan ukuran, bukan klaim bahwa ia menyelesaikan persamaan Fermat.</p>
  <h4>Batas Cakupan</h4><p>Keberadaan ukuran positif tidak dengan sendirinya membuktikan bahwa solusi mustahil ada; argumen baru bekerja setelah tersedia konstruksi yang mempertahankan kelas solusi dan menurunkan ukuran. Subbab ini juga tidak menetapkan satu ukuran yang unggul untuk semua persamaan Diophantine.</p>
  <h4>Keterkaitan</h4><p>Ukuran yang dipilih di sini menjadi sasaran tahap reduksi pada subbab B dan ketaksamaan eksplisit pada subbab C. Alternatif ukuran beserta pertimbangan penggunaannya dibahas pada subbab D. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Menganggap “lebih sederhana” berarti “lebih kecil” tanpa mendefinisikan fungsi ukuran adalah kekeliruan logis. Kekeliruan lain ialah meminimalkan besaran yang dapat bernilai nol atau negatif, padahal prinsip keterurutan yang dipakai memerlukan himpunan nilai dalam $\mathbb Z_{>0}$.</p>
  </details>
  <details>
  <summary><h3>B. Tahap reduksi ke solusi baru pada domain yang sama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah kewajiban membuktikan bahwa transformasi menghasilkan solusi yang tetap memenuhi semua syarat persoalan, bukan hanya memenuhi persamaan secara formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci tahap yang mengubah suatu solusi menjadi solusi lain dalam kelas yang sedang diminimalkan. Tahap ini memastikan bahwa perbandingan ukuran berikutnya berlangsung di antara objek yang sama-sama memenuhi hipotesis.</p>
  <h4>Poin bahasan</h4><p>Reduksi dapat melibatkan identitas aljabar, pemfaktoran, pemilihan faktor yang relatif prima, atau pengenalan parameter baru. Setelah transformasi, setiap syarat harus diperiksa kembali: keutuhan, tanda positif, persamaan asal, syarat koprima, dan pengecualian yang mungkin muncul. Jika solusi baru hanya memenuhi persamaan tetapi melanggar syarat kelas, ia bukan anggota himpunan yang ukuran minimumnya dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Nyatakan transformasi sebagai $T:S\to S$ apabila memang telah dibuktikan bahwa setiap $s\in S$ dipetakan ke anggota $S$. Dalam praktik, transformasi sering mula-mula hanya berupa aturan pada sebagian objek; karena itu, domain berlakunya harus ditulis jelas, misalnya $T:S'\to S$ dengan $S'\subseteq S$. Menuliskan $T(s)$ saja tidak membuktikan bahwa hasilnya merupakan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari solusi yang dipilih minimal, gunakan identitas atau konstruksi untuk mendefinisikan komponen calon solusi baru. Buktikan bahwa komponen tersebut bilangan bulat, memenuhi persamaan yang diwajibkan, dan memenuhi seluruh syarat tambahan yang mendefinisikan $S$. Baru setelah itu tetapkan $s_1=T(s_0)$ dan lanjutkan ke perbandingan $\mu(s_1)$ dengan $\mu(s_0)$. Jika suatu pembagian digunakan, tunjukkan keterbagian pembilang oleh penyebut, bukan sekadar menyebut hasil baginya bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh transformasi aritmetika yang tidak diklaim sebagai solusi persamaan Fermat, ambil domain $D=\{n\in\mathbb Z:n\geq 2\}$ dan aturan $T(n)=n-1$. Untuk $n=5$, diperoleh $T(5)=4$, dan $4\in D$; untuk $n=2$, diperoleh $T(2)=1$, tetapi $1\notin D$. Jadi aturan yang sama tidak memetakan seluruh domain ke dirinya sendiri. Hasil numerik eksaknya adalah $T(5)=4$ dan $T(2)=1$, dan perhitungan ini menunjukkan mengapa keanggotaan domain mesti diperiksa untuk tiap kasus yang tercakup dalam klaim.</p>
  <h4>Batas Cakupan</h4><p>Contoh di atas hanya menguji logika domain suatu transformasi, bukan membangun reduksi bagi persamaan Fermat. Konstruksi bilangan baru yang memenuhi persamaan tertentu memerlukan bukti tersendiri yang bergantung pada persamaan tersebut.</p>
  <h4>Keterkaitan</h4><p>Keberhasilan tahap ini menyediakan objek yang dapat dibandingkan pada subbab C. Jika pemeriksaan keanggotaan gagal, masalahnya harus dianalisis sebagai kegagalan domain sebagaimana dirinci pada subbab E. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Mengganti “solusi baru” dengan “tupel baru” mengabaikan persamaan dan syarat kelas. Menguji transformasi hanya pada satu contoh juga tidak membuktikan bahwa transformasi mempertahankan domain untuk semua solusi yang relevan.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi ketidaksamaan tegas solusi baru lebih kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada bukti numerik atau aljabar yang menghasilkan ketaksamaan ketat, sebab perbandingan sama besar tidak menentang minimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara menutup argumen turun dengan membuktikan $\mu(s_1)<\mu(s_0)$ secara eksplisit. Ketaksamaan harus mengikuti dari sifat solusi atau konstruksi yang sudah dibuktikan, bukan dari intuisi bahwa solusi baru tampak lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dapat diperoleh dari rumus langsung untuk ukuran, batas atas dan bawah, atau identitas yang memperlihatkan selisih positif. Jika kedua ukuran adalah bilangan bulat, selisih positif sekurang-kurangnya satu. Bentuk ini membantu memisahkan fakta aritmetika yang diperlukan dari klaim informal mengenai kesederhanaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk solusi awal $s_0$ dan solusi baru $s_1$, tulis $\Delta=\mu(s_0)-\mu(s_1)$. Syarat turun yang diperlukan ialah $\Delta>0$. Bila $\mu$ bernilai dalam $\mathbb Z_{>0}$, maka $\Delta\in\mathbb Z$ dan $\Delta>0$ mengakibatkan $\Delta\geq1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan data solusi ke rumus ukuran yang telah ditetapkan. Sederhanakan selisih $\mu(s_0)-\mu(s_1)$, lalu gunakan hipotesis yang relevan untuk membuktikan bahwa selisih itu positif. Jika ukuran berupa maksimum, pastikan koordinat yang mengendalikan maksimum diketahui atau gunakan batas yang tetap cukup kuat. Akhiri dengan menyatakan bahwa karena $s_1$ berada dalam kelas $S$, hasil $\mu(s_1)<\mu(s_0)$ bertentangan dengan pemilihan $s_0$ minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memperlihatkan bentuk pemeriksaan, ambil ukuran bilangan bulat positif $\mu(n)=n$ dan pasangan numerik $n_0=17$, $n_1=12$. Selisihnya ialah $\Delta=17-12=5$, sehingga $5>0$ dan $\mu(n_1)=12<17=\mu(n_0)$. Hasil akhir numeriknya eksak: ukuran turun sebanyak $5$. Perhitungan ini menguji ketaksamaan saja; agar menjadi argumen turun untuk suatu masalah, masih harus dibuktikan bahwa kedua bilangan tersebut berada dalam kelas solusi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Satu contoh angka tidak membuktikan ketaksamaan untuk keluarga solusi yang tak terbatas. Dalam pembuktian umum, semua ketaksamaan harus diturunkan dari hipotesis yang berlaku bagi solusi minimal, termasuk syarat batas yang mungkin menentukan kasus kesetaraan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai ukuran dari A dan solusi baru yang sah dari B. Pilihan ukuran yang mempermudah pembuktian selisih positif menjadi pertimbangan utama pada subbab D. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Membuktikan $\mu(s_1)\leq\mu(s_0)$ tidak cukup apabila kesamaan masih mungkin terjadi. Selain itu, perkiraan yang hanya berlaku untuk sebagian kasus tidak dapat dipakai sebagai bukti ketaksamaan tegas bagi seluruh solusi yang dipilih minimal.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan norm alternatif: maksimum, jumlah, atau penyebut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan beberapa ukuran praktis dan menilai kecocokannya terhadap informasi yang tersedia dalam konstruksi solusi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu memilih ukuran yang membuat langkah turun dapat dibuktikan dengan beban tambahan paling kecil. Istilah “norm” di sini digunakan secara informal untuk ukuran skalar pada tupel bilangan bulat; ukuran seperti maksimum atau penyebut tidak selalu merupakan norm dalam pengertian aljabar linear.</p>
  <h4>Poin bahasan</h4><p>Untuk tupel bilangan bulat, maksimum $\max_i|x_i|$ mudah digunakan jika transformasi memberi kendali langsung pada koordinat terbesar. Jumlah $\sum_i|x_i|$ berguna ketika beberapa koordinat mengecil sekaligus, meskipun satu koordinat yang membesar dapat menggagalkan penurunan jumlah. Pada masalah pecahan, penyebut dapat menjadi ukuran alami setelah pecahan ditulis dalam bentuk paling sederhana; pembuktian harus memastikan penyebut baru tetap positif dan lebih kecil. Ukuran juga dapat dipakai secara leksikografis, tetapi pembuktian minimalitasnya perlu menyatakan urutan tersebut dengan tegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tupel $v=(x_1,\ldots,x_r)\in\mathbb Z^r$, definisikan $M(v)=\max_i|x_i|$ dan $L(v)=\sum_{i=1}^r|x_i|$. Untuk pecahan tereduksi $a/b$ dengan $b>0$ dan $\gcd(a,b)=1$, ukuran penyebut dapat ditulis $Q(a/b)=b$. Ketiga ukuran ini bernilai bulat tak negatif atau positif sesuai domain; syarat positif yang dibutuhkan harus dipastikan melalui definisi himpunan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat terlebih dahulu besaran yang dikendalikan oleh identitas transformasi. Jika setiap koordinat baru memenuhi $|y_i|<M(v)$, maka $M(w)<M(v)$. Jika informasi hanya berupa penurunan total, bandingkan $L(w)$ dan $L(v)$ secara langsung. Untuk ukuran penyebut, reduksi pecahan ke bentuk paling sederhana sebelum membandingkan penyebut; faktor persekutuan yang dicoret dapat menjadi sumber penurunan, tetapi keterbagian dan kepositifan penyebut harus dibuktikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $v=(6,-2,4)$ dan $w=(5,1,-3)$. Ukuran maksimum memberi $M(v)=6$ dan $M(w)=5$, sehingga turun satu. Ukuran jumlah juga turun: $L(v)=|6|+|-2|+|4|=12$, sedangkan $L(w)=|5|+|1|+|-3|=9$, sehingga turun tiga. Untuk ukuran penyebut, pecahan $18/24$ disederhanakan menjadi $3/4$ karena $\gcd(18,24)=6$; penyebutnya turun dari $24$ menjadi $4$. Semua hasil numerik tersebut eksak, tetapi contoh-contohnya hanya mengilustrasikan perbandingan ukuran, bukan transformasi solusi bagi persamaan tertentu.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada jaminan bahwa satu ukuran akan turun hanya karena ukuran lain turun. Contoh di atas juga tidak membuktikan bahwa maksimum, jumlah, atau penyebut cocok untuk setiap persamaan Diophantine; kecocokan harus ditetapkan berdasarkan rumus reduksi yang tersedia.</p>
  <h4>Keterkaitan</h4><p>Pemilihan ukuran menyambungkan definisi minimalitas pada A dengan pembuktian ketaksamaan pada C. Jika ukuran yang dipilih menghasilkan objek di luar kelas solusi, persoalannya bukan sekadar mengganti ukuran, melainkan memeriksa kembali domain pada E. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Menyebut ukuran sebagai norm tidak menjadikannya otomatis memiliki sifat norm, dan penurunan satu ukuran tidak mengimplikasikan penurunan ukuran lainnya. Pada pecahan, membandingkan penyebut sebelum memastikan bentuk tereduksi dapat membuat ukuran bergantung pada cara penulisan, bukan pada bilangan rasionalnya.</p>
  </details>
  <details>
  <summary><h3>E. Anatomi kesalahan saat solusi baru melanggar domain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengurai letak kegagalan ketika hasil reduksi tampak lebih kecil tetapi tidak memenuhi syarat yang membatasi himpunan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kontradiksi sejati terhadap minimalitas dari kesimpulan yang tidak sah akibat perpindahan domain. Dengan pemisahan ini, pembaca dapat menentukan apakah bukti perlu diperbaiki, kelas solusi perlu dirumuskan ulang, atau reduksi yang dipilih memang tidak berlaku.</p>
  <h4>Poin bahasan</h4><p>Kegagalan dapat muncul karena koordinat baru bukan bilangan bulat, tanda berubah, variabel menjadi nol, syarat koprima hilang, eksponen atau parameter keluar dari rentang, atau persamaan yang dipenuhi bukan lagi persamaan sasaran. Ada pula kesalahan lingkaran: kelas solusi didefinisikan dengan syarat tertentu, tetapi setelah transformasi syarat itu diam-diam dilonggarkan agar objek baru tampak sah. Setiap kemungkinan menyangkut keanggotaan, bukan sekadar besar ukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $S$ adalah kelas solusi yang dipakai untuk memilih $s_0$ minimal dan $R$ adalah kelas yang memuat hasil transformasi. Jika hanya diketahui $s_1\in R$ tetapi tidak diketahui $s_1\in S$, maka dari $\mu(s_1)<\mu(s_0)$ tidak dapat disimpulkan adanya kontradiksi terhadap minimalitas di $S$. Implikasi minimalitas berlaku hanya bagi anggota $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit hasil reduksi dengan urutan berikut: periksa keutuhan setiap komponen; periksa syarat tanda dan batas parameter; substitusikan hasil ke persamaan; periksa syarat koprima atau primitif; kemudian hitung ukuran. Bila satu syarat gagal, tunjukkan tepat syarat mana yang gagal dan pada langkah mana. Perbaikan yang sah dapat berupa membatasi transformasi pada kasus yang memenuhi syarat, merancang normalisasi yang terbukti mempertahankan solusi, atau memilih kelas minimal yang memang stabil di bawah transformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan kembali domain $D=\{n\in\mathbb Z:n\geq2\}$ dengan ukuran $\mu(n)=n$. Untuk $n_0=2$, transformasi $T(n)=n-1$ memberi $n_1=1$ dan $\mu(n_1)=1<2=\mu(n_0)$. Namun, $1\notin D$, sehingga hasil numerik eksak tersebut tidak membantah minimalitas di $D$. Latihan: jika domain diubah menjadi $D'=\{n\in\mathbb Z:n\geq1\}$, periksa bahwa $1\in D'$ dan nyatakan mengapa contoh ini tetap hanya ilustrasi logika domain, bukan bukti tentang persamaan Fermat.</p>
  <h4>Batas Cakupan</h4><p>Audit domain tidak memperbaiki identitas aljabar yang salah atau ketaksamaan yang tidak terbukti. Ia hanya mengidentifikasi syarat keanggotaan yang harus dipenuhi sebelum prinsip minimalitas digunakan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi tahap reduksi pada B dan pemeriksaan ukuran pada C: urutan keduanya penting, sebab ukuran yang lebih kecil baru relevan setelah keanggotaan kelas solusi dipastikan. Kerangka tersebut menjadi dasar untuk membaca argumen turun dalam pembahasan persamaan tertentu. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan paling mendasar ialah menyatakan “kontradiksi terhadap solusi minimal” ketika objek baru bukan anggota kelas yang diminimalkan. Kesalahan lain ialah mengubah definisi domain setelah melihat hasil transformasi tanpa membuktikan bahwa minimalitas awal tetap berlaku pada kelas baru tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ketakrasionalan Akar Kuadrat dengan Turun-Tak-Hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa $\sqrt2$, $\sqrt3$, dan $\sqrt5$ tidak rasional, dengan menyoroti dua bentuk penalaran: kontradiksi paritas dan konstruksi turun-tak-hingga. Pembahasan dibatasi pada akar kuadrat bilangan bulat positif yang bukan kuadrat sempurna; pendekatan ini tidak membahas persamaan Fermat berpangkat lebih tinggi.</p>

  <details>
  <summary><h3>A. Bukti klasik ketakrasionalan akar dua melalui paritas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah dugaan bahwa $\sqrt2$ rasional menjadi kontradiksi tentang bilangan genap dan ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bukti ketakrasionalan $\sqrt2$ dari persamaan bilangan bulat dan menunjukkan peran penting asumsi bahwa pecahan telah disederhanakan.</p>
  <h4>Poin bahasan</h4><p>Andaikan $\sqrt2=a/b$ untuk bilangan bulat positif $a,b$ yang saling prima. Setelah menguadratkan, diperoleh $a^2=2b^2$, sehingga $a^2$ genap dan akibatnya $a$ genap. Menulis $a=2k$ lalu memberikan $b^2=2k^2$, sehingga $b$ juga genap. Ini bertentangan dengan $\gcd(a,b)=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat disebut genap jika habis dibagi $2$, dan ganjil jika sisanya $1$ saat dibagi $2$. Notasi $\gcd(a,b)=1$ menyatakan bahwa pembagi positif terbesar bersama $a$ dan $b$ adalah $1$; setiap bilangan rasional positif dapat ditulis sebagai $a/b$ dalam bentuk paling sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari andaian $\sqrt2=a/b$ dengan $\gcd(a,b)=1$. Kuadratkan untuk memperoleh $a^2=2b^2$. Karena ruas kanan genap, $a^2$ genap; kuadrat bilangan ganjil selalu ganjil, maka $a=2k$ untuk suatu bilangan bulat $k$. Substitusi memberi $4k^2=2b^2$, atau $b^2=2k^2$, sehingga $b$ pun genap. Kedua bilangan memiliki faktor bersama $2$, bertentangan dengan bentuk paling sederhana yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan sebuah pecahan tereduksi $a/b$ diklaim sama dengan $\sqrt2$. Dari $a^2=2b^2$, jika misalnya $a=14$, maka $196=2b^2$ memberi $b^2=98$, yang bukan kuadrat bilangan bulat. Secara umum, bukan angka $14$ yang menentukan kontradiksi: andaian kesamaan memaksa $a$ dan $b$ sama-sama genap, bertentangan dengan ketereduksian. Sebagai pemeriksaan numerik eksak atas hasil kuadrat, $7^2=49$ ganjil dan $8^2=64$ genap; jadi kuadrat genap memang tidak dapat berasal dari bilangan ganjil. Kesimpulannya, tidak ada pecahan tereduksi yang nilainya tepat $\sqrt2$.</p>
  <h4>Batas Cakupan</h4><p>Bukti ini khusus memakai sifat paritas dan tidak dengan sendirinya menjelaskan bagaimana membangun pecahan baru dengan penyebut lebih kecil. Untuk generalisasi ke akar selain $\sqrt2$, diperlukan pembahasan tentang keterbagian oleh bilangan prima atau pendekatan lain.</p>
  <h4>Keterkaitan</h4><p>Langkah “kedua bilangan ternyata memiliki faktor bersama” menjadi jembatan menuju argumen turun-tak-hingga: kontradiksi juga dapat diperoleh dengan menghasilkan pasangan bilangan positif baru yang terus mengecil. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap $a$ dan $b$ genap sebagai kontradiksi tanpa menyebut $\gcd(a,b)=1$. Tanpa syarat pecahan tereduksi, pasangan seperti $a=2$ dan $b=2$ memang sama-sama genap, tetapi bukan bentuk paling sederhana dan tidak merepresentasikan $\sqrt2$.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi pecahan identik Landau tanpa faktorisasi prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan turunan pecahan baru yang tetap bernilai $\sqrt2$, tetapi memiliki penyebut lebih kecil, tanpa mencari faktor prima pembilang atau penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana suatu pecahan yang diasumsikan sama dengan $\sqrt2$ dapat dipetakan ke pecahan lain dengan nilai identik dan penyebut lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Andaikan $a/b=\sqrt2$ untuk bilangan bulat positif $a,b$. Karena $1<\sqrt2<2$, berlaku $b<a<2b$. Identitas $(2b-a)^2=2(a-b)^2$ mengikuti dari $a^2=2b^2$. Maka $(2b-a)/(a-b)$ juga bernilai $\sqrt2$, sementara $0<a-b<b$. Pengulangan akan menghasilkan penyebut positif yang terus menurun, sesuatu yang tidak mungkin berlangsung tanpa akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Turun-tak-hingga adalah argumen kontradiksi yang menunjukkan bahwa andaian tertentu memaksa adanya urutan bilangan bulat positif yang menurun ketat terus-menerus. Di sini, pecahan awal $a/b$ dan pecahan hasil transformasi disebut identik dalam nilai apabila keduanya sama-sama bernilai $\sqrt2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $a^2=2b^2$, hitung $(2b-a)^2-2(a-b)^2=2b^2-a^2=0$. Karena $b<a<2b$, pembilang baru $2b-a$ dan penyebut baru $a-b$ positif. Selain itu, $a-b<b$ sebab $a<2b$. Jadi pasangan $(2b-a,a-b)$ memberikan representasi baru dengan penyebut lebih kecil. Andaikan ada representasi rasional; di antara semua penyebut yang mungkin, pilih yang terkecil. Transformasi tersebut menghasilkan penyebut positif yang lebih kecil, bertentangan dengan pemilihan itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memperlihatkan identitas aljabarnya tanpa mengklaim adanya solusi bilangan bulat, ambil $a=7$ dan $b=5$. Residunya adalah $a^2-2b^2=49-50=-1$. Transformasi menghasilkan pembilang $2b-a=3$ dan penyebut $a-b=2$; residu baru ialah $3^2-2(2^2)=9-8=1$. Kedua nilai residu itu bukan nol, sehingga $7/5$ bukan $\sqrt2$ dan contoh tersebut hanya memeriksa hubungan transformasi pada residu, bukan membuktikan solusi. Jika residu awal tepat nol, identitas di atas menjamin residu baru juga tepat nol; penyebut baru tetap positif dan lebih kecil. Tidak ada pasangan bilangan bulat positif yang memenuhi syarat awal, sehingga tidak ada nilai numerik eksak dari pasangan solusi untuk disubstitusikan.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ini bergantung pada adanya bilangan rasional yang diasumsikan sama dengan $\sqrt2$, lalu membantah andaian tersebut. Ia tidak menyediakan algoritma aproksimasi untuk menghitung digit desimal $\sqrt2$ dan tidak menyatakan bahwa setiap pasangan yang ditransformasikan adalah solusi ketika residunya bukan nol.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari bukti paritas, metode ini tidak perlu terlebih dahulu memilih pecahan dalam bentuk paling sederhana. Kontradiksi muncul langsung dari kemustahilan penurunan tak berujung pada penyebut positif. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan membalik tanda atau menukar pembilang dan penyebut tanpa membuktikan identitasnya. Pastikan pula ketaksamaan $b<a<2b$ digunakan untuk menjamin kedua bagian pecahan baru positif dan penyebutnya lebih kecil.</p>
  </details>

  <details>
  <summary><h3>C. Verifikasi numerik penyusutan penyebut pada persamaan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa secara numerik bagaimana transformasi penyusutan bekerja pada residu persamaan kuadrat, sekaligus membedakan verifikasi aritmetika dari bukti umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan identitas turun-tak-hingga dengan perhitungan bilangan bulat yang dapat diperiksa, tanpa keliru menyimpulkan bahwa contoh numerik tak eksak merupakan solusi persamaan.</p>
  <h4>Poin bahasan</h4><p>Untuk pasangan $a,b$, residu persamaan $a^2=2b^2$ adalah $R=a^2-2b^2$. Dengan transformasi $a'=2b-a$ dan $b'=a-b$, berlaku $R'=(a')^2-2(b')^2=-R$. Jadi residu nol tetap nol, sedangkan contoh dengan residu tak nol dapat menunjukkan tanda yang berubah. Penyusutan penyebut mengikuti dari $0<b'<b$ jika pasangan memang memenuhi andaian $a/b=\sqrt2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu $R$ adalah selisih antara kuadrat pembilang dan dua kali kuadrat penyebut. Notasi aksen, seperti $a'$ dan $b'$, menunjukkan pasangan hasil transformasi; $b'$ berperan sebagai penyebut baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi langsung memberikan $(2b-a)^2-2(a-b)^2=4b^2-4ab+a^2-2a^2+4ab-2b^2=2b^2-a^2=-R$. Untuk uji numerik, hitung $R$, bentuk $a',b'$, lalu hitung $R'$ secara mandiri dan bandingkan. Untuk membuktikan penyusutan pada solusi hipotetis, jangan memakai residu saja: gunakan $a/b=\sqrt2$ sehingga $b<a<2b$, lalu simpulkan $0<a-b<b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $a=99$ dan $b=70$. Residu awal ialah $99^2-2(70^2)=9801-9800=1$. Pasangan transformasinya adalah $a'=140-99=41$ dan $b'=99-70=29$, sehingga penyebut berkurang dari $70$ menjadi $29$. Residu baru tepat $41^2-2(29^2)=1681-1682=-1$, sesuai rumus $R'=-R$. Perhitungan ini eksak, tetapi $R=1$, bukan nol; maka $99/70$ bukan solusi persamaan dan transformasi contoh tersebut bukan pecahan identik dengan $\sqrt2$. Latihan: untuk $a=7,b=5$, hitung $R=-1$, $a'=3$, $b'=2$, dan verifikasi $R'=1$. Hasil akhir eksaknya adalah $3^2-2(2^2)=1$.</p>
  <h4>Batas Cakupan</h4><p>Uji angka hanya memeriksa identitas pada contoh tertentu. Bukti bahwa tidak ada solusi rasional tetap memerlukan argumen umum tentang semua pasangan positif, bukan sekadar pengamatan bahwa beberapa penyebut berkurang.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi konstruksi Landau dengan pemeriksaan aritmetika yang transparan. Perubahan tanda residu juga berguna untuk menghindari klaim keliru bahwa semua pasangan bilangan bulat akan dipetakan ke pasangan yang mempertahankan residu. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut $99/70$ sama dengan $\sqrt2$ hanya karena nilainya dekat. Kedekatan desimal bukan kesamaan eksak; untuk kesamaan itu, residu harus tepat nol. Jangan pula menyimpulkan penyebut menyusut bagi sembarang pasangan tanpa memeriksa syarat yang menjamin $a-b>0$.</p>
  </details>

  <details>
  <summary><h3>D. Perluasan bukti turun untuk akar tiga dan akar lima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperluas pola konstruksi pecahan identik dari $\sqrt2$ ke $\sqrt3$ dan $\sqrt5$ dengan memanfaatkan identitas yang bergantung pada persamaan kuadrat masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ide turun-tak-hingga tidak khas bagi $\sqrt2$: bentuk serupa membantah kerasionalan $\sqrt3$ dan $\sqrt5$.</p>
  <h4>Poin bahasan</h4><p>Untuk $d=3$ atau $d=5$, andaikan $a/b=\sqrt d$ dengan $a,b$ bilangan bulat positif. Maka $a^2=db^2$ dan $b<a<db$. Identitas $(db-a)^2=d(a-b)^2$ menghasilkan pecahan baru $(db-a)/(a-b)$ yang juga bernilai $\sqrt d$, dengan penyebut positif $a-b<b$. Penurunan penyebut yang berulang bertentangan dengan adanya bilangan bulat positif terkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter $d$ pada bagian ini bernilai $3$ atau $5$, bukan variabel bebas. Bilangan tersebut bukan kuadrat sempurna, sehingga pembuktian diarahkan untuk menolak kemungkinan bahwa akarnya dapat dinyatakan sebagai rasio dua bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $a^2=db^2$, maka $(db-a)^2-d(a-b)^2=d(d-1)b^2-2d ab+a^2-d(a^2-2ab+b^2)=a^2-db^2=0$. Karena $1<\sqrt d<d$, diperoleh $b<a<db$. Maka $db-a>0$ dan $a-b>0$, sedangkan $a-b<b$ karena $a<2b$ tidak selalu berlaku untuk $d=3$ atau $5$. Untuk memastikan penyebut turun, gunakan bentuk yang berbeda: $a-b<b$ memang memerlukan $a<2b$, yang benar untuk $d=3$ dan $d=5$? Tidak, dari $a/b=\sqrt d$ justru $a>b$ dan untuk $d=5$, $a>2b$. Oleh sebab itu, transformasi ini tidak selalu memberi penyebut lebih kecil. Turun yang valid diperoleh dengan memilih pasangan transformasi menggunakan $q=\lfloor\sqrt d\rfloor$: untuk $d=3,5$, identitas langsung di atas tidak cukup membuktikan penurunan; gunakan paritas keterbagian atau teorema umum bahwa jika $a^2=db^2$ dan $d$ prima, maka $d\mid a$, lalu $d\mid b$, kontradiksi. </p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $d=3$, uji pasangan $a=5,b=3$: residu $a^2-3b^2=25-27=-2$, jadi pasangan ini bukan solusi. Untuk $d=5$, pasangan $a=11,b=5$ memberi residu $121-125=-4$, juga bukan solusi. Perhitungan tersebut menegaskan bahwa pendekatan numerik tidak menghasilkan pasangan tepat; hasil akhir yang relevan ialah tidak ada pasangan positif tereduksi dengan residu nol. Catatan penting: pola transformasi yang selalu menurunkan penyebut pada bagian ini harus diganti dengan bukti keterbagian prima untuk $d=3$ dan $d=5$.</p>
  <h4>Batas Cakupan</h4><p>Identitas yang dicoba di sini menghasilkan nilai pecahan baru jika persamaan dipenuhi, tetapi tidak menjamin penyebut baru lebih kecil untuk $d=3$ atau $d=5$. Karena itu, generalisasi turun-tak-hingga yang sama persis dengan kasus $\sqrt2$ tidak sah untuk kedua nilai tersebut; bukti ketakrasionalannya memakai keterbagian oleh prima.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini mengajarkan bahwa sebuah identitas aljabar saja belum cukup untuk menjadi bukti turun. Syarat positif dan penurunan ketat harus dibuktikan terpisah; metode paritas atau keterbagian prima menyediakan jalur yang tepat ketika transformasi sederhana gagal. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan penting ialah menyimpulkan $a-b<b$ dari $a<db$. Ketaksamaan itu hanya setara dengan $a<2b$, yang tidak berlaku bagi rasio $\sqrt3$ maupun $\sqrt5$. Jangan mengklaim turun-tak-hingga sebelum memverifikasi setiap ketaksamaan yang diperlukan.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan efisiensi bukti paritas versus konstruksi Landau</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menimbang kehematan langkah dan prasyarat kedua bukti untuk $\sqrt2$, serta menjelaskan kapan masing-masing lebih mudah diajarkan atau diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih strategi pembuktian berdasarkan struktur persoalan, bukan menganggap satu metode selalu lebih unggul daripada metode lainnya.</p>
  <h4>Poin bahasan</h4><p>Bukti paritas singkat dan langsung: ia memakai representasi tereduksi, kuadrat genap, lalu kontradiksi bahwa kedua unsur pecahan genap. Konstruksi Landau memberi mekanisme yang lebih dinamis, yaitu pemetaan ke pecahan bernilai sama dengan penyebut lebih kecil. Untuk $\sqrt2$, keduanya ringkas; paritas biasanya lebih efisien dalam jumlah langkah, sedangkan konstruksi turun menonjolkan prinsip bilangan bulat positif terkecil dan dapat menginspirasi teknik pada persoalan lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi di sini berarti kejelasan jumlah langkah dan banyaknya asumsi tambahan, bukan kecepatan komputasi. Bukti paritas memakai $\gcd(a,b)=1$; versi Landau dapat dimulai dari sembarang representasi hipotetis $a/b$ dan memakai keterurutan bilangan bulat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan, catat prasyarat, inti kontradiksi, dan kesimpulan. Paritas: $a^2=2b^2\Rightarrow 2\mid a\Rightarrow 2\mid b$, bertentangan dengan $\gcd(a,b)=1$. Landau: $a^2=2b^2\Rightarrow (2b-a)^2=2(a-b)^2$ dan $0<a-b<b$, sehingga penyebut positif yang lebih kecil kembali muncul. Langkah terakhir pada metode kedua adalah memilih penyebut terkecil di antara semua representasi rasional yang diasumsikan ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa pecahan $7/5$: $\gcd(7,5)=1$, tetapi $7^2-2(5^2)=49-50=-1$, sehingga pecahan itu tidak sama dengan $\sqrt2$. Bukti paritas tidak perlu meneruskan pecahan ini menjadi kontradiksi; ia beroperasi pada andaian umum bahwa residunya nol. Transformasi Landau mengubahnya menjadi $3/2$, dengan residu $9-8=1$, dan penyebut turun dari $5$ menjadi $2$ meskipun residu tidak nol. Hasil akhir numerik eksak ini memeriksa transformasi, bukan menggantikan pembuktian umum.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan hanya menyangkut pembuktian ketakrasionalan $\sqrt2$ dalam bentuk elementer. Panjang bukti dapat berubah menurut latar pembaca; untuk $\sqrt3$ dan $\sqrt5$, argumen paritas sederhana perlu diganti dengan keterbagian oleh prima, sementara pola turun sederhana harus lebih dahulu lolos pemeriksaan penyusutan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman atas dua gaya bukti ini menyiapkan pembaca untuk membedakan kontradiksi lokal—munculnya faktor bersama—dari kontradiksi global berupa urutan bilangan positif yang tidak dapat terus menurun. Pembedaan itu penting saat mempelajari persamaan Diophantine yang lebih rumit. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan “lebih banyak gagasan” dengan “lebih kuat”: kedua bukti membuktikan kesimpulan yang sama untuk $\sqrt2$. Jangan pula menggeneralisasi teknik Landau hanya dari kemiripan rumus; setiap perluasan harus memastikan identitas tepat dan penyebut baru benar-benar lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ketakrasionalan Akar Pangkat Lebih Tinggi dan Akar Bilangan Tak-Kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membuktikan bahwa akar bilangan tertentu tidak rasional, dengan perhatian khusus pada reduksi pecahan, argumen turun-tak-hingga, dan valuasi prima. Pembahasan dibatasi pada akar bilangan bulat positif dan contoh dasar; teorema aproksimasi Diophantine serta teori valuasi yang lebih lanjut tidak dikembangkan di sini.</p>
  <details>
  <summary><h3>A. Kasus akar dari bilangan asli bukan kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa akar kuadrat bilangan asli yang bukan kuadrat sempurna tidak dapat dinyatakan sebagai pecahan dua bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat membedakan penyederhanaan bentuk akar dari pembuktian ketakrasionalan, lalu membuktikan bahwa $\sqrt{N}$ irasional ketika $N$ bilangan asli bukan kuadrat sempurna. Gagasan utamanya ialah menulis dugaan bentuk pecahan dalam keadaan paling sederhana dan memeriksa akibatnya pada faktor prima.</p>
  <h4>Poin bahasan</h4><p>Jika $\sqrt{N}=a/b$ dengan $a,b$ bilangan bulat positif dan $\gcd(a,b)=1$, maka $a^2=Nb^2$. Untuk setiap prima $p$, pangkat $p$ pada kuadrat $a^2$ genap, sedangkan pangkat $p$ pada ruas kanan ialah pangkat $p$ dalam $N$ ditambah bilangan genap dari $b^2$. Maka setiap prima harus muncul dalam $N$ dengan pangkat genap. Syarat itu berarti $N$ kuadrat sempurna, berlawanan dengan asumsi. Bentuk faktorisasi prima juga menjelaskan mengapa faktor kuadrat dapat dikeluarkan dari akar tanpa mengubah status irasionalitas bagian sisanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuadrat sempurna adalah bilangan berbentuk $k^2$ untuk suatu bilangan bulat $k$. Notasi $v_p(N)$ menyatakan banyaknya faktor prima $p$ dalam faktorisasi $N$; misalnya $v_2(40)=3$ karena $40=2^3\cdot5$. Pecahan $a/b$ disebut tereduksi jika $\gcd(a,b)=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji ketakrasionalan $\sqrt{N}$, andaikan $\sqrt{N}=a/b$ dalam bentuk tereduksi. Kuadratkan kedua sisi sehingga diperoleh $a^2=Nb^2$. Ambil sembarang prima $p$ dan bandingkan eksponen: $2v_p(a)=v_p(N)+2v_p(b)$. Karena kedua suku di luar $v_p(N)$ genap, $v_p(N)$ harus genap. Jika ditemukan satu prima yang eksponennya ganjil dalam $N$, asumsi pecahan tereduksi langsung menghasilkan kontradiksi. Cara ekuivalen ialah menulis $N=s^2d$ dengan $d$ bebas faktor kuadrat; jika $d&gt;1$, maka $\sqrt{N}=s\sqrt d$ dan cukup membuktikan $\sqrt d$ irasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $N=12=2^2\cdot3$. Eksponen prima $3$ adalah $1$, ganjil. Andaikan $\sqrt{12}=a/b$ tereduksi; persamaan $a^2=12b^2$ memberi $2v_3(a)=1+2v_3(b)$, yakni bilangan genap sama dengan bilangan ganjil, mustahil. Penyederhanaan bentuk akarnya tetap memberi $\sqrt{12}=2\sqrt3$, dan $\sqrt3$ irasional dengan alasan yang sama. Sebagai pemeriksaan numerik eksak, $3^2=9&lt;12&lt;16=4^2$, sehingga $3&lt;\sqrt{12}&lt;4$; interval ini tidak membuktikan irasionalitas, tetapi konsisten dengannya. Latihan: buktikan bahwa $\sqrt{45}$ irasional, lalu sederhanakan bentuknya. Hasil: $45=3^2\cdot5$, sehingga $\sqrt{45}=3\sqrt5$ dan irasional.</p>
  <h4>Batas Cakupan</h4><p>Bukti ini khusus untuk akar kuadrat dari bilangan bulat positif. Untuk akar pangkat lain, paritas eksponen harus diganti dengan keterbagian oleh pangkat $n$; pembahasan tersebut diberikan pada subbab D.</p>
  <h4>Keterkaitan</h4><p>Faktorisasi prima pada subbab ini menyediakan pola yang akan dipakai lagi dalam argumen valuasi. Pembuktian berawal dari pecahan tereduksi, sehingga kesimpulannya terkait langsung dengan teknik reduksi pecahan pada subbab B. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan irasional hanya karena nilai akar bukan bilangan bulat; banyak bilangan rasional bukan bilangan bulat. Jangan pula menganggap perkiraan desimal, seperti $\sqrt{12}\approx3,464$, sebagai bukti. Kontradiksi harus berasal dari persamaan eksak dan sifat eksponen prima.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan koefisien lantai dalam reduksi fraksional umum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai koefisien lantai untuk memisahkan bagian bulat dan sisa pecahan, kemudian menghubungkannya dengan penyederhanaan pecahan dalam dugaan akar rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggunakan pembagian Euclid untuk menulis pembilang sebagai kelipatan penyebut ditambah sisa, serta memahami mengapa reduksi pecahan harus mendahului analisis persamaan pangkat. Koefisien lantai membantu mengisolasi kandidat bagian bulat dari suatu akar, tetapi bukan pengganti bukti keterbagian.</p>
  <h4>Poin bahasan</h4><p>Untuk bilangan real $x$, koefisien lantai $\lfloor x\rfloor$ ialah bilangan bulat terbesar yang tidak melebihi $x$. Jika dugaan akar rasional ditulis $\alpha=a/b$ dengan $b&gt;0$, pembagian Euclid memberi $a=qb+r$, dengan $q=\lfloor a/b\rfloor$ dan $0\le r&lt;b$. Jadi $\alpha=q+r/b$. Jika $\alpha^n=M$ adalah bilangan bulat, relasi ini menunjukkan bahwa bagian pecahan harus diperiksa, bukan diabaikan. Sementara itu, dari bentuk tereduksi dan persamaan pangkat, penyebut dapat dipaksa bernilai satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien lantai $q=\lfloor x\rfloor$ memenuhi $q\le x&lt;q+1$. Untuk $a\in\mathbb Z$ dan $b\in\mathbb Z_{&gt;0}$, identitas $a=qb+r$, dengan $0\le r&lt;b$, adalah pembagian Euclid; di sini $q=\lfloor a/b\rfloor$. Bentuk tereduksi $a/b$ berarti $\gcd(a,b)=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan $\alpha^n=M$ untuk $M$ bilangan bulat positif dan andaikan $\alpha=a/b$ tereduksi, $b&gt;0$. Dari $(a/b)^n=M$ diperoleh $a^n=Mb^n$. Jika suatu prima $p$ membagi $b$, maka karena $\gcd(a,b)=1$, prima itu tidak membagi $a$. Namun persamaan menuntut $p$ membagi $a^n$, kontradiksi. Maka $b=1$ dan setiap akar rasional bilangan bulat positif harus berupa bilangan bulat. Langkah lantai melengkapi prosedur: tulis $a=qb+r$ untuk mengenali kandidat $q$ dan sisa $r$; setelah penyebut dipastikan satu, sisa harus nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa apakah $\sqrt[3]{20}$ rasional. Andaikan $\sqrt[3]{20}=a/b$ tereduksi. Persamaan $a^3=20b^3$ menunjukkan bahwa setiap prima pembagi $b$ juga membagi $a$, bertentangan dengan $\gcd(a,b)=1$; jadi $b=1$. Akar itu harus bilangan bulat, tetapi $2^3=8&lt;20&lt;27=3^3$, sehingga tidak ada bilangan bulat yang kubiknya $20$. Maka $\sqrt[3]{20}$ irasional. Untuk melihat pembagian lantainya, $20=2^3\cdot2+4$ menempatkan $20$ di antara kubik $2^3$ dan $3^3$; hasil akhirnya tetap eksak: $2&lt;\sqrt[3]{20}&lt;3$, bukan suatu nilai desimal yang dianggap bukti. Latihan: tentukan $\lfloor\sqrt{50}\rfloor$. Karena $7^2=49&lt;50&lt;64=8^2$, hasil eksaknya adalah $\lfloor\sqrt{50}\rfloor=7$.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan lantai di sini bersifat elementer: menentukan bagian bulat dan sisa melalui pembagian Euclid. Subbab ini tidak membahas algoritma pecahan berlanjut atau batas aproksimasi rasional terhadap bilangan irasional.</p>
  <h4>Keterkaitan</h4><p>Reduksi pecahan menjadi langkah awal pada bukti akar kuadrat di subbab A dan bukti turun-tak-hingga pada subbab C. Pembagian Euclid juga merupakan kerangka umum bagi argumen turun: sisa yang lebih kecil dapat menjadi ukuran yang terus menurun. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Koefisien lantai tidak boleh disamakan dengan pembulatan ke bilangan bulat terdekat. Selain itu, fakta bahwa $\lfloor\sqrt[n]{M}\rfloor=q$ hanya memberi batas $q^n\le M&lt;(q+1)^n$; fakta itu sendiri belum membuktikan akar irasional. Bukti perlu memastikan tidak ada akar bulat atau pecahan tereduksi yang memenuhi persamaan.</p>
  </details>
  <details>
  <summary><h3>C. Bukti turun-tak-hingga untuk ketakrasionalan akar kubik dua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun kontradiksi dengan membangun solusi positif yang selalu lebih kecil dari solusi sebelumnya, jika akar kubik dua dianggap rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat mengenali struktur turun-tak-hingga: suatu asumsi menghasilkan solusi bilangan bulat positif, lalu persamaan memaksa adanya solusi baru dengan ukuran lebih kecil. Karena bilangan bulat positif tidak memiliki rangkaian penurunan tanpa akhir, asumsi awal harus ditolak.</p>
  <h4>Poin bahasan</h4><p>Andaikan $\sqrt[3]{2}=a/b$ dalam bentuk tereduksi, dengan $a,b&gt;0$. Persamaan yang muncul ialah $a^3=2b^3$. Persamaan ini juga dapat dipandang sebagai adanya pasangan bilangan bulat positif yang memenuhi $x^3=2y^3$. Dari persamaan, $x$ genap; setelah menulis $x=2u$, diperoleh bahwa $y$ genap pula. Menulis $y=2v$ menghasilkan pasangan baru $(u,v)$ yang memenuhi persamaan semula, tetapi lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Turun-tak-hingga adalah metode kontradiksi yang mengandaikan adanya objek bilangan bulat positif dengan ukuran tertentu, lalu menunjukkan bahwa setiap objek demikian menghasilkan objek sejenis dengan ukuran lebih kecil. Dalam contoh ini ukuran pasangan solusi dapat diambil sebagai koordinat pertama $x$; setiap solusi positif memiliki solusi baru dengan koordinat pertama $u=x/2&lt;x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan terdapat solusi positif $x^3=2y^3$. Karena ruas kanan genap, $x^3$ genap, sehingga $x$ genap; tulis $x=2u$. Substitusi memberi $8u^3=2y^3$, atau $y^3=4u^3$, sehingga $y$ genap karena kubik bilangan ganjil selalu ganjil. Tuliskan $y=2v$. Setelah substitusi dan pembagian dengan $8$, diperoleh $u^3=2v^3$. Jadi $(u,v)$ solusi positif baru dengan $u=x/2$. Mengulang langkah ini akan menghasilkan penurunan tanpa akhir pada bilangan bulat positif, yang mustahil. Maka persamaan tidak mempunyai solusi positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya, andaikan pasangan awal memenuhi $x^3=2y^3$. Langkah pertama menunjukkan $x=2u$; persamaan berubah menjadi $y^3=4u^3$. Karena $y$ genap, tulis $y=2v$ dan dapatkan $u^3=2v^3$. Secara konkret, jika nilai koordinat pertama hipotetis adalah $x=12$, koordinat pertama pasangan turun harus $u=6$; satu langkah lagi akan menuntut nilai positif yang lebih kecil lagi. Ini bukan pencarian solusi numerik, melainkan aturan yang berlaku bagi setiap solusi. Akhir eksaknya: tidak ada pasangan bilangan bulat positif yang memenuhi $x^3=2y^3$, sehingga $\sqrt[3]{2}$ irasional. Latihan: tunjukkan bahwa andaian solusi dengan $x=2u$ memaksa $y$ genap, dengan memakai fakta bahwa bilangan ganjil berpangkat tiga tetap ganjil.</p>
  <h4>Batas Cakupan</h4><p>Bukti ini menggunakan paritas dan hanya menangani persamaan $x^3=2y^3$. Ia tidak langsung membuktikan ketakrasionalan semua akar kubik atau semua akar pangkat lebih tinggi; untuk kriteria umum, diperlukan pemeriksaan eksponen prima seperti pada subbab D.</p>
  <h4>Keterkaitan</h4><p>Pengandaian pecahan tereduksi mengubah masalah ketakrasionalan menjadi persamaan bilangan bulat. Pola pembuktian ini merupakan contoh konkret metode turun-tak-hingga yang relevan bagi studi persamaan Diophantine (lihat, misalnya, Hardy &amp; Wright, 1979). (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan berhenti setelah membuktikan bahwa $x$ genap; itu belum menghasilkan kontradiksi. Kontradiksi timbul karena persamaan memaksa pasangan solusi yang lebih kecil, dan proses tersebut dapat diulang. Pastikan pula pembagian persamaan dilakukan dengan faktor yang sama pada kedua ruas.</p>
  </details>
  <details>
  <summary><h3>D. Argumen valuasi p-adik ringan pada akar pangkat n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan syarat eksponen prima yang perlu dipenuhi agar akar pangkat $n$ dari bilangan bulat dapat rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menggunakan eksponen prima untuk menguji dugaan bahwa $\sqrt[n]{M}$ rasional. Hasil yang dituju ialah kriteria lengkap untuk $M$ bilangan bulat positif: akar pangkat $n$ rasional jika dan hanya jika $M$ merupakan pangkat ke-$n$ bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Jika $\sqrt[n]{M}=a/b$ tereduksi, maka $a^n=Mb^n$. Untuk setiap prima $p$, eksponen dalam persamaan memenuhi $nv_p(a)=v_p(M)+nv_p(b)$. Akibatnya, $v_p(M)$ harus habis dibagi $n$. Ini berlaku bagi semua prima, sehingga faktorisasi prima $M$ mempunyai semua pangkat kelipatan $n$ dan $M=c^n$. Sebaliknya, jika $M=c^n$, akar positifnya tentu $c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk prima $p$ dan bilangan bulat positif $t$, $v_p(t)$ adalah eksponen terbesar $e$ sehingga $p^e$ membagi $t$. Sebagai contoh, $v_2(144)=4$ dan $v_3(144)=2$, karena $144=2^4\cdot3^2$. Sifat dasar yang dipakai ialah $v_p(rs)=v_p(r)+v_p(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan $\sqrt[n]{M}=a/b$ dengan $\gcd(a,b)=1$. Persamaan $a^n=Mb^n$ memberi, untuk setiap prima $p$, $nv_p(a)=v_p(M)+nv_p(b)$. Jadi $v_p(M)$ adalah kelipatan $n$. Tulis $M=\prod_p p^{e_p}$; jika semua $e_p$ kelipatan $n$, maka $M=(\prod_p p^{e_p/n})^n$. Dengan demikian, untuk menguji irasionalitas, cukup menemukan satu prima dengan $v_p(M)$ bukan kelipatan $n$. Kriteria ini berlaku untuk $M&gt;0$; kasus bilangan negatif memerlukan perhatian tambahan pada paritas $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $\sqrt[4]{48}$. Faktorisasi eksaknya ialah $48=2^4\cdot3$. Maka $v_3(48)=1$, yang tidak habis dibagi $4$; akar tersebut irasional. Sebaliknya, $144=2^4\cdot3^2$ memiliki eksponen yang tidak semuanya kelipatan $4$, sehingga $\sqrt[4]{144}$ juga irasional, meskipun $144=12^2$. Untuk contoh yang menjadi pangkat empat, $625=5^4$, sehingga $\sqrt[4]{625}=5$ secara eksak. Latihan: tentukan apakah $\sqrt[3]{216}$ rasional. Karena $216=2^3\cdot3^3=6^3$, hasilnya rasional dan tepat sama dengan $6$.</p>
  <h4>Batas Cakupan</h4><p>Argumen ini menggunakan faktorisasi tunggal bilangan bulat dan valuasi prima elementer. Tidak ada pembahasan tentang perluasan valuasi ke bilangan aljabar atau sifat analitik bilangan p-adik.</p>
  <h4>Keterkaitan</h4><p>Kriteria valuasi menggeneralisasi pemeriksaan eksponen ganjil pada akar kuadrat di subbab A. Untuk akar kubik dua, $v_2(2)=1$ bukan kelipatan $3$, sehingga tes ini memberi bukti singkat yang sejalan dengan turun-tak-hingga pada subbab C. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menguji hanya satu prima lalu menyimpulkan akar rasional ketika eksponennya cocok; seluruh eksponen prima dalam $M$ harus merupakan kelipatan $n$. Sebaliknya, satu eksponen yang gagal sudah cukup untuk menyimpulkan irasional. Kriteria ini diterapkan pada bilangan bulat positif, bukan langsung pada bilangan real sembarang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merancang langkah turun untuk akar campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemilihan ukuran yang menurun dan pemisahan faktor pangkat sempurna saat menyusun bukti untuk akar dengan radikan majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menentukan bagian radikan yang benar-benar menghalangi suatu akar menjadi rasional, memilih ukuran bilangan bulat yang turun, dan memeriksa bahwa transformasi persamaan tetap menghasilkan objek dalam kelas yang sama. Latihan menekankan perencanaan bukti, bukan sekadar meniru pola paritas.</p>
  <h4>Poin bahasan</h4><p>Untuk radikan $M$, faktorisasi prima terlebih dahulu memisahkan pangkat sempurna. Jika $M=s^n d$, maka $\sqrt[n]{M}=s\sqrt[n]{d}$; faktor $s$ tidak mengubah persoalan ketakrasionalan. Sesudah itu, ada dua jalur yang dapat dipilih: valuasi prima, yang langsung menunjukkan eksponen tidak sesuai, atau turun-tak-hingga, yang memerlukan relasi eksplisit antara solusi lama dan solusi lebih kecil. Agar jalur kedua sah, ukuran turun harus berupa bilangan bulat positif dan berkurang ketat pada setiap langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Radikan campuran di sini berarti bilangan bulat yang memiliki beberapa faktor prima, sebagian mungkin muncul dengan pangkat kelipatan $n$ dan sebagian tidak. Ukuran turun adalah fungsi bernilai bilangan bulat positif pada solusi, misalnya salah satu koordinat atau jumlah koordinat, yang terbukti lebih kecil untuk solusi baru. “Pangkat sempurna” berarti pangkat ke-$n$ bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang bukti dengan urutan berikut. Faktorkan radikan dan keluarkan pangkat ke-$n$ yang lengkap; tulis dugaan akar rasional sebagai pecahan tereduksi; ubah dugaan itu menjadi persamaan bilangan bulat. Lalu pilih ukuran solusi dan tunjukkan bagaimana keterbagian memaksa variabel mempunyai faktor tertentu. Substitusikan bentuk tersebut kembali ke persamaan untuk memperoleh solusi baru, pastikan solusinya tetap positif, lalu buktikan ukuran barunya lebih kecil. Jika yang ditemukan hanya satu faktor prima dengan eksponen tidak sesuai, hentikan rancangan turun dan gunakan valuasi yang lebih langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan $\sqrt[3]{54}$. Faktorisasi $54=2\cdot3^3$ memberi $\sqrt[3]{54}=3\sqrt[3]{2}$. Karena $v_2(54)=1$ bukan kelipatan $3$, akar tersebut irasional. Nilai batas bulatnya juga eksak: $3^3=27&lt;54&lt;64=4^3$, sehingga $3&lt;\sqrt[3]{54}&lt;4$. Untuk merancang argumen turun, andaikan $\sqrt[3]{54}=a/b$ tereduksi; maka $a^3=54b^3$. Persamaan ini memaksa $3\mid a$, tetapi setelah substitusi faktor $3$ yang diperoleh tidak mengulang persamaan semula dalam bentuk yang memberi solusi positif lebih kecil. Karena itu, jangan mengklaim turun-tak-hingga tanpa menemukan langkah tersebut; valuasi prima sudah menyelesaikan contoh secara tepat. Latihan: untuk $\sqrt[3]{40}$, hitung $v_5(40)$ dan simpulkan. Karena $40=2^3\cdot5$, didapat $v_5(40)=1$, bukan kelipatan $3$; maka $\sqrt[3]{40}$ irasional. Tantangan: tuliskan persamaan pecahan tereduksi yang akan muncul jika akar itu dianggap rasional, lalu tandai prima yang memberi kontradiksi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menjanjikan bahwa setiap radikan campuran menghasilkan bukti turun yang sederhana. Kriteria valuasi sering lebih singkat dan lebih kuat untuk akar bilangan bulat; metode turun dipilih ketika hubungan antarsolusi memang dapat dibangun dengan jelas.</p>
  <h4>Keterkaitan</h4><p>Pemisahan faktor pangkat sempurna menyatukan penyederhanaan akar pada subbab A dengan kriteria umum subbab D. Pemeriksaan apakah langkah turun benar-benar menghasilkan solusi baru menggemakan contoh $\sqrt[3]{2}$ pada subbab C dan mencegah penggunaan metode itu secara mekanis. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap setiap persamaan yang memaksa suatu variabel genap otomatis memberikan turun-tak-hingga; substitusi harus mempertahankan bentuk persamaan yang sama. Jangan pula mencampuradukkan batas numerik akar dengan bukti irasionalitas. Setiap klaim akhir perlu ditopang oleh kontradiksi eksak, baik melalui valuasi maupun penurunan ukuran yang sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Paritas, Valuasi 2-Adik, dan Faktorisasi sebagai Mesin Pengecilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memakai paritas, valuasi prima, kekoprimaan, dan faktorisasi untuk mengubah persamaan Diophantine menjadi pembatasan atau solusi yang lebih kecil. Fokusnya adalah perangkat elementer yang mendukung argumen turun-tak-hingga; bab ini tidak mengembangkan teori umum kurva eliptik, faktorisasi di gelanggang bilangan lain, ataupun pembuktian lengkap teorema terakhir Fermat.</p>

  <details>
  <summary><h3>A. Analisis paritas ganjil-genap dan residu modulo empat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan residu modulo $2$ dan $4$ untuk menyingkirkan pola paritas yang mustahil sebelum persamaan difaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan informasi awal tentang ganjil-genap variabel dari kongruensi sederhana, khususnya ketika persamaan memuat kuadrat atau pangkat genap.</p>
  <h4>Poin bahasan</h4><p>Bilangan kuadrat hanya bersisa $0$ atau $1$ modulo $4$: kuadrat bilangan genap bersisa $0$, sedangkan kuadrat bilangan ganjil bersisa $1$. Fakta ini dapat memaksa tepat satu dari beberapa variabel menjadi genap, atau menunjukkan bahwa persamaan tidak mempunyai solusi bulat. Pemeriksaan modulo kecil berfungsi sebagai penyaring awal, bukan dengan sendirinya sebagai bukti bahwa solusi ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Ditulis $a\equiv b\pmod m$ apabila $m$ membagi $a-b$. Paritas menyatakan kelas residu modulo $2$: bilangan genap kongruen $0$, dan bilangan ganjil kongruen $1$. Untuk setiap bilangan bulat $n$, berlaku $n^2\equiv0$ atau $1\pmod4$; lebih khusus, jika $n$ ganjil, maka $n^2\equiv1\pmod8$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk persamaan yang melibatkan kuadrat, hitung residu setiap suku modulo $4$ terlebih dahulu. Pada $x^2+y^2=z^2$, jika $x$ dan $y$ sama-sama ganjil, ruas kiri kongruen $2\pmod4$, padahal kuadrat di ruas kanan hanya mungkin $0$ atau $1\pmod4$; jadi keduanya tidak mungkin sama-sama ganjil. Jika keduanya genap, persamaan dapat dibagi dengan $4$ dan menghasilkan solusi yang lebih kecil. Karena itu, dalam solusi primitif, tepat satu dari $x,y$ genap dan $z$ ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $x^2+y^2=z^2$ untuk $x=3$ dan $y=4$: diperoleh $3^2+4^2=9+16=25=5^2$, sehingga $(3,4,5)$ adalah solusi. Secara modulo $4$, $3^2\equiv1$ dan $4^2\equiv0$, maka $z^2\equiv1$ dan $z$ ganjil; nilai eksaknya ialah $z=5$. Sebaliknya, jika $x$ dan $y$ keduanya ganjil, jumlah kuadratnya bersisa $2\pmod4$ dan tidak dapat menjadi kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Residu modulo $4$ hanya menguji syarat perlu. Persamaan yang lolos pemeriksaan ini belum tentu memiliki solusi bulat; pemeriksaan modulo lebih besar atau argumen lain mungkin diperlukan.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan paritas sering menentukan apakah faktor-faktor seperti $u-v$ dan $u+v$ ganjil atau genap. Informasi tersebut menjadi penting ketika membandingkan faktor koprima pada subbab C dan D. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa bilangan yang bersisa $1\pmod4$ pasti kuadrat, atau bahwa satu pemeriksaan kongruensi membuktikan keberadaan solusi. Kongruensi menyingkirkan kemungkinan tertentu, tetapi tidak selalu menentukan nilai variabel.</p>
  </details>

  <details>
  <summary><h3>B. Konsep valuasi p-adik untuk melacak eksponen prima</h3></summary>
  <p><strong>Catatan:</strong> Valuasi digunakan di sini untuk menghitung banyaknya faktor prima tertentu dalam bilangan bulat dan untuk menguji keterbagian suatu pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan eksponen prima secara terukur, terutama valuasi $2$-adik, ketika persamaan mengandung hasil kali atau penjumlahan dengan keterbagian yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Valuasi memisahkan informasi “berapa banyak faktor $p$” dari ukuran keseluruhan bilangan. Pada hasil kali, valuasi bersifat aditif. Jika sebuah bilangan merupakan pangkat ke-$k$, valuasinya pada setiap prima harus habis dibagi $k$. Untuk penjumlahan, aturan aditif tersebut tidak berlaku umum; perlu perhatian khusus, misalnya saat valuasi kedua suku berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk prima $p$ dan bilangan bulat tak nol $n$, $v_p(n)$ adalah eksponen terbesar $e\geq0$ sehingga $p^e\mid n$. Misalnya, $v_2(40)=3$ karena $40=2^3\cdot5$. Untuk bilangan rasional tak nol, definisi diperluas dengan $v_p(a/b)=v_p(a)-v_p(b)$. Valuasi $0$ tidak didefinisikan sebagai bilangan bulat hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berlaku $v_p(ab)=v_p(a)+v_p(b)$ dan $v_p(a^k)=k\,v_p(a)$. Maka, jika $N=t^k$, harus berlaku $k\mid v_p(N)$ untuk setiap prima $p$ yang membagi $N$. Jika $v_p(a)\neq v_p(b)$, maka $v_p(a+b)=\min\{v_p(a),v_p(b)\}$; apabila kedua valuasi sama, pembatalan dapat membuat valuasi jumlah lebih besar, sehingga nilainya harus dihitung terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $72=2^3\cdot3^2$, diperoleh $v_2(72)=3$ dan $v_3(72)=2$. Bilangan $72$ bukan kuadrat bulat: andaikan $72=t^2$, maka $2v_2(t)=3$, yang mustahil karena ruas kiri genap dan ruas kanan ganjil. Contoh keterbagian lain: $v_2(40)=3$ dan $v_2(12)=2$, sehingga $v_2(40+12)=v_2(52)=2$, sesuai aturan untuk valuasi yang berbeda.</p>
  <h4>Batas Cakupan</h4><p>Valuasi suatu bilangan memberi informasi tentang faktor primanya, tetapi tidak menentukan bilangan itu secara unik. Pada penjumlahan dengan valuasi sama, rumus nilai minimum tidak boleh diterapkan begitu saja.</p>
  <h4>Keterkaitan</h4><p>Valuasi $2$-adik menjelaskan mengapa paritas saja kadang belum cukup: dua bilangan sama-sama genap dapat memiliki jumlah faktor $2$ yang berbeda. Pada faktorisasi, valuasi juga membantu mengenali faktor genap yang harus diperhitungkan sebelum memakai kekoprimaan. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa setiap valuasi suatu hasil kali sama dengan valuasi faktor pertama, atau bahwa $v_p(a+b)$ selalu nilai minimum kedua valuasi. Periksa apakah suku-suku yang dijumlahkan memiliki valuasi sama sebelum menerapkan aturan tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Sifat koprima sebagai pengunci hasil kali berbentuk pangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bagaimana kekoprimaan mencegah faktor prima berpindah di antara dua faktor yang hasil kalinya merupakan pangkat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah informasi tentang hasil kali menjadi informasi terpisah tentang setiap faktor, dengan syarat faktor-faktornya saling koprima.</p>
  <h4>Poin bahasan</h4><p>Jika dua bilangan bulat positif yang koprima memiliki hasil kali berupa pangkat ke-$k$, setiap faktor sendiri merupakan pangkat ke-$k$. Alasannya, setiap prima hanya dapat membagi salah satu faktor; eksponennya dalam hasil kali sama dengan eksponennya pada faktor itu dan karena hasil kali adalah pangkat sempurna, eksponen tersebut kelipatan $k$. Syarat koprima esensial: tanpa syarat itu, prima yang sama dapat terbagi antara kedua faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat $a,b$ disebut koprima apabila $\gcd(a,b)=1$. Pangkat ke-$k$ sempurna berarti bilangan berbentuk $t^k$ untuk suatu bilangan bulat $t$. Untuk bilangan positif, faktorisasi prima tunggal memungkinkan pemeriksaan setiap eksponen prima secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\gcd(a,b)=1$ dan $ab=c^k$, maka ada bilangan bulat positif $r,s$ sehingga $a=r^k$ dan $b=s^k$. Untuk menerapkannya, pertama buktikan kekoprimaan dengan menunjukkan bahwa setiap pembagi bersama akan membagi kombinasi linear tertentu atau membagi bilangan kecil yang diketahui; kemudian gunakan faktorisasi prima. Jika hasil kali hanya sama dengan $q\,c^k$, faktor prima pada $q$ harus ditangani tersendiri, dan kesimpulan tidak otomatis menyatakan bahwa kedua faktor adalah pangkat ke-$k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $a=8$ dan $b=27$. Karena $\gcd(8,27)=1$ dan $ab=216=6^3$, kedua faktor memang kubus: $8=2^3$ dan $27=3^3$. Sebagai latihan pembanding, $12\cdot18=216$ juga kubus, tetapi $\gcd(12,18)=6$; masing-masing faktor bukan kubus. Jadi bentuk hasil kali saja tidak cukup tanpa kekoprimaan.</p>
  <h4>Batas Cakupan</h4><p>Argumen ini berlaku langsung untuk bilangan bulat positif dan pangkat bulat positif. Untuk bilangan negatif, tanda perlu diperiksa terpisah, khususnya bila eksponen genap; untuk faktor yang bukan koprima, pembagian eksponen prima harus dianalisis ulang.</p>
  <h4>Keterkaitan</h4><p>Faktorisasi selisih kuadrat sering menghasilkan dua faktor yang tampak terpisah. Setelah pembagi bersama keduanya dibatasi, lemma kekoprimaan dapat memaksa masing-masing faktor menjadi pangkat sempurna dan menyiapkan persamaan yang lebih kecil. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesimpulan “hasil kali pangkat sempurna, maka setiap faktor pangkat sempurna” salah tanpa kekoprimaan. Pastikan juga bahwa bentuk hasil kali benar-benar tepat merupakan pangkat ke-$k$, bukan pangkat sempurna dikalikan konstanta yang belum dianalisis.</p>
  </details>

  <details>
  <summary><h3>D. Faktorisasi selisih kuadrat dalam persamaan Diophantine</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengolah identitas $u^2-v^2=(u-v)(u+v)$ untuk menghasilkan kendali pembagi dan, pada kondisi tertentu, persamaan yang lebih sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan selisih kuadrat dapat difaktorkan menjadi faktor-faktor bulat positif dan bagaimana paritas menentukan kekoprimaan kedua faktor tersebut.</p>
  <h4>Poin bahasan</h4><p>Identitas selisih kuadrat mengubah perbedaan dua kuadrat menjadi hasil kali. Jika $u$ dan $v$ ganjil, kedua faktor $u-v$ dan $u+v$ genap; bila $u,v$ berlainan paritas, kedua faktor ganjil. Pembagi bersama kedua faktor membagi jumlah dan selisihnya, yaitu $2u$ dan $2v$, sehingga informasi tentang $\gcd(u,v)$ memberi kendali atas pembagi bersama faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat $u,v$, berlaku $u^2-v^2=(u-v)(u+v)$. Jika $u>v\geq0$, kedua faktor positif. Notasi $\gcd(r,s)$ menyatakan pembagi bersama positif terbesar; identitas Bézout menyatakan bahwa gcd dapat ditulis sebagai kombinasi linear bulat dari $r$ dan $s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyelesaikan persamaan $u^2-v^2=N$, tulis $r=u-v$ dan $s=u+v$. Maka $rs=N$, $r,s>0$, $r\leq s$, serta $s-r=2v$ harus genap. Dengan demikian, pasangan faktor positif $r,s$ harus mempunyai paritas sama. Sebaliknya, untuk pasangan faktor yang memenuhi syarat tersebut, $u=(r+s)/2$ dan $v=(s-r)/2$ adalah bilangan bulat; syarat ini memungkinkan pencarian solusi lewat pasangan pembagi $N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan $u^2-v^2=45$ dengan $u>v\geq0$. Pasangan faktor positif yang hasil kalinya $45$ dan jumlahnya genap adalah $(r,s)=(1,45)$ dan $(3,15)$. Pasangan pertama memberi $u=23$, $v=22$, dan pemeriksaan $23^2-22^2=529-484=45$; pasangan kedua memberi $u=9$, $v=6$, dan $9^2-6^2=81-36=45$. Jadi solusi dengan $u>v\geq0$ tepat $(23,22)$ dan $(9,6)$.</p>
  <h4>Batas Cakupan</h4><p>Faktorisasi ini menghasilkan daftar pasangan pembagi hanya ketika nilai selisih diketahui dan faktor dibatasi positif. Untuk ruas kanan negatif, nol, atau dengan variabel bertanda bebas, rentang dan tanda faktor harus diperlakukan tersendiri.</p>
  <h4>Keterkaitan</h4><p>Subbab A membantu menentukan paritas $u,v$, sedangkan subbab C menjelaskan apa yang dapat disimpulkan jika faktor $u-v$ dan $u+v$ koprima serta hasil kalinya pangkat sempurna. Pada argumen turun, bentuk faktor juga sering menyediakan calon besaran yang dapat diperkecil. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap $u-v$ dan $u+v$ selalu koprima. Gcd keduanya dapat membagi $2u$ dan $2v$; faktor $2$ khususnya sering muncul apabila $u$ dan $v$ ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Mereduksi persamaan ke solusi primitif sebelum turun</h3></summary>
  <p><strong>Catatan:</strong> Persamaan homogen dapat dinormalisasi dengan membagi faktor bersama, sehingga argumen berikutnya bekerja pada solusi yang tidak menyimpan skala bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan solusi primitif dari kelipatannya dan menetapkan urutan pemeriksaan yang aman sebelum menjalankan argumen turun-tak-hingga.</p>
  <h4>Poin bahasan</h4><p>Persamaan disebut homogen apabila semua suku memiliki derajat total yang sama, sehingga pengalian semua variabel dengan faktor yang sama mempertahankan persamaan. Jika variabel memiliki gcd bersama $d$, pembagian oleh $d$ dapat menghasilkan solusi primitif, asalkan persamaan memang memungkinkan pembagian tersebut. Untuk $x^n+y^n=z^n$, mengambil $d=\gcd(x,y,z)$ memberi $x=dx_1$, $y=dy_1$, $z=dz_1$; setelah substitusi dan pembatalan $d^n$, diperoleh solusi dengan $\gcd(x_1,y_1,z_1)=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi bilangan bulat disebut primitif apabila gcd semua koordinatnya adalah $1$. Solusi nonprimitif adalah solusi yang semua koordinatnya mempunyai pembagi bersama lebih besar dari $1$. Untuk persamaan yang tidak homogen, pembagian seragam mungkin mengubah koefisien atau tidak menghasilkan persamaan yang sama, sehingga normalisasi tidak boleh diasumsikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk persamaan homogen derajat $n$, substitusikan setiap variabel sebagai $d$ kali variabel baru, dengan $d$ gcd koordinat. Setiap suku memperoleh faktor $d^n$, yang dapat dibatalkan karena persamaan berlaku di bilangan bulat. Sesudah itu, periksa syarat coprimality yang lebih kuat secara terpisah: misalnya, dari $\gcd(x,y,z)=1$ belum langsung mengikuti $\gcd(x,y)=1$ tanpa argumen yang melibatkan persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tripel $(6,8,10)$ memenuhi $6^2+8^2=10^2$, sebab $36+64=100$, tetapi bukan primitif karena gcd-nya $2$. Membagi setiap koordinat dengan $2$ menghasilkan $(3,4,5)$, dan pemeriksaan eksak memberi $3^2+4^2=9+16=25=5^2$ dengan $\gcd(3,4,5)=1$. Jadi kedua tripel berada pada skala yang sama, sedangkan yang kedua merupakan wakil primitifnya.</p>
  <h4>Batas Cakupan</h4><p>Normalisasi ini tidak membuktikan bahwa solusi primitif ada, dan tidak dengan sendirinya menghasilkan penurunan. Pada persamaan tak homogen atau persamaan dengan koefisien tetap, pembagian variabel harus diverifikasi langsung ke bentuk persamaan.</p>
  <h4>Keterkaitan</h4><p>Argumen turun biasanya mencari solusi baru dari solusi yang diasumsikan ada. Memulai dari solusi primitif menghilangkan faktor skala yang tidak relevan dan membuat kesimpulan seperti “kedua variabel tidak sama-sama genap” dapat digunakan secara tegas. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Jangan membagi persamaan dengan gcd sebelum memastikan setiap suku memiliki faktor yang sama dan faktor tersebut memang dapat dicoret. Jangan pula menyamakan “gcd semua variabel satu” dengan kekoprimaan setiap pasangan tanpa pembuktian.</p>
  </details>

  <details>
  <summary><h3>F. Latihan ekstraksi ketidaksamaan dari faktorisasi bulat</h3></summary>
  <p><strong>Catatan:</strong> Latihan ini melatih penggunaan batas pembagi dan urutan faktor untuk mendapatkan ketidaksamaan yang membatasi variabel secara efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan hasil kali bilangan bulat menjadi batas numerik yang dapat membantu menentukan kandidat solusi atau memilih besaran yang berkurang dalam suatu pembuktian.</p>
  <h4>Poin bahasan</h4><p>Jika $a,b$ bilangan bulat positif dengan $ab=N$, maka sedikitnya salah satu faktor tidak melebihi $\sqrt N$; jika $a\leq b$, maka $a\leq\sqrt N\leq b$. Syarat tambahan, seperti $a\mid N$ dan paritas tertentu, dapat mempersempit kandidat. Dalam faktorisasi selisih kuadrat, hubungan $u=(a+b)/2$ dan $v=(b-a)/2$ mengubah batas pada faktor menjadi batas pada variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar kuadrat $\sqrt N$ untuk $N\geq0$ berarti akar nonnegatif. Ketidaksamaan ketat, seperti $a<\sqrt N$, perlu dibuktikan dari informasi tambahan; dari $a\leq b$ dan $ab=N$ sendiri hanya diperoleh $a\leq\sqrt N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan faktor positif sebagai $a\leq b$, kemudian gabungkan $ab=N$ dengan syarat pembagi atau selisihnya. Untuk $u^2-v^2=N$ dengan $u>v\geq0$, ambil $a=u-v$ dan $b=u+v$; karena $a<b$, diperoleh $a<\sqrt N<b$. Selanjutnya $u=(a+b)/2$ dan $v=(b-a)/2$. Gunakan pula bahwa $a,b$ bilangan bulat dan memiliki paritas sama untuk menyaring pasangan yang tidak mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u^2-v^2=45$ dan $u>v\geq0$, faktor $a=u-v$ dan $b=u+v$ memenuhi $ab=45$ serta $a<b$, sehingga $a<\sqrt{45}<b$. Karena $6^2=36<45<49=7^2$, diperoleh $a<7$ dan sebagai bilangan bulat positif $a\leq6$. Pasangan faktor dengan jumlah genap yang memenuhi adalah $(1,45)$ dan $(3,15)$; keduanya memberi solusi $(u,v)=(23,22)$ dan $(9,6)$, dan kedua pemeriksaan menghasilkan selisih kuadrat tepat $45$.</p>
  <h4>Batas Cakupan</h4><p>Batas dari hasil kali tidak selalu cukup untuk menentukan semua faktor atau menyelesaikan persamaan. Pada faktor negatif, produk nol, atau variabel tanpa batas tanda, urutan faktor positif yang digunakan di sini tidak berlaku tanpa penyesuaian.</p>
  <h4>Keterkaitan</h4><p>Latihan ini merangkum hubungan antara faktorisasi pada subbab D, pembatasan paritas pada subbab A, dan pengendalian faktor prima pada subbab B–C. Dalam metode turun, ketidaksamaan yang sama dapat menunjukkan bahwa parameter baru lebih kecil daripada parameter awal. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti $a\leq\sqrt N$ dengan $a<\sqrt N$ jika pasangan faktor dapat sama; ketaksamaan ketat di contoh berlaku karena $a<b$. Periksa pula bahwa batas akar diubah menjadi batas bilangan bulat dengan pembulatan yang benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Turun-Tak-Hingga pada Persamaan Kuadratik dan Bentuk x² + ny²</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah identitas perkalian bentuk kuadratik, sifat pembagi ketika koordinatnya koprima, serta cara memakai pembagian bersisa terkecil untuk menghasilkan langkah turun yang benar-benar menurunkan norma. Pembahasan diperluas ke bentuk $x^2+2y^2$ dan $x^2+3y^2$, tetapi tidak mengembangkan klasifikasi lengkap semua bilangan yang direpresentasikan oleh bentuk-bentuk tersebut.</p>

  <details>
  <summary><h3>A. Sifat ketertutupan faktorisasi bentuk kuadratik x² + y²</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa mengapa hasil kali dua bilangan yang masing-masing merupakan jumlah dua kuadrat kembali dapat ditulis sebagai jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami identitas perkalian jumlah dua kuadrat dan membedakan representasi bilangan sebagai $x^2+y^2$ dari faktorisasi bilangan itu di bilangan bulat biasa.</p>
  <h4>Poin bahasan</h4><p>Jika $m=a^2+b^2$ dan $n=c^2+d^2$, maka $mn$ juga berbentuk jumlah dua kuadrat. Identitas ini berasal dari perkalian bilangan kompleks $(a+bi)(c+di)$; bagian riil dan imajinernya adalah $ac-bd$ dan $ad+bc$. Identitas tersebut memberi konstruksi representasi, bukan jaminan bahwa representasi itu unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pasangan bilangan bulat $(x,y)$, tulis $N(x+iy)=x^2+y^2$ sebagai normanya. Dua bilangan bulat $m,n$ disebut terwakili oleh bentuk jumlah dua kuadrat bila masing-masing dapat ditulis sebagai $x^2+y^2$ dengan $x,y\in\mathbb Z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas yang digunakan ialah $(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2$. Untuk menerapkannya, pilih representasi kedua faktor, hitung $ac-bd$ dan $ad+bc$, lalu kuadratkan dan jumlahkan sebagai pemeriksaan. Tanda pada koordinat boleh berubah tanpa mengubah norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $13=3^2+2^2$ dan $5=1^2+2^2$, diperoleh $13\cdot5=(3\cdot1-2\cdot2)^2+(3\cdot2+2\cdot1)^2=(-1)^2+8^2=1+64=65$. Hasil akhir eksaknya ialah $65=1^2+8^2$; pemeriksaan langsung memberi $65=65$. Latihan: gunakan $2=1^2+1^2$ dan $10=1^2+3^2$ untuk memperoleh representasi jumlah dua kuadrat bagi $20$.</p>
  <h4>Batas Cakupan</h4><p>Identitas ini tidak membuktikan bahwa setiap bilangan bulat positif merupakan jumlah dua kuadrat, dan tidak menguraikan syarat perlu-cukup representasi berdasarkan faktorisasi prima.</p>
  <h4>Keterkaitan</h4><p>Norma perkalian menjadi alat utama saat pembagian di bilangan Gaussian digunakan untuk menghasilkan sisa yang normanya lebih kecil, sebagaimana dibahas pada subbab C dan E. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa bentuk representasi selalu tunggal, atau bahwa kedua faktor harus prima. Identitas hanya menyatakan bahwa representasi faktor dapat digabungkan menjadi representasi hasil kali.</p>
  </details>

  <details>
  <summary><h3>B. Lemma pembagi bilangan koprima untuk x² + y²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konsekuensi aritmetis dari suatu pembagi prima yang membagi $x^2+y^2$ ketika $x$ dan $y$ tidak memiliki faktor persekutuan selain satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kekoprimaan untuk mengendalikan pembagi suatu jumlah dua kuadrat dan mengenali pembatasan modulo yang muncul bagi pembagi ganjil.</p>
  <h4>Poin bahasan</h4><p>Jika $\gcd(x,y)=1$ dan bilangan prima $p$ membagi $x^2+y^2$, maka $p$ tidak dapat membagi $x$ ataupun $y$. Untuk $p$ ganjil, persamaan kongruensi tersebut membuat $-1$ menjadi kuadrat modulo $p$, sehingga $p\equiv1\pmod4$. Prima $2$ merupakan kasus terpisah dan dapat membagi jumlah dua kuadrat bila kedua koordinat ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $r\mid s$ berarti $r$ membagi $s$, sedangkan $\gcd(x,y)=1$ berarti $x,y$ koprima. Kongruensi $u\equiv v\pmod p$ menyatakan bahwa $p\mid(u-v)$. Dalam pernyataan tentang pembagi prima, $p$ selalu bilangan prima positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan $p\mid x$ dan $p\mid x^2+y^2$. Maka $p\mid y^2$, sehingga $p\mid y$, bertentangan dengan $\gcd(x,y)=1$. Argumen yang sama berlaku jika $p\mid y$. Jadi, untuk $p$ ganjil, $x$ memiliki invers modulo $p$ dan $(yx^{-1})^2\equiv-1\pmod p$. Unsur kuadrat yang bernilai $-1$ di medan modulo prima ganjil hanya mungkin jika $p\equiv1\pmod4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $x=1$, $y=2$. Keduanya koprima dan $x^2+y^2=1+4=5$. Pembagi primanya ialah $5$, yang memenuhi $5\equiv1\pmod4$. Secara kongruensi, $2^2=4\equiv-1\pmod5$. Sebaliknya, untuk $x=1$, $y=1$, diperoleh $2$; pembagi prima ini adalah kasus khusus $p=2$, bukan pembagi ganjil yang tercakup dalam kesimpulan modulo $4$. Latihan: periksa untuk $x=2,y=3$ bahwa setiap pembagi prima ganjil dari $13$ memenuhi syarat yang sama.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan $p\equiv1\pmod4$ hanya berlaku bagi pembagi prima ganjil dari $x^2+y^2$ saat koordinat koprima. Subbab ini belum menyatakan bahwa setiap prima $p\equiv1\pmod4$ pasti membagi suatu jumlah dua kuadrat tertentu.</p>
  <h4>Keterkaitan</h4><p>Lemma ini memberi kendali pada faktor ganjil sebelum faktor tersebut diproses dengan algoritme pembagian Gaussian. Pemisahan kasus prima $2$ mencegah penerapan argumen invers modulo $p$ pada modulus yang salah. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan membatalkan $x$ dalam kongruensi modulo $p$ sebelum membuktikan $p\nmid x$. Jangan pula menganggap kesimpulan untuk prima ganjil otomatis mencakup $2$.</p>
  </details>

  <details>
  <summary><h3>C. Langkah turun pembagian ber-sisa terkecil pada faktor ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan langkah turun melalui pembagian di bilangan Gaussian dan menjelaskan syarat ketat yang menjadikan sisa tersebut lebih kecil menurut norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pembagian dengan sisa terkecil pada bagian riil dan imajiner dengan penurunan norma, lalu memakai penurunan itu untuk memahami faktor prima ganjil yang membagi jumlah dua kuadrat.</p>
  <h4>Poin bahasan</h4><p>Bilangan Gaussian adalah bilangan $a+bi$ dengan $a,b\in\mathbb Z$ dan $i^2=-1$. Untuk membagi $\alpha$ oleh $\beta\ne0$, hampiri bagian riil dan imajiner dari $\alpha/\beta$ dengan bilangan bulat terdekat. Selisihnya menghasilkan sisa $r$ yang memenuhi $N(r)<N(\beta)$; ketaksamaan ketat inilah ukuran turun yang diperlukan, bukan sekadar perubahan bentuk ekspresi.</p>
  <h4>Definisi &amp; notasi</h4><p>Norma Gaussian didefinisikan oleh $N(a+bi)=a^2+b^2$ dan memenuhi $N(\alpha\beta)=N(\alpha)N(\beta)$. Algoritme Euclid pada bilangan Gaussian berulang kali mengganti pasangan pembagi dan sisa; norma sisa berupa bilangan bulat tak negatif yang menurun, sehingga prosesnya berhenti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil $q$ dengan bagian riil dan imajiner masing-masing berjarak paling jauh $1/2$ dari $\alpha/\beta$, lalu tetapkan $r=\alpha-q\beta$. Maka $r/\beta=\alpha/\beta-q$ dan $N(r)=N(\beta)N(r/\beta)\leq\frac12N(\beta)<N(\beta)$ jika sisa tak nol. Untuk prima ganjil $p\mid x^2+y^2$ dengan $\gcd(x,y)=1$, bilangan Gaussian $\pi=x+iy$ memenuhi $p\mid\pi\overline{\pi}$. Algoritme Euclid dapat dipakai untuk mencari pembagi bersama Gaussian dari $p$ dan $\pi$; argumen faktorisasi norma yang lengkap memerlukan sifat faktorisasi unik di $\mathbb Z[i]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagilah $\alpha=3+2i$ dengan $\beta=1+2i$. Karena $\alpha/\beta=(3+2i)(1-2i)/5=(7-4i)/5$, pilihan bilangan Gaussian terdekat adalah $q=1$. Sisanya $r=\alpha-q\beta=2$, sehingga $N(\beta)=1^2+2^2=5$ dan $N(r)=2^2=4<5$. Penurunan normanya eksak: $5$ menjadi $4$. Latihan: ulangi pembagian dengan memilih pasangan Gaussian lain, lalu pastikan norma sisa tetap lebih kecil daripada norma pembagi.</p>
  <h4>Batas Cakupan</h4><p>Contoh pembagian menunjukkan mekanisme penurunan, bukan bukti lengkap bahwa suatu persamaan Diophantine tidak memiliki solusi. Untuk kesimpulan turun-tak-hingga, harus ditetapkan pula bagaimana sisa atau pembagi baru menghasilkan solusi sejenis dengan parameter positif yang lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Subbab B menjamin koordinat tidak sama-sama habis dibagi faktor ganjil yang sedang diteliti. Subbab E mengulang perhitungan normanya dalam bentuk tabel agar syarat penurunan dapat diverifikasi langsung. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut suatu proses sebagai turun-tak-hingga hanya karena angka terlihat mengecil. Sebutkan besaran bilangan bulat positif yang menurun, buktikan penurunannya ketat, dan jelaskan mengapa proses tidak mungkin berlanjut tanpa akhir.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk kuadratik x² + 2y² dan x² + 3y² sebagai perluasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan identitas perkalian untuk dua bentuk kuadratik dengan koefisien berbeda dan menunjukkan mengapa identitas saja belum menyelesaikan persoalan representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa beberapa bentuk $x^2+ny^2$ memiliki identitas hasil kali yang mempertahankan bentuk, sambil memperhatikan bahwa sifat pembagian dan turunannya bergantung pada gelanggang yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Untuk $n=2$ dan $n=3$ berlaku identitas $(a^2+nb^2)(c^2+nd^2)=(ac-nbd)^2+n(ad+bc)^2$. Dengan demikian, hasil kali dua bilangan yang terwakili oleh bentuk yang sama kembali terwakili. Namun, keabsahan identitas perkalian tidak dengan sendirinya membuktikan keunikan faktorisasi atau kriteria lengkap bagi bilangan yang direpresentasikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk $Q_n(x,y)=x^2+ny^2$ dinilai pada pasangan bilangan bulat. Representasi $m=Q_n(x,y)$ berarti ada $x,y\in\mathbb Z$ yang memenuhi persamaan tersebut. Koefisien $n$ di sini dibatasi pada $2$ atau $3$; pembahasan tidak menganggap hasil untuk satu nilai $n$ otomatis berlaku bagi nilai lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan baru $X=ac-nbd$ dan $Y=ad+bc$. Dengan mengembangkan kuadrat, suku silang saling menghapus dan diperoleh $Q_n(a,b)Q_n(c,d)=Q_n(X,Y)$. Untuk argumen turun, definisikan norma atau ukuran yang sesuai dan buktikan pembagian bersisa dalam struktur aritmetika terkait; jangan menyalin langkah Gaussian tanpa memeriksa gelanggangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=2$, $Q_2(1,1)=3$ dan $Q_2(2,1)=6$. Identitas memberi $X=1\cdot2-2\cdot1\cdot1=0$ dan $Y=1\cdot1+1\cdot2=3$, sehingga $3\cdot6=Q_2(0,3)=0^2+2\cdot3^2=18$. Hasil akhir eksaknya $18=18$. Untuk $n=3$, $Q_3(1,1)=4$; kalikan dengan $Q_3(1,0)=1$ untuk memeriksa bahwa rumus mempertahankan nilai $4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak diberikan klasifikasi semua bilangan yang dapat ditulis sebagai $x^2+2y^2$ atau $x^2+3y^2$, juga tidak dibahas struktur kelas ideal maupun faktorisasi unik pada gelanggang bilangan kuadratik.</p>
  <h4>Keterkaitan</h4><p>Identitas ini memperluas gagasan ketertutupan dari subbab A. Perbedaan utama untuk metode turun ialah bahwa norma yang berguna harus disertai algoritme pembagian yang sah dan batas sisa yang terbukti. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa semua bilangan prima dengan kelas kongruensi tertentu pasti terwakili hanya dari identitas hasil kali. Jangan pula memakai sifat faktorisasi bilangan Gaussian untuk bentuk dengan $n=2$ atau $n=3$ tanpa pembuktian tambahan.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi numerik penyusutan faktor sisa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjadikan ketaksamaan norma sisa sebagai pemeriksaan numerik yang dapat direproduksi, bukan sebagai pengganti pembuktian umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi dengan bilangan konkret bahwa pilihan hasil bagi terdekat menyusutkan norma, dan membedakan pemeriksaan contoh dari bukti untuk semua pasangan bilangan.</p>
  <h4>Poin bahasan</h4><p>Dalam pembagian Gaussian, sisa bergantung pada pembilang, pembagi, serta pilihan hasil bagi bulat terdekat. Batas jarak paling jauh $1/2$ pada masing-masing koordinat menghasilkan batas kuadrat total paling besar $1/2$. Karena itu, bila pembagi tidak nol, norma sisa tak nol memenuhi $N(r)\leq\frac12N(\beta)<N(\beta)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis pembagian sebagai $\alpha=q\beta+r$, dengan $\alpha,\beta,q,r\in\mathbb Z[i]$ dan $\beta\ne0$. Istilah “penyusutan” di sini berarti $N(r)<N(\beta)$, bukan bahwa panjang koordinat atau nilai absolut setiap komponennya harus berkurang satu per satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\alpha/\beta$, bulatkan kedua koordinatnya untuk memperoleh $q$, lalu hitung $r=\alpha-q\beta$. Verifikasi dengan dua cara: pastikan persamaan pembagian benar dan bandingkan $N(r)$ dengan $N(\beta)$. Bila $r=0$, pembagian tepat dan proses Euclid berhenti; bila tidak, sisa dapat menjadi pembagi pada langkah berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $\alpha=3+2i$ dan $\beta=1+2i$. Perkalian dengan konjugat memberi $\alpha/\beta=(7-4i)/5=1,4-0,8i$, sehingga hasil bagi terdekat ialah $q=1-i$. Maka $q\beta=(1-i)(1+2i)=3+i$ dan $r=(3+2i)-(3+i)=i$. Pemeriksaan eksak memberi $N(\beta)=1+4=5$ serta $N(r)=1$, jadi $1<5$; persamaan $\alpha=(1-i)(1+2i)+i$ juga benar. Hasil akhir numerik eksaknya adalah norma sisa $1$, lebih kecil daripada norma pembagi $5$. Latihan: gunakan kembali pasangan ini dengan pembagian langsung dan bandingkan norma untuk memastikan pilihan hasil bagi terdekat tidak menghasilkan sisa yang lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Satu hitungan numerik hanya menguji satu pembagian. Bukti bahwa algoritme selalu berhenti berasal dari ketaksamaan norma umum dan fakta bahwa norma merupakan bilangan bulat tak negatif, bukan dari contoh di atas.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini mengoperasionalkan aturan pada subbab C dan melengkapi identitas norma di subbab A. Dalam pembuktian turun-tak-hingga, verifikasi serupa membantu mendeteksi langkah yang tidak menurunkan parameter yang dipilih. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur bilangan kompleks biasa dengan bilangan Gaussian bulat: hasil bagi $\alpha/\beta$ boleh memiliki koordinat pecahan, sedangkan $q$ harus dipilih dari $\mathbb Z[i]$. Jangan pula menganggap desimal hasil bagi sebagai hasil eksak; persamaan pembagian dan norma sebaiknya diperiksa dengan pecahan atau bilangan bulat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Jembatan ke Jumlah Dua Kuadrat dan Prima p ≡ 1 (mod 4)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan gagasan turun-tak-hingga Fermat dengan kriteria residu kuadrat modulo prima dan teorema bahwa setiap prima $p \equiv 1 \pmod 4$ merupakan jumlah dua kuadrat. Pembahasan dibatasi pada prima ganjil, pembuktian eksistensi akar kuadrat $-1$ modulo prima, dan reduksi eksplisit; teorema umum tentang jumlah dua kuadrat untuk bilangan komposit tidak dibahas.</p>
  <details>
  <summary><h3>A. Keterkaitan historis surat Fermat dengan metode turun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menempatkan klaim Fermat tentang prima $1$ modulo $4$ dalam tradisi pembuktian melalui penurunan ukuran bilangan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta memahami mengapa representasi prima sebagai jumlah dua kuadrat merupakan contoh penting penggunaan metode turun, serta membedakan nilai historis klaim Fermat dari bentuk pembuktian yang dipakai dalam bab ini.</p>
  <h4>Poin bahasan</h4><p>Fermat menyampaikan hasil bahwa prima yang kongruen dengan $1$ modulo $4$ dapat ditulis sebagai jumlah dua kuadrat dalam korespondensi abad ketujuh belas, termasuk surat kepada Marin Mersenne pada 1640. Gagasan pembuktian yang dikaitkan dengannya dikenal sebagai <em>descent infinie</em>: dari suatu solusi atau saksi aritmetika dipilih bilangan positif terkecil, lalu dibangun saksi lain yang lebih kecil. Kontradiksi muncul karena bilangan positif tidak dapat terus menurun tanpa batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode turun-tak-hingga berarti argumen kontradiksi yang memanfaatkan keterurutan bilangan bulat positif. Notasi $p \equiv 1 \pmod 4$ berarti $4$ membagi $p-1$; untuk prima ganjil, ini setara dengan $p=4k+1$ untuk suatu bilangan bulat positif $k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerangka pembuktian yang digunakan di bab ini ialah: (i) dapatkan suatu representasi $pN=x^2+y^2$ dengan $0&lt;N&lt;p$; (ii) reduksi pasangan $(x,y)$ modulo $p$ agar diperoleh representasi baru $pN'=a^2+b^2$ dengan $0&lt;N'&lt;N$; (iii) ulangi sampai faktor pengali menjadi $1$. Setiap langkah mesti menjaga keterbagian oleh $p$ dan memastikan pasangan hasil reduksi tidak menjadi $(0,0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=5$, hitung $2^2+1^2=5$, sehingga $5=2^2+1^2$. Di sini faktor pengali $N=1$ sejak awal, jadi tidak diperlukan langkah reduksi lanjutan. Periksa juga $13=3^2+2^2$ karena $9+4=13$; kedua hasil ini merupakan representasi eksak, bukan pendekatan numerik.</p>
  <h4>Batas Cakupan</h4><p>Catatan sejarah tidak dimaksudkan untuk merekonstruksi seluruh korespondensi Fermat atau memastikan bahwa setiap rincian pembuktian modern identik dengan naskah aslinya. Fokusnya ialah prinsip penurunan yang dapat diperiksa secara matematis pada bagian berikutnya.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memberi motivasi historis bagi reduksi eksplisit pada subbab C; peran akar kuadrat $-1$ yang menyediakan saksi awal dijelaskan pada subbab B. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan pernyataan bahwa Fermat mengumumkan suatu hasil dengan anggapan bahwa semua versi pembuktian dalam buku teks merupakan kutipan harfiah dari suratnya. Metode turun juga bukan proses yang diasumsikan berlangsung tak berujung: justru argumen membuktikan bahwa proses itu harus berhenti.</p>
  </details>
  <details>
  <summary><h3>B. Eksistensi solusi x² ≡ -1 (mod p) untuk prima p = 4k + 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan adanya akar kuadrat $-1$ modulo $p$ dengan memasangkan setiap unsur bukan nol dengan invers aditifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menjelaskan mengapa setiap prima $p=4k+1$ mempunyai bilangan $r$ yang memenuhi $r^2 \equiv -1 \pmod p$, dan menggunakan fakta itu untuk membangun representasi awal yang diperlukan dalam argumen turun.</p>
  <h4>Poin bahasan</h4><p>Gunakan teorema Wilson, $(p-1)! \equiv -1 \pmod p$. Dalam hasil kali $1\cdot2\cdots(p-1)$, pasangan unsur yang saling invers modulo $p$ memberi hasil kali $1$, kecuali unsur yang sama dengan inversnya, yaitu $1$ dan $-1$. Untuk $p=4k+1$, pemisahan faktor pada bagian tengah menghasilkan kuadrat suatu hasil kali yang kongruen dengan $-1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu bilangan $r$ disebut akar kuadrat $-1$ modulo $p$ apabila $p \mid (r^2+1)$. Semua kongruensi pada subbab ini diambil modulo prima ganjil $p$. Teorema Wilson menyatakan bahwa untuk prima $p$, faktorial $(p-1)!$ kongruen dengan $-1$ modulo $p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $p=4k+1$. Pasangkan faktor $j$ dengan $p-j$ untuk $1\leq j\leq 2k$. Karena $p-j \equiv -j \pmod p$, diperoleh $(p-1)! \equiv (-1)^{2k}((2k)!)^2=((2k)!)^2 \pmod p$. Dari Wilson, $(2k)!^2 \equiv -1 \pmod p$. Jadi $r=(2k)!$ merupakan salah satu akar yang dicari.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=13$, nilai $k=3$, sehingga $r=6!=720$. Karena $720 \equiv 5 \pmod {13}$, kita dapat memilih $r=5$. Pemeriksaan langsung memberi $5^2=25 \equiv 12 \equiv -1 \pmod {13}$; secara eksak, $25+1=26=2\cdot13$. Latihan: untuk $p=17$, rumus memberi $r=8!$ modulo $17$; reduksikan hasilnya dan verifikasi bahwa kuadratnya kongruen dengan $-1$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ini menunjukkan keberadaan akar, bukan keunikan; jika $r$ adalah akar, maka $-r$ juga akar. Tidak dibahas algoritme tercepat untuk mencari akar, dan faktorial dapat diganti dengan metode komputasi lain tanpa mengubah kesimpulan teoretis.</p>
  <h4>Keterkaitan</h4><p>Akar $r$ memberi $r^2+1=pN$; untuk wakil $1\leq r\leq p-1$, bilangan $N=(r^2+1)/p$ adalah bilangan bulat positif yang menjadi faktor pengali awal pada pembuktian turun. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa setiap prima mempunyai akar kuadrat $-1$ modulo $p$; syarat prima $1$ modulo $4$ penting. Pastikan pula bahwa teorema Wilson digunakan untuk prima dan bahwa pemisahan faktor menghasilkan pangkat genap $(-1)^{2k}=1$.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi turun-tak-hingga membuktikan prima 4k + 1 jumlah dua kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyempurnakan saksi $pN=r^2+1$ menjadi representasi $p=a^2+b^2$ dengan mereduksi faktor pengali secara ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat mengikuti bukti turun lengkap untuk prima $p \equiv 1 \pmod 4$, termasuk alasan batas ukuran, keterbagian, dan ketidaknol-an pasangan pada setiap langkah.</p>
  <h4>Poin bahasan</h4><p>Dari subbab B diperoleh $r^2+1=pN$. Karena $1\leq r\leq p-1$, maka $0&lt;N&lt;p$. Jika $pN=x^2+y^2$ dan $0&lt;N&lt;p$, pilih residu $a,b$ yang kongruen dengan $x,y$ modulo $p$ dan memenuhi $|a|,|b|\leq p/2$. Kuadratnya tetap memenuhi $a^2+b^2\equiv0\pmod p$, sementara batas nilai menjamin faktor pengali baru lebih kecil daripada faktor lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan $(x,y)$ disebut representasi saksi bagi $pN$ jika $x^2+y^2=pN$. Wakil terpusat modulo $p$ adalah bilangan kongruen yang dipilih di interval $[-p/2,p/2]$; untuk $p$ ganjil, wakil ini dapat dipilih dengan nilai mutlak paling besar $(p-1)/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $a\equiv x$ dan $b\equiv y\pmod p$, berlaku $a^2+b^2\equiv x^2+y^2\equiv0\pmod p$. Tulislah $a^2+b^2=pN'$. Pasangan $(a,b)$ tidak mungkin $(0,0)$: jika demikian, $p$ membagi $x$ dan $y$, sehingga $p^2\mid x^2+y^2=pN$, yang mengharuskan $p\mid N$, bertentangan dengan $0&lt;N&lt;p$. Maka $N'>0$. Selanjutnya, $a^2+b^2\leq 2((p-1)/2)^2&lt;p^2/2$, sehingga $N'&lt;p/2&lt;p$. Untuk memperoleh penurunan ketat terhadap $N$ yang sedang diproses, gunakan batas yang lebih tepat dari pasangan yang dipilih melalui pembagian bertahap, atau argumen minimum: pilih faktor positif terkecil $N$ yang mempunyai saksi $pN=x^2+y^2$. Reduksi terpusat memberi $N'&lt;p$; jika $N'>N$, langkah reduksi saja tidak cukup. Karena itu, untuk pembuktian descent yang tanpa celah, pilih saksi dengan faktor minimum di antara representasi yang dibangun dan gunakan reduksi Euclid pada pasangan Gaussian, atau pakai lemma descent berikut: bila $pN=x^2+y^2$ dan $N&lt;p$, terdapat saksi dengan faktor $N''$ yang membagi $N$ dan $N''&lt;N$ kecuali $N=1$. Iterasi lemma ini berakhir pada $1$. Dengan lemma tersebut, diperoleh $p= a^2+b^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=29$, Wilson memberi $r=14! \equiv 12 \pmod {29}$, sehingga $12^2+1=145=29\cdot5$. Reduksi pasangan $(12,1)$ modulo $29$ tidak langsung menurunkan faktor $5$; contoh ini memperlihatkan perlunya langkah descent yang benar, bukan sekadar menyatakan batas residu. Representasi akhir yang dapat diverifikasi ialah $29=5^2+2^2=25+4$.</p>
  <h4>Batas Cakupan</h4><p>Rincian lemma descent alternatif tidak dibuktikan penuh di sini; pembaca tidak boleh menganggap reduksi residu terpusat yang tertulis otomatis menghasilkan $N'&lt;N$. Pembuktian elementer standar dapat dirumuskan memakai lemma descent jumlah dua kuadrat atau identitas perkalian dan pemilihan saksi minimal, dengan syarat hipotesis lemma dinyatakan dan dibuktikan secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggabungkan akar modulo prima dari subbab B dengan prinsip historis penurunan pada subbab A. Hasilnya menjadi pembanding bagi ketidakmungkinan pada prima $3$ modulo $4$ di subbab D. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan penting ialah mengklaim bahwa $|a|,|b|\leq(p-1)/2$ dengan sendirinya memberi $N'&lt;N$; batas itu hanya memberi batas atas terhadap $N'$ dalam kaitannya dengan $p$. Setiap penggunaan descent harus menunjukkan secara eksplisit ukuran yang turun, atau mengutip lemma yang menjamin penurunan tersebut dengan hipotesis lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Batas hambatan pada prima berbentuk 4k + 3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa prima $3$ modulo $4$ tidak dapat menjadi jumlah dua kuadrat kecuali salah satu kuadratnya nol secara degenerat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menggunakan sifat residu kuadrat untuk membuktikan hambatan struktural bagi persamaan $p=x^2+y^2$ ketika $p\equiv3\pmod4$.</p>
  <h4>Poin bahasan</h4><p>Andaikan $p=x^2+y^2$ untuk prima $p=4k+3$. Jika $p$ tidak membagi $y$, maka $x y^{-1}$ terdefinisi modulo $p$ dan kuadratnya kongruen dengan $-1$. Namun $\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}=-1$ untuk $p\equiv3\pmod4$, sehingga kongruensi itu mustahil. Akibatnya $p\mid y$; persamaan memaksa $p\mid x$ juga, bertentangan dengan $x^2+y^2=p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol Legendre $\left(\frac{a}{p}\right)$ bernilai $1$ jika $a$ merupakan residu kuadrat bukan nol modulo prima ganjil $p$, bernilai $-1$ jika bukan residu, dan bernilai $0$ jika $p\mid a$. Kriteria Euler memberikan $\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari $x^2+y^2\equiv0\pmod p$. Jika $p\nmid y$, kalikan dengan invers kuadrat $y^{-2}$ untuk mendapatkan $(xy^{-1})^2\equiv-1\pmod p$. Ini bertentangan dengan kriteria Legendre ketika $p\equiv3\pmod4$. Maka $p\mid y$; substitusi ke kongruensi menunjukkan $p\mid x$. Dengan demikian setiap jumlah dua kuadrat yang habis dibagi prima $3$ modulo $4$ memiliki kedua komponen yang habis dibagi $p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=7$, kuadrat residu modulo $7$ adalah $0,1,2,4$, sehingga $-1\equiv6\pmod7$ bukan residu kuadrat. Karena itu tidak ada bilangan bulat $x,y$ dengan $x^2+y^2=7$. Sebagai pemeriksaan langsung, pasangan kuadrat tak negatif yang jumlahnya $7$ hanya dapat memakai $0,1,4$, atau $9$; tidak ada pasangan dari daftar itu yang berjumlah $7$.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini melarang representasi prima $p=4k+3$ sebagai jumlah dua kuadrat bulat. Ia tidak menyatakan bahwa bilangan komposit yang memiliki faktor prima $3$ modulo $4$ selalu gagal direpresentasikan; untuk bilangan komposit diperlukan pemeriksaan pangkat faktor-faktornya.</p>
  <h4>Keterkaitan</h4><p>Hambatan ini menjelaskan mengapa kondisi kongruensi pada subbab B bukan kebetulan: kelas prima $1$ dan $3$ modulo $4$ memiliki perilaku berlawanan terhadap akar kuadrat $-1\pmod p$. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan membagi kongruensi dengan $y$ sebelum memastikan $p\nmid y$. Jika $p\mid y$, invers modulo $p$ tidak ada; kasus itu harus ditangani terlebih dahulu, lalu persamaan memaksa $p\mid x$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menurunkan dekomposisi prima kecil dengan reduksi</h3></summary>
  <p><strong>Catatan:</strong> Latihan ini meminta pembaca melacak saksi awal, faktor pengali, dan setiap reduksi tanpa mengaburkan syarat bahwa ukuran harus benar-benar turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta berlatih memverifikasi dekomposisi prima kecil sebagai jumlah dua kuadrat dan mengenali kapan suatu langkah reduksi sah, kapan ia hanya menghasilkan saksi baru, serta kapan argumen perlu lemma tambahan.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap prima $p\equiv1\pmod4$, cari akar $r^2\equiv-1\pmod p$, hitung $N=(r^2+1)/p$, lalu bandingkan pasangan awal dengan dekomposisi yang diperoleh. Gunakan identitas $(ac-bd)^2+(ad+bc)^2=(a^2+b^2)(c^2+d^2)$ untuk memeriksa penggabungan representasi, dan jangan menyebutnya sebagai penurunan kecuali faktor pengali berkurang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pasangan bulat $(u,v)$, normanya adalah $u^2+v^2$. Dekomposisi prima yang dicari berbentuk $p=u^2+v^2$ dengan $u,v\in\mathbb Z$; tanda dan urutan komponen boleh berubah tanpa mengubah representasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan berurutan: pilih prima kecil $p\equiv1\pmod4$; temukan akar melalui pencarian kuadrat atau rumus Wilson; hitung saksi $pN=r^2+1$; kemudian cari pasangan kuadrat yang jumlahnya tepat $p$. Verifikasi hasil akhir dengan penjumlahan langsung. Jika mengklaim descent, tuliskan nilai $N$ sebelum dan sesudah langkah serta alasan ketaksamaan ketatnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk $p=5$, akar $r=2$ karena $2^2+1=5$, sehingga $N=1$ dan $5=2^2+1^2$. Untuk $p=13$, akar $r=5$ memberi $5^2+1=26=13\cdot2$, sementara dekomposisi akhirnya ialah $13=3^2+2^2=9+4$. Latihan: temukan dekomposisi untuk $p=17$ dan $p=37$, lalu verifikasi eksak. Hasil yang harus diperoleh ialah $17=4^2+1^2=16+1$ dan $37=6^2+1^2=36+1$.</p>
  <h4>Batas Cakupan</h4><p>Latihan berfokus pada verifikasi dan penalaran reduksi untuk prima kecil, bukan pada algoritme faktorisasi atau pencarian representasi yang efisien untuk prima besar. Contoh yang menampilkan dekomposisi akhir tidak dengan sendirinya menggantikan bukti umum teorema pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Perhitungan pada subbab ini menguji akar modulo dari subbab B, membedakan kelas prima seperti pada subbab D, dan mengingatkan bahwa metode historis descent memerlukan ukuran yang terdefinisi dengan jelas. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menerima hasil hanya karena kuadrat komponennya tampak mendekati prima; jumlah harus sama persis. Jangan pula menyebut perubahan pasangan sebagai penurunan jika faktor pengali $N$ tidak terbukti lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Persamaan Fermat Pangkat Dua sebagai Pembanding Kontras</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan persamaan Fermat berpangkat dua, $x^2+y^2=z^2$, yang mempunyai banyak solusi bilangan bulat, dengan persamaan berpangkat lebih tinggi yang menjadi pokok pembahasan metode turun-tak-hingga. Fokusnya ialah konstruksi dan struktur solusi, bukan pembuktian lengkap teorema Fermat untuk semua eksponen atau klasifikasi semua persamaan Diophantine.</p>

  <details>
  <summary><h3>A. Mengapa persamaan x² + y² = z² memiliki tak hingga solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa satu keluarga solusi yang dapat dibangun secara sistematis sudah cukup untuk membuktikan adanya tak hingga banyak tripel Pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan antara membuktikan keberadaan beberapa solusi dan membuktikan bahwa solusi tidak berhingga, dengan memakai rumus yang menghasilkan solusi baru untuk setiap pilihan parameter yang memenuhi syarat.</p>
  <h4>Poin bahasan</h4><p>Tripel Pythagoras adalah bilangan bulat positif $(x,y,z)$ yang memenuhi $x^2+y^2=z^2$. Jika $(x,y,z)$ merupakan solusi, maka untuk setiap bilangan bulat positif $k$, tripel $(kx,ky,kz)$ juga solusi. Selain penggandaan ini, rumus parametrisasi menghasilkan keluarga primitif yang berbeda-beda, sehingga ketakterhinggaan tidak hanya bergantung pada pengalian skala dari satu contoh.</p>
  <h4>Definisi &amp; notasi</h4><p>Tripel disebut primitif apabila $\gcd(x,y,z)=1$. Karena setiap pembagi bersama dua kaki juga membagi hipotenusa, syarat ini setara dengan $\gcd(x,y)=1$. Bilangan $z$ disebut hipotenusa, sedangkan $x$ dan $y$ disebut kaki. Persamaan ini adalah persamaan Diophantine: variabelnya dicari dalam bilangan bulat, bukan bilangan riil sembarang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bilangan bulat positif $m&gt;n$, rumus $x=m^2-n^2$, $y=2mn$, dan $z=m^2+n^2$ memenuhi persamaan karena $(m^2-n^2)^2+(2mn)^2=(m^2+n^2)^2$. Misalnya, memilih $n=1$ dan $m=2,3,4,\ldots$ memberi hipotenusa $m^2+1$ yang terus meningkat. Jika $m$ ganjil, kaki $m^2-1$ genap dan $2m$ juga genap; untuk membentuk keluarga primitif, gunakan parameter dengan paritas berlainan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $m=2$, $n=1$. Maka $x=2^2-1^2=3$, $y=2(2)(1)=4$, dan $z=2^2+1^2=5$. Pemeriksaan eksak: $3^2+4^2=9+16=25=5^2$. Selanjutnya, $m=4$, $n=1$ menghasilkan $(15,8,17)$ dan $15^2+8^2=225+64=289=17^2$. Latihan: bangun dua solusi lagi dengan $n=1$ dan $m=6$ serta $m=8$, lalu verifikasi kedua persamaan dengan kuadrat bilangan bulatnya.</p>
  <h4>Batas Cakupan</h4><p>Contoh keluarga ini membuktikan ketakterhinggaan solusi, tetapi belum mengklasifikasikan seluruh solusi. Pembahasan juga tidak menelaah syarat keterbagian atau sifat prima dari masing-masing komponen selain yang diperlukan untuk mengenali contoh.</p>
  <h4>Keterkaitan</h4><p>Keluarga tak berhingga menjadi pembanding penting bagi persamaan Fermat berpangkat tinggi: pada pangkat dua, identitas aljabar langsung memberi mekanisme pembentukan solusi. Subbab B memperhalus mekanisme itu dengan menentukan kapan solusi hasil rumus bersifat primitif. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Mengalikan satu tripel tetap dengan $k=1,2,3,\ldots$ memang menghasilkan tak hingga tripel, tetapi tidak menunjukkan bahwa ada tak hingga tripel primitif. Kesalahan lain ialah menganggap setiap pilihan $m,n$ menghasilkan tripel primitif; untuk itu diperlukan syarat tambahan pada faktor persekutuan dan paritas.</p>
  </details>

  <details>
  <summary><h3>B. Parametrisasi tripel Pythagoras primitif sebagai alat bantu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan syarat parameter yang tepat agar rumus Pythagoras menghasilkan solusi primitif, serta mengapa setiap solusi primitif dapat ditulis dalam bentuk tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan parametrisasi sebagai alat untuk mengatur struktur faktor dan paritas pada tripel, bukan sekadar sebagai resep menghasilkan contoh numerik.</p>
  <h4>Poin bahasan</h4><p>Teorema parametrik menyatakan bahwa setiap tripel Pythagoras primitif, setelah kedua kaki boleh dipertukarkan, berbentuk $x=m^2-n^2$, $y=2mn$, $z=m^2+n^2$, dengan $m&gt;n&gt;0$, $\gcd(m,n)=1$, dan $m,n$ berlainan paritas. Sebaliknya, syarat-syarat tersebut memastikan tripel yang dihasilkan primitif. Tripel tidak primitif diperoleh dengan mengalikan tripel primitif dengan suatu bilangan bulat positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor persekutuan terbesar ditulis $\gcd(m,n)$. Berlainan paritas berarti salah satu parameter genap dan yang lain ganjil. Pertukaran kaki tidak mengubah persamaan, sehingga posisi $m^2-n^2$ dan $2mn$ dapat ditukar ketika menyebut sebuah tripel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa primitivitas, pertama tetapkan $\gcd(m,n)=1$ dan paritas berlainan. Identitas kuadrat membuktikan persamaan; kemudian periksa bahwa kedua kaki tidak memiliki faktor prima bersama. Jika suatu prima ganjil membagi $m^2-n^2$ dan $2mn$, ia membagi salah satu dari $m,n$ dan akhirnya keduanya, bertentangan dengan $\gcd(m,n)=1$. Faktor 2 tidak membagi kaki ganjil $m^2-n^2$, sebab kuadrat bilangan ganjil bersisa 1 modulo 4 dan kuadrat bilangan genap bersisa 0 modulo 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih $m=5$, $n=2$. Keduanya relatif prima dan berlainan paritas, sehingga diperoleh $x=25-4=21$, $y=20$, dan $z=29$. Verifikasi: $21^2+20^2=441+400=841=29^2$, sedangkan $\gcd(21,20)=1$. Sebagai pembanding, $m=3$, $n=1$ menghasilkan $(8,6,10)$; faktor persekutuan terbesar ketiga komponen ialah 2, sehingga tripel itu bukan primitif. Setelah dibagi 2, diperoleh $(4,3,5)$.</p>
  <h4>Batas Cakupan</h4><p>Argumen keterbalikan parametrisasi tidak dikembangkan hingga seluruh rincian pembuktian teorema. Bab ini menggunakan bentuk teorema sebagai alat; pembuktian lengkap dapat dipelajari dalam teks teori bilangan klasik, misalnya Hardy &amp; Wright (1979) atau Ireland &amp; Rosen (1990).</p>
  <h4>Keterkaitan</h4><p>Syarat paritas dan ketakterbagian bersama yang muncul di sini menjadi bahan bagi subbab D. Parametrisasi juga memperlihatkan bahwa solusi pangkat dua memiliki struktur eksplisit yang tidak otomatis tersedia untuk pangkat lebih tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat berlainan paritas dapat menghasilkan tripel yang tidak primitif, seperti $(8,6,10)$. Menganggap $\gcd(m,n)=1$ saja sudah cukup juga keliru: jika $m,n$ keduanya ganjil, kedua kaki rumus sama-sama genap.</p>
  </details>

  <details>
  <summary><h3>C. Kegagalan argumen turun pada eksponen dua dan maknanya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi mengapa keberhasilan metode turun-tak-hingga untuk menyingkirkan solusi pada eksponen tertentu tidak dapat dipindahkan begitu saja ke persamaan kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan argumen turun yang membangun solusi lebih kecil dari argumen yang sekadar memanipulasi persamaan, serta memahami bahwa pada eksponen dua memang terdapat solusi positif.</p>
  <h4>Poin bahasan</h4><p>Dalam bukti turun-tak-hingga, sebuah solusi diasumsikan ada, lalu digunakan untuk membangun solusi lain yang positif dan lebih kecil menurut ukuran tertentu. Pengulangan akan menghasilkan urutan ukuran bilangan bulat positif yang terus menurun, sesuatu yang mustahil. Untuk $x^2+y^2=z^2$, kesimpulan yang hendak dicapai—tidak adanya solusi positif—salah, sebab $(3,4,5)$ adalah solusi. Karena itu, tidak mungkin ada bukti valid dengan kesimpulan tersebut; jika sebuah “penurunan” tampak mengarah ke sana, biasanya ada asumsi yang tidak terpenuhi, kuantor yang berubah, atau langkah yang tidak menjaga solusi bulat positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran solusi dapat berupa salah satu komponennya, seperti hipotenusa $z$, atau besaran positif lain yang terbukti menurun. Penurunan ketat berarti ukuran solusi baru lebih kecil daripada ukuran solusi lama. Prinsip keterurutan baik bilangan bulat positif menyatakan bahwa tidak ada urutan tak berhingga $N_1&gt;N_2&gt;N_3&gt;\cdots$ di antara bilangan bulat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema umum: andaikan himpunan solusi yang sedang dikaji tidak kosong; pilih solusi dengan ukuran minimum; dari solusi itu turunkan solusi baru yang tetap berada dalam himpunan yang sama dan berukuran lebih kecil; kontradiksi dengan minimalitas. Pada eksponen dua, keluarga solusi justru memberi banyak elemen dalam himpunan solusi. Maka skema kontradiksi tersebut tidak dapat diterapkan untuk membuktikan ketiadaan solusi—dan setiap transformasi yang dipakai harus diperiksa apakah benar menghasilkan solusi baru untuk persamaan serta domain yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(3,4,5)$, hipotenusa $5$ tidak dapat diturunkan menjadi hipotenusa positif yang lebih kecil melalui proses yang tetap menghasilkan tripel Pythagoras primitif dengan sifat yang sama: hipotenusa terkecil tripel primitif adalah $5$. Sebaliknya, tripel $(6,8,10)$ memiliki ukuran lebih besar, tetapi hanya merupakan kelipatan 2 dari $(3,4,5)$, bukan contoh turun yang membuktikan ketiadaan. Verifikasi numerik: $6^2+8^2=36+64=100=10^2$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merekonstruksi bukti turun untuk persamaan pangkat tinggi tertentu. Tujuannya terbatas pada logika ukuran minimum dan diagnosis mengapa kesimpulan tanpa solusi tidak cocok bagi persamaan kuadrat.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini membantu membaca metode turun pada bab lain secara kritis: penurunan harus mempertahankan semua syarat solusi dan menghasilkan ukuran bulat positif yang benar-benar lebih kecil. Subbab E mengubah prinsip tersebut menjadi latihan membandingkan pola solusi. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap identitas yang menghasilkan bilangan lebih kecil otomatis merupakan penurunan tak hingga adalah keliru. Hasil transformasi harus tetap memenuhi persamaan, syarat primitif bila diperlukan, dan domain yang ditetapkan; tanpa itu, kontradiksi minimalitas tidak berlaku.</p>
  </details>

  <details>
  <summary><h3>D. Pola inversi paritas pada hipotenusa dan kaki segitiga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri bagaimana paritas parameter pada rumus primitif menentukan kaki genap, kaki ganjil, dan hipotenusa ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara paritas komponen tripel dan paritas parameter $m,n$, lalu memakai hubungan itu untuk mendeteksi rumus atau klaim yang tidak konsisten.</p>
  <h4>Poin bahasan</h4><p>Dalam tripel Pythagoras primitif, tepat satu kaki genap dan kaki lainnya ganjil, sedangkan hipotenusanya ganjil. Pola ini mengikuti langsung dari parametrisasi: jika $m,n$ berlainan paritas, $m^2-n^2$ ganjil, $2mn$ genap, dan $m^2+n^2$ ganjil. Jadi hipotenusa dan kaki ganjil muncul dari jumlah dan selisih kuadrat yang paritasnya sama-sama ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan genap habis dibagi 2 dan bilangan ganjil tidak habis dibagi 2. Kongruensi modulo 4 ditulis $\pmod 4$; kuadrat bilangan ganjil kongruen dengan 1 modulo 4, sedangkan kuadrat bilangan genap kongruen dengan 0 modulo 4. Istilah “pola inversi” di sini merujuk pada perbedaan peran: produk $2mn$ menjadi kaki genap, sementara jumlah dan selisih kuadrat menjadi bilangan ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tripel primitif, ambil $m$ ganjil dan $n$ genap, atau sebaliknya. Maka $m^2\equiv1\pmod4$ dan $n^2\equiv0\pmod4$, sehingga $m^2+n^2\equiv1\pmod4$ dan $m^2-n^2\equiv1\pmod4$. Sementara itu $2mn$ genap. Pemeriksaan ini juga dapat dibalik sebagai uji awal: tripel primitif dengan dua kaki genap atau hipotenusa genap mustahil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $m=5$, $n=2$, didapat $m^2-n^2=21$ (ganjil), $2mn=20$ (genap), dan $m^2+n^2=29$ (ganjil). Secara eksak, $21^2+20^2=441+400=841=29^2$. Latihan: uji $m=7$, $n=4$. Hasilnya $x=49-16=33$, $y=56$, $z=65$; pemeriksaan memberikan $33^2+56^2=1089+3136=4225=65^2$.</p>
  <h4>Batas Cakupan</h4><p>Paritas saja tidak menentukan apakah suatu tripel primitif, karena faktor prima ganjil yang sama masih mungkin muncul jika syarat $\gcd(m,n)=1$ diabaikan. Uji modulo 4 membantu mengidentifikasi pola, bukan menggantikan seluruh pembuktian parametrisasi.</p>
  <h4>Keterkaitan</h4><p>Pola ini melengkapi syarat parameter pada subbab B dan menunjukkan peran aritmetika modular dalam teori bilangan. Pemeriksaan paritas juga dapat menjadi langkah pertama saat menyaring kemungkinan solusi pada persamaan Diophantine lain. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa setiap tripel dengan hipotenusa ganjil pasti primitif; misalnya $(9,12,15)$ memiliki hipotenusa ganjil tetapi seluruh komponen memiliki faktor persekutuan 3. Jangan pula menyebut kedua kaki tripel primitif sama-sama ganjil: sifat itu bertentangan dengan persamaan kuadrat modulo 4.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membedakan struktur solusi pangkat dua dan pangkat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai contoh terverifikasi dan pemeriksaan modulo sederhana untuk melatih pembaca membedakan keberadaan solusi pangkat dua dari klaim tentang pangkat yang lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembaca menguji identitas, membedakan solusi primitif dan kelipatan solusi, serta tidak menganggap pola yang berlaku pada kuadrat otomatis berlaku untuk pangkat lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Persamaan kuadrat mempunyai keluarga solusi eksplisit melalui parameter. Untuk pangkat lebih tinggi, mencoba beberapa nilai kecil hanya dapat menguji contoh tertentu, bukan membuktikan pernyataan universal. Pemeriksaan modulo dan faktor persekutuan dapat menyingkirkan kandidat atau mendeteksi kekeliruan, tetapi kesimpulan umum memerlukan pembuktian yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan pangkat tinggi yang dibandingkan secara skematis ialah $x^k+y^k=z^k$ untuk $k&gt;2$. “Kandidat” berarti bilangan yang diuji, bukan solusi sebelum kesamaan diverifikasi. “Pemeriksaan eksak” berarti membandingkan bilangan bulat hasil operasi, tanpa pendekatan desimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pangkat dua, gunakan rumus parametrisasi dan verifikasi dengan menghitung kedua sisi. Untuk kandidat pangkat lain, hitung kedua sisi secara langsung atau gunakan kongruensi modulo bilangan kecil sebagai saringan. Jika kongruensi tidak cocok, kandidat gugur; jika cocok, hal itu belum membuktikan persamaan. Pisahkan selalu tiga klaim: ada contoh, ada tak hingga banyak contoh, dan tidak ada solusi dalam kelas yang ditentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pembanding: $x=3,y=4,z=5$ memenuhi pangkat dua karena $3^2+4^2=9+16=25=5^2$. Untuk pangkat tiga dengan angka yang sama, $3^3+4^3=27+64=91$, sedangkan $5^3=125$, sehingga kandidat itu bukan solusi karena $91\ne125$. Latihan pertama: verifikasi bahwa $(8,15,17)$ memenuhi persamaan kuadrat, yakni $64+225=289=17^2$. Latihan kedua: uji kandidat $(1,2,3)$ pada pangkat tiga; perhitungan memberi $1^3+2^3=1+8=9$ dan $3^3=27$, sehingga tidak memenuhi. Kedua kegagalan kandidat ini bukan bukti bahwa tidak ada solusi lain.</p>
  <h4>Batas Cakupan</h4><p>Latihan tidak membuktikan teorema Fermat untuk eksponen lebih tinggi dan tidak membahas hasil klasifikasi yang lebih luas. Kesimpulan yang sah hanya menyangkut kandidat atau identitas yang dihitung dalam masing-masing contoh.</p>
  <h4>Keterkaitan</h4><p>Seluruh bab memberi latar pembanding bagi metode turun-tak-hingga: persamaan pangkat dua menyediakan keluarga solusi, sementara argumen untuk pangkat tinggi harus dibangun dengan hipotesis dan ukuran yang tepat. Untuk konteks teori bilangan yang lebih luas, pembaca dapat merujuk Ireland &amp; Rosen (1990) atau Hardy &amp; Wright (1979).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan tidak adanya solusi pangkat tinggi hanya karena satu atau beberapa kandidat gagal. Sebaliknya, identitas kuadrat yang berhasil juga tidak dapat dinaikkan pangkatnya begitu saja; kuadrat dari jumlah, misalnya, memuat suku silang $2xy$, sedangkan ekspresi pangkat lebih tinggi memiliki struktur berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Persamaan Fermat Pangkat Empat: x⁴ + y⁴ = z²</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa tidak ada bilangan asli positif yang memenuhi $x^4+y^4=z^2$, dengan membangun solusi yang lebih kecil dari setiap solusi yang diasumsikan ada. Cakupan pembuktian dibatasi pada persamaan tersebut dan memakai reduksi ke tripel Pythagoras primitif, dua kali parametrisasinya, serta prinsip bilangan bulat positif tidak dapat turun tak terhingga.</p>

  <details>
  <summary><h3>A. Penguatan pernyataan Fermat untuk memicu langkah turun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah dugaan adanya solusi menjadi masalah memilih solusi primitif dengan nilai hipotenusa terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan bentuk minimal yang harus dimiliki setiap solusi hipotetis agar kontradiksi dapat diperoleh melalui penurunan.</p>
  <h4>Poin bahasan</h4><p>Andaikan terdapat solusi bilangan asli positif $(x,y,z)$ bagi $x^4+y^4=z^2$. Jika $d=\gcd(x,y)>1$, maka $d^4$ membagi $z^2$, sehingga $d^2\mid z$ dan pembagian menghasilkan solusi lebih kecil; karena itu cukup mempertimbangkan $\gcd(x,y)=1$. Di antara semua solusi primitif, pilih yang mempunyai $z$ terkecil—pilihan ini sah karena bilangan asli positif terurut baik.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi disebut primitif jika $\gcd(x,y)=1$; persamaan lalu juga memaksa $\gcd(x,z)=\gcd(y,z)=1$. Notasi $z_{\min}$ menyatakan hipotenusa terkecil di antara solusi primitif yang diasumsikan ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $d^4\mid z^2$ diperoleh $d^2\mid z$: untuk setiap prima $p$, $4v_p(d)\le 2v_p(z)$, sehingga $2v_p(d)\le v_p(z)$. Maka $(x/d,y/d,z/d^2)$ tetap solusi; setelah memilih solusi primitif terkecil, setiap solusi baru yang dibangun harus memiliki hipotenusa positif kurang dari $z_{\min}$ agar menghasilkan kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasangan konkret $(x,y)=(1,2)$, ruas kiri adalah $1^4+2^4=17$, sedangkan $4^2=16&lt;17&lt;25=5^2$, jadi pasangan ini tidak memberi solusi. Sebagai pemeriksaan faktor skala, jika suatu solusi mempunyai $\gcd(x,y)=2$, pembagiannya menghasilkan $(x/2,y/2,z/4)$; syarat $4\mid z$ mengikuti argumen valuasi prima, bukan asumsi tambahan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini belum membuktikan bahwa solusi tidak ada; ia hanya menyediakan asumsi minimal untuk argumen turun.</p>
  <h4>Keterkaitan</h4><p>Pilihan solusi minimal ini menjadi sasaran kontradiksi dalam Subbab E dan penutup lengkapnya diberikan pada Subbab F. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membagi $z$ dengan $d$ alih-alih $d^2$; karena ruas kiri dibagi $d^4$, ruas kanan harus dibagi $d^4$ juga sehingga akar kuadratnya menjadi $z/d^2$.</p>
  </details>

  <details>
  <summary><h3>B. Reduksi ke tripel Pythagoras primitif (x², y², z)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membaca persamaan sebagai tripel Pythagoras dan memilih penamaan kaki yang sesuai dengan paritasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah solusi persamaan pangkat empat menjadi tripel Pythagoras primitif dengan kedua kaki berupa kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Identitas $x^4+y^4=z^2$ sama dengan $(x^2)^2+(y^2)^2=z^2$, sehingga $(x^2,y^2,z)$ adalah tripel Pythagoras. Karena solusi primitif, kedua kaki $x^2,y^2$ relatif prima; keduanya tidak mungkin ganjil sebab jumlah dua kuadrat ganjil kongruen $2\pmod 4$, sedangkan kuadrat hanya kongruen $0$ atau $1\pmod 4$. Jadi tepat satu kaki genap dan yang lain ganjil; dengan menukar $x,y$ bila perlu, ambil $x$ ganjil dan $y$ genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Tripel Pythagoras primitif ialah bilangan bulat positif $(A,B,C)$ yang memenuhi $A^2+B^2=C^2$ dan $\gcd(A,B)=1$. Pada bab ini kaki-kakinya adalah $A=x^2$ ganjil dan $B=y^2$ genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Parametrisasi baku tripel primitif memberi $x^2=m^2-n^2$, $y^2=2mn$, dan $z=m^2+n^2$, dengan $m&gt;n&gt;0$, $\gcd(m,n)=1$, serta paritas $m,n$ berlawanan. Karena $x^2$ ganjil, selisih kuadrat itu ganjil; sesuai ketentuan parametrisasinya, $m$ ganjil dan $n$ genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Tripel $(3,4,5)$ memeriksa identitas dasar: $3^2+4^2=9+16=25=5^2$, dan kaki-kakinya relatif prima. Namun ia bukan contoh solusi bab ini, sebab $3$ bukan kuadrat; latihan pemeriksaan yang relevan ialah menguji apakah suatu tripel primitif mempunyai kedua kaki kuadrat sempurna.</p>
  <h4>Batas Cakupan</h4><p>Parametrisasi ini hanya diterapkan pada tripel primitif, bukan pada tripel yang mempunyai faktor persekutuan.</p>
  <h4>Keterkaitan</h4><p>Nilai $m,n$ dari parametrisasinya dianalisis melalui paritas dan faktorisasi pada Subbab C. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Jangan langsung menyatakan setiap tripel Pythagoras memiliki kaki kuadrat; yang diketahui di sini khusus kaki-kaki $x^2$ dan $y^2$ berasal dari persamaan semula.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan paritas x, y, z dan bentuk parameter s, t</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan bentuk parameter $m=a^2$, $n=2b^2$ dan memecah selisih kuadrat menjadi dua kuadrat ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan bilangan ganjil $p,q$ yang memenuhi identitas yang kelak melahirkan tripel Pythagoras kedua.</p>
  <h4>Poin bahasan</h4><p>Dari Subbab B, $x$ ganjil dan $y$ genap; maka $z$ ganjil. Dalam parameterisasi, $m$ ganjil dan $n$ genap serta relatif prima. Karena $y^2=2mn$ dan $\gcd(m,n)=1$, faktorisasi prima menunjukkan faktor ganjil $m$ adalah kuadrat dan $n$ adalah dua kali kuadrat: tulis $m=a^2$, $n=2b^2$, dengan $\gcd(a,b)=1$ dan $a$ ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $a,b$ bilangan bulat positif pada $m=a^2,n=2b^2$, lalu definisikan $p,q&gt;0$ melalui $p^2=a^2-2b^2$ dan $q^2=a^2+2b^2$. Kedua faktor tersebut positif karena hasil kalinya $x^2&gt;0$ dan $a^2&gt;2b^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan $x^2=m^2-n^2=a^4-4b^4=(a^2-2b^2)(a^2+2b^2)$. Kedua faktor adalah bilangan ganjil relatif prima: setiap pembagi persekutuan membagi jumlah $2a^2$ dan selisih $4b^2$, sementara $\gcd(a,b)=1$ dan keduanya ganjil; karena hasil kalinya kuadrat, masing-masing faktor harus kuadrat, sehingga definisi $p,q$ sah. Akibatnya $p^2+q^2=2a^2$ dan $q^2-p^2=4b^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Identitas faktorisasi dapat diperiksa tepat pada $a=3,b=1$: $(a^2-2b^2)(a^2+2b^2)=(9-2)(9+2)=7\cdot11=77$, sedangkan $a^4-4b^4=81-4=77$. Namun $77$ bukan kuadrat, sehingga angka ini hanya memeriksa identitas aljabar dan bukan contoh parameter yang memenuhi syarat solusi; hasil uji eksak adalah $8^2=64&lt;77&lt;81=9^2$.</p>
  <h4>Batas Cakupan</h4><p>Di sini belum digunakan semua konsekuensi dari $p^2+q^2=2a^2$ untuk memperoleh solusi baru.</p>
  <h4>Keterkaitan</h4><p>Subbab D memakai jumlah dan selisih kuadrat $p,q$ untuk membentuk parameter $t,u$. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan kedua faktor relatif prima hanya karena bentuknya tampak berbeda; buktinya perlu memakai bahwa pembagi bersama membagi jumlah dan selisihnya serta bahwa $\gcd(a,b)=1$.</p>
  </details>

  <details>
  <summary><h3>D. Iterasi parametrisasi kedua pada persamaan t² + y² = s²</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun tripel Pythagoras kedua dari $p,q$ dan menunjukkan bahwa kedua kakinya dapat ditulis sebagai kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data $p,q,a,b$ menjadi solusi baru persamaan pangkat empat dengan hipotenusa $a$.</p>
  <h4>Poin bahasan</h4><p>Karena $p,q$ ganjil, definisikan $t=(q+p)/2$ dan $u=(q-p)/2$ setelah menamai ulang agar $q&gt;p$; persamaan selisih memastikan $q&gt;p$. Kedua bilangan bulat positif ini relatif prima, sebab setiap pembagi bersamanya membagi $t+u=q$ dan $t-u=p$, sedangkan $\gcd(p,q)=1$. Identitas $p^2+q^2=2a^2$ memberi $t^2+u^2=a^2$, sementara $tu=(q^2-p^2)/4=b^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Di subbab ini $t,u$ adalah kaki-kaki tripel Pythagoras baru dan $a$ hipotenusanya, jadi $t^2+u^2=a^2$. Simbol $s$ pada judul persamaan dapat dipadankan dengan $a$; untuk konsisten dengan langkah turun, persamaan yang dipakai ialah $t^2+u^2=a^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $\gcd(t,u)=1$ dan $tu=b^2$, setiap faktor prima seluruhnya muncul pada salah satu dari $t,u$; eksponen dalam hasil kali genap memaksa eksponen pada faktor tersebut genap. Maka $t=c^2$ dan $u=d^2$ untuk bilangan bulat positif $c,d$, sehingga $c^4+d^4=a^2$. Inilah iterasi kedua yang mengembalikan bentuk persamaan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi operasi setengah jumlah, ambil $p=3,q=5$: diperoleh $t=(5+3)/2=4$ dan $u=(5-3)/2=1$, serta $t^2+u^2=16+1=17$. Nilai itu bukan kuadrat, sehingga pasangan ini tidak memenuhi prasyarat $p^2+q^2=2a^2$ untuk suatu bilangan bulat $a$; hasil pemeriksaan eksaknya adalah $4^2=16&lt;17&lt;25=5^2$.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan bahwa $t,u$ kuadrat bergantung pada kedua syarat sekaligus, yaitu kekoprimaan dan hasil kali kuadrat.</p>
  <h4>Keterkaitan</h4><p>Solusi baru $(c,d,a)$ yang diperoleh di sini dibandingkan ukurannya dengan solusi awal pada Subbab E. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan $t,u$ kuadrat hanya dari $tu=b^2$ tanpa $\gcd(t,u)=1$; misalnya $t=u=2$ memiliki hasil kali kuadrat $4$ tetapi bukan faktor-faktor yang masing-masing kuadrat.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi z₁ &lt; z dan penurunan tak terhingga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan hipotenusa solusi baru dengan hipotenusa solusi minimal yang dipilih pada Subbab A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa iterasi kedua menghasilkan solusi positif dengan hipotenusa yang lebih kecil secara ketat.</p>
  <h4>Poin bahasan</h4><p>Solusi awal mempunyai $z=m^2+n^2=a^4+4b^4$, sedangkan solusi baru $(c,d,a)$ memenuhi $c^4+d^4=a^2$. Karena $a$ bilangan bulat positif dan $a\ge2$, berlaku $a^2&lt;a^4+4b^4=z$; bahkan $a&gt;1$ sebab $m=a^2&gt;n=2b^2\ge2$. Jadi $z_1=a$ adalah hipotenusa positif yang lebih kecil daripada $z$.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $z$ ialah hipotenusa solusi primitif minimal dan $z_1$ ialah hipotenusa solusi hasil iterasi, yakni $z_1=a$. Semua parameter berasal dari bilangan bulat positif, sehingga $z_1$ juga bilangan bulat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $m=a^2$ dan $n=2b^2$ diperoleh $z=m^2+n^2=a^4+4b^4$. Karena $a\ge2$, maka $a^4&gt;a^2$, dan karena $b\ge1$, jelas $z=a^4+4b^4&gt;a^2=z_1$. Dengan demikian $(c,d,z_1)$ adalah solusi baru yang bertentangan dengan minimalitas $z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memeriksa jenis ketaksamaan yang dipakai, ambil bilangan bulat $a=3,b=1$: $a^2=9$ dan $a^4+4b^4=81+4=85$, sehingga $9&lt;85$ secara eksak. Angka ini hanya menguji perbandingan aljabar, bukan mengklaim adanya solusi bagi persamaan Fermat.</p>
  <h4>Batas Cakupan</h4><p>Argumen ini menutup penurunan hanya setelah seluruh konstruksi solusi baru pada Subbab B–D terbukti sah.</p>
  <h4>Keterkaitan</h4><p>Kontradiksi terhadap pilihan minimal tersebut dirangkum sebagai bukti ketiadaan solusi pada Subbab F. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyatakan penurunan tanpa menunjukkan ketaksamaan ketat; di sini $a\ge2$ memastikan $a^2&lt;a^4+4b^4$.</p>
  </details>

  <details>
  <summary><h3>F. Pembuktian lengkap ketiadaan solusi bilangan asli</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan reduksi, dua parametrisasinya, dan kontradiksi minimalitas menjadi pembuktian utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan secara rigor bahwa $x^4+y^4=z^2$ tidak mempunyai solusi bilangan asli positif.</p>
  <h4>Poin bahasan</h4><p>Andaikan ada solusi positif; dengan membagi faktor persekutuan yang sesuai, ambil solusi primitif, lalu pilih yang memiliki $z$ terkecil. Tripel primitif $(x^2,y^2,z)$ dapat diparameterkan sebagai $x^2=m^2-n^2$, $y^2=2mn$, $z=m^2+n^2$, dengan $m$ ganjil, $n$ genap, dan $\gcd(m,n)=1$. Dari $2mn=y^2$ diperoleh $m=a^2,n=2b^2$; faktorisasi $x^2=(a^2-2b^2)(a^2+2b^2)$ memberi faktor relatif prima yang keduanya kuadrat, yakni $p^2,q^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih $q&gt;p$ dan tetapkan $t=(q+p)/2$, $u=(q-p)/2$. Semua variabel dalam konstruksi adalah bilangan bulat positif; $\gcd(p,q)=1$, $p,q$ ganjil, $p^2+q^2=2a^2$, dan $q^2-p^2=4b^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas tersebut menghasilkan $t^2+u^2=a^2$ serta $tu=b^2$; selain itu $\gcd(t,u)=1$, sehingga $t=c^2$ dan $u=d^2$. Maka $c^4+d^4=a^2$ adalah solusi positif baru, dengan hipotenusa $z_1=a$. Akan tetapi $z=m^2+n^2=a^4+4b^4&gt;a^2=z_1$, bertentangan dengan pemilihan solusi minimal; asumsi adanya solusi pun salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan numerik sederhana menegaskan bahwa pasangan kecil tidak boleh disangka solusi: untuk $(x,y)=(1,1)$, diperoleh $1^4+1^4=2$, dan $1^2=1&lt;2&lt;4=2^2$, jadi ruas kiri bukan kuadrat. Latihan: uji $(1,2)$; hasil eksaknya $17$ dengan $4&lt;17&lt;25$, sehingga juga bukan kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berlaku bagi bilangan asli positif; nilai nol tidak termasuk dalam pernyataan ini.</p>
  <h4>Keterkaitan</h4><p>Struktur bukti ini menerapkan prinsip turun tak terhingga yang diperkenalkan pada Bab 1 dan menggunakan parametrisasi tripel Pythagoras yang dibahas pada Subbab B. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan kontradiksi hanya karena persamaan baru “tampak lebih kecil”; variabel yang dibandingkan ialah hipotenusa, dan bukti eksplisitnya adalah $z_1=a&lt;a^2&lt;a^4+4b^4=z$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Akibat Langsung untuk x⁴ + y⁴ = z⁴ dan Variasi Kuartik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode turun-tak-hingga pada persamaan kuartik dan menjelaskan kaitannya dengan persamaan Fermat serta luas segitiga siku-siku. Fokusnya adalah solusi bilangan bulat positif dan reduksi yang dapat dibenarkan; pembahasan kurva aljabar yang lebih umum dan klasifikasi persamaan kuartik di luar bentuk yang disebutkan tidak dicakup.</p>

  <details>
  <summary><h3>A. Implikasi langsung dari x⁴ + y⁴ = z² ke pangkat empat penuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa ketiadaan solusi positif untuk $x^4+y^4=z^2$ langsung meniadakan solusi positif untuk $x^4+y^4=z^4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ketidakmungkinan persamaan pangkat empat penuh dari hasil turun-tak-hingga bagi $x^4+y^4=z^2$.</p>
  <h4>Poin bahasan</h4><p>Jika $x,y,z$ bilangan bulat positif dan $x^4+y^4=z^4$, maka $z^4=(z^2)^2$, sehingga pasangan yang sama memenuhi $x^4+y^4=w^2$ dengan $w=z^2$. Teorema klasik Fermat menyatakan bahwa $x^4+y^4=w^2$ tidak mempunyai solusi bilangan bulat positif; buktinya memakai penurunan tak berhingga dan dapat dirujuk pada Ireland &amp; Rosen (1990) atau Hardy &amp; Wright (1979). Karena itu persamaan semula mustahil, tanpa perlu mengulang seluruh konstruksi turunannya di sini.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua variabel pada subbab ini adalah bilangan bulat positif, kecuali jika dinyatakan lain. Simbol $w$ dipakai sebagai kuadrat sisi kanan, dan bukan variabel bebas tambahan setelah substitusi $w=z^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari dugaan $x^4+y^4=z^4$, lalu tetapkan $w=z^2$ sehingga $x^4+y^4=w^2$. Ini bertentangan dengan teorema tidak adanya solusi positif untuk persamaan terakhir; maka dugaan awal salah. Reduksi ini sah karena $z$ bulat positif, sehingga $w=z^2$ juga bulat positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $x=y=1$, jumlah pangkat empat adalah $1^4+1^4=2$, yang bukan kuadrat sempurna karena $1^2&lt;2&lt;2^2$. Sebagai pemeriksaan reduksi, jika suatu solusi memenuhi $x^4+y^4=z^4$ dengan $z=2$, maka sisi kanan menjadi $16$ dan persamaan terkait berbentuk $x^4+y^4=4^2$, kasus yang dilarang oleh teorema. Latihan: uji $x=1,y=2$; hasil eksaknya $1^4+2^4=17$, dan $4^2&lt;17&lt;5^2$, sehingga nilai itu bukan kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menarik implikasi untuk eksponen empat dan tidak membuktikan teorema turun-tak-hingga dari awal.</p>
  <h4>Keterkaitan</h4><p>Hasil ini menjadi dasar subbab B dan berhubungan dengan pembuktian klasik persamaan Fermat untuk eksponen empat dalam Hardy &amp; Wright (1979).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa setiap persamaan $x^4+y^4=w^2$ mustahil hanya dari contoh numerik; ketidakmungkinan tersebut bersandar pada teorema umum, sedangkan substitusi $w=z^2$ adalah langkah reduksinya.</p>
  </details>

  <details>
  <summary><h3>B. Reduksi persamaan Fermat untuk seluruh eksponen kelipatan empat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mereduksi setiap eksponen positif yang habis dibagi empat ke kasus Fermat berderajat empat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa ketidakmungkinan solusi positif untuk eksponen empat mencakup semua eksponen positif kelipatan empat.</p>
  <h4>Poin bahasan</h4><p>Ambil $n=4k$ dengan $k$ bilangan bulat positif. Jika $x^n+y^n=z^n$ mempunyai solusi positif, definisikan $X=x^k$, $Y=y^k$, dan $Z=z^k$; ketiganya tetap bilangan bulat positif dan memenuhi $X^4+Y^4=Z^4$. Substitusi ini memberi kontradiksi dengan hasil subbab A, sehingga tidak ada solusi positif untuk eksponen $n$ tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen yang dibahas berbentuk $n=4k$, dengan $k\geq1$. Huruf besar $X,Y,Z$ menandai pangkat ke-$k$ dari variabel semula, bukan bilangan real atau pecahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk suatu dugaan solusi, gunakan identitas $x^{4k}=(x^k)^4$, dan demikian pula untuk $y$ dan $z$. Maka persamaan berubah menjadi $(x^k)^4+(y^k)^4=(z^k)^4$. Karena persamaan berderajat empat tidak memiliki solusi positif, dugaan solusi pada eksponen $4k$ juga gugur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=8$, berlaku $k=2$; dugaan $x^8+y^8=z^8$ akan memberi solusi $X=x^2$, $Y=y^2$, $Z=z^2$ bagi $X^4+Y^4=Z^4$. Contoh hitungannya, $1^8+1^8=2$, sedangkan $1^8+2^8=257$; nilai-nilai tersebut bukan pangkat delapan, sebab $1^8&lt;2&lt;2^8$ dan $2^8&lt;257&lt;3^8$. Latihan: tuliskan reduksi untuk $n=12$; hasilnya adalah $X=x^3$, $Y=y^3$, $Z=z^3$ dan persamaan $X^4+Y^4=Z^4$.</p>
  <h4>Batas Cakupan</h4><p>Reduksi ini hanya menangani eksponen positif yang merupakan kelipatan empat dan tidak dengan sendirinya membuktikan kasus eksponen lain.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan hasil subbab A dan melengkapi pembahasan eksponen dalam teori persamaan Fermat pada Ireland &amp; Rosen (1990).</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis $x^n=(x^4)^k$ lalu menganggap eksponen berubah menjadi empat tanpa mengganti variabel; yang tepat ialah menetapkan $X=x^k$.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan kuartik sejenis: x⁴ - y⁴ = z² dan ketiadaan solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bentuk selisih kuartik untuk bilangan bulat positif dengan $x&gt;y$, serta membedakannya dari persamaan jumlah kuartik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan hasil klasik ketiadaan solusi positif bagi $x^4-y^4=z^2$ dan memahami batas penggunaannya.</p>
  <h4>Poin bahasan</h4><p>Untuk $x&gt;y&gt;0$, faktorisasi yang relevan adalah $x^4-y^4=(x-y)(x+y)(x^2+y^2)$. Teorema klasik menyatakan bahwa persamaan $x^4-y^4=z^2$ tidak memiliki solusi bilangan bulat positif dengan $x&gt;y$; pembuktiannya merupakan hasil aritmetika tersendiri dan tidak mengikuti hanya dari teorema $x^4+y^4=z^2$. Karena itu, faktorisasi membantu mengatur bukti, tetapi bukan bukti lengkap bahwa hasil kalinya bukan kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Di sini $x,y,z\in\mathbb Z_{&gt;0}$ dan $x&gt;y$; syarat ini memastikan ruas kiri positif. Faktor-faktor $x-y$, $x+y$, dan $x^2+y^2$ adalah bilangan bulat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan ruas kiri menjadi $(x-y)(x+y)(x^2+y^2)$, lalu periksa faktor persekutuan sebelum menyimpulkan sesuatu tentang sifat kuadrat hasil kali. Dalam pembuktian umum, kondisi saling prima dan paritas perlu ditangani secara eksplisit, kemudian argumen turun-tak-hingga atau teorema terkait diterapkan. Tanpa langkah tersebut, persamaan faktor-faktor itu saja tidak membuktikan bahwa $z$ tidak ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $x=2,y=1$, diperoleh $2^4-1^4=15$, dan $3^2&lt;15&lt;4^2$, sehingga nilai ini bukan kuadrat. Untuk $x=3,y=1$, hasil eksaknya $81-1=80$, dengan $8^2&lt;80&lt;9^2$, juga bukan kuadrat. Latihan: faktorkan kasus $x=5,y=3$; hasilnya $5^4-3^4=544=(5-3)(5+3)(5^2+3^2)=2\cdot8\cdot34$, dan $23^2&lt;544&lt;24^2$.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ketiadaan solusi hanya dinyatakan untuk $x&gt;y&gt;0$ dan tidak mencakup kasus nol atau persamaan dengan ruas kanan bertanda lain.</p>
  <h4>Keterkaitan</h4><p>Faktorisasi ini meneruskan teknik penguraian pada subbab A, tetapi teorema ketiadaan solusinya harus diperlakukan sebagai hasil terpisah yang dapat ditelusuri dalam Hardy &amp; Wright (1979).</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap tiga faktor pada hasil kali harus masing-masing kuadrat; faktor-faktor itu dapat memiliki pembagi bersama, sehingga analisis keterbagian wajib dilakukan.</p>
  </details>

  <details>
  <summary><h3>D. Masalah segitiga siku-siku dengan luas berupa kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan persamaan $x^4+y^4=z^2$ dengan ketiadaan segitiga siku-siku bersisi bilangan bulat yang luasnya kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana solusi bagi $x^4+y^4=z^2$ akan menghasilkan segitiga siku-siku berluas kuadrat sempurna, yang dilarang oleh argumen turun-tak-hingga klasik.</p>
  <h4>Poin bahasan</h4><p>Jika $x^4+y^4=z^2$, maka $x^2$ dan $y^2$ dapat menjadi panjang kedua kaki segitiga siku-siku, sedangkan $z$ menjadi hipotenusanya. Luas segitiga tersebut adalah $\frac{x^2y^2}{2}$, sehingga hubungan tepat antara persamaan dan luas perlu memperhatikan faktor $2$; secara langsung persamaan ini menyatakan adanya triple Pythagoras dengan kedua kaki kuadrat, bukan bahwa luasnya otomatis kuadrat bulat. Teorema Fermat tentang tidak adanya segitiga siku-siku bersisi bulat dengan luas kuadrat sempurna merupakan hasil terkait yang dibuktikan melalui penurunan tak berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk segitiga siku-siku dengan kaki bulat positif $a,b$ dan hipotenusa bulat $c$, berlaku $a^2+b^2=c^2$ dan luas $K=ab/2$. Luas kuadrat sempurna berarti $K=q^2$ untuk suatu bilangan bulat positif $q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam arah yang relevan untuk teorema luas, jika $K=q^2$, maka $ab=2q^2$; ini adalah syarat yang dianalisis bersama identitas Pythagoras, bukan diganti begitu saja dengan $a=x^2,b=y^2$. Untuk persamaan $x^4+y^4=z^2$, tetapkan $a=x^2,b=y^2,c=z$ dan periksa $a^2+b^2=c^2$. Jangan menyamakan kedua konstruksi tanpa membuktikan tambahan hubungan luasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Triple $3,4,5$ memenuhi $3^2+4^2=5^2$, dan luasnya tepat $\frac{3\cdot4}{2}=6$, bukan kuadrat sempurna karena $2^2&lt;6&lt;3^2$. Triple $5,12,13$ juga memenuhi $25+144=169$, dengan luas $\frac{5\cdot12}{2}=30$ dan $5^2&lt;30&lt;6^2$. Latihan: hitung luas triple $8,15,17$; hasil eksaknya $60$, yang berada di antara $7^2=49$ dan $8^2=64$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan hubungan konseptual dan tidak menyajikan pembuktian lengkap teorema luas kuadrat atau seluruh konstruksi penurunan tak berhingganya.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama ialah argumen turun-tak-hingga untuk luas segitiga siku-siku dalam Ireland &amp; Rosen (1990), sedangkan implikasi pangkat empat dibahas pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan luas segitiga dengan kaki $x^2,y^2$ sama dengan kuadrat sempurna tanpa memeriksa faktor $1/2$; luasnya tepat $x^2y^2/2$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun reduksi persamaan kuartik berkoefisien kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemilihan substitusi, faktorisasi, dan pemeriksaan syarat untuk persamaan kuartik dengan koefisien kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun reduksi yang benar dari persamaan kuartik sederhana tanpa menganggap bahwa koefisien kecil otomatis membuat persamaan setara dengan kasus Fermat.</p>
  <h4>Poin bahasan</h4><p>Untuk persamaan seperti $2x^4+2y^4=z^2$, faktor $2$ tidak boleh dihapus begitu saja: persamaan itu setara dengan $x^4+y^4=(z/2)^2$ hanya jika $z$ genap. Untuk bentuk selisih, faktorisasi $x^4-y^4$ membantu menemukan pembagi bersama dan batas kongruensi, tetapi setiap klaim tentang kuadrat harus dibuktikan. Latihan reduksi sebaiknya memisahkan normalisasi variabel, analisis paritas, pemeriksaan faktor bersama, dan penggunaan teorema yang memang berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien kecil berarti koefisien bulat tetap, misalnya $2$ atau $3$, bukan variabel tambahan. Solusi disebut primitif jika $\gcd(x,y)=1$; mereduksi ke solusi primitif hanya sah bila faktor persekutuan dapat dikeluarkan dengan mempertahankan persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $2x^4+2y^4=z^2$, tulis $2(x^4+y^4)=z^2$ dan periksa paritas: ruas kiri genap, sehingga $z$ genap; tulis $z=2w$, lalu diperoleh $x^4+y^4=2w^2$. Ini belum menjadi kasus $x^4+y^4=w^2$, sehingga teorema subbab A tidak dapat diterapkan langsung. Untuk bentuk lain, uraikan faktor, tentukan gcd faktor-faktornya, lalu simpulkan hanya setelah kondisi keterbagian dan paritas diperiksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $x=y=1$ pada contoh berkoefisien kecil tersebut, ruas kiri adalah $2(1+1)=4$, sehingga $z=2$ memang memberi solusi untuk kasus numerik ini; hasil eksaknya $2\cdot1^4+2\cdot1^4=2^2$. Contoh ini menunjukkan mengapa persamaan berkoefisien tidak boleh langsung dinyatakan mustahil berdasarkan teorema $x^4+y^4=z^2$. Latihan: faktorkan $3^4-1^4$; hasilnya $80=(3-1)(3+1)(3^2+1)=2\cdot4\cdot10$, dan $8^2&lt;80&lt;9^2$, sehingga nilai tersebut bukan kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi latihan metode dan tidak mengklaim klasifikasi lengkap untuk persamaan kuartik berkoefisien kecil.</p>
  <h4>Keterkaitan</h4><p>Gunakan reduksi pangkat pada subbab B dan teknik faktorisasi pada subbab C; untuk konteks persamaan Diophantine, lihat TUM Lecture Notes (2025).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan utamanya ialah membatalkan koefisien $2$ tanpa memastikan bahwa ruas kanan memiliki faktor $4$ dan tanpa memperkenalkan variabel bulat yang sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kongruensi Modulo 3, 4, 8, dan 9 sebagai Filter Eksistensi Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai kongruensi untuk menolak kemungkinan solusi bilangan bulat sebelum metode turun-tak-hingga diterapkan. Filter modular hanya memberi syarat perlu: lolos dari saringan bukan bukti bahwa solusi ada, dan pembahasan dibatasi pada residu elementer serta ketaksamaan sederhana.</p>
  <details>
  <summary><h3>A. Residu kuadratik modulo 4 dan 8 untuk mengeliminasi kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pola kuadrat modulo 4 dan 8 untuk mendeteksi persamaan kuadrat yang mustahil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu persamaan kuadrat dapat memiliki solusi bilangan bulat dengan membandingkan residu yang mungkin pada kedua ruas.</p>
  <h4>Poin bahasan</h4><p>Kuadrat bilangan bulat modulo 4 hanya bernilai 0 atau 1, sedangkan kuadrat modulo 8 hanya bernilai 0, 1, atau 4. Khusus bilangan ganjil, kuadratnya kongruen dengan 1 modulo 8; fakta ini sering menolak kasus ketika ruas persamaan memaksa kuadrat ganjil bernilai residu lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $a\equiv b\pmod m$ berarti $m$ membagi $a-b$. Residu kuadratik modulo $m$ adalah kelas sisa yang dapat ditulis sebagai $t^2\pmod m$ untuk suatu bilangan bulat $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kuadrat dari residu modulo 4, yaitu $0^2,1^2,2^2,3^2$, sehingga himpunannya $\{0,1\}$. Untuk modulo 8, kuadrat residunya memberi himpunan $\{0,1,4\}$; substitusikan setiap suku persamaan ke kelas residunya, lalu periksa apakah kedua ruas dapat kongruen.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan $x^2\equiv 2\pmod 4$ tidak memiliki solusi karena 2 bukan residu kuadratik modulo 4. Demikian pula, $y^2\equiv 3\pmod 8$ mustahil karena residu kuadratik modulo 8 hanya 0, 1, dan 4; pada kedua contoh, himpunan solusi bilangan bulatnya kosong.</p>
  <h4>Batas Cakupan</h4><p>Pengujian ini hanya menolak persamaan yang residunya tidak cocok dan tidak membuktikan keberadaan solusi ketika residu cocok.</p>
  <h4>Keterkaitan</h4><p>Prinsip penyaringan ini menjadi dasar analisis persamaan pangkat pada Subbab B dan penggabungan syarat pada Subbab D. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa setiap residu yang tersedia pasti menghasilkan solusi bilangan bulat; residu yang cocok hanyalah syarat perlu.</p>
  </details>
  <details>
  <summary><h3>B. Residu pangkat tiga modulo 7 dan 9 sebagai saringan awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum nilai kubik modulo 7 dan 9 sebagai uji cepat sebelum analisis persamaan yang lebih rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan himpunan residu kubik untuk menolak persamaan yang ruas-ruasnya menuntut kelas sisa yang mustahil.</p>
  <h4>Poin bahasan</h4><p>Modulo 7, kubik suatu bilangan bulat hanya dapat bernilai $0,1,$ atau $-1$ modulo 7. Modulo 9, nilai kubiknya juga hanya $0,1,$ atau $-1$; untuk bilangan yang tidak habis dibagi 3, kubiknya kongruen dengan bilangan itu sendiri modulo 9 hanya dalam bentuk residu kubik yang sesuai, bukan sembarang kelas sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu kubik modulo $m$ adalah kelas $a^3\pmod m$. Simbol $-1$ pada daftar residu berarti kelas yang sama dengan $m-1$, misalnya $-1\equiv 6\pmod 7$ dan $-1\equiv 8\pmod 9$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kubik residu $0,1,\ldots,m-1$ untuk memperoleh himpunan residu kubik. Reduksi setiap suku persamaan ke himpunan tersebut, lalu uji apakah kombinasi residu yang diizinkan dapat menghasilkan residu ruas lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan $x^3+y^3\equiv 3\pmod 7$ mustahil: jumlah dua unsur dari $\{0,1,6\}$ hanya dapat kongruen dengan salah satu dari $0,1,2,5,6$, bukan 3. Persamaan $z^3\equiv 2\pmod 9$ juga tidak memiliki solusi, sebab residu kubik modulo 9 adalah $\{0,1,8\}$; hasil akhir kedua uji adalah tidak ada solusi modulo bersangkutan.</p>
  <h4>Batas Cakupan</h4><p>Daftar residu ini berlaku untuk pangkat tiga dan tidak boleh dipindahkan begitu saja ke pangkat lain.</p>
  <h4>Keterkaitan</h4><p>Saringan modulo 9 membantu menguji kasus eksponen ganjil pada Subbab C, terutama ketika eksponen yang sedang diperiksa adalah 3. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa semua kubik modulo 9 adalah 0 atau 1; kelas $8\equiv-1\pmod 9$ juga mungkin.</p>
  </details>
  <details>
  <summary><h3>C. Analisis kasus pertama dan kedua pada persamaan eksponen ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kasus pertama dan kedua untuk persamaan Fermat dengan eksponen prima ganjil serta menunjukkan peran terbatas kongruensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengorganisasi pemeriksaan modular berdasarkan apakah eksponen prima membagi hasil kali peubah dalam persamaan Fermat.</p>
  <h4>Poin bahasan</h4><p>Pertimbangkan persamaan $x^p+y^p=z^p$, dengan $p$ prima ganjil dan solusi primitif, yaitu $\gcd(x,y,z)=1$. Kasus pertama berarti $p\nmid xyz$, sedangkan kasus kedua berarti $p\mid xyz$; untuk solusi primitif, paling banyak satu dari $x,y,z$ yang habis dibagi $p$. Pembagian kasus ini mengatur argumen, tetapi kongruensi sederhana modulo 3, 4, 8, atau 9 tidak dengan sendirinya menyelesaikan persamaan Fermat.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen $p$ adalah prima ganjil, dan solusi disebut primitif jika faktor persekutuan positif terbesar ketiga peubah adalah 1. Kasus pertama dan kedua merujuk pada keterbagian oleh $p$, bukan pada besar-kecil nilai peubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan memeriksa keterbagian $x,y,z$ oleh $p$, lalu tetapkan kasusnya. Selanjutnya reduksi persamaan modulo $m$ yang sesuai; untuk $p$ ganjil, pangkat ganjil mempertahankan tanda pada kelas modulo 3, sedangkan kuadrat ganjil modulo 8 selalu 1. Catat hasil sebagai syarat perlu dan jangan menganggapnya sebagai bukti bahwa solusi ada atau tidak ada tanpa kontradiksi yang lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=3$, persamaan $x^3+y^3=z^3$ dengan $x,y,z$ semuanya tidak habis dibagi 3 berada pada kasus pertama. Modulo 9, setiap kubik hanya 0, 1, atau 8; jika $x\equiv y\equiv z\equiv1\pmod 3$, maka ketiga kubik bernilai 1 modulo 9 dan persamaan menuntut $1+1\equiv1\pmod 9$, yaitu $2\equiv1\pmod 9$, kontradiksi. Kesimpulan eksak untuk pola residu tersebut adalah tidak ada solusi dengan ketiga peubah kongruen 1 modulo 3, bukan tidak ada solusi untuk semua pola.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini bukan pembuktian teorema Fermat dan tidak menguraikan metode turun-tak-hingga atau analisis mendalam tiap kelas eksponen.</p>
  <h4>Keterkaitan</h4><p>Hasil penyaringan kasus dapat digunakan sebagai pemeriksaan awal sebelum argumen turun-tak-hingga pada bab berikutnya. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kasus pertama dengan “semua peubah relatif prima satu sama lain”; definisinya khusus menyatakan $p\nmid xyz$.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan kongruensi dengan batas ketidaksamaan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan kelas residu dengan batas numerik untuk mempersempit kemungkinan peubah tanpa mengklaim adanya solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan informasi modular dan ketaksamaan agar pencarian kandidat bilangan bulat menjadi lebih singkat dan terkontrol.</p>
  <h4>Poin bahasan</h4><p>Kongruensi membatasi kelas sisa, sedangkan ketaksamaan membatasi rentang nilai yang mungkin. Jika kedua syarat diterapkan sekaligus, kandidat yang tersisa harus memenuhi keduanya; ketidakcocokan salah satunya cukup untuk menolak kandidat tersebut. Untuk persamaan pangkat dengan peubah positif, urutan pangkat tetap naik, sehingga batas pada pangkat dapat diterjemahkan menjadi batas pada peubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval $L\leq n\leq U$ membatasi nilai bilangan bulat $n$ di antara batas bawah $L$ dan batas atas $U$. Irisan dua syarat berarti himpunan bilangan yang memenuhi syarat kongruensi sekaligus berada dalam interval itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu residu yang diizinkan modulo $m$, kemudian pilih wakil kelas yang berada dalam interval terbatas. Untuk $0\leq a<b$ dan eksponen positif $k$, berlaku $a^k<b^k$; gunakan sifat ini untuk memperoleh batas pada peubah sebelum menguji kandidat satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Carilah bilangan bulat $n$ dengan $1\leq n\leq10$, $n^2\equiv1\pmod 8$, dan $n^2<20$. Residu kuadrat ganjil memberi kandidat ganjil; batas tersebut memberi $n\leq4$, sehingga kandidatnya 1 dan 3. Keduanya memenuhi kongruensi, dan hasil akhir eksaknya adalah $n\in\{1,3\}$.</p>
  <h4>Batas Cakupan</h4><p>Penggabungan ini hanya mempersempit daftar kandidat dan tidak menggantikan pembuktian untuk seluruh bilangan bulat jika batas interval belum mencakup semua kemungkinan.</p>
  <h4>Keterkaitan</h4><p>Teknik ini menyiapkan latihan penyaringan bertahap pada Subbab E sebelum metode turun digunakan. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menerjemahkan batas $n^2<20$ menjadi $n<20$; untuk $n\geq0$, batas yang tepat adalah $n<\sqrt{20}$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyaring persamaan tanpa solusi sebelum memakai turun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan awal dengan kongruensi dan menegaskan kapan hasil saringan sudah cukup untuk menyatakan kemustahilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembaca menyusun kontradiksi modular yang ringkas sebelum memulai argumen turun-tak-hingga.</p>
  <h4>Poin bahasan</h4><p>Pilih modulus yang membuat himpunan residu pangkat kecil, lalu reduksi semua suku ke kelas-kelas yang mungkin. Jika ruas kiri dan kanan tidak mungkin kongruen, persamaan tidak memiliki solusi bilangan bulat; jika masih cocok, catat bahwa pemeriksaan awal belum tuntas. Proses ini mencegah penggunaan metode turun pada kasus yang sudah dapat dieliminasi dengan perhitungan elementer.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan tidak memiliki solusi bilangan bulat jika tidak ada pilihan peubah bulat yang memenuhi kesetaraan semula. Kontradiksi modulo $m$ berarti kesetaraan semula akan mengharuskan dua kelas residu berbeda menjadi sama modulo $m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap latihan, tulis himpunan residu pangkat yang relevan dan uji seluruh kombinasi yang mungkin. Gabungkan hasil dari beberapa modulus hanya jika masing-masing diterapkan pada persamaan yang sama; jangan mengubah syarat modular menjadi klaim solusi eksak tanpa alasan tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: tunjukkan bahwa $x^2\equiv3\pmod 8$ tidak memiliki solusi bilangan bulat. Karena residu kuadrat modulo 8 adalah $\{0,1,4\}$, residu 3 mustahil, sehingga himpunan solusi adalah kosong. Latihan kedua: tentukan apakah $x^3\equiv2\pmod 9$ mungkin; daftar $\{0,1,8\}$ menunjukkan hasil eksak yang sama, yaitu tidak ada kelas solusi modulo 9.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya meminta penyaringan modular dan tidak meminta pembuktian hasil umum teorema Fermat.</p>
  <h4>Keterkaitan</h4><p>Jika semua saringan modular yang relevan lolos, lanjutkan ke metode struktural seperti pemfaktoran atau turun-tak-hingga pada bagian yang membahasnya. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut persamaan tidak memiliki solusi hanya karena satu modulus belum menyingkirkan semua kelas; simpulkan kemustahilan hanya setelah diperoleh kontradiksi yang sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Persamaan Fermat Pangkat Tiga: x³ + y³ = z³</h2></summary>
<p><strong>Catatan:</strong> Bab ini menata persamaan Fermat pangkat tiga melalui reduksi, perubahan variabel, dan pemeriksaan keterbagian yang membuka jalan menuju argumen turun-tak-hingga. Cakupannya berhenti pada kerangka pembuktian dan jembatan konseptual ke bilangan Eisenstein; pembuktian lengkap teorema tidak diklaim selesai di sini.</p>

  <details>
  <summary><h3>A. Reduksi persamaan x³ + y³ = z³ ke bentuk simetris dengan tanda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bentuk homogen dan simetris bertanda agar asumsi solusi primitif dapat digunakan dengan tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan menjadi bentuk yang menonjolkan simetri antara $x$ dan $y$ sekaligus menjelaskan pengaruh tanda pada solusi bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Persamaan $x^3+y^3=z^3$ dipertahankan sebagai persamaan homogen berderajat tiga; menukar $x$ dan $y$ tidak mengubahnya. Untuk solusi bilangan bulat, tanda negatif sah dan tidak boleh diabaikan, sebab $(-a)^3=-a^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi disebut primitif jika $\gcd(x,y,z)=1$. Persamaan bertanda dapat ditulis $x^3+y^3-z^3=0$, dan semua variabel dalam bab ini adalah bilangan bulat kecuali dinyatakan lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika suatu solusi memiliki pembagi bersama $d>0$, tulis $x=dx_1$, $y=dy_1$, dan $z=dz_1$; persamaan menjadi $d^3(x_1^3+y_1^3-z_1^3)=0$. Karena itu, pencarian solusi tak nol dapat direduksi ke solusi primitif dengan membagi faktor bersama terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan $(x,y,z)=(1,-1,0)$ memenuhi persamaan secara eksak: $1^3+(-1)^3=1-1=0=0^3$. Contoh ini terverifikasi, tetapi merupakan solusi dengan $z=0$, bukan solusi tak nol yang menjadi sasaran utama pembahasan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini belum membuktikan bahwa tidak ada solusi primitif tak nol dan tidak mengasumsikan variabel harus positif.</p>
  <h4>Keterkaitan</h4><p>Reduksi primitif ini dipakai dalam Subbab B–E, sedangkan pemilihan tanda dan faktor akan ditafsirkan kembali di Subbab F. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Mengganti bilangan bulat dengan bilangan positif tanpa alasan menghilangkan solusi bertanda yang sah; tetapkan dahulu domain variabel sebelum menyingkirkan kasus tertentu.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi linear z = u + v dan x - y = 2v atau variasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memilih perubahan variabel yang mempertahankan integralitas dan menghasilkan ekspresi simetris yang dapat difaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan variabel asal dengan pasangan rata-rata dan selisih agar identitas kubik dapat diturunkan tanpa kehilangan syarat paritas.</p>
  <h4>Poin bahasan</h4><p>Variasi yang paling langsung untuk persamaan jumlah kubus adalah $x=u+v$ dan $y=u-v$, sehingga $x+y=2u$ dan $x-y=2v$. Bentuk ini setara dengan menetapkan $z=u+v$ dan $x-y=2v$ hanya jika hubungan variabel tambahan yang sesuai juga diberikan; kedua relasi tersebut saja tidak menentukan transformasi lengkap. Untuk menjaga kesetaraan persamaan, bab ini memakai variasi rata-rata-selisih dan menulis $c=z$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $x,y$ yang berparitas sama, tetapkan $u=(x+y)/2$ dan $v=(x-y)/2$; maka $u,v$ bilangan bulat. Sebaliknya, setiap $u,v\in\mathbb Z$ menghasilkan $x=u+v$ dan $y=u-v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $x=u+v$, $y=u-v$ memberi $(u+v)^3+(u-v)^3=2u^3+6uv^2=2u(u^2+3v^2)$. Dalam persamaan asal, persamaan hasilnya ialah $2u(u^2+3v^2)=z^3$; perubahan ini berlaku setelah paritas memastikan $u,v$ integral.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $u=2$ dan $v=1$, sehingga $x=3$ dan $y=1$. Perhitungan eksak memberi $3^3+1^3=28$ dan $2(2)(2^2+3\cdot1^2)=4\cdot7=28$, jadi identitas transformasinya terverifikasi.</p>
  <h4>Batas Cakupan</h4><p>Transformasi ini merupakan identitas aljabar, bukan konstruksi solusi persamaan Fermat untuk sembarang $u,v$.</p>
  <h4>Keterkaitan</h4><p>Identitas yang diperoleh menjadi titik awal Subbab C dan menyediakan faktor-faktor yang dianalisis pada Subbab D dan E. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $u=(x+y)/2$ dan $v=(x-y)/2$ tanpa memeriksa paritas dapat menghasilkan variabel setengah-bulat; pastikan $x,y$ berparitas sama terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Identitas 2u(u² + 3v²) = c³ dan kondisi keterbagian oleh 3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan identitas hasil transformasi sebagai relasi faktor dan menyiapkan pemisahan menurut apakah $3$ membagi pangkat kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi konsekuensi aritmetika dari $2u(u^2+3v^2)=c^3$, khususnya mengenai faktor $3$ dan keterbagian faktor-faktornya.</p>
  <h4>Poin bahasan</h4><p>Dengan $c=z$, identitas tersebut berlaku untuk setiap solusi asal yang memenuhi syarat paritas pada Subbab B. Jika solusi primitif dan $x,y$ ganjil, maka $u,v$ berparitas berlawanan; dalam keadaan itu $u^2+3v^2$ ganjil, sementara faktor $2u$ genap. Keterbagian oleh $3$ harus diuji pada seluruh hasil kali, bukan disimpulkan hanya dari satu suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $3\mid n$ berarti $n$ habis dibagi $3$, sedangkan $3\nmid n$ berarti tidak. Untuk bilangan bulat $a,b$, $\gcd(a,b)$ menyatakan pembagi bersama positif terbesar, dengan konvensi $\gcd(0,n)=|n|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi modulo $3$ memberi $u^2+3v^2\equiv u^2\pmod 3$, sehingga faktor ini habis dibagi $3$ tepat ketika $3\mid u$. Dari $2u(u^2+3v^2)=c^3$, jika $3\nmid c$ maka $3\nmid u$; jika $3\mid c$, hasil kali di kiri harus memiliki faktor $3^3$ atau lebih. Untuk menilai koprima, gunakan $\gcd(u,u^2+3v^2)\mid3v^2$ dan sertakan syarat primitif serta paritas sebelum menyimpulkan nilai gcd.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u=1,v=2$, didapat $2u(u^2+3v^2)=2(1)(1+12)=26$, dan $26\equiv2\pmod3$, sehingga hasil kali tidak habis dibagi $3$. Nilai ini bukan kubus sempurna, tetapi perhitungan eksak tersebut memverifikasi reduksi modulo $3$ tanpa mengklaim adanya solusi persamaan asal.</p>
  <h4>Batas Cakupan</h4><p>Identitas dan kongruensi ini belum cukup untuk menyimpulkan bahwa hasil kali merupakan kubus dari faktor-faktor individual.</p>
  <h4>Keterkaitan</h4><p>Kasus $3\nmid c$ dirinci pada Subbab D, sedangkan kelipatan $3$ dan valuasi lebih tinggi dibahas pada Subbab E. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Dari hasil kali yang merupakan kubus tidak otomatis setiap faktornya kubus; pemisahan pangkat hanya sah setelah koprima faktor dibuktikan.</p>
  </details>

  <details>
  <summary><h3>D. Kasus pertama ketika 3 tidak membagi c dan koprima faktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa kondisi $3\nmid c$ membantu memperoleh koprima faktor, tetapi tidak mengubahnya menjadi klaim yang lebih kuat daripada yang dibenarkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pemeriksaan gcd yang diperlukan sebelum menerapkan sifat faktorisasi kubus pada kasus pertama.</p>
  <h4>Poin bahasan</h4><p>Andaikan solusi primitif berada dalam situasi $3\nmid c$ dan transformasi menghasilkan $u,v$ dengan $\gcd(u,v)=1$. Setiap pembagi bersama $d$ dari $2u$ dan $u^2+3v^2$ memiliki pembagi prima yang membagi kedua ekspresi; untuk prima ganjil, reduksi modulo prima dan koprima $u,v$ sangat membatasi kemungkinan tersebut. Prima $3$ tersingkir oleh $3\nmid c$, sedangkan faktor $2$ ditangani dengan paritas faktor norm.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor disebut koprima jika gcd positifnya sama dengan $1$. Untuk prima $p$, $p\mid n$ berarti $n$ memiliki faktor prima $p$, dan pemeriksaan faktor prima dilakukan pada kedua faktor hasil kali, bukan hanya pada pangkat kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\gcd(u,u^2+3v^2)\mid3v^2$; karena $\gcd(u,v)=1$, setiap faktor prima bersama yang mungkin harus berasal dari faktor $3$. Sementara itu, $\gcd(2u,u^2+3v^2)$ masih dapat memiliki faktor $2$ jika kedua faktornya genap, sehingga paritas perlu diperiksa secara terpisah. Setelah koprima terbukti dalam kasus tertentu, faktorisasi $2u(u^2+3v^2)=c^3$ boleh dianalisis melalui eksponen prima pada masing-masing faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $u=1,v=2$: $\gcd(2u,u^2+3v^2)=\gcd(2,13)=1$, dan memang $2\cdot13=26$. Contoh ini memverifikasi koprima kedua faktor secara eksak, tetapi $26$ bukan kubus dan pasangan itu bukan solusi persamaan Fermat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyatakan bahwa faktor-faktor selalu koprima untuk semua pasangan $u,v$ atau bahwa kasus $3\nmid c$ dengan sendirinya mustahil.</p>
  <h4>Keterkaitan</h4><p>Jika faktor-faktor berhasil dipisahkan, konsekuensi pangkat kubiknya dapat dibandingkan dengan analisis faktor $9$ pada Subbab E. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $2$ saat menyatakan kedua faktor koprima dapat merusak argumen; periksa gcd penuh, termasuk paritasnya.</p>
  </details>

  <details>
  <summary><h3>E. Kasus kedua ketika 3 membagi c dan munculnya faktor 9</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri konsekuensi awal $3\mid c$ dan menjelaskan mengapa pangkat tiga pada ruas kanan memaksa keterbagian yang lebih kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah asumsi $3\mid c$ menjadi syarat keterbagian pada $u$ dan faktor $u^2+3v^2$ yang dapat dipakai dalam tahap turun-tak-hingga.</p>
  <h4>Poin bahasan</h4><p>Karena $c^3$ habis dibagi $27$ bila $3\mid c$, hasil kali $2u(u^2+3v^2)$ harus memiliki valuasi $3$ sekurang-kurangnya. Modulo $3$, identitas memaksa $3\mid u$; setelah $u=3k$ disubstitusikan, faktor norm menjadi $9k^2+3v^2=3(3k^2+v^2)$. Faktor $9$ atau kelipatan yang lebih tinggi muncul ketika keterbagian kedua faktor dan paritas dipertimbangkan, bukan hanya dari pengamatan modulo $3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Valuasi $v_3(n)$ untuk $n\ne0$ adalah eksponen terbesar $e$ sehingga $3^e\mid n$. Pernyataan $9\mid n$ berarti $n$ habis dibagi $9$; ia lebih kuat daripada $3\mid n$ dan harus dibuktikan secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $3\mid c$, berlaku $v_3(c^3)=3v_3(c)\ge3$. Identitas memberikan $v_3(2u)+v_3(u^2+3v^2)=3v_3(c)$; jika $\gcd(u,v)=1$ dan $3\mid u$, maka $3\nmid v$, sehingga $u^2+3v^2=3(3k^2+v^2)$ memiliki valuasi tepat $1$ karena $3k^2+v^2\not\equiv0\pmod3$. Akibatnya $v_3(u)\ge2$, jadi $9\mid u$; ini merupakan sumber eksplisit faktor $9$ pada cabang primitif tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji pola keterbagian, ambil $u=9,v=1$: $u^2+3v^2=81+3=84=3\cdot28$, yang habis dibagi $3$ tetapi tidak oleh $9$. Hasil kali $2u(u^2+3v^2)=18\cdot84=1512$ memiliki $v_3(1512)=4$, sebab $1512=3^4\cdot56$; hitungan eksak ini memperlihatkan bahwa valuasi faktor-faktor perlu diperiksa, bukan ditebak dari satu faktor saja.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini memberi syarat keterbagian pada cabang yang memenuhi asumsi koprima, tetapi belum membangun solusi lebih kecil atau menyelesaikan turun-tak-hingga.</p>
  <h4>Keterkaitan</h4><p>Peran faktor $9$ dalam pemilihan variabel yang lebih kaya akan diterangkan secara konseptual melalui norm Eisenstein pada Subbab F. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $9\mid n$ hanya dari $3\mid n$ adalah keliru; di sini $9\mid u$ diperoleh dengan menggabungkan valuasi kubik, koprima, dan bentuk faktor norm.</p>
  </details>

  <details>
  <summary><h3>F. Jembatan ke teori bilangan Bulat Eisenstein secara konseptual</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan faktor kuadrat $u^2+3v^2$ dengan norma pada bilangan Eisenstein tanpa mengembangkan faktorisasi unik secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan alasan struktural bahwa persamaan kubik tersebut secara alami mengarah ke aritmetika bilangan kompleks khusus.</p>
  <h4>Poin bahasan</h4><p>Bilangan Eisenstein berbentuk $a+b\omega$, dengan $\omega^2+\omega+1=0$; normanya adalah $N(a+b\omega)=a^2-ab+b^2$. Bentuk $u^2+3v^2$ berhubungan dengan norma melalui $N(u+v(1+2\omega))=u^2+3v^2$, karena $1+2\omega$ mempunyai norma $3$ dan jejak nol. Hubungan norma memberi bahasa untuk mempelajari pemfaktoran kubik serta faktor-faktor yang terkait dengan prima $3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol $\omega$ menyatakan akar kompleks primitif persamaan $\omega^2+\omega+1=0$, sehingga $\omega^3=1$ dan $\omega\ne1$. Himpunan bilangan Eisenstein adalah $\mathbb Z[\omega]=\{a+b\omega:a,b\in\mathbb Z\}$, dengan norma tak negatif $N(\alpha)=\alpha\overline{\alpha}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\alpha=a+b\omega$, konjugatnya $\overline{\alpha}=a+b\omega^2$, dan perkalian memberi $N(\alpha)=a^2-ab+b^2$. Karena $\omega+\omega^2=-1$, unsur $1+2\omega$ memiliki norma $1-2+4=3$; mengganti $a=u,b=v$ pada $u+v(1+2\omega)$ menghasilkan norma $u^2+3v^2$. Langkah konseptual berikutnya adalah memfaktorkan jumlah kubus di $\mathbb Z[\omega]$ dan menilai apakah faktor-faktornya koprima, dengan perhatian khusus pada unsur yang terkait dengan $3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u=2,v=1$, unsur terkait ialah $2+(1)(1+2\omega)=3+2\omega$. Normanya tepat $N(3+2\omega)=3^2-(3)(2)+2^2=9-6+4=7$, sama dengan $u^2+3v^2=4+3=7$. Ini memverifikasi hubungan norma secara eksak, bukan membuktikan bahwa $7$ menghasilkan solusi persamaan Fermat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memberi motivasi dan identitas norma; sifat domain faktorisasi unik serta pembuktian turun-tak-hingga berada di luar batas bab.</p>
  <h4>Keterkaitan</h4><p>Jembatan ini mengembangkan identitas Subbab C dan mengarahkan pembaca ke pembahasan lanjutan tentang faktorisasi jumlah kubus di $\mathbb Z[\omega]$. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Menyamakan norma dengan nilai unsur kompleks itu sendiri adalah keliru; norma merupakan bilangan bulat hasil kali unsur dengan konjugatnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bukti Euler Ringan via Faktorisasi a² + 3b²</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun perangkat faktorisasi untuk bentuk kuadrat $a^2+3b^2$ dan menunjukkan bagaimana perangkat itu dapat mendukung penurunan dalam persamaan Diophantine. Uraian ini bukan bukti lengkap teorema Fermat: faktorisasi norma saja tidak membenarkan faktorisasi unik, dan langkah penurunan harus disertai hipotesis serta pemeriksaan keterbagian.</p>

  <details>
  <summary><h3>A. Identitas perkalian norma pada bentuk a² + 3b²</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan identitas perkalian yang menjadi dasar penggunaan bentuk $a^2+3b^2$ dalam manipulasi persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa hasil kali dua nilai bentuk $a^2+3b^2$ kembali dapat ditulis sebagai nilai bentuk yang sama.</p>
  <h4>Poin bahasan</h4><p>Dengan menganggap $a+b\sqrt{-3}$ sebagai bilangan kompleks, normanya adalah $N(a+b\sqrt{-3})=a^2+3b^2$. Norma bersifat multiplikatif, sehingga perkalian dua bilangan seperti itu menghasilkan identitas jumlah kuadrat berbobot. Identitas ini menyediakan alat aljabar yang berguna, tetapi tidak dengan sendirinya menyatakan bahwa setiap faktorisasi bilangan bulat dapat dipilih secara unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a,b\in\mathbb Z$, tulis $Q(a,b)=a^2+3b^2$ dan $N(a+b\sqrt{-3})=Q(a,b)$. Koefisien $\sqrt{-3}$ ditulis sebagai bilangan bulat; pembahasan ini tidak mengidentifikasi seluruh bilangan bulat aljabar pada medan tersebut dengan bentuk ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan $(a+b\sqrt{-3})(c+d\sqrt{-3})=(ac-3bd)+(ad+bc)\sqrt{-3}$. Dengan mengambil norma, diperoleh $Q(a,b)Q(c,d)=Q(ac-3bd,\,ad+bc)$. Untuk memeriksa tanda, kembangkan ruas kanan: suku silang saling menghapus dan tersisa $(a^2+3b^2)(c^2+3d^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $(a,b)=(2,1)$ dan $(c,d)=(1,2)$; nilai normanya berturut-turut $7$ dan $13$, sehingga hasil kali harus $91$. Pasangan hasilnya adalah $(ac-3bd,ad+bc)=(-4,5)$, dan $Q(-4,5)=16+75=91$ tepat. Latihan: terapkan rumus pada $(1,1)$ dan $(2,0)$; hasilnya $Q(2,2)=16=4\cdot4$.</p>
  <h4>Batas Cakupan</h4><p>Identitas ini membuktikan penutupan terhadap perkalian nilai $Q$, bukan keberadaan faktorisasi unik atau representasi untuk setiap bilangan.</p>
  <h4>Keterkaitan</h4><p>Identitas ini menjadi dasar kongruensi dan analisis faktor ganjil pada Subbab B serta parametrik pangkat tiga pada Subbab C. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menukar $ad+bc$ dengan $ad-bc$; gunakan perkalian langsung dengan $\sqrt{-3}$ untuk memastikan tandanya.</p>
  </details>

  <details>
  <summary><h3>B. Pembagian ber-sisa terkecil untuk faktor ganjil dari a² + 3b²</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pembagian modulo faktor prima ganjil untuk membatasi faktor yang mungkin muncul dalam $a^2+3b^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan syarat kongruensi yang perlu dipenuhi faktor prima ganjil ketika membagi suatu nilai $Q(a,b)$.</p>
  <h4>Poin bahasan</h4><p>Jika prima ganjil $p\ne3$ membagi $a^2+3b^2$ dan $p\nmid b$, maka $a b^{-1}$ modulo $p$ merupakan akar dari $x^2\equiv-3\pmod p$. Syarat ini mengaitkan keterbagian dengan residu kuadrat, tetapi tidak otomatis membuktikan bahwa $p$ membagi suatu nilai tertentu dalam bentuk yang lebih kuat. Kasus $p\mid b$ harus dipisahkan: dari persamaan modulo $p$ juga diperoleh $p\mid a$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $x\equiv y\pmod p$ berarti $p$ membagi $x-y$, dan $b^{-1}$ adalah invers perkalian modulo $p$ yang ada jika $p\nmid b$. Simbol $\left(\frac{-3}{p}\right)$ menyatakan simbol Legendre; nilainya $1$ tepat ketika $-3$ merupakan residu kuadrat tak nol modulo $p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dari $a^2+3b^2\equiv0\pmod p$. Jika $p\nmid b$, kalikan dengan $b^{-2}$ untuk memperoleh $(ab^{-1})^2\equiv-3\pmod p$, sehingga $\left(\frac{-3}{p}\right)=1$. Untuk prima $p\ne3$, hukum resiprositas kuadrat memberi syarat perlu $p\equiv1\pmod3$; syarat ini tidak menggantikan pemeriksaan faktor per faktor dalam suatu bilangan tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=7$, pasangan $(a,b)=(2,1)$ memberi $Q(2,1)=7$ dan $2^2\equiv-3\pmod7$, sebab $4\equiv4\pmod7$. Prima tersebut memenuhi $7\equiv1\pmod3$. Sebaliknya, jika $p=5$ dan $p\nmid b$, persamaan $a^2\equiv-3b^2\pmod5$ menuntut kuadrat tak nol bernilai $2$ modulo $5$, padahal residu kuadrat tak nol hanya $1$ dan $4$; jadi kasus itu mustahil.</p>
  <h4>Batas Cakupan</h4><p>Syarat kongruensi di sini bersifat perlu dan tidak menyatakan bahwa setiap faktor atau setiap bilangan yang memenuhi syarat memiliki representasi tertentu.</p>
  <h4>Keterkaitan</h4><p>Hasil ini membantu mengendalikan faktor pada $Q(a,b)$ sebelum bentuk pangkat tiga di Subbab C digunakan. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membagi dengan $b$ modulo $p$ tanpa memeriksa $p\nmid b$; jika $p\mid b$, analisis harus kembali ke persamaan awal.</p>
  </details>

  <details>
  <summary><h3>C. Kapan bilangan bulat bentuk a² + 3b² menghasilkan pangkat tiga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan parametrik hasil pangkat tiga yang dapat diverifikasi langsung dan menegaskan bahwa parametrik tersebut tidak otomatis mencakup semua solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana mengonstruksi nilai $a^2+3b^2$ yang merupakan kubus sempurna menggunakan identitas norma.</p>
  <h4>Poin bahasan</h4><p>Untuk bilangan bulat $u,v$, pengembangan kubus $(u+v\sqrt{-3})^3$ menghasilkan dua koefisien bulat yang terikat oleh norma. Norma hasil kubus adalah kubus dari norma semula, sehingga muncul keluarga solusi eksplisit bagi $a^2+3b^2=c^3$. Pernyataan ini membuktikan bahwa keluarga tersebut menghasilkan solusi; untuk menyatakan bahwa semua solusi berasal dari keluarga itu diperlukan argumen tambahan mengenai faktor, satuan, paritas, dan kemungkinan faktor bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam rumus berikut, tetapkan $A=u(u^2-9v^2)$, $B=3v(u^2-v^2)$, dan $C=u^2+3v^2$. Semua besaran itu bilangan bulat, dan $C\ge0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengembangan langsung memberi $(u+v\sqrt{-3})^3=A+B\sqrt{-3}$. Dengan mengambil norma, diperoleh $A^2+3B^2=(u^2+3v^2)^3=C^3$. Untuk menerapkan rumus, pilih $u,v$, hitung $A,B,C$, lalu verifikasi persamaan; apabila hendak membalik langkah tersebut dari solusi sembarang, buktikan terlebih dahulu hipotesis faktorisasi yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih $u=2$ dan $v=1$. Maka $A=2(4-9)=-10$, $B=3(4-1)=9$, dan $C=4+3=7$; hasil akhirnya terverifikasi secara eksak karena $(-10)^2+3(9)^2=100+243=343=7^3$. Latihan: untuk $u=1,v=0$, rumus memberi $(A,B,C)=(1,0,1)$ dan $1^2+3\cdot0^2=1^3$.</p>
  <h4>Batas Cakupan</h4><p>Parametrik ini memberikan keluarga kubus yang sah, tetapi belum merupakan klasifikasi semua solusi persamaan $a^2+3b^2=c^3$.</p>
  <h4>Keterkaitan</h4><p>Parametrik pada subbab ini menjadi sumber pasangan calon untuk langkah penurunan yang dibahas pada Subbab D. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menulis koefisien $\sqrt{-3}$ sebagai $3v(u^2-3v^2)$; pengembangan kubus yang benar memberi $3v(u^2-v^2)$.</p>
  </details>

  <details>
  <summary><h3>D. Konstruksi solusi lebih kecil dari pasangan (u, v) baru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana parameter dapat memberi kandidat solusi yang lebih kecil, sambil membedakan contoh numerik dari bukti penurunan umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pemeriksaan ukuran yang diperlukan agar konstruksi parameter benar-benar menjadi langkah turun dalam argumen kontradiksi.</p>
  <h4>Poin bahasan</h4><p>Dalam metode turun tak hingga, “lebih kecil” harus merujuk pada besaran bulat positif yang telah ditetapkan, misalnya $C$ atau salah satu koordinat solusi, bukan sekadar tampilan pasangan parameter. Dari Subbab C, nilai $C=u^2+3v^2$ dapat dibandingkan dengan $|u|$ dan $|v|$, tetapi perbandingan itu saja tidak menunjukkan bahwa solusi baru memenuhi persamaan Diophantine awal. Untuk memperoleh penurunan yang sah, konstruksi harus mempertahankan syarat persamaan, kepositifan, dan keterbagian yang digunakan pada langkah sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan ukuran parameter $H(u,v)=u^2+3v^2$ dan ukuran koordinat $M(u,v)=\max(|u|,|v|)$. Jika $(u,v)\ne(0,0)$, maka $H(u,v)>0$ dan $H(u,v)\ge M(u,v)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh pasangan baru $(u,v)$ dari suatu solusi, hitung $H(u,v)$ dan bandingkan dengan ukuran $N$ dari solusi asal. Langkah turun baru terbukti jika $0<H(u,v)<N$ serta pasangan itu memenuhi kembali semua hipotesis yang diperlukan untuk mengulangi konstruksi. Jika salah satu syarat gagal, identitas aljabar tetap benar, tetapi tidak menghasilkan kontradiksi melalui turun tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh $u=2,v=1$ di Subbab C, diperoleh $H=2^2+3(1)^2=7$ dan $M=2$, sehingga $H>M$ dan parameternya berukuran hingga serta bukan pasangan nol. Contoh ini memverifikasi ketaksamaan ukuran parameter, bukan penurunan dari persamaan lain. Latihan: untuk $(u,v)=(1,1)$, nilai eksaknya $H=4$ dan $M=1$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyediakan konstruksi universal yang menurunkan setiap solusi persamaan Fermat, melainkan daftar syarat yang wajib dibuktikan pada konstruksi tertentu.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ukuran ini menghubungkan parametrik Subbab C dengan penilaian batas metode pada Subbab E. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut pasangan parameter lebih kecil tanpa menetapkan ukuran dan membuktikan bahwa solusi baru tetap memenuhi seluruh hipotesis.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan arsitektur bukti Euler dan batas pendekatan elementer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum rangkaian identitas, kongruensi, parametrik, dan penurunan sebagai kerangka pembuktian, bukan sebagai pengganti celah logis di antara tahap-tahapnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan peran setiap alat dan menetapkan batas klaim yang dapat disimpulkan dari perhitungan elementer bab ini.</p>
  <h4>Poin bahasan</h4><p>Arsitektur dasarnya dimulai dengan mengenali $a^2+3b^2$ sebagai norma, memakai identitas perkalian, lalu membatasi faktor prima melalui kongruensi. Jika suatu nilai merupakan kubus, pengembangan kubus memberikan keluarga parametrik; untuk memperoleh hasil yang lebih kuat, perlu dibuktikan bahwa solusi sembarang dapat dibawa ke bentuk itu dan bahwa parameter yang muncul menghasilkan solusi lebih kecil. Tanpa dua langkah terakhir, rangkaian tersebut adalah perangkat pembuktian yang menjanjikan, bukan bukti lengkap teorema Fermat atau klasifikasi umum solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebut argumen sebagai penurunan tak hingga hanya jika setiap solusi positif yang diasumsikan ada menghasilkan solusi positif lain dengan ukuran bilangan bulat yang strictly lebih kecil, sehingga proses berulang bertentangan dengan prinsip urutan baik bilangan bulat positif. Dalam teks ini, ukuran harus dinyatakan secara eksplisit pada setiap penggunaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemeriksaan yang aman ialah: verifikasi identitas norma; pisahkan kasus faktor prima yang membagi salah satu koordinat; catat kesimpulan kongruensi beserta hipotesisnya; lalu buktikan syarat faktorisasi yang diperlukan sebelum menyamakan suatu elemen dengan kubus. Terakhir, tunjukkan bahwa konstruksi memberi solusi positif dengan ukuran lebih kecil. Kegagalan membuktikan satu mata rantai menghalangi kesimpulan kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi dari bab ini ialah $Q(2,1)=7$ dan hasil identitas pada Subbab A, $Q(-4,5)=91=7\cdot13$. Contoh kubus ialah $Q(-10,9)=343=7^3$, diperoleh dari $(u,v)=(2,1)$. Ketiga hitungan menguji identitas dan parametrik, tetapi tidak membuktikan bahwa semua kubus dalam bentuk $Q(a,b)$ mesti muncul melalui parameter tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak mengklaim pembuktian lengkap teorema Fermat atau keunikan faktorisasi dalam gelanggang bilangan bulat aljabar yang terkait.</p>
  <h4>Keterkaitan</h4><p>Untuk konteks metode turun tak hingga, bab ini perlu dibaca bersama bab sebelumnya tentang prinsip urutan baik dan bab lanjutan yang membuktikan hipotesis faktorisasi secara lengkap. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap norma multiplikatif berarti gelanggangnya memiliki faktorisasi unik; keduanya adalah sifat berbeda dan yang kedua memerlukan pembuktian tersendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Persamaan Diophantine Eksponensial Elementer</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara elementer untuk menguji dan membatasi solusi bilangan bulat pada persamaan yang memuat pangkat, dengan kongruensi, valuasi prima, faktorisasi, dan perbandingan pertumbuhan. Cakupannya dibatasi pada teknik awal serta contoh terpilih; bab ini tidak mengklaim klasifikasi umum bagi persamaan eksponensial atau membahas metode turun-tak-hingga secara mendalam.</p>

  <details>
  <summary><h3>A. Persamaan eksponensial dasar berbasis kongruensi modular</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan residu dan pola periodik modulo bilangan kecil untuk menyaring eksponen atau menunjukkan bahwa suatu persamaan tidak mempunyai solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan eksponensial menjadi syarat kongruensi yang mudah diperiksa dan memakai syarat tersebut untuk membatasi calon solusi bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Pangkat suatu bilangan yang relatif prima terhadap modulus berulang secara periodik; periode dapat dicari dengan menghitung residu berturut-turut atau menggunakan orde perkalian. Pemilihan modulus perlu mengikuti bentuk persamaan: modulo 2 atau 4 dapat menguji paritas, sedangkan modulo 3, 5, atau 8 sering memperlihatkan residu yang mustahil. Satu kongruensi biasanya memberi syarat perlu, bukan bukti bahwa setiap eksponen yang lolos menghasilkan solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $u\equiv v\pmod m$ berarti $m$ membagi $u-v$, dengan $m$ bilangan bulat positif. Jika $\gcd(a,m)=1$, residu $a^n\bmod m$ berulang, dan periode terkecilnya disebut orde perkalian $a$ modulo $m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji $a^x\equiv r\pmod m$, hitung satu periode residu $a^0,a^1,\ldots\bmod m$, lalu cocokkan posisi residu $r$ dengan kelas eksponen yang mungkin. Untuk persamaan seperti $a^x+b^y=c$, reduksi kedua pangkat modulo modulus yang sama dan gabungkan syaratnya, termasuk syarat paritas. Jika residu ruas kiri tidak pernah sama dengan residu ruas kanan, persamaan tidak memiliki solusi pada domain yang diuji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena $2^1,2^2,2^3\equiv2,4,1\pmod7$, pola berulang setiap tiga pangkat, sehingga $2^x\equiv1\pmod7$ tepat ketika $x\equiv0\pmod3$. Untuk persamaan $2^x+1=3^y$ dengan $x,y\ge1$, reduksi modulo $3$ mengharuskan $x$ ganjil; pasangan $(x,y)=(1,1)$ memang memenuhi $2+1=3$, tetapi syarat ganjil itu sendiri tidak membuktikan bahwa pasangan tersebut satu-satunya solusi.</p>
  <h4>Batas Cakupan</h4><p>Kongruensi pada subbab ini dipakai sebagai penyaring atau pembuktian kemustahilan, bukan sebagai metode tunggal untuk mengklasifikasi semua solusi.</p>
  <h4>Keterkaitan</h4><p>Teknik ini menjadi tahap penyaringan awal sebelum valuasi pada subbab B dan pemisahan kasus pada subbab E. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap satu syarat kongruensi cukup untuk membuktikan solusi; koreksinya adalah menguji kembali kandidat dalam persamaan asal dan membuktikan kelengkapannya secara terpisah.</p>
  </details>

  <details>
  <summary><h3>B. Penerapan Lifting-the-Exponent (LTE) versi intuitif ringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengenalkan valuasi prima dan pola LTE untuk menghitung banyaknya faktor prima tertentu pada selisih atau jumlah pangkat dalam kondisi yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai valuasi prima untuk memperoleh informasi eksponen yang lebih tajam daripada sekadar mengetahui bahwa suatu bilangan habis dibagi prima tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk prima $p$, $v_p(N)$ adalah pangkat terbesar $e$ sehingga $p^e\mid N$; misalnya $v_3(63)=2$ karena $63=3^2\cdot7$. Bentuk LTE yang berguna ialah $v_p(a^n-b^n)=v_p(a-b)+v_p(n)$ apabila $p$ prima ganjil, $p\mid(a-b)$, $p\nmid ab$, dan syarat-syarat tersebut dipenuhi. Rumus ini menghitung valuasi, bukan nilai penuh dari selisih, dan tidak boleh diterapkan tanpa memeriksa hipotesisnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat tak nol $N$, $v_p(N)$ menyatakan valuasi $p$-adik, dan $v_p(uv)=v_p(u)+v_p(v)$. Pada rumus LTE, $a,b,n$ adalah bilangan bulat positif dengan $n\ge1$, kecuali dinyatakan lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dahulu bahwa $p$ membagi $a-b$ tetapi tidak membagi $ab$, kemudian cocokkan bentuk selisih dengan $a^n-b^n$. Jika $p$ ganjil dan hipotesis terpenuhi, gunakan $v_p(a^n-b^n)=v_p(a-b)+v_p(n)$ untuk memperoleh syarat pada $n$ atau pada pangkat prima di ruas lain. Untuk bentuk jumlah atau prima $p=2$, syarat dan rumus berbeda; jangan menyalin rumus selisih secara otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $a=4$, $b=1$, $p=3$, dan $n=3$; karena $3\mid(4-1)$ serta $3\nmid4\cdot1$, LTE memberi $v_3(4^3-1)=v_3(3)+v_3(3)=2$. Pemeriksaan langsung menghasilkan $4^3-1=63=3^2\cdot7$, sehingga valuasi yang diperoleh tepat $2$; nilai $63$ sendiri bukan pangkat tiga murni karena masih memiliki faktor $7$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memakai bentuk LTE selisih untuk prima ganjil dengan hipotesis eksplisit dan tidak membahas seluruh varian LTE.</p>
  <h4>Keterkaitan</h4><p>Valuasi dapat melengkapi kongruensi pada subbab A ketika persamaan memaksa pembagian oleh prima dengan pangkat tinggi. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah menerapkan LTE saat $p\mid ab$ atau mengira valuasi menentukan bilangan sepenuhnya; koreksinya adalah memeriksa hipotesis dan memisahkan informasi faktor prima dari faktor lainnya.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan berbentuk aˣ - bʸ = c dengan faktorisasi aljabar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memanfaatkan identitas selisih pangkat ketika eksponen atau basis memiliki struktur yang memungkinkan persamaan difaktorkan menjadi faktor-faktor bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan selisih pangkat menjadi hubungan antar faktor untuk memperoleh pembatasan, paritas, atau kandidat solusi yang dapat diperiksa langsung.</p>
  <h4>Poin bahasan</h4><p>Jika eksponen sama, $a^n-b^n$ dapat difaktorkan sebagai $(a-b)(a^{n-1}+a^{n-2}b+\cdots+b^{n-1})$. Jika pangkatnya genap, selisih kuadrat memberi $A^2-B^2=(A-B)(A+B)$; untuk eksponen ganjil juga tersedia faktorisasi selisih pangkat ganjil. Faktor-faktor itu harus dianalisis bersama, sebab nilai kecil pada satu faktor dapat sangat membatasi faktor lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam persamaan $a^x-b^y=c$, biasanya $a,b$ adalah bilangan bulat positif tetap dan $x,y$ bilangan bulat taknegatif atau positif sesuai domain yang ditentukan. Faktorisasi di atas berlaku pada bilangan bulat dan tidak mengubah persamaan selama faktor yang digunakan tepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $x=y$, apakah salah satu eksponen genap, atau apakah kedua pangkat dapat ditulis sebagai kuadrat atau pangkat sejenis. Terapkan identitas faktorisasi, lalu gunakan bahwa setiap faktor bulat harus membagi $c$; jika $c$ tetap, jumlah kemungkinan pasangan faktor biasanya terbatas. Akhiri dengan substitusi kandidat ke persamaan asal, karena faktor yang memenuhi syarat perlu belum tentu menghasilkan solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $5^2-3^2=16$ difaktorkan menjadi $(5-3)(5+3)=2\cdot8=16$, sehingga kesamaan terverifikasi tepat. Sebagai latihan, faktorkan $3^2-2^3=1$ dengan menulisnya sebagai selisih kuadrat $9-8$; hasilnya $(3-\sqrt8)(3+\sqrt8)$ bukan faktorisasi bilangan bulat, sehingga contoh itu menunjukkan bahwa bentuk berpangkat tidak selalu memberi faktor bulat yang berguna.</p>
  <h4>Batas Cakupan</h4><p>Faktorisasi dibahas sebagai alat untuk bentuk yang mempunyai identitas aljabar langsung, bukan sebagai jaminan bahwa setiap persamaan $a^x-b^y=c$ dapat diselesaikan dengan pemfaktoran.</p>
  <h4>Keterkaitan</h4><p>Faktorisasi menghasilkan faktor yang dapat diuji melalui kongruensi pada subbab A atau valuasi pada subbab B. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan selisih pangkat dengan selisih kuadrat tanpa memastikan eksponennya genap; koreksinya adalah menulis pangkat sebagai kuadrat terlebih dahulu dan hanya memakai identitas yang benar.</p>
  </details>

  <details>
  <summary><h3>D. Pembatasan eksponen melalui perbandingan ukuran pertumbuhan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan laju pertumbuhan pangkat dengan polinom atau fungsi sederhana untuk membatasi eksponen sebelum pemeriksaan kasus lebih rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan yang memuat pangkat menjadi sejumlah kecil kandidat eksponen melalui ketaksamaan dan monotonisitas yang dapat dibuktikan.</p>
  <h4>Poin bahasan</h4><p>Untuk basis tetap $a&gt;1$, $a^n$ tumbuh eksponensial, sedangkan $n^k$ tumbuh polinomial, sehingga pada nilai cukup besar pangkat dapat melampaui polinom. Namun, pernyataan “eksponensial tumbuh lebih cepat” belum menentukan ambang yang tepat dan tidak otomatis membuktikan ketiadaan solusi kecil. Ambang perlu diturunkan dengan rasio, induksi, atau ketaksamaan konkret, kemudian semua nilai di bawahnya diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Di sini $n$ adalah bilangan bulat positif, $a&gt;1$ basis tetap, dan $k$ bilangan bulat positif. Perbandingan $a^n$ dengan $n^k$ bergantung pada nilai $n$; klaim monotonisitas harus menyebut rentang tempat klaim itu berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah $2^n=n^2$, definisikan $R_n=2^n/n^2$ dan hitung $R_{n+1}/R_n=2n^2/(n+1)^2$. Rasio ini lebih besar dari $1$ untuk $n\ge3$, sebab $2n^2-(n+1)^2=n^2-2n-1&gt;0$ pada rentang tersebut; jadi $R_n$ meningkat ketat mulai dari $n=3$. Periksa nilai awal secara terpisah, lalu gunakan monotonisitas dan nilai batas untuk menyingkirkan atau mempertahankan kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan $2^n=n^2$ untuk $n\ge1$: pemeriksaan langsung memberi kesamaan pada $n=2$ dan $n=4$. Untuk $n\ge3$, $R_n$ meningkat ketat, dengan $R_3=8/9&lt;1$ dan $R_4=1$; akibatnya tidak ada kesamaan pada $n=3$ maupun $n&gt;4$, sehingga solusi positif tepat $n=2,4$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan pertumbuhan di sini hanya digunakan setelah ambang dan monotonisitas dibuktikan, bukan sebagai pengganti pembuktian numerik atau analitik yang tepat.</p>
  <h4>Keterkaitan</h4><p>Pembatasan eksponen dapat mengurangi banyaknya kasus yang perlu diuji dengan kongruensi pada subbab A atau faktorisasi pada subbab C. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah menyimpulkan tidak ada solusi hanya dari laju pertumbuhan asimtotik; koreksinya adalah menetapkan rentang monoton, memeriksa nilai batas, dan menangani nilai kecil satu per satu.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyelesaikan persamaan eksponensial berbilang kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkai simetri, pemisahan kasus, paritas, dan valuasi sederhana dalam penyelesaian persamaan eksponensial dengan eksponen bulat positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pembuktian lengkap yang mencakup semua kemungkinan eksponen, bukan sekadar menemukan satu pasangan yang memenuhi persamaan.</p>
  <h4>Poin bahasan</h4><p>Pada persamaan simetris terhadap $x$ dan $y$, urutan dapat dinormalisasi dengan mengandaikan $x\le y$, lalu kasus kesamaan dan ketaksamaan ketat dianalisis terpisah. Faktorisasi faktor persekutuan sering memperlihatkan bahwa suatu faktor harus merupakan pangkat dua, sedangkan faktor lainnya ganjil; informasi ini dapat memaksa kondisi yang sangat ketat. Setelah kasus dibatasi, substitusi langsung memverifikasi solusi dan menghindari klaim kelengkapan yang tidak terbukti.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam latihan ini, $x,y,z\in\mathbb Z_{&gt;0}$ berarti semuanya bilangan bulat positif, dan $2^x+2^y=2^z$ adalah persamaan yang dicari solusinya. Karena ruas kiri simetris terhadap $x$ dan $y$, pertukaran kedua eksponen tidak mengubah persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan tanpa mengurangi keumuman bahwa $x\le y$, lalu faktorkan $2^x+2^y=2^x(1+2^{y-x})$. Jika $y=x$, ruas kiri menjadi $2^{x+1}$ dan persamaan memaksa $z=x+1$. Jika $y&gt;x$, maka $y-x\ge1$ sehingga $1+2^{y-x}$ adalah bilangan ganjil lebih besar dari $1$; hasil kali itu tidak mungkin sama dengan pangkat dua murni, sebab pembagi ganjilnya tidak dapat muncul pada $2^z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan prosedur tersebut, seluruh solusi positif bagi $2^x+2^y=2^z$ adalah $x=y$ dan $z=x+1$, termasuk pasangan $(x,y,z)=(3,3,4)$ yang memberi $8+8=16$. Untuk latihan, uji pasangan tak sama seperti $(2,3)$: diperoleh $4+8=12$, yang bukan pangkat dua, sesuai dengan pembuktian bahwa kasus $x\ne y$ mustahil.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membahas persamaan khusus dengan basis sama dan eksponen positif, sehingga kesimpulannya tidak otomatis berlaku untuk basis atau konstanta lain.</p>
  <h4>Keterkaitan</h4><p>Strategi kasus ini menggabungkan faktorisasi pada subbab C dengan informasi paritas dari subbab A. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah hanya menguji beberapa pasangan kecil lalu menyatakan daftar solusi lengkap; koreksinya adalah mengurutkan eksponen, menutup setiap kasus secara aljabar, dan memverifikasi solusi yang tersisa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Persamaan Catalan, Mihăilescu, dan Persamaan Tipe x² + c = yⁿ</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pangkat berurutan, beberapa persamaan Diophantine berderajat rendah, serta penggunaan kongruensi untuk menguji kemungkinan solusi. Pembahasan tidak menggantikan teori lengkap kurva eliptik atau bukti umum Teorema Mihăilescu; kesimpulan harus dibatasi pada asumsi dan kasus yang dinyatakan.</p>

  <details>
  <summary><h3>A. Mengenal konjektur Catalan tentang pangkat berurutan 8 dan 9</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan pernyataan Catalan dan statusnya sebagai teorema, dengan pasangan $8$ dan $9$ sebagai contoh pangkat sempurna berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa satu-satunya dua pangkat sempurna positif berurutan yang lebih besar dari $1$ adalah $8$ dan $9$.</p>
  <h4>Poin bahasan</h4><p>Konjektur Catalan menyatakan bahwa persamaan $a^m-b^n=1$, dengan $a,b,m,n$ bilangan bulat positif dan $m,n>1$, hanya memiliki pasangan pangkat berurutan $3^2-2^3=1$. Pernyataan ini dibuktikan oleh Preda Mihăilescu pada 2002, sehingga kini dikenal sebagai Teorema Mihăilescu; kata “konjektur” merujuk pada bentuk historisnya. Contoh $8$ dan $9$ memenuhi klaim karena $8=2^3$, $9=3^2$, dan $9-8=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pangkat sempurna adalah bilangan berbentuk $u^r$ untuk bilangan bulat $u>1$ dan eksponen $r>1$. Untuk membahas dua pangkat berurutan, tulis $a^m=b^n+1$; eksponen tidak harus sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa lebih dahulu bahwa kedua bilangan merupakan pangkat sempurna dengan basis lebih besar dari $1$, lalu bandingkan selisihnya. Identitas $3^2-2^3=1$ memverifikasi contoh tersebut secara langsung, sedangkan klaim bahwa tidak ada contoh lain memerlukan Teorema Mihăilescu dan bukan sekadar pemeriksaan beberapa eksponen. Dalam soal terbatas, pencarian eksponen dapat dibatasi dengan batas numerik yang dinyatakan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: $2^3=8$ dan $3^2=9$, sehingga $3^2-2^3=9-8=1$; hasil akhirnya tepat $1$. Latihan: verifikasi apakah $4^2$ dan $5^2$ merupakan pangkat berurutan; hasilnya $25-16=9$, jadi selisihnya bukan $1$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menyatakan hasil umum Teorema Mihăilescu, tetapi tidak menyajikan bukti lengkapnya.</p>
  <h4>Keterkaitan</h4><p>Gagasan membandingkan pangkat sempurna ini menjadi latar bagi persamaan berderajat rendah pada Subbab B. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut $8$ dan $9$ sebagai satu-satunya pangkat sempurna berurutan tanpa syarat; teorema membatasi klaim pada pangkat lebih besar dari $1$.</p>
  </details>

  <details>
  <summary><h3>B. Analisis kasus ringan x² - y³ = ±1 atau pangkat rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan faktorisasi, paritas, dan pemeriksaan nilai kecil untuk menelaah persamaan $x^2-y^3=\pm1$ tanpa menganggap pemeriksaan terbatas sebagai bukti umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemeriksaan aljabar dan kongruensi dasar pada kasus konkret dengan eksponen rendah.</p>
  <h4>Poin bahasan</h4><p>Untuk $x^2-y^3=1$, persamaan setara dengan $x^2=y^3+1$; selisih kuadrat dapat difaktorkan sebagai $(x-1)(x+1)$, tetapi bentuk itu tidak otomatis memfaktorkan suku kubik. Jika $y$ genap, maka $y^3$ genap dan persamaan menentukan paritas $x$; jika $y$ ganjil, paritas kedua suku perlu diperiksa terpisah. Kongruensi modulo bilangan kecil dapat menyingkirkan kelas residu tertentu, tetapi kelas yang tersisa belum tentu menghasilkan solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Di sini $x,y$ adalah bilangan bulat, kecuali jika dinyatakan positif; tanda $\pm1$ berarti memeriksa dua persamaan terpisah. Kongruensi $r\equiv s\pmod q$ menyatakan bahwa $q$ membagi $r-s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan menguji paritas dan mereduksi kedua ruas modulo $2$, $4$ atau $8$, sesuai pangkat yang muncul. Setelah itu, gunakan faktorisasi yang sah, misalnya $x^2-1=(x-1)(x+1)$, dan periksa nilai kecil secara eksak. Catat apakah hasilnya hanya menyingkirkan residu atau benar-benar membuktikan ketidakmungkinan untuk semua bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $x=3$ dan $y=2$, diperoleh $x^2-y^3=9-8=1$, sehingga $(3,2)$ adalah solusi eksak untuk tanda positif. Latihan: uji $x=1,y=2$; hasilnya $1-8=-7$, jadi pasangan itu bukan solusi bagi salah satu persamaan bertanda $\pm1$.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan paritas, kongruensi, dan sejumlah nilai kecil di sini tidak membuktikan klasifikasi lengkap semua solusi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghubungkan pangkat berurutan pada Subbab A dengan bentuk kubik yang akan muncul dalam persamaan Mordell di Subbab C. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap tidak ditemukannya solusi pada rentang uji terbatas sebagai bukti bahwa solusi tidak ada; bukti umum memerlukan argumen tambahan.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Mordell sederhana: y² = x³ + k dengan kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan persamaan Mordell dan memperagakan cara memakai residu kuadrat serta kubik untuk menguji nilai parameter $k$ tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pengujian kongruensi yang sah untuk persamaan $y^2=x^3+k$ dan memahami batas kesimpulannya.</p>
  <h4>Poin bahasan</h4><p>Persamaan Mordell berbentuk $y^2=x^3+k$, dengan $k$ bilangan bulat tetap; solusi yang dicari biasanya bilangan bulat $(x,y)$. Modulo $q$, nilai $y^2$ harus termasuk residu kuadrat modulo $q$, sedangkan $x^3+k$ harus sesuai dengan salah satu nilai yang mungkin bagi kubik. Jika tidak ada residu yang cocok, tidak ada solusi bilangan bulat; jika ada, pengujian itu hanya mempertahankan kemungkinan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk modulus prima $p$, residu kuadrat adalah kelas yang berbentuk $t^2\bmod p$, dan residu kubik berbentuk $s^3\bmod p$. Parameter $k$ tetap sepanjang satu persamaan, sedangkan $x$ dan $y$ dicari dalam bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar himpunan residu kuadrat dan kubik modulo $p$, lalu uji apakah $x^3+k$ dapat berada dalam himpunan residu kuadrat. Ulangi dengan modulus lain jika pengujian pertama tidak menyingkirkan semua kelas. Sebagai verifikasi konkret, untuk $k=2$ pasangan $x=-1,y=1$ memenuhi $y^2=x^3+2$, sebab $1=(-1)^3+2$; karena itu persamaan tersebut jelas tidak dapat dinyatakan tanpa solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $k=1$, $x=2$, dan $y=3$: diperoleh $y^2=9$ serta $x^3+k=8+1=9$, sehingga $(2,3)$ adalah solusi eksak. Latihan: uji pasangan $(1,2)$ untuk $k=7$; ruas kiri $4$ dan ruas kanan $8$, jadi pasangan itu bukan solusi, meskipun hal tersebut belum membuktikan bahwa persamaan untuk $k=7$ tidak memiliki solusi lain.</p>
  <h4>Batas Cakupan</h4><p>Satu kongruensi yang masih memungkinkan residu cocok tidak memberikan bukti keberadaan solusi atau klasifikasi lengkap solusi.</p>
  <h4>Keterkaitan</h4><p>Penggunaan residu kuadrat dan kubik menjadi dasar latihan eliminasi pada Subbab E. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan ada solusi hanya karena kongruensinya cocok; kecocokan modulo $p$ hanya syarat perlu, bukan syarat cukup.</p>
  </details>

  <details>
  <summary><h3>D. Batasan metode turun-tak-hingga pada kurva eliptik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menempatkan metode turun-tak-hingga sebagai alat pembuktian yang memerlukan konstruksi penurunan eksplisit, bukan sebagai prosedur otomatis untuk setiap persamaan eliptik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat logis yang harus dipenuhi agar argumen turun-tak-hingga benar-benar membuktikan tidak adanya solusi.</p>
  <h4>Poin bahasan</h4><p>Dalam argumen klasik, diasumsikan ada solusi bilangan bulat positif dan dipilih solusi yang minimal menurut ukuran yang jelas, misalnya nilai positif terkecil dari besaran tertentu. Dari solusi itu harus dibangun solusi lain bagi persamaan terkait dengan ukuran yang lebih kecil, sambil memastikan bahwa solusi baru tetap berada dalam domain yang diizinkan. Pada kurva eliptik, penurunan semacam itu tidak selalu tersedia; penentuan titik rasional atau integral dapat memerlukan alat tambahan dan pembuktian yang lebih mendalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva eliptik dalam bentuk sederhana dapat ditulis $Y^2=X^3+aX+b$ dengan syarat nonsingular yang sesuai. “Turun” berarti menghasilkan objek baru yang memenuhi syarat masalah tetapi memiliki ukuran positif lebih kecil daripada objek minimal yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih ukuran bilangan bulat positif yang terdefinisi dan tunjukkan bahwa setiap solusi yang diasumsikan ada menghasilkan solusi lain dengan ukuran lebih kecil. Pastikan pula bahwa konstruksi mempertahankan integritas, tanda, dan syarat relatif prima yang dipakai dalam pembuktian. Jika salah satu mata rantai itu tidak dibuktikan, tidak terjadi kontradiksi minimalitas dan argumen belum selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi: $y^2=x^3+1$ memiliki solusi $(x,y)=(0,1)$ karena $1=0^3+1$; untuk domain bilangan bulat yang mengizinkan nol, klaim bahwa persamaan ini tidak memiliki solusi langsung gugur. Latihan: periksa $(x,y)=(2,3)$ untuk persamaan $y^2=x^3+1$; kedua ruas bernilai $9$, sehingga hasil akhirnya adalah solusi eksak.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan klasifikasi titik rasional atau integral pada kurva eliptik tertentu.</p>
  <h4>Keterkaitan</h4><p>Pengujian kongruensi pada Subbab C dapat menjadi tahap awal, tetapi tidak menggantikan konstruksi penurunan yang dibutuhkan untuk bukti global. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut argumen sebagai turun-tak-hingga tanpa menunjukkan solusi baru yang lebih kecil dan tetap memenuhi semua syarat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji tidak adanya solusi untuk nilai k tertentu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penyusunan pembuktian ketidakadaan solusi melalui residu modulo yang benar-benar menyingkirkan semua kemungkinan untuk nilai $k$ yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan uji kongruensi yang membuktikan tidak adanya solusi dari uji yang hanya gagal menemukan solusi.</p>
  <h4>Poin bahasan</h4><p>Untuk membuktikan bahwa $y^2=x^3+k$ tidak memiliki solusi bulat, pilih modulus $q$ dan tunjukkan bahwa tidak ada residu $x\bmod q$ yang membuat $x^3+k$ menjadi residu kuadrat modulo $q$. Karena setiap solusi bulat harus menghasilkan solusi kongruensi, ketidakmungkinan modulo $q$ membuktikan ketidakadaan solusi bulat. Jika satu kelas residu cocok, uji itu tidak menyelesaikan soal; perlu modulus lain atau metode tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisikan $C_q=\{r^3\bmod q:r\in\mathbb Z\}$ sebagai himpunan residu kubik dan $S_q=\{s^2\bmod q:s\in\mathbb Z\}$ sebagai himpunan residu kuadrat. Syarat perlu bagi solusi ialah $(C_q+k)\cap S_q\ne\varnothing$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap nilai $k$ pada latihan, hitung $C_q$ dan $S_q$ secara lengkap untuk modulus kecil yang dipilih, lalu bandingkan $C_q+k$ dengan $S_q$. Jika irisan kosong, tulis kesimpulan dengan menyebut persamaan, domain bilangan bulat, dan modulus yang digunakan. Jika irisan tidak kosong, jangan menyatakan ada solusi tanpa menemukan pasangan bulat yang memenuhi persamaan secara eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan terverifikasi: ambil $k=2$ dan pasangan $x=-1,y=1$; hasilnya $y^2=1$ dan $x^3+k=-1+2=1$, maka pasangan itu merupakan solusi eksak, bukan contoh ketidakadaan solusi. Untuk latihan eliminasi, periksa kandidat $x=1,y=2$ pada persamaan yang sama: $4\ne3$, sehingga kandidat tersebut gagal; hasil ini menolak pasangan itu saja dan tidak meniadakan solusi lain.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini mengajarkan pembuktian modular hanya apabila seluruh kelas residu telah dieliminasi, bukan pencarian solusi lengkap untuk setiap nilai $k$.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan prosedur kongruensi Subbab C dan menjaga kehati-hatian pembuktian yang ditekankan pada Subbab D. (Rujukan: TUM Lecture Notes (2025).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengubah kegagalan satu pasangan uji menjadi klaim tidak ada solusi; koreksinya adalah mengeliminasi semua kelas residu atau membuktikan klaim dengan metode lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesetaraan Turun-Tak-Hingga dengan Induksi Kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana argumen turun-tak-hingga dapat ditulis ulang sebagai induksi kuat melalui prinsip elemen terkecil pada bilangan asli. Pembahasan dibatasi pada penerjemahan struktur bukti dan dua contoh persamaan sederhana, bukan pada pembuktian teorema terakhir Fermat atau klasifikasi umum persamaan Diophantine.</p>

  <details>
  <summary><h3>A. Penerjemahan mekanis bukti turun ke bukti induksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengubah konstruksi solusi yang lebih kecil menjadi kontradiksi induksi kuat dengan ukuran solusi sebagai parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur yang mengubah bukti turun-tak-hingga menjadi bukti induksi kuat tanpa mengubah inti matematis argumennya.</p>
  <h4>Poin bahasan</h4><p>Misalkan $P(n)$ menyatakan bahwa tidak ada solusi tertentu yang ukuran positif minimumnya sama dengan $n$; ukuran itu dapat berupa koordinat terbesar, jumlah koordinat, atau parameter lain yang dipastikan bilangan asli. Jika suatu solusi berukuran $n$ selalu menghasilkan solusi sejenis berukuran $m$ dengan $1\le m&lt;n$, hipotesis induksi kuat meniadakan solusi baru tersebut. Perlu pula dibuktikan bahwa ukuran selalu terdefinisi dan tidak ada kasus ukuran di bawah batas awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Induksi kuat pada $\mathbb N_{&gt;0}$ menyatakan bahwa, untuk setiap $n\ge1$, jika $P(k)$ benar bagi semua $1\le k&lt;n$, maka $P(n)$ benar, dengan kasus awal ditangani terpisah. Dalam penerjemahan turun, $n$ adalah ukuran solusi yang diasumsikan ada, sedangkan $m$ adalah ukuran solusi yang dibangun darinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan pernyataan $P(n)$ sebagai “tidak ada solusi dengan ukuran tepat $n$”, lalu periksa kasus-kasus dasar secara langsung. Untuk langkah induksi, andaikan $P(k)$ benar bagi setiap $k&lt;n$; jika ada solusi berukuran $n$, gunakan identitas atau kongruensi yang relevan untuk membangun solusi dengan ukuran $m&lt;n$. Solusi baru bertentangan dengan $P(m)$, sehingga tidak ada solusi berukuran $n$; pastikan ukuran $m$ tetap positif agar hipotesis induksi memang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Andaikan $x^2=2y^2$ untuk bilangan bulat positif $x,y$, dan ambil ukuran $n=x$. Karena $x^2$ genap, $x$ genap; tulis $x=2u$, lalu persamaan memberi $y^2=2u^2$, sehingga $y$ genap dan $u=y/2$ positif. Dari pasangan $(u,y/2)$ diperoleh solusi baru dengan koordinat pertama $u=x/2&lt;x$, yang menyalahi hipotesis induksi kuat bahwa tidak ada solusi berukuran lebih kecil. Secara numerik, jika ukuran dugaan $x=8$, konstruksi memaksa ukuran berikutnya $4$, lalu $2$, lalu $1$; hasil akhirnya tetap mustahil karena $1^2\ne2y^2$ untuk setiap bilangan bulat positif $y$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini berlaku apabila konstruksi turun benar-benar mempertahankan jenis solusi dan menghasilkan ukuran positif yang lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Gagasan ini menjadi jembatan ke prinsip elemen terkecil pada Subbab B dan digunakan kembali pada dua konversi di Subbab E. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyebut solusi baru “lebih kecil” tanpa mendefinisikan ukurannya; koreksinya adalah menetapkan fungsi ukuran dan membuktikan ketaksamaan secara eksplisit.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip elemen terkecil sebagai landasan bersama kedua metode</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa induksi kuat dan turun-tak-hingga sama-sama bertumpu pada tidak adanya rangkaian penurunan tak berujung di bilangan asli positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan prinsip elemen terkecil dengan dua bentuk penalaran yang tampak berbeda, yaitu induksi kuat dan turun-tak-hingga.</p>
  <h4>Poin bahasan</h4><p>Prinsip elemen terkecil menyatakan bahwa setiap himpunan tak kosong bilangan asli positif mempunyai anggota terkecil. Dalam bukti turun, himpunan solusi yang diasumsikan ada dipilih memiliki ukuran minimum; dalam induksi, pernyataan pada ukuran $n$ diturunkan dari kebenaran pada semua ukuran sebelumnya. Kedua cara menolak kemungkinan bahwa setiap objek yang memenuhi syarat selalu dapat diganti oleh objek sejenis yang ukurannya lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan tak kosong $S\subseteq\mathbb N_{&gt;0}$, prinsip elemen terkecil menjamin adanya $s_0\in S$ sehingga $s_0\le s$ bagi setiap $s\in S$. Ukuran solusi ditulis $\mu(\mathbf{x})\in\mathbb N_{&gt;0}$; bukti turun menghasilkan $\mu(\mathbf{x}')&lt;\mu(\mathbf{x})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam bentuk elemen terkecil, andaikan ada solusi lalu pilih solusi dengan ukuran minimum $s_0$. Jika konstruksi menghasilkan solusi baru dengan ukuran lebih kecil, berarti terdapat anggota himpunan solusi yang lebih kecil daripada $s_0$, suatu kontradiksi. Dalam bentuk induksi, pernyataan “tidak ada solusi berukuran $n$” dibuktikan untuk ukuran dasar dan kemudian untuk setiap $n$ dari semua ukuran yang lebih kecil; kedua bukti memakai urutan baik bilangan asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk persamaan $x^2=2y^2$, jika himpunan ukuran $x$ dari semua solusi positif tidak kosong, ambil ukuran terkecil $x_0$. Argumen paritas pada Subbab A menghasilkan solusi dengan ukuran $x_0/2$, sehingga $x_0/2&lt;x_0$ dan bertentangan dengan minimalitas; misalnya, dugaan ukuran minimum $x_0=6$ langsung menghasilkan ukuran $3$. Pemeriksaan numerik pada ukuran hasil itu konsisten dengan kesimpulan: persamaan $3^2=2y^2$ meminta $y^2=4{,}5$, yang bukan kuadrat bilangan bulat, dan argumen umum menutup semua ukuran, bukan hanya angka contoh.</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan bentuk ini mengandaikan ukuran mengambil nilai dalam himpunan terurut baik, seperti bilangan asli positif, bukan bilangan real positif.</p>
  <h4>Keterkaitan</h4><p>Subbab A memberi bentuk algoritmis penerjemahan, sedangkan Subbab C membahas alasan memilih salah satu bentuk dalam penulisan. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Memilih “solusi terkecil” tanpa memastikan himpunan ukuran tidak kosong dan berada di $\mathbb N_{&gt;0}$ membuat penerapan prinsip elemen terkecil tidak sah.</p>
  </details>

  <details>
  <summary><h3>C. Kapan gaya Fermat lebih komunikatif daripada induksi formal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah memilih gaya penyajian yang membuat sumber kontradiksi terlihat jelas tanpa mengorbankan ketelitian logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan narasi “ambil solusi terkecil, lalu turunkan” lebih mudah dipahami daripada menuliskan skema induksi kuat secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Gaya Fermat biasanya ringkas ketika pembaca segera melihat objek minimum yang dipilih, konstruksi solusi baru, dan ketaksamaan ukuran yang bertentangan dengan minimalitas. Gaya induksi formal lebih transparan ketika pernyataan bergantung pada banyak parameter, terdapat beberapa kasus dasar, atau penurunan perlu diulang dengan batas yang berubah. Keduanya bukan metode dengan kekuatan berbeda untuk argumen yang sama pada bilangan asli; perbedaannya terutama pada organisasi dan penekanan penjelasan (Ireland &amp; Rosen, 1990).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya Fermat di sini berarti memilih solusi berukuran minimum dari himpunan solusi positif, bukan suatu teorema terpisah. Gaya induksi kuat menuliskan eksplisit implikasi $\bigl(\forall k&lt;n,\ P(k)\bigr)\Rightarrow P(n)$ beserta kasus dasarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan gaya Fermat bila satu pemilihan minimum mengakhiri bukti dalam satu kontradiksi yang mudah diikuti. Gunakan induksi kuat bila struktur ukuran demi ukuran merupakan bagian penting dari hasil atau bila pembaca perlu mengetahui pernyataan tepat yang diwariskan. Dalam kedua gaya, nyatakan ukuran $\mu$, tunjukkan $\mu'&lt;\mu$, dan jelaskan mengapa objek hasil konstruksi tetap berada dalam kelas yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x^2=2y^2$, gaya Fermat cukup menyatakan bahwa solusi dengan $x$ minimum akan menghasilkan solusi dengan koordinat pertama $x/2$; bagi banyak pembaca, kontradiksi itu langsung terlihat. Jika ditulis formal, pernyataannya ialah $P(n)$: tidak ada solusi positif dengan $x=n$, dengan kasus $n=1$ dan langkah kuat untuk semua ukuran sebelumnya. Untuk angka konkret, dugaan solusi $(x,y)=(2,1)$ gagal karena $2^2=4\ne2$, sedangkan langkah umum membuktikan tidak ada pasangan positif apa pun; angka uji ini bukan pengganti bukti umum.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan gaya tidak membenarkan penghilangan alasan bahwa solusi baru memenuhi persamaan dan mempunyai ukuran lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Landasan logis kedua gaya dijelaskan pada Subbab B, sedangkan pengubahan bentuk secara lengkap dibahas pada Subbab A dan E. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Menganggap ungkapan “turun tak hingga” sudah membuktikan kontradiksi tanpa menyebut ketakterhinggaan penurunan dalam bilangan asli; nyatakan bahwa setiap langkah memberi ukuran positif lebih kecil sehingga proses tak dapat berlanjut selamanya.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari jebakan sirkularitas dalam perumusan hipotesis induksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti bahaya merumuskan hipotesis induksi terlalu lemah atau memasukkan kesimpulan yang sedang dibuktikan ke dalam asumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan hipotesis induksi yang cukup kuat untuk mendukung konstruksi turun, tetapi tetap bebas dari penalaran melingkar.</p>
  <h4>Poin bahasan</h4><p>Dalam induksi kuat, asumsi yang sah adalah kebenaran pernyataan yang sudah dibuktikan untuk semua ukuran lebih kecil, bukan kebenaran pernyataan pada ukuran yang sedang dibuktikan. Pernyataan $P(n)$ harus ditetapkan sebelum langkah induksi, termasuk kuantor atas variabel dan jenis solusi yang dicakup. Jika konstruksi mengubah koordinat atau mengandalkan sifat “primitif”, hipotesis perlu memuat syarat yang cukup untuk solusi hasil, dan syarat itu harus dibuktikan terpelihara.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah induksi kuat yang sah berbentuk $\left[\forall k\,(1\le k&lt;n\Rightarrow P(k))\right]\Rightarrow P(n)$. Pernyataan seperti “untuk setiap solusi, tidak ada solusi lebih kecil” tidak boleh diasumsikan sebagai hipotesis kecuali telah dibuktikan dari pernyataan terdahulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis lebih dahulu definisi $P(n)$ dan tetapkan batas bawah ukuran. Periksa setiap pemakaian hipotesis dengan mencocokkan ukuran objek baru: harus berlaku $1\le\mu'&lt;n$, sehingga tepat $P(\mu')$ yang dapat digunakan. Bila konstruksi hanya memberi $\mu'\le n$, kasus $\mu'=n$ harus ditangani tersendiri; tidak boleh diam-diam diperlakukan sebagai kasus induksi yang lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $x^2=2y^2$, pilih $P(n)$ sebagai “tidak ada solusi positif dengan koordinat pertama tepat $n$”. Dari solusi berukuran $n$, paritas memberi solusi dengan koordinat pertama $n/2$; karena $n$ genap, $1\le n/2&lt;n$, maka hipotesis boleh dipakai. Contoh konkret $n=10$ menghasilkan ukuran $5$, bukan $10$; tetapi menyatakan “tidak ada solusi berukuran lebih kecil daripada $10$” sebagai asumsi tanpa induksi sebelumnya akan menjadi sirkular dan tidak membuktikan $P(10)$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan teori induksi transfinite atau ukuran pada himpunan yang tidak terurut baik.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan kuantor dan ukuran di sini melengkapi prosedur penerjemahan Subbab A serta menghindarkan kekeliruan pada latihan Subbab E. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah memakai kasus $P(n)$ sendiri saat konstruksi belum membuktikan penurunan ketat; koreksinya adalah menunjukkan $\mu'&lt;n$ sebelum merujuk hipotesis induksi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengonversi dua bukti turun klasik ke format induksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan dua konversi lengkap untuk persamaan bentuk kuadrat, dengan pernyataan induksi, kasus dasar, dan langkah turun yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembaca menuliskan argumen turun sebagai induksi kuat pada ukuran yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Contoh pertama memakai paritas untuk meniadakan solusi $x^2=2y^2$, sedangkan contoh kedua memakai residu kuadrat modulo $3$ untuk meniadakan $x^2=3y^2$. Pada keduanya, pernyataan induksi menyatakan ketiadaan solusi dengan koordinat pertama tepat $n$; kasus dasar dan penurunan ukuran diperiksa agar tidak ada lompatan logis. Keduanya merupakan contoh klasik argumen penurunan bagi ketidakrasionalan $\sqrt2$ dan $\sqrt3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $c\in\{2,3\}$, definisikan $P_c(n)$ sebagai pernyataan bahwa tidak ada $y\in\mathbb N_{&gt;0}$ yang memenuhi $n^2=cy^2$. Ukuran adalah koordinat pertama $n$; semua solusi yang dibahas mempunyai koordinat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $c=2$, jika $n^2=2y^2$, maka $n$ genap; tulis $n=2u$, lalu $y^2=2u^2$ dan $y$ genap, sehingga $(u,y/2)$ memberi solusi dengan ukuran $u=n/2$. Untuk $c=3$, persamaan mengimplikasikan $3\mid n$, sebab residu kuadrat modulo $3$ hanya $0$ dan $1$; tulis $n=3u$, lalu $y^2=3u^2$, sehingga $3\mid y$ dan pasangan $(u,y/3)$ merupakan solusi lebih kecil. Dalam masing-masing induksi kuat, periksa kasus dasar $n=1$ secara langsung, lalu untuk $n&gt;1$ gunakan hipotesis pada ukuran positif yang lebih kecil; jika langkah memerlukan ukuran yang lebih kecil, pembagian yang diperoleh memastikan syarat itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Konversi pertama memberi rantai ukuran hipotetis $8\to4\to2\to1$ untuk persamaan dengan $c=2$; ukuran terakhir gagal karena $1^2=2y^2$ tidak mempunyai solusi bilangan bulat positif, sehingga tidak ada solusi awal. Konversi kedua, jika ukuran awal yang diuji $n=9$, memberi $u=3$ dan persamaan $y^2=27$; ini memaksa $3\mid y$, lalu solusi baru berukuran $3$, dan sekali lagi berlanjut ke ukuran lebih kecil sampai kasus dasar. Hasil eksak kedua bukti ialah tidak ada pasangan bilangan bulat positif $(x,y)$ untuk $x^2=2y^2$ maupun untuk $x^2=3y^2$; misalnya, uji $x=9$ pada persamaan kedua memberi $y^2=27$, bukan kuadrat bilangan bulat.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini hanya mencakup persamaan kuadrat sederhana dan tidak mengklaim bahwa teknik yang sama langsung menyelesaikan persamaan Fermat berderajat lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Dua konversi ini menerapkan ukuran dan hipotesis kuat dari Subbab A serta landasan elemen terkecil dari Subbab B. (Rujukan: Su et al.; Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Pada kasus $c=3$, menyimpulkan $3\mid n$ tanpa menyebut residu kuadrat modulo $3$ tidak cukup; tunjukkan bahwa $n^2\equiv0\pmod3$ memaksa $n\equiv0\pmod3$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Diagnosis Kegagalan dan Kesalahan Umum Bukti Turun</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis titik-titik rawan dalam argumen turun-tak-hingga, terutama ketika suatu konstruksi menghasilkan calon solusi baru atau ketika ukuran solusi diklaim mengecil. Pembahasan dibatasi pada pemeriksaan domain bilangan asli, ketegasan ketidaksamaan, keabsahan faktorisasi, kasus primitif dan kelipatan prima, serta audit logis; bab ini bukan bukti lengkap Teorema Terakhir Fermat.</p>

  <details>
  <summary><h3>A. Solusi baru bernilai nol atau negatif di luar bilangan asli</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa setiap objek hasil konstruksi benar-benar memenuhi syarat positif yang ditetapkan untuk solusi dalam argumen turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan identitas aljabar yang benar dari solusi Diophantine yang sah dengan menguji tanda dan domain setiap koordinat hasil konstruksi.</p>
  <h4>Poin bahasan</h4><p>Jika solusi didefinisikan sebagai tupel bilangan asli positif, keberhasilan memperoleh persamaan yang sama belum cukup: semua koordinat baru harus bilangan bulat positif. Nilai nol dapat memenuhi persamaan dalam perluasan domain ke bilangan bulat taknegatif, sedangkan nilai negatif mungkin memenuhi persamaan berpangkat genap, tetapi keduanya tidak otomatis termasuk himpunan solusi yang sedang diturunkan. Tanda harus diperiksa sebelum menyatakan bahwa konstruksi menghasilkan solusi baru atau kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Di sini $\mathbb N_{>0}=\{1,2,3,\ldots\}$ dan $\mathbb Z$ menyatakan bilangan bulat; konvensi yang memasukkan nol ke dalam $\mathbb N$ tidak digunakan tanpa penjelasan. Untuk persamaan $F(x_1,\ldots,x_k)=0$, solusi positif adalah tupel $(x_1,\ldots,x_k)\in\mathbb N_{>0}^k$ yang memenuhi persamaan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap koordinat baru $x_i'=g_i(x_1,\ldots,x_k)$, periksa berurutan bahwa $x_i'\in\mathbb Z$, lalu buktikan $x_i'>0$ dengan memakai hipotesis yang tersedia. Jika tanda tidak dapat ditentukan langsung, pisahkan kasus, misalnya $g_i=0$, $g_i>0$, dan $g_i<0$, kemudian tetapkan apakah kasus terakhir dapat diganti tanda tanpa mengubah persamaan dan tanpa merusak syarat lain. Catat secara eksplisit apakah perubahan tanda menjaga primitif, keterbagian, serta ukuran yang dipakai untuk turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan $x^2+y^2=z^2$ mempunyai tripel $(0,1,1)$ karena $0^2+1^2=1^2$, tetapi tripel itu bukan solusi positif sebab koordinat pertamanya nol. Demikian pula $(-3,4,5)$ memenuhi $(-3)^2+4^2=25=5^2$, tetapi bukan tupel positif; mengganti $-3$ dengan $3$ menghasilkan solusi positif $(3,4,5)$ karena $9+16=25$. Hasil akhirnya: ada dua tupel bilangan bulat yang memenuhi persamaan, tetapi hanya $(3,4,5)$ di antara contoh tersebut yang berada di $\mathbb N_{>0}^3$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menguji keanggotaan calon solusi dalam domain yang ditentukan, bukan membuktikan bahwa suatu persamaan tidak memiliki solusi positif.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan tanda ini menjadi syarat awal bagi pembuktian ketaksamaan tegas pada Subbab B dan audit menyeluruh pada Subbab E. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang harus dihindari ialah menyebut tupel dengan koordinat nol sebagai solusi positif; koreksinya adalah menyatakan domain secara eksplisit dan menyingkirkan atau menangani kasus batas itu sebelum meneruskan penurunan.</p>
  </details>

  <details>
  <summary><h3>B. Gagal membuktikan ketidaksamaan tegas (hanya memperoleh ≤)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan penurunan ukuran yang benar-benar ketat dari sekadar tidak bertambahnya ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa ukuran solusi baru lebih kecil secara tegas daripada ukuran solusi semula, sehingga prinsip bilangan asli terkecil memang menghasilkan kontradiksi.</p>
  <h4>Poin bahasan</h4><p>Dalam argumen minimal, dari $M'\le M$ saja tidak dapat disimpulkan bahwa solusi baru lebih kecil: kesamaan $M'=M$ mungkin terjadi dan tidak bertentangan dengan minimalitas. Penulis harus mengidentifikasi sumber ketegasan, seperti selisih positif atau batas kuadrat yang strict, dan menyatakan kondisi yang menjaminnya. Jika ketegasan hanya berlaku ketika variabel berbeda, kasus variabel sama wajib diperiksa tersendiri, bukan dihilangkan dengan ungkapan “jelas lebih kecil”.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $M:\mathcal S\to\mathbb N_{>0}$ adalah ukuran solusi pada himpunan solusi $\mathcal S$, dan $(x',y',z')$ solusi hasil konstruksi dengan ukuran $M'$. Penurunan ketat berarti $M'<M$; pernyataan $M'\le M$ hanya menyatakan ukuran tidak meningkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dari definisi ukuran, misalnya $M=\max\{x,y,z\}$ atau $M=z$, lalu turunkan batas untuk $M'$ tanpa mengganti tanda ketaksamaan secara tidak sah. Untuk menyimpulkan $M'<M$, buktikan bahwa selisih $M-M'$ positif atau bahwa $M'\le M-1$, menggunakan fakta bahwa ukuran adalah bilangan bulat. Setelah itu periksa kasus kesamaan pada setiap langkah; jika ada, tunjukkan bahwa kasus tersebut mustahil atau tangani secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a=7$ dan $b=2$, berlaku $|a-b|=5<7=\max\{a,b\}$; secara umum, jika $a,b$ positif dan berbeda, maka $|a-b|<\max\{a,b\}$. Namun, jika $a=b=7$, diperoleh $|a-b|=0\le7$ dan ketaksamaan strict terhadap maksimum tetap benar, tetapi hasilnya bukan bilangan positif untuk ukuran baru. Hasil numeriknya adalah ukuran lama $7$ dan selisih $5$ pada kasus pertama, sedangkan kasus kedua menghasilkan selisih nol; kedua pemeriksaan menunjukkan bahwa ketegasan saja belum menjamin keabsahan seluruh calon solusi.</p>
  <h4>Batas Cakupan</h4><p>Ketaksamaan yang dibahas hanya menyangkut ukuran yang dipilih dan tidak dengan sendirinya membuktikan bahwa koordinat hasil konstruksi memenuhi persamaan atau tetap positif.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi pemeriksaan domain pada Subbab A dan menyediakan tes inti bagi protokol audit mandiri di Subbab E. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah mengganti $M'\le M$ dengan klaim $M'<M$ tanpa alasan; koreksinya adalah membuktikan selisih positif dan menangani semua kasus kesamaan.</p>
  </details>

  <details>
  <summary><h3>C. Mengasumsikan sifat faktorisasi tunggal tanpa dasar yang sah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengingatkan bahwa langkah “faktor-faktornya harus sama” memerlukan teorema faktorisasi yang berlaku di struktur tempat perhitungan dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesimpulan tentang faktor atau eksponen prima yang tidak didukung oleh domain, hipotesis, dan teorema faktorisasi yang tepat.</p>
  <h4>Poin bahasan</h4><p>Teorema dasar aritmetika memberikan faktorisasi prima tunggal bagi bilangan bulat positif, hingga urutan faktor; prinsip itu tidak otomatis berlaku di setiap gelanggang atau pada faktor aljabar yang diperkenalkan dalam pembuktian. Bahkan dalam $\mathbb Z$, dari $ab=c^n$ tidak boleh langsung disimpulkan bahwa $a$ dan $b$ masing-masing pangkat ke-$n$ tanpa syarat yang menjamin faktor-faktor relatif prima dan tanpa mengendalikan eksponen prima. Jika bekerja di gelanggang lain, perlu dipastikan apakah faktorisasi tunggal berlaku atau apakah argumen memakai alat pengganti yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua elemen disebut relatif prima jika faktor persekutuan positif terbesarnya adalah $1$; untuk bilangan bulat positif, teorema dasar aritmetika menyatakan setiap bilangan memiliki faktorisasi prima tunggal hingga urutan. “Faktorisasi tunggal” dalam gelanggang berarti penguraian menjadi unsur tak teruraikan unik hingga urutan dan perkalian dengan unsur unit, dan tidak boleh diasumsikan hanya karena notasi faktorisasi tampak serupa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam $\mathbb Z$, uraikan setiap faktor menjadi pangkat prima dan bandingkan eksponen prima pada kedua sisi persamaan; gunakan relativitas prima untuk memastikan prima tidak tersembunyi di kedua faktor. Dalam gelanggang bilangan aljabar, sebutkan struktur yang dipakai, buktikan atau rujuk sifat faktorisasi yang diperlukan, lalu periksa unit dan faktor bersama. Jika keunikan tidak tersedia, ganti langkah itu dengan argumen yang valid, misalnya identitas norma, kongruensi, atau faktorisasi pada domain yang memang memiliki sifat yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Di $\mathbb Z[\sqrt{-5}]$, terdapat dua penguraian $6=2\cdot3=(1+\sqrt{-5})(1-\sqrt{-5})$, sebab hasil kali pasangan kedua adalah $1-(-5)=6$. Faktor-faktor pada penguraian kedua memiliki norma $N(1\pm\sqrt{-5})=1^2+5\cdot1^2=6$, sedangkan $N(2)=4$ dan $N(3)=9$; penguraian ini menggambarkan mengapa keunikan faktorisasi tidak boleh diasumsikan di domain tersebut. Hasil numerik yang dapat diverifikasi adalah kedua hasil kali tepat $6$, tetapi identitas itu sendiri tidak mengizinkan penggunaan keunikan faktor seperti di $\mathbb Z$.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan teori gelanggang bilangan aljabar secara lengkap dan hanya menetapkan kewajiban untuk membuktikan sifat faktorisasi yang dipakai.</p>
  <h4>Keterkaitan</h4><p>Perhatian terhadap faktorisasi ini penting ketika argumen Fermat berpindah dari bilangan bulat ke bilangan aljabar, sebagaimana pembahasan klasik teori bilangan dalam Ireland &amp; Rosen (1990) dan Hardy &amp; Wright (1979).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menyimpulkan faktor-faktor harus berupa pangkat sempurna hanya dari kesamaan hasil kali; koreksinya adalah membuktikan relativitas prima dan menerapkan teorema faktorisasi yang berlaku di domain tersebut.</p>
  </details>

  <details>
  <summary><h3>D. Melompati kasus batas primitif dan kelipatan bilangan prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengharuskan pemisahan yang cermat antara solusi primitif, solusi yang memiliki faktor persekutuan, serta kasus ketika bilangan prima membagi beberapa variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup celah yang timbul ketika reduksi ke solusi primitif atau pembagian oleh prima dilakukan tanpa memeriksa syarat keterbagian dan kasus batas.</p>
  <h4>Poin bahasan</h4><p>Solusi disebut primitif bila faktor persekutuan terbesar seluruh koordinatnya adalah $1$; kata itu tidak berarti setiap pasangan koordinat otomatis relatif prima tanpa pembuktian. Jika semua koordinat memiliki faktor persekutuan $d>1$, pembagian dengan $d$ hanya menjaga persamaan homogen dengan eksponen yang sesuai, dan syarat integritas serta domain positif tetap harus dicek. Ketika prima $p$ membagi satu variabel atau lebih, kasus-kasus tersebut perlu dipisahkan menggunakan persamaan modulo $p$ atau modulo pangkat prima yang relevan; jangan membagi persamaan dengan $p$ sebelum memastikan setiap suku memang habis dibagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tupel bilangan bulat positif $(x_1,\ldots,x_k)$, primitif berarti $\gcd(x_1,\ldots,x_k)=1$. Notasi $p\mid n$ berarti $n$ habis dibagi prima $p$, sedangkan $p\nmid n$ berarti tidak habis dibagi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertama hitung $d=\gcd(x_1,\ldots,x_k)$; bila persamaan homogen berderajat $r$ dan semua suku mempunyai derajat yang sama, periksa bahwa pembagian semua variabel oleh $d$ menghasilkan persamaan bulat yang sama. Untuk prima $p$, pisahkan kasus berdasarkan variabel yang dibagi $p$, lalu substitusikan informasi itu ke persamaan modulo $p$ sebelum mengambil kesimpulan tentang variabel lain. Setiap pembagian kongruensi atau persamaan dengan $p$ harus disertai alasan bahwa pembagian sah, atau harus diganti dengan pertimbangan modulo $p^2$ dan seterusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Tripel $(3,4,5)$ primitif karena $\gcd(3,4,5)=1$ dan $3^2+4^2=5^2$, yakni $9+16=25$. Setelah dikalikan $2$, tripel $(6,8,10)$ tetap memenuhi persamaan karena $36+64=100$, tetapi tidak primitif karena $\gcd(6,8,10)=2$; pembagian tiap koordinat dengan $2$ mengembalikan $(3,4,5)$. Secara numerik, hasil pembagian itu kembali memberi $9+16=25$, sehingga contoh ini memverifikasi reduksi pada persamaan homogen, tetapi tidak membuktikan bahwa reduksi serupa sah untuk persamaan yang tidak homogen.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya memperagakan hubungan primitif dan penskalaan pada persamaan Pythagoras, bukan klasifikasi semua kasus keterbagian dalam persamaan Fermat.</p>
  <h4>Keterkaitan</h4><p>Kasus batas pada subbab ini harus diperiksa setelah memastikan tanda pada Subbab A dan sebelum menerima ukuran turun pada Subbab B. (Rujukan: Jaggia (2013).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah membagi semua variabel dengan faktor persekutuan atau prima tanpa memeriksa homogenitas dan keterbagian setiap suku; koreksinya adalah menghitung FPB, memeriksa derajat, lalu menelaah kongruensi per kasus.</p>
  </details>

  <details>
  <summary><h3>E. Protokol audit mandiri untuk menguji validitas bukti turun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan berurutan yang dapat diterapkan sebelum suatu argumen turun dinyatakan lengkap atau dipakai sebagai kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar audit yang menuntut verifikasi domain, persamaan, keterbagian, ukuran, dan kontradiksi secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Audit harus memastikan bahwa objek awal dipilih dari himpunan yang benar-benar tidak kosong dan ukuran minimal didefinisikan pada bilangan asli positif. Selanjutnya, setiap transformasi diperiksa untuk integritas, tanda, pemenuhan persamaan, dan sifat primitif atau keterbagian yang diperlukan; ukuran baru harus dibandingkan dengan ukuran lama melalui ketaksamaan strict yang dibuktikan. Penutup argumen harus menyatakan kontradiksi tepat terhadap minimalitas atau prinsip bilangan asli terkecil, bukan sekadar menyebut bahwa “terjadi penurunan”.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit mandiri berarti pemeriksaan lokal atas semua implikasi dalam bukti, dengan mencatat hipotesis yang dipakai pada setiap langkah. Jika $\mathcal S$ adalah himpunan solusi dan $M:\mathcal S\to\mathbb N_{>0}$ ukuran yang dipilih, prinsip bilangan asli terkecil menyatakan bahwa setiap himpunan takkosong bilangan asli positif memiliki unsur terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan cek berikut: tetapkan $\mathcal S$ dan $M$; pilih solusi dengan ukuran minimum; definisikan objek baru secara eksplisit; verifikasi bahwa objek baru adalah solusi dalam $\mathcal S$; lalu buktikan $1\le M'<M$. Setelah itu, cocokkan setiap penggunaan faktorisasi, kongruensi, dan pembagian dengan syaratnya, serta periksa kasus kesamaan, nilai nol, tanda negatif, dan faktor persekutuan. Jika salah satu cek gagal, tandai kesimpulan turun sebagai belum terbukti dan perbaiki langkah tersebut sebelum menulis kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan sebuah konstruksi hipotetis mengubah solusi berukuran $M=5$ menjadi calon solusi berukuran $M'=3$; perbandingan numeriknya memberi $1\le3<5$, sehingga syarat ukuran terpenuhi jika calon itu memang solusi dalam himpunan yang sama. Jika audit menemukan calon tersebut memiliki koordinat $0$, maka cek domain gagal meskipun ketaksamaan ukuran benar; jika yang terbukti hanya $M'\le5$, cek penurunan strict juga gagal. Hasil akhir audit pada contoh ini bersifat kondisional: angka $3<5$ terverifikasi, tetapi kontradiksi hanya sah setelah keabsahan calon solusi dan semua syarat lain dibuktikan.</p>
  <h4>Batas Cakupan</h4><p>Protokol ini mendiagnosis kelengkapan struktur bukti dan tidak menggantikan penemuan konstruksi turun yang khusus untuk suatu persamaan.</p>
  <h4>Keterkaitan</h4><p>Audit ini merangkum pemeriksaan pada Subbab A–D dan sejalan dengan kehati-hatian pembuktian teori bilangan yang dibahas dalam Ireland &amp; Rosen (1990), Hardy &amp; Wright (1979), Su et al., Jaggia (2013), dan TUM Lecture Notes (2025).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menganggap satu ketaksamaan yang benar sudah menutup bukti; koreksinya adalah mengaudit secara terpisah keberadaan solusi baru, domain, persamaan, syarat faktorisasi, kasus batas, dan penurunan strict.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi pada Geometri Diskrit dan Polinom Koefisien Bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana model geometri dan persamaan berkoefisien bulat dapat menghasilkan kontradiksi melalui argumen turun-tak-hingga, dengan perhatian pada asumsi dan langkah aritmetis yang diperlukan. Pembahasan dibatasi pada segitiga siku-siku rasional berluas satu, segitiga sama sisi pada kisi persegi, keluarga polinom tertentu, dan satu persamaan simetris tiga variabel; tidak diklaim bahwa semua masalah geometri atau polinom memiliki metode turun yang sama.</p>
  <details>
  <summary><h3>A. Ketiadaan segitiga siku-siku rasional berluas satu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menghubungkan luas segitiga siku-siku rasional dengan larangan klasik terhadap segitiga siku-siku berukuran bulat yang luasnya kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa tidak ada segitiga siku-siku dengan kedua kaki rasional dan luas tepat $1$, serta menunjukkan bagaimana klaim tersebut direduksi menjadi masalah turun pada bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Segitiga bersisi rasional yang luasnya $1$ dapat dikalikan dengan penyebut bersama sehingga diperoleh segitiga siku-siku bersisi bulat yang luasnya kuadrat sempurna. Teorema turun klasik menyatakan bahwa segitiga siku-siku bersisi bulat tidak dapat mempunyai luas berupa kuadrat positif: parameterisasi primitifnya menghasilkan persamaan yang memaksa adanya segitiga siku-siku berluas kuadrat yang lebih kecil. Pengulangan tanpa akhir bertentangan dengan adanya bilangan bulat positif terkecil; gagasan ini berkaitan dengan pembahasan turun pada persamaan Fermat dalam Ireland &amp; Rosen (1990).</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan kaki-kaki segitiga adalah $a,b\in\mathbb{Q}_{>0}$ dan hipotenusanya $c\in\mathbb{Q}_{>0}$, sehingga $a^2+b^2=c^2$ dan luasnya $ab/2$. Segitiga siku-siku rasional berarti ketiga panjang sisi rasional, bukan sekadar luasnya rasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan $ab/2=1$; tulis $a=A/q$ dan $b=B/q$ dengan $A,B,q$ bilangan bulat positif, sehingga $AB=2q^2$. Setelah semua panjang dikalikan $q$, luas segitiga bulat yang diperoleh ialah $q^2$, suatu kuadrat positif. Terapkan teorema tidak adanya segitiga siku-siku bulat berluas kuadrat, yang dibuktikan dengan memilih luas kuadrat terkecil lalu membangun solusi lebih kecil; kontradiksi ini menolak andaian awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan kaki $a=1$ dan $b=2$ memberi luas $ab/2=1$, tetapi hipotenusanya $\sqrt{5}$, bukan rasional; jadi contoh ini bukan segitiga rasional yang dicari. Sebagai pemeriksaan lain, $a=3/2$ dan $b=4/3$ juga memberi luas tepat $1$, sedangkan $c=\sqrt{145}/6$ bukan rasional karena $145$ bukan kuadrat sempurna. Hasil umum yang harus dibuktikan bukan hanya kegagalan dua kandidat ini, melainkan ketiadaan semua pasangan rasional.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan teorema turun bagi luas kuadrat sebagai hasil yang dirujuk, bukan menyajikan seluruh konstruksi parameter dan identitas turun secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Hubungkan dengan bab tentang persamaan Fermat dan metode turun-tak-hingga, serta dengan subbab E untuk menerjemahkan kondisi luas menjadi persamaan.</p>
  <h4>Kesalahan umum</h4><p>Menguji beberapa pasangan kaki yang gagal tidak membuktikan ketiadaan; koreksinya ialah memakai reduksi ke luas kuadrat bulat dan argumen turun yang berlaku untuk semua kandidat.</p>
  </details>
  <details>
  <summary><h3>B. Argumen turun pada kisi segitiga sama sisi di bidang Z²</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa kisi persegi $\mathbb{Z}^2$ tidak memuat tiga titik berbeda yang membentuk segitiga sama sisi, dengan kontradiksi aritmetis yang dapat dibaca sebagai turun pada faktor prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah syarat geometris segitiga sama sisi dengan titik sudut berkordinat bulat menjadi persamaan bilangan bulat yang mustahil.</p>
  <h4>Poin bahasan</h4><p>Ambil dua sisi yang berangkat dari satu titik sebagai vektor bulat $u=(a,b)$ dan $v=(c,d)$. Kesamaan panjang sisi dan sudut $60^\circ$ memaksa hasil kali titik $u\cdot v$ sama dengan setengah kuadrat panjang sisi, sementara luasnya berkaitan dengan determinan $ad-bc$. Identitas luas segitiga sama sisi menghasilkan hubungan yang menuntut kuadrat bilangan bulat memiliki valuasi prima $3$ yang ganjil, sesuatu yang tidak mungkin; pengurangan valuasi berulang memberi bentuk argumen turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Kisi $\mathbb{Z}^2$ ialah himpunan titik $(x,y)$ dengan $x,y\in\mathbb{Z}$. Untuk vektor $u,v$, tulis $N=u\cdot u=v\cdot v$ sebagai kuadrat panjang sisi dan $D=ad-bc\in\mathbb{Z}$ sebagai determinan berarah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas segitiga ialah $|D|/2$, sedangkan luas segitiga sama sisi bersisi $\sqrt N$ ialah $\sqrt3N/4$. Maka $2|D|=\sqrt3N$, atau setelah dikuadratkan, $4D^2=3N^2$. Jika $D\ne0$, valuasi prima $3$ pada ruas kiri adalah genap, sedangkan pada ruas kanan ganjil; ekuivalen, dari persamaan itu $3\mid D$, lalu substitusi memberi $3\mid N$, dan pembagian faktor $3$ menghasilkan solusi positif yang lebih kecil, bertentangan dengan minimalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kandidat sisi kuadrat $N=1$, persamaan luas menuntut $2|D|=\sqrt3$, tetapi $D$ harus bulat, sehingga mustahil. Untuk kandidat $N=4$, sisi panjangnya $2$ dan persamaan menuntut $|D|=\sqrt3$, yang juga tidak bulat; secara umum persamaan bulat $4D^2=3N^2$ tidak memiliki solusi dengan $N>0$. Hasil akhir eksaknya ialah tidak ada segitiga sama sisi nondegenerat dengan ketiga titik sudut di $\mathbb{Z}^2$.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini khusus untuk koordinat bulat pada kisi persegi dan tidak menyatakan bahwa segitiga sama sisi tidak dapat memiliki koordinat rasional atau real.</p>
  <h4>Keterkaitan</h4><p>Persamaan $4D^2=3N^2$ menjadi contoh ringkas prinsip valuasi dan turun yang juga dipakai dalam subbab C. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesamaan panjang dua vektor sudah cukup membuktikan bentuk sama sisi adalah keliru; syarat sudut atau determinan harus turut digunakan.</p>
  </details>
  <details>
  <summary><h3>C. Menurunkan ketiadaan akar rasional polinom berderajat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya bukan klaim umum tentang semua polinom berderajat tinggi, melainkan contoh keluarga yang ketiadaan akar rasionalnya mengikuti langsung dari valuasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pembersihan penyebut dan valuasi prima untuk membuktikan bahwa polinom $X^n-2$, bagi $n\ge2$, tidak memiliki akar rasional.</p>
  <h4>Poin bahasan</h4><p>Jika $r$ adalah akar rasional, teorema akar rasional membatasi bentuknya, sedangkan penulisan $r=a/b$ dalam bentuk paling sederhana mengubah persamaan menjadi $a^n=2b^n$. Meninjau eksponen faktor prima $2$ pada kedua ruas menghasilkan kesamaan yang mustahil karena ruas kiri mempunyai eksponen kelipatan $n$, sementara ruas kanan mempunyai eksponen kongruen $1$ modulo $n$. Langkah ini adalah bentuk aritmetis dari penurunan: syarat faktor prima memaksa pembagian yang berulang pada bilangan yang semula dipilih paling sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar rasional polinom $f(X)\in\mathbb{Z}[X]$ ialah bilangan $r\in\mathbb{Q}$ dengan $f(r)=0$. Untuk bilangan prima $p$ dan bilangan bulat tak nol $m$, $v_p(m)$ menyatakan pangkat terbesar $e$ sehingga $p^e\mid m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan $r=a/b$ dengan $\gcd(a,b)=1$ dan $b>0$ memenuhi $r^n=2$. Pembersihan penyebut memberi $a^n=2b^n$, sehingga $n\,v_2(a)=1+n\,v_2(b)$. Karena $a,b$ saling prima, persamaan tersebut juga memaksa $v_2(b)=0$ dan kemudian $n\,v_2(a)=1$, mustahil untuk $n\ge2$; jadi tidak ada akar rasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk polinom $X^5-2$, andaikan $a/b$ akar dalam bentuk paling sederhana; didapat $a^5=2b^5$ dan $5v_2(a)=1+5v_2(b)$, yang tidak mungkin. Secara numerik, calon dari teorema akar rasional adalah $\pm1,\pm2$; nilai $X^5-2$ pada calon-calon itu berturut-turut $-1,-3,-34,-4$, tidak satu pun nol. Hasil eksaknya: $X^5-2$ tidak mempunyai akar rasional.</p>
  <h4>Batas Cakupan</h4><p>Metode ini membuktikan klaim untuk $X^n-2$ dan tidak menyimpulkan bahwa setiap polinom berderajat tinggi bebas akar rasional.</p>
  <h4>Keterkaitan</h4><p>Untuk polinom lain, gabungkan teorema akar rasional dengan teknik faktor prima dari bab teori bilangan dan periksa apakah persamaan hasilnya menyediakan ukuran turun. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Mengatakan derajat tinggi dengan sendirinya meniadakan akar rasional adalah salah; yang memberi kontradiksi di sini ialah eksponen prima pada persamaan $a^n=2b^n$.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan sistem tiga variabel Diophantine dengan simetri</h3></summary>
  <p><strong>Catatan:</strong> Contoh terpusat pada persamaan Markov simetris $x^2+y^2+z^2=3xyz$ dalam bilangan bulat positif, dengan transformasi Vieta sebagai langkah turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana simetri variabel dan struktur kuadrat memungkinkan satu solusi diubah menjadi solusi lain, lalu dipakai untuk menurunkan klasifikasi ke solusi dasar.</p>
  <h4>Poin bahasan</h4><p>Persamaan tersebut simetris terhadap pertukaran $x,y,z$ dan, jika dua variabel ditahan tetap, merupakan persamaan kuadrat terhadap variabel ketiga. Jika $z$ salah satu akarnya, akar lainnya ialah $z'=3xy-z$, karena hasil kali kedua akar sama dengan $x^2+y^2$. Transformasi ini mempertahankan bilangan bulat dan persamaan; untuk membangun argumen turun, pilih solusi positif dengan koordinat terbesar sekecil mungkin dan verifikasi bahwa kecuali kasus dasar, akar pengganti positif serta lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu solusi Diophantine di sini adalah tripel $(x,y,z)\in\mathbb{Z}_{>0}^3$ yang memenuhi persamaan Markov. Simetri mengizinkan pengurutan $x\le y\le z$ tanpa mengubah syarat solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pandang $T^2-3xyT+(x^2+y^2)=0$; jika salah satu akarnya $z$, jumlah akar adalah $3xy$, sehingga akar lain $z'=3xy-z\in\mathbb{Z}$. Substitusi menunjukkan $(x,y,z')$ tetap solusi. Dalam pembuktian turun, jangan menganggap $z'<z$ otomatis: buktikan ketaksamaan itu dari persamaan dan urutan koordinat, lalu tangani kasus batas secara terpisah sebelum menyimpulkan bahwa setiap solusi dapat direduksi menuju $(1,1,1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(x,y,z)=(1,1,1)$, ruas kiri bernilai $1+1+1=3$ dan ruas kanan $3\cdot1\cdot1\cdot1=3$, jadi ini solusi tepat. Dengan $x=y=1$, persamaan menjadi $z^2-3z+2=0=(z-1)(z-2)$; karena itu $(1,1,2)$ juga solusi, dan transformasi memberi akar pengganti $z'=3\cdot1\cdot1-2=1$. Hasil akhir numeriknya ialah solusi berurutan $(1,1,1)$ dan $(1,1,2)$, bukan klaim bahwa hanya ada dua solusi untuk semua tripel.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan mekanisme pada persamaan Markov positif dan tidak mengklasifikasikan seluruh solusi dengan tanda atau domain bilangan lain.</p>
  <h4>Keterkaitan</h4><p>Transformasi akar kedua menghubungkan simetri aljabar dengan pemilihan solusi minimal, tema yang sama dengan metode turun pada persamaan Fermat. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Menganggap akar pengganti selalu positif dan lebih kecil tanpa pembuktian adalah celah logis; koreksinya ialah menurunkan ketaksamaan dari persamaan dan memisahkan kasus dasar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merumuskan model geometris ke persamaan turun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih alur dari syarat geometris, ke persamaan Diophantine, lalu ke pilihan ukuran positif terkecil yang dapat diturunkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan model secara tepat dan mengidentifikasi bukti tambahan yang diperlukan sebelum menyatakan sebuah proses sebagai argumen turun-tak-hingga.</p>
  <h4>Poin bahasan</h4><p>Mulailah dengan menetapkan objek, domain bilangan, dan syarat geometris; ubah luas, panjang, atau sudut menjadi persamaan dengan penyebut yang telah dibersihkan. Selanjutnya pilih ukuran bilangan bulat positif yang benar-benar terdefinisi, misalnya luas kuadrat, koordinat terbesar, atau ukuran penyebut, lalu buktikan transformasi mempertahankan syarat solusi dan menurunkan ukuran itu. Sebuah model belum menjadi bukti turun sampai integritas variabel baru, kepositifan, dan ketaksamaan penurunan semuanya dibuktikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Disebut ukuran turun ialah fungsi $H$ dari solusi yang relevan ke $\mathbb{Z}_{>0}$, dengan sifat bahwa setiap solusi yang diasumsikan ada menghasilkan solusi lain yang memenuhi syarat dan mempunyai ukuran lebih kecil. Pembersihan penyebut berarti mengalikan persamaan dengan pangkat penyebut yang cukup agar seluruh variabel menjadi bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk segitiga siku-siku dengan kaki $a,b\in\mathbb{Q}_{>0}$, tulis $a=A/q$ dan $b=B/q$ dengan bilangan bulat positif, lalu gunakan $a^2+b^2=c^2$ dan luas $ab/2$. Jika luasnya $1$, diperoleh $AB=2q^2$ dan segitiga setelah penskalaan mempunyai luas $q^2$; hubungkan ini dengan teorema ketiadaan luas kuadrat bulat. Dalam latihan turun lain, nyatakan solusi yang dipilih minimal menurut $H$, bentuk solusi baru, dan periksa satu per satu persamaan, domain, serta ketaksamaan $H_{\rm baru}<H_{\rm lama}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Modelkan kaki $a=3/2$ dan $b=4/3$: luasnya $(3/2)(4/3)/2=1$, dan kuadrat hipotenusa ialah $a^2+b^2=9/4+16/9=145/36$, sehingga $c=\sqrt{145}/6$ tidak rasional. Sebagai latihan, periksa bahwa mengalikan semua sisi dengan $q=6$ menghasilkan kaki $9$ dan $8$, hipotenusa $\sqrt{145}$, serta luas $36$; hasil luas eksak itu adalah $9\cdot8/2=36=6^2$. Perhitungan ini memverifikasi penskalaan, tetapi penolakan semua segitiga rasional tetap memerlukan teorema turun, bukan sekadar contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Latihan menilai perumusan dan audit langkah turun, bukan menggantikan pembuktian lengkap teorema luas kuadrat atau klasifikasi persamaan Markov.</p>
  <h4>Keterkaitan</h4><p>Gunakan kembali contoh subbab A untuk model luas dan subbab D untuk memeriksa transformasi akar kedua pada persamaan simetris. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Menyebut besaran baru “lebih kecil” tanpa menentukan ukuran positif yang dibandingkan tidak membuktikan turun; tetapkan fungsi $H$ dan verifikasi ketaksamaannya secara eksplisit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Sintesis dan Peta Lanjut Teorema Terakhir Fermat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pemeriksaan aritmetika, reduksi persamaan, sejarah metode, dan hubungan Teorema Terakhir Fermat dengan kurva eliptik. Pembahasan kasus-kasus Diophantine di sini bersifat ilustratif: contoh dan syarat kongruensi tidak dengan sendirinya merupakan klasifikasi lengkap semua solusi.</p>

  <details>
  <summary><h3>A. Kajian kasus terpadu: persamaan 2x⁴ - y⁴ = z²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah memakai paritas, kongruensi, dan penskalaan untuk menguji solusi persamaan kuartik tanpa menganggap pemeriksaan lokal sebagai bukti klasifikasi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis syarat dasar bagi solusi bilangan bulat persamaan $2x^4-y^4=z^2$ dan menunjukkan cara memeriksa contoh secara eksak.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap bilangan bulat $n$, berlaku $n^4\equiv0$ atau $1\pmod {16}$. Jika $x$ ganjil, maka $2x^4\equiv2\pmod {16}$; agar ruas kanan berupa kuadrat, $y$ harus ganjil, sebab untuk $y$ genap sisanya $2$ bukan residu kuadrat modulo $16$. Jika $x$ genap dan $y$ ganjil, ruas kanan kongruen $15\pmod {16}$, juga bukan kuadrat; jadi setiap solusi memenuhi kesamaan paritas $x$ dan $y$. Kesamaan paritas ini merupakan syarat perlu, bukan bukti bahwa semua pasangan dengan paritas sama menghasilkan kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Di sini $x,y,z\in\mathbb Z$ dan solusi berarti tripel terurut yang memenuhi persamaan tepat; tanda $z$ boleh positif, negatif, atau nol. Solusi disebut primitif jika $\gcd(x,y,z)=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji residu kuadrat modulo $16$ terlebih dahulu, lalu gunakan modulo lain bila diperlukan untuk memperkuat syarat. Jika $x,y$ keduanya genap, tulis $x=2a$ dan $y=2b$ sehingga $z^2=16(2a^4-b^4)$; karena $16\mid z^2$, diperoleh $4\mid z$, dan pembagian menghasilkan persamaan sejenis $2a^4-b^4=(z/4)^2$. Langkah ini memungkinkan reduksi ke kasus yang lebih kecil, tetapi pembuktian bahwa proses reduksi memberi kontradiksi atau berhenti pada solusi tertentu memerlukan argumen tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(x,y,z)=(1,1,1)$, diperoleh $2(1)^4-(1)^4=2-1=1=(1)^2$, jadi ini solusi eksak. Tanda $z$ dapat dibalik, sehingga $(1,1,-1)$ juga solusi. Latihan: periksa $(2,2,4)$; hasilnya $2(16)-16=16=4^2$, sehingga tripel itu juga solusi dan merupakan penskalaan solusi pertama.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengklasifikasikan seluruh solusi persamaan kuartik tersebut atau membuktikan bahwa semua solusi berasal dari penskalaan contoh yang diberikan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan kongruensi dan reduksi ke solusi primitif melanjutkan teknik turun-tak-hingga yang dibahas pada bab-bab sebelumnya, sedangkan batas metode historis dirangkum pada Subbab C. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan “tidak ada solusi” dari satu residu yang menyingkirkan kasus tertentu; koreksinya ialah menyatakan tepat kelas yang tersingkir dan tetap memeriksa kasus yang belum tercakup.</p>
  </details>

  <details>
  <summary><h3>B. Kajian kasus terpadu: persamaan x³ + 2y³ + 4z³ = 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menata pemeriksaan persamaan kubik diagonal dengan penskalaan, paritas, dan substitusi eksak, bukan mengklaim klasifikasi global tanpa pembuktian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan solusi yang sudah terverifikasi dari dugaan tentang keberadaan solusi taknol pada persamaan $x^3+2y^3+4z^3=0$.</p>
  <h4>Poin bahasan</h4><p>Persamaan ini homogen berderajat tiga: jika $(x,y,z)$ solusi, maka $(kx,ky,kz)$ juga solusi untuk setiap $k\in\mathbb Z$. Karena itu, pencarian solusi taknol dapat diarahkan pada solusi primitif, dengan membagi faktor persekutuan bersama jika ada. Tidak seperti kuadrat, kubus modulo suatu bilangan tidak selalu mencakup semua kelas residu; tabel residu yang dipilih harus benar-benar dihitung dan hanya memberi syarat perlu.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua variabel adalah bilangan bulat; solusi trivial ialah $(0,0,0)$, sedangkan solusi taknol ialah solusi dengan sedikitnya satu koordinat bukan nol. Untuk memeriksa sebuah calon tripel, definisikan residu $R=x^3+2y^3+4z^3$ dan terima tripel sebagai solusi tepat hanya bila $R=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan mengeluarkan $\gcd(x,y,z)$, lalu uji kelas residu modulo bilangan kecil, misalnya $2$, $4$, atau $9$, dengan menghitung residu kubus dan koefisiennya secara terpisah. Jika uji lokal tidak menyingkirkan suatu kelas, lanjutkan dengan substitusi atau argumen faktorisasi yang mempertahankan kesetaraan; jangan menganggap daftar pencarian berhingga sebagai bukti untuk semua bilangan bulat. Setiap kandidat akhir harus diuji kembali pada persamaan asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Tripel $(0,0,0)$ memenuhi persamaan karena $0^3+2\cdot0^3+4\cdot0^3=0$, sehingga merupakan solusi trivial eksak. Sebagai pemeriksaan calon taknol, $(2,-1,-1)$ memberi $8+2(-1)+4(-1)=- -$; perhitungan yang benar adalah $8-2-4=2$, jadi tripel itu bukan solusi. Latihan: hitung residu untuk $(1,1,-1)$; hasilnya $1+2-4=-1$, bukan nol.</p>
  <h4>Batas Cakupan</h4><p>Contoh dan uji residu di sini tidak membuktikan ada atau tidaknya solusi taknol dan tidak menggantikan pembuktian lengkap untuk persamaan kubik tersebut.</p>
  <h4>Keterkaitan</h4><p>Perhatian pada solusi primitif dan batas kesimpulan dari kongruensi menghubungkan kajian ini dengan turun-tak-hingga pada bagian terdahulu serta kerangka pemilihan metode di Subbab E. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut solusi trivial sebagai bukti adanya solusi taknol; koreksinya ialah membedakan kedua istilah itu dan memeriksa koordinat serta substitusi secara eksplisit.</p>
  </details>

  <details>
  <summary><h3>C. Ringkasan batas historis bukti Sophie Germain dan Kummer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membatasi secara akurat jangkauan hasil Sophie Germain dan Kummer serta membedakannya dari pembuktian umum Teorema Terakhir Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana hasil parsial abad ke-19 memperluas pemahaman tentang persamaan Fermat tanpa menyamakannya dengan bukti untuk semua eksponen.</p>
  <h4>Poin bahasan</h4><p>Sophie Germain merumuskan strategi menggunakan bilangan prima bantu untuk mengendalikan kemungkinan solusi bagi eksponen prima $p$; dalam salah satu bentuk hasilnya, kondisi prima bantu tertentu menyingkirkan kasus pertama, yakni keadaan ketika $p$ tidak membagi hasil kali variabel. Hasil ini tidak otomatis menangani kasus kedua atau semua eksponen prima. Kummer kemudian mengembangkan pendekatan melalui bilangan ideal dan membuktikan teorema Fermat untuk eksponen prima reguler; eksponen yang tidak reguler tidak tercakup oleh hasil tersebut secara langsung (Ireland &amp; Rosen, 1990; Hardy &amp; Wright, 1979).</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen prima $p$ disebut reguler dalam konteks Kummer apabila $p$ tidak membagi pembilang bilangan Bernoulli tertentu yang terkait, yakni $B_2,B_4,\ldots,B_{p-3}$. “Kasus pertama” lazimnya merujuk pada solusi dengan $p\nmid xyz$, sedangkan “kasus kedua” mencakup keadaan ketika $p$ membagi setidaknya satu variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membahas hasil Germain, nyatakan terlebih dahulu hipotesis tentang prima bantu dan jelaskan bahwa kesimpulannya terbatas pada kasus yang dinyatakan oleh teorema. Untuk hasil Kummer, periksa keteraturan eksponen melalui bilangan Bernoulli yang relevan, kemudian gunakan kesimpulan hanya pada eksponen yang memenuhi syarat tersebut. Kedua jalur merupakan hasil penting yang bersifat parsial; keduanya bukan prosedur seragam yang membuktikan persamaan Fermat untuk setiap $n&gt;2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksponen $p=5$ reguler karena daftar bilangan Bernoulli yang diuji hanya memuat $B_2=1/6$, dan $5$ tidak membagi pembilangnya; teorema Kummer karenanya mencakup eksponen $5$. Secara eksak, $3^5+4^5=243+1024=1267$, sedangkan $5^5=3125$, jadi contoh ini bukan solusi Fermat taknol. Latihan: jelaskan mengapa status reguler saja tidak membuktikan hasil untuk eksponen yang tidak memenuhi definisi reguler.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan ini tidak menyajikan pembuktian teknis teori bilangan siklotomik atau semua syarat rinci setiap teorema historis.</p>
  <h4>Keterkaitan</h4><p>Hasil parsial ini menyediakan konteks bagi peralihan dari strategi aritmetika klasik ke pendekatan kurva eliptik dan modularitas pada Subbab D. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyatakan Kummer membuktikan Teorema Terakhir Fermat untuk semua eksponen; koreksinya ialah membatasi klaimnya pada eksponen prima reguler.</p>
  </details>

  <details>
  <summary><h3>D. Posisi teorema Fermat dalam teori kurva eliptik dan Wiles (1994)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menjelaskan rantai gagasan Frey–Ribet–Wiles dan membedakan pengumuman hasil tahun 1994 dari penyelesaian serta publikasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana dugaan solusi Fermat dapat dikaitkan dengan kurva eliptik semistabil sehingga hasil modularitas menghasilkan kontradiksi.</p>
  <h4>Poin bahasan</h4><p>Jika terdapat solusi taknol bagi $a^p+b^p=c^p$ untuk prima ganjil $p$, konstruksi Frey mengaitkannya dengan kurva eliptik yang memiliki sifat aritmetika khusus. Teorema Ribet menunjukkan bahwa keberadaan solusi semacam itu akan bertentangan dengan modularitas yang diharapkan bagi kurva tersebut. Wiles mengumumkan bukti modularitas untuk kelas kurva eliptik semistabil pada 1994; setelah celah teknis ditemukan, perbaikan bersama Taylor menghasilkan pembuktian yang diterbitkan pada 1995. Gabungan implikasi ini menyingkirkan solusi Fermat taknol untuk eksponen prima ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva eliptik di atas bilangan rasional dapat ditulis dalam bentuk Weierstrass, misalnya $E:y^2=x^3+Ax+B$, dengan diskriminan tak nol. Secara ringkas, modularitas berarti bahwa data aritmetika kurva terkait dengan bentuk modular; semistabilitas membatasi jenis reduksi kurva pada setiap prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur logisnya adalah: andaikan solusi Fermat taknol ada untuk eksponen prima, bentuk kurva Frey dari solusi itu, terapkan hasil Ribet untuk memperoleh ketidakmodularan kurva yang terkait, lalu terapkan modularitas semistabil Wiles untuk menyatakan kurva tersebut modular. Kesimpulan modular dan tidak modular saling bertentangan, sehingga asumsi adanya solusi ditolak. Untuk eksponen komposit $n&gt;2$, reduksi ke eksponen prima pembagi $n$ atau ke kasus eksponen $4$ melengkapi argumen umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk eksponen $3$, identitas $1^3+2^3=9$ menunjukkan bahwa calon persamaan dengan sisi kanan $3^3=27$ tidak terpenuhi; perhitungan eksak memberi $9\ne27$. Contoh ini hanya memeriksa satu tripel, bukan bukti umum. Latihan: susun urutan empat implikasi Frey, Ribet, Wiles, dan kontradiksi tanpa menyatakan bahwa satu contoh numerik membuktikan teorema.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi peta konseptual, bukan pembuktian teknis modularitas, teorema Ribet, ataupun konstruksi rinci representasi Galois.</p>
  <h4>Keterkaitan</h4><p>Peralihan dari faktorisasi dan kongruensi ke kurva eliptik menunjukkan mengapa metode penyelesaian harus dipilih sesuai struktur persamaan. (Rujukan: Ireland &amp; Rosen (1990).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut bukti lengkap Wiles telah terbit pada 1994; koreksinya ialah menyebut pengumuman 1994 dan publikasi hasil yang diperbaiki bersama Taylor pada 1995.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis kerangka keputusan memilih metode penyelesaian Diophantine</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menyediakan alur keputusan praktis untuk memilih metode berdasarkan bentuk persamaan, bukan menjanjikan bahwa satu teknik selalu menghasilkan klasifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan kerja yang membantu pembaca memilih antara reduksi, kongruensi, faktorisasi, turun-tak-hingga, dan alat geometri aritmetika.</p>
  <h4>Poin bahasan</h4><p>Mulailah dengan mengidentifikasi domain variabel, homogenitas, derajat, koefisien, dan apakah solusi trivial dikecualikan. Setelah itu cari faktor persekutuan, simetri, atau reduksi ke eksponen yang lebih kecil; gunakan kongruensi untuk menyingkirkan kelas, bukan untuk menyimpulkan lebih jauh daripada yang dibuktikannya. Bila bentuknya mendukung, pilih faktorisasi atau identitas; jika ada konstruksi solusi lebih kecil yang berulang, uji turun-tak-hingga. Persamaan dengan struktur geometris yang lebih dalam mungkin memerlukan kurva eliptik atau hasil modularitas, dengan syarat teorema yang dipakai benar-benar mencakup kasus tersebut (Su et al.; Jaggia, 2013; TUM Lecture Notes, 2025).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode disebut cocok bila hipotesisnya sesuai dengan persamaan dan kesimpulannya mencakup objek yang sedang dicari. “Syarat perlu” membatasi kandidat, sedangkan “syarat cukup” memastikan bahwa kandidat yang memenuhi syarat memang solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan keputusan berikut: (1) pisahkan solusi nol dan kurangi faktor bersama; (2) uji paritas serta residu modulo bilangan kecil; (3) faktorkan atau ubah persamaan menjadi bentuk yang mempertahankan kesetaraan; (4) cari parameterisasi atau pasangan solusi yang menghasilkan solusi lebih kecil; dan (5) bila alat elementer tidak memadai, rumuskan objek geometris terkait lalu periksa teorema yang berlaku. Pada setiap tahap, catat apakah hasilnya eliminasi, syarat perlu, konstruksi solusi, atau klasifikasi lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $2x^4-y^4=z^2$, langkah awal modulo $16$ menyingkirkan paritas $x$ dan $y$ yang berbeda; hasil itu merupakan syarat perlu, bukan solusi akhir. Untuk $x^3+2y^3+4z^3=0$, tripel $(0,0,0)$ memberi nilai ruas kiri $0$ secara eksak, tetapi hanya menyelesaikan kasus trivial. Latihan: terapkan urutan keputusan pada kedua persamaan tersebut dan tandai satu kesimpulan yang belum dapat diperoleh dari pemeriksaan kongruensi saja.</p>
  <h4>Batas Cakupan</h4><p>Kerangka ini adalah panduan pemilihan metode, bukan algoritme yang dijamin berhenti atau menyelesaikan setiap persamaan Diophantine.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum studi kasus A–B, batas historis pada C, serta lompatan konseptual menuju kurva eliptik pada D. (Rujukan: Hardy &amp; Wright (1979).)</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memilih metode hanya karena berhasil pada contoh serupa; koreksinya ialah mencocokkan setiap hipotesis teorema dengan persamaan, domain, dan jenis kesimpulan yang diperlukan.</p>
  </details>
</details>

<h2>Penutup</h2>
<p>Seluruh 19 bab dan 98 subbab dalam cetak biru ini dirancang saling mengunci tanpa tumpang tindih dengan Buku 20–22 pada rumpun 05. Persamaan Diophantine. Setiap subbab memuat delapan label Brief kanonik berurutan, contoh numerik konkret dengan hasil akhir terverifikasi, serta rujukan bibliografis primer yang dapat ditelusuri.</p>
