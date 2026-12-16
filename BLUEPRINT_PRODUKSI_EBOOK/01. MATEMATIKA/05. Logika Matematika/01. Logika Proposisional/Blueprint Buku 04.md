<h1>Implikasi dan Biimplikasi</h1>
<h2>Daftar Bab Buku 04</h2>
<p><strong>Batas Cakupan:</strong> Buku <em>Implikasi dan Biimplikasi</em> membahas secara terstruktur logika kondisional dan bikondisional klasik — meliputi arah anteseden-konsekuen, tabel kebenaran $p \to q$, kebenaran hampa, konvers, invers, kontraposisi, biimplikasi $p \leftrightarrow q$, syarat perlu dan cukup, negasi implikasi $\neg(p \to q) \equiv p \land \neg q$, rangkaian implikasi, serta penerapannya pada aturan harian, definisi matematika, dan kajian kasus jaminan produk. Aturan inferensi formal berada pada Buku 12, pola argumen keliru berada pada Buku 31, dan teori kuantor penuh berada pada Rumpun 02 (Logika Predikat dan Inferensi).</p>
<p><strong>Konvensi Notasi &amp; Sumber Utama:</strong> Variabel proposisi menggunakan $p, q, r$; nilai kebenaran B (benar) dan S (salah); konjungsi $\land$, disjungsi $\lor$, negasi $\neg$, implikasi $\to$, biimplikasi $\leftrightarrow$, dan ekuivalensi logis $\equiv$. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>, <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>, <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth &amp; Ryan (2004)</a>, dan <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<details>
<summary><h2>Bab 1: Implikasi dan arahnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk, arah, dan pemaknaan implikasi material serta cara menerjemahkan kalimat bersyarat ke notasi. Pembahasan dibatasi pada logika proposisional; penalaran kausal dan ragam makna kondisional dalam bahasa sehari-hari hanya dibedakan seperlunya.</p>
<details>
<summary><h3>A. Struktur kalimat bersyarat jika-maka</h3></summary>
<p><strong>Brief:</strong> Kenali bentuk kalimat bersyarat sebagai hubungan antara syarat dan pernyataan yang mengikuti syarat tersebut.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari subbab ini, pembaca dapat mengenali pola “jika ..., maka ...”, memisahkan bagian syarat dari bagian hasil, dan menuliskannya sebagai proposisi majemuk $p \to q$ tanpa menukar urutannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kalimat bersyarat memuat dua proposisi: bagian setelah “jika” dan bagian setelah “maka”.</li>
<li>Kata “jika” umumnya memperkenalkan syarat, sedangkan “maka” memperkenalkan konsekuensi.</li>
<li>Bentuk bahasa dapat bervariasi: “jika $p$, maka $q$”, “$q$ jika $p$”, atau “$p$ hanya jika $q$”.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $p$ dan $q$ adalah proposisi, yakni kalimat yang memiliki nilai benar atau salah. Implikasi $p \to q$ dibaca “jika $p$, maka $q$”; $p$ disebut syarat yang diajukan, sedangkan $q$ adalah pernyataan yang dijanjikan berlaku apabila $p$ benar. Sebagai contoh, tetapkan $p$: “bilangan bulat $n$ habis dibagi 4” dan $q$: “$n$ genap”. Kalimat “Jika $n$ habis dibagi 4, maka $n$ genap” ditulis $p \to q$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguraikan kalimat, pertama-tama tandai “jika” atau ungkapan syarat yang sepadan. Kedua, tuliskan proposisi yang menjadi syarat sebagai $p$. Ketiga, identifikasi pernyataan yang diklaim mengikuti syarat itu sebagai $q$. Terakhir, tulis $p \to q$ dan baca kembali dengan urutan “jika $p$, maka $q$”. Implikasi material hanya salah ketika $p$ benar dan $q$ salah; nilai kebenarannya tidak menyatakan bahwa $p$ menyebabkan $q$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalimat “Jika lampu indikator menyala, maka perangkat sedang aktif” memiliki $p$: “lampu indikator menyala” dan $q$: “perangkat sedang aktif”, sehingga bentuknya $p \to q$. Latihan: tetapkan $r$: “suatu bilangan bulat habis dibagi 10” dan $s$: “bilangan itu berakhiran 0”. Tulislah kalimat bersyarat yang menyatakan $r \to s$, lalu sebutkan bagian syarat dan konsekuennya. Periksa jawaban dengan memastikan bahwa $r$ muncul sesudah “jika”, bukan sesudah “maka”.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini memperkenalkan pola kalimat dan notasi, bukan menguji kebenaran semua pernyataan dalam matematika atau bahasa sehari-hari. Kata “jika” juga dapat memiliki fungsi pragmatis yang tidak tercakup oleh tabel kebenaran proposisional.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan dua bagian kalimat menjadi bekal untuk menamai anteseden dan konsekuen pada Subbab B. Konvensi notasi dan tabel kebenaran implikasi dibahas dalam buku logika matematika, antara lain <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap urutan kata dalam seluruh kalimat selalu sama dengan urutan simbol. Pada “$q$ jika $p$”, syarat tetap $p$, sehingga bentuknya $p \to q$, bukan $q \to p$. Kesalahan lain adalah membaca tanda panah sebagai tanda sebab-akibat, padahal di sini tanda itu menyatakan hubungan kebenaran formal.</p>
</details>
<details>
<summary><h3>B. Anteseden dan konsekuen dalam proposisi majemuk</h3></summary>
<p><strong>Brief:</strong> Tetapkan nama dan fungsi setiap komponen implikasi agar pembacaan serta manipulasi notasi tetap terarah.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi anteseden dan konsekuen pada $p \to q$, menghubungkan keduanya dengan urutan kalimat, serta menentukan nilai implikasi dari nilai kebenaran komponennya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anteseden adalah proposisi di sebelah kiri tanda panah.</li>
<li>Konsekuen adalah proposisi di sebelah kanan tanda panah.</li>
<li>Istilah “syarat” dan “hasil” sering membantu membaca bentuk “jika-maka”, tetapi tidak otomatis menyatakan sebab dan akibat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam $p \to q$, proposisi $p$ disebut anteseden (atau hipotesis), sedangkan $q$ disebut konsekuen (atau kesimpulan). Sebutan tersebut menunjukkan posisi dan fungsi dalam bentuk implikasi. Tabel kebenarannya adalah: jika $p$ benar dan $q$ benar, implikasi benar; jika $p$ benar dan $q$ salah, implikasi salah; jika $p$ salah, implikasi benar, baik $q$ benar maupun salah. Karena itu, $p \to q$ ekuivalen dengan $\neg p \lor q$ dalam logika proposisional klasik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa bentuk yang sudah ditulis, lihat ekspresi tepat di kiri dan kanan tanda $\to$. Kemudian, bila nilai kebenaran diketahui, gunakan aturan: satu-satunya baris yang membuat implikasi salah ialah $p$ benar dan $q$ salah. Misalnya, untuk $p$: “6 habis dibagi 3” dan $q$: “6 genap”, kedua proposisi benar, sehingga $p \to q$ benar menurut tabel. Penetapan nilai ini tidak membuktikan bahwa hubungan tersebut merupakan penjelasan sebab-akibat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam “Jika suatu bilangan bulat habis dibagi 8, maka bilangan itu genap”, antesedennya adalah “bilangan bulat habis dibagi 8”, sedangkan konsekuennya adalah “bilangan itu genap”. Latihan: untuk $u$: “12 adalah bilangan prima” dan $v$: “12 lebih besar daripada 5”, tentukan anteseden dan konsekuen pada $u \to v$, lalu gunakan tabel kebenaran untuk menentukan nilai implikasi. Jawaban diperiksa dengan mencatat bahwa $u$ salah dan $v$ benar; baris dengan anteseden salah menghasilkan implikasi benar.</p>
<h4>Batas Cakupan</h4>
<p>Nilai benar pada tabel bukan bukti bahwa konsekuen dapat diturunkan dari anteseden berdasarkan definisi atau teorema matematika. Pembuktian hubungan matematis memerlukan premis dan aturan inferensi, yang akan dibedakan dari evaluasi proposisi dalam bab-bab lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Penamaan komponen mendukung pembahasan asimetri pada Subbab C. Uraian mengenai implikasi, anteseden, dan konsekuen juga dapat dirujuk pada <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyebut $q$ sebagai anteseden hanya karena $q$ muncul lebih dahulu dalam susunan kata. Dalam “$q$ jika $p$”, simbol yang berada di kiri tanda panah setelah diterjemahkan tetap $p$. Selain itu, jangan menyimpulkan bahwa anteseden benar hanya karena konsekuennya benar; implikasi tidak membalik arah penalaran tersebut.</p>
</details>
<details>
<summary><h3>C. Asimetri arah pada implikasi material</h3></summary>
<p><strong>Brief:</strong> Bandingkan implikasi dengan arah kebalikannya dan amati mengapa pertukaran anteseden serta konsekuen dapat mengubah nilai kebenaran.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan $p \to q$ dari $q \to p$, menguji keduanya menggunakan contoh dan tabel kebenaran, serta menghindari anggapan bahwa satu arah otomatis menjamin arah sebaliknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi memiliki urutan: anteseden berada di kiri dan konsekuen di kanan.</li>
<li>Kebalikan dari $p \to q$ adalah $q \to p$; kedua bentuk tidak ekuivalen pada semua penilaian.</li>
<li>Jika $p$ benar dan $q$ salah, $p \to q$ salah, sementara $q \to p$ benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk implikasi $p \to q$, bentuk kebalikannya ialah $q \to p$. Kebalikan bukan sekadar cara baca lain, melainkan proposisi majemuk dengan anteceden dan konsekuen tertukar. Contoh: $p$: “bilangan bulat $n$ habis dibagi 4” dan $q$: “$n$ genap”. Pernyataan $p \to q$ benar untuk setiap bilangan bulat, tetapi $q \to p$ tidak selalu benar: $n=6$ genap, tetapi tidak habis dibagi 4. Dua arah dapat dirangkum oleh $p \leftrightarrow q$, yang benar tepat ketika $p$ dan $q$ memiliki nilai kebenaran sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji apakah kebalikan mengikuti, cari kasus ketika anteseden kebalikan benar tetapi konsekuennya salah. Dalam contoh di atas, $n=6$ membuat $q$ benar dan $p$ salah, sehingga $q \to p$ salah. Jika kedua arah memang hendak dinyatakan, tulis $(p \to q) \land (q \to p)$ atau $p \leftrightarrow q$. Jangan mengganti $p \to q$ dengan biimplikasi tanpa alasan yang membenarkan kedua arah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan $p$: “sebuah persegi adalah persegi panjang” dan $q$: “sebuah persegi mempunyai empat sudut siku-siku”. Untuk objek yang sama, kedua pernyataan saling terkait; namun contoh ini perlu dibaca dengan definisi geometri yang dipakai. Latihan: tetapkan $p$: “$n$ habis dibagi 6” dan $q$: “$n$ habis dibagi 3”, dengan $n$ bilangan bulat. Nyatakan arah $p \to q$ dan $q \to p$, lalu uji arah kedua dengan $n=3$. Tunjukkan nilai $p$ dan $q$ untuk kasus itu dan simpulkan apakah $q \to p$ selalu benar.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas perbedaan nilai kebenaran antara implikasi dan kebalikannya. Istilah “kebalikan” di sini menunjuk pertukaran posisi, bukan negasi, kontraposisi, atau perubahan makna kata dalam bahasa sehari-hari.</p>
<h4>Keterkaitan</h4>
<p>Asimetri ini menjadi dasar untuk membaca kalimat “hanya jika” pada Subbab E dan membedakan implikasi dari biimplikasi pada bab berikutnya. Perlakuan formal atas implikasi dan ekuivalensi dapat dilihat pada <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan utama ialah menyimpulkan “jika $p$, maka $q$” dan “jika $q$, maka $p$” setara tanpa pengujian. Contoh bilangan genap yang tidak habis dibagi 4 membantah arah kebalikan. Jangan pula menyamakan kebalikan $q \to p$ dengan kontraposisi $\neg q \to \neg p$; keduanya berbeda bentuk, meskipun kontraposisi ekuivalen dengan implikasi asal.</p>
</details>
<details>
<summary><h3>D. Membedakan implikasi material dan hubungan sebab-akibat</h3></summary>
<p><strong>Brief:</strong> Pisahkan syarat kebenaran formal dari dugaan bahwa suatu peristiwa menimbulkan peristiwa lain.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan apa yang dinilai oleh implikasi material, mengenali batas informasi yang diberikan tanda $\to$, dan menghindari klaim kausal yang tidak didukung oleh kalimat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi material adalah operator proposisional dengan syarat kebenaran tertentu.</li>
<li>Hubungan sebab-akibat menyatakan keterkaitan kausal yang memerlukan informasi tambahan.</li>
<li>Jika anteseden salah, implikasi material benar menurut definisinya, tetapi ini tidak berarti ada peristiwa yang menyebabkan konsekuen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Implikasi material $p \to q$ bernilai salah hanya ketika $p$ benar dan $q$ salah; pada tiga kombinasi nilai lainnya, implikasi bernilai benar. Definisi formal ini tidak memasukkan mekanisme penyebab, urutan waktu, atau korelasi. Sebagai contoh, “Jika 2 adalah bilangan ganjil, maka Jakarta berada di Indonesia” memiliki anteseden salah dan konsekuen benar. Implikasi materialnya benar menurut tabel, tetapi bagian-bagiannya tidak membentuk penjelasan kausal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketika menemukan kalimat bersyarat, lakukan dua pemeriksaan terpisah. Pertama, tentukan bentuk proposisional dan nilai kebenaran $p \to q$ menurut tabel. Kedua, jika kalimat dimaksudkan sebagai klaim sebab-akibat, tanyakan bukti apa yang menghubungkan peristiwa $p$ dengan $q$, apakah ada faktor lain, dan apakah urutan waktunya sesuai. Hasil pemeriksaan formal tidak boleh dipakai sebagai bukti untuk pemeriksaan kausal. Pembahasan kondisional bahasa alami menunjukkan bahwa maknanya dapat melampaui analisis material; lihat <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil $p$: “sensor mendeteksi suhu di atas 80°C” dan $q$: “sistem mengaktifkan alarm”. Kalimat $p \to q$ menyatakan bahwa setiap kali kondisi yang dirumuskan sebagai $p$ benar, $q$ juga benar dalam model tersebut. Untuk menyatakan bahwa sensor menyebabkan alarm aktif, diperlukan keterangan tentang rancangan sistem dan hubungan kerja sensor, bukan tanda panah saja. Latihan: tulis satu contoh implikasi dengan anteseden salah dan konsekuen benar. Nyatakan nilai implikasi menurut tabel, kemudian jelaskan dalam satu kalimat mengapa nilai itu tidak membuktikan hubungan sebab-akibat.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membangun teori kausal, tidak menilai rancangan eksperimen, dan tidak memutuskan makna semua kalimat kondisional bahasa alami. Fokusnya ialah membatasi kesimpulan yang sah dari notasi proposisional $p \to q$.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini membantu pembaca menerjemahkan pernyataan matematika tanpa menambahkan makna empiris. Konsep implikasi material dalam sistem formal juga dibahas oleh Huth dan Ryan (2004).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa $p$ menyebabkan $q$ hanya karena ditulis $p \to q$. Jangan pula menganggap implikasi yang benar dengan anteseden salah sebagai laporan bahwa syarat tersebut pernah terjadi. Nilai formal tersebut mengikuti definisi operator; penilaian kausal memerlukan bukti dan kerangka analisis tersendiri.</p>
</details>
<details>
<summary><h3>E. Translasi kalimat bersyarat ke notasi p → q</h3></summary>
<p><strong>Brief:</strong> Latih penerjemahan kalimat bersyarat dengan memperhatikan penanda bahasa, cakupan negasi, dan arah syarat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menetapkan proposisi sederhana, menerjemahkan beberapa bentuk kalimat bersyarat ke $p \to q$, serta mengenali ungkapan “hanya jika” yang sering tertukar arahnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kalimat “jika $p$, maka $q$” dan “$q$ jika $p$” sama-sama menyatakan $p \to q$.</li>
<li>Kalimat “$p$ hanya jika $q$” juga menyatakan $p \to q$.</li>
<li>“$p$ jika dan hanya jika $q$” menyatakan dua arah, yakni $p \leftrightarrow q$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Translasi adalah pemetaan kalimat ke simbol dengan mempertahankan hubungan logisnya. Misalkan $p$: “siswa menyerahkan formulir” dan $q$: “siswa dapat mengikuti seleksi”. “Siswa dapat mengikuti seleksi jika siswa menyerahkan formulir” berarti $p \to q$, bukan $q \to p$. Ungkapan “hanya jika” menandai syarat perlu: “$p$ hanya jika $q$” berarti apabila $p$ terjadi, $q$ harus terjadi. Sebaliknya, “$p$ jika $q$” berarti $q \to p$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan dahulu arti setiap huruf tanpa meringkasnya secara ambigu. Lingkari penanda kondisional: “jika”, “hanya jika”, atau “jika dan hanya jika”. Untuk “$p$ jika $q$”, letakkan $q$ sebagai anteseden; untuk “$p$ hanya jika $q$”, letakkan $p$ sebagai anteseden. Jika ada negasi, masukkan operator $\neg$ pada proposisi yang tepat, misalnya “jika tidak hujan, jalan tetap kering” menjadi $\neg p \to q$, dengan $p$: “hujan” dan $q$: “jalan tetap kering”.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tetapkan $p$: “bilangan bulat $n$ habis dibagi 10” dan $q$: “digit terakhir $n$ adalah 0”. Kalimat “$n$ habis dibagi 10 hanya jika digit terakhirnya 0” diterjemahkan menjadi $p \to q$. Latihan: tetapkan $r$: “berkas dikirim sebelum pukul 17.00” dan $s$: “berkas diproses pada hari yang sama”. Terjemahkan “Berkas diproses pada hari yang sama jika berkas dikirim sebelum pukul 17.00” ke notasi. Lalu terjemahkan “Berkas dikirim sebelum pukul 17.00 hanya jika berkas diproses pada hari yang sama”. Keduanya menghasilkan $r \to s$; jelaskan penanda bahasa yang menentukan arah itu.</p>
<h4>Batas Cakupan</h4>
<p>Contoh translasi menganggap setiap bagian kalimat dapat diperlakukan sebagai proposisi. Kalimat yang memuat kuantor, waktu, modalitas, atau beberapa syarat sekaligus mungkin memerlukan logika yang lebih kaya daripada logika proposisional sederhana.</p>
<h4>Keterkaitan</h4>
<p>Kemampuan menerjemahkan kalimat adalah prasyarat untuk menguji arah implikasi pada Subbab F. Rujukan pengantar pembuktian dan pernyataan bersyarat tersedia dalam Velleman (2019).</p>
<h4>Kesalahan umum</h4>
<p>“Hanya jika” kerap diterjemahkan dengan arah terbalik. Gunakan parafrasa: “$p$ hanya jika $q$” berarti tidak mungkin $p$ benar sementara $q$ salah, sehingga bentuknya $p \to q$. Kesalahan lain ialah meniadakan seluruh kalimat tanpa memeriksa cakupan; $\neg(p \to q)$ ekuivalen dengan $p \land \neg q$, bukan sekadar $\neg p \to q$.</p>
</details>
<details>
<summary><h3>F. Uji cepat identifikasi arah anteseden ke konsekuen</h3></summary>
<p><strong>Brief:</strong> Terapkan pemeriksaan singkat untuk memastikan bahwa syarat ditempatkan sebagai anteseden dan pernyataan yang diikuti sebagai konsekuen.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memakai uji arah pada kalimat baru, memeriksa notasi yang dibuat, dan memberikan alasan singkat atas pilihan anteseden serta konsekuen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji dengan parafrasa “andaikan $p$ terjadi, pernyataan apa yang dijanjikan?”</li>
<li>Bandingkan urutan simbol dengan penanda bahasa, bukan semata-mata urutan kata.</li>
<li>Gunakan contoh tandingan untuk memeriksa apakah arah kebalikan dapat disimpulkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji arah adalah prosedur membaca yang memeriksa fungsi setiap proposisi dalam $p \to q$. Tanyakan: “Jika $p$ benar, apa yang diklaim harus benar?” Jawaban atas pertanyaan kedua menjadi $q$. Uji ini tidak menyatakan bahwa $p$ benar atau bahwa $q$ benar; uji ini hanya menetapkan susunan implikasi. Sebagai pemeriksaan tambahan, bentuk tabel menunjukkan bahwa satu-satunya keadaan yang membantah $p \to q$ ialah $p$ benar dan $q$ salah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan empat langkah berikut. (1) Pecah kalimat menjadi dua proposisi bernama. (2) Parafrasakan dengan “jika ... maka ...”. (3) Letakkan bagian setelah “jika” sebagai anteseden di kiri $\to$, dan bagian setelah “maka” sebagai konsekuen di kanan. (4) Uji kebalikan dengan mencari contoh ketika konsekuen benar tetapi anteseden salah. Jika contoh itu ada, jangan menulis $p \leftrightarrow q$ tanpa syarat tambahan. Untuk kalimat “$q$ jika $p$”, parafrasa langkah kedua menjadi “jika $p$, maka $q$”.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalimat “Akun dapat masuk jika kata sandi benar” menetapkan $p$: “kata sandi benar” dan $q$: “akun dapat masuk”, sehingga ditulis $p \to q$. Uji cepatnya: jika kata sandi benar, apa yang dinyatakan? Akun dapat masuk. Latihan operasional: gunakan $a$: “suatu bilangan bulat habis dibagi 5” dan $b$: “digit terakhirnya 0 atau 5”. Terjemahkan “Digit terakhir bilangan itu 0 atau 5 jika bilangan itu habis dibagi 5”, tunjukkan arah panah, lalu uji kebalikannya dengan $n=15$. Catat nilai $a$ dan $b$ untuk menentukan apakah contoh tersebut membantah arah kebalikan.</p>
<h4>Batas Cakupan</h4>
<p>Uji ini merupakan alat identifikasi arah, bukan metode pembuktian teorema dan bukan pengganti analisis tata bahasa untuk kalimat kompleks. Jika sebuah kalimat ambigu, nyatakan tafsir yang dipilih sebelum menulis simbol.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum struktur pada Subbab A, istilah pada Subbab B, dan kewaspadaan terhadap arah kebalikan pada Subbab C. Notasi $\to$ dan $\leftrightarrow$ harus tetap dibedakan karena implikasi menyatakan satu arah, sedangkan biimplikasi menyatakan kedua arah. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4>
<p>Jangan menentukan arah hanya dari posisi kalimat pertama atau dari urutan nama proposisi. Jangan menambahkan arah kedua karena contoh yang diuji kebetulan memenuhi keduanya. Untuk menyatakan $p \leftrightarrow q$, kedua implikasi harus benar; satu contoh yang mendukung $p \to q$ belum cukup untuk memastikan $q \to p$.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Tabel kebenaran implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menentukan nilai kebenaran implikasi material melalui tabel, kasus sehari-hari, dan bentuk ekuivalennya. Pembahasan dibatasi pada logika proposisional klasik; makna kondisional dalam percakapan sehari-hari tidak selalu sama dengan nilai tabel tersebut.</p>
<details>
<summary><h3>A. Kondisi tunggal yang menyalahkan implikasi (B → S)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kapan pernyataan bersyarat bernilai salah dengan memeriksa anteseden dan konsekuennya. Subbab ini menetapkan pola pemeriksaan yang dipakai pada tabel empat baris di subbab berikutnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anteseden adalah bagian yang dinyatakan setelah “jika”; konsekuen adalah bagian setelah “maka”.</li>
<li>Implikasi hanya salah saat syarat terpenuhi, tetapi hasil yang dijanjikan tidak terjadi.</li>
<li>Tiga pasangan nilai lainnya menghasilkan implikasi benar dalam semantik material.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $B$ adalah proposisi “saya mengirim berkas sebelum pukul 17.00” dan $S$ adalah proposisi “saya menerima tanda terima”. Implikasi $B \to S$ dibaca “jika $B$, maka $S$”. Dalam notasi proposisional, $B$ disebut anteseden dan $S$ disebut konsekuen. Nilai kebenaran proposisi ditulis benar (B) atau salah (S); simbol S untuk proposisi konsekuen pada judul tidak dengan sendirinya berarti nilai salah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan penentunya adalah $B \to S$ salah jika dan hanya jika $B$ benar serta $S$ salah. Untuk memeriksa sebuah kasus, tentukan dahulu nilai $B$, lalu nilai $S$, kemudian cocokkan pasangan itu dengan aturan tersebut. Jangan menyimpulkan bahwa implikasi salah hanya karena antesedennya salah atau karena konsekuennya salah: jika anteseden salah, implikasi material tetap benar, apa pun nilai konsekuennya. Aturan ini merupakan definisi tabel kebenaran, bukan klaim bahwa setiap janji sehari-hari terasa masuk akal saat syaratnya tidak terpenuhi. Rujuk pembahasan implikasi proposisional dalam <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan pernyataannya “Jika saya mengirim berkas sebelum pukul 17.00, saya menerima tanda terima.” Jika berkas dikirim sebelum pukul 17.00 tetapi tanda terima tidak diterima, pasangan nilainya B,S sehingga implikasi salah. Jika berkas tidak dikirim sebelum pukul 17.00, pasangan nilainya S,B atau S,S dan implikasi bernilai benar menurut definisi material, tanpa menyatakan apakah tanda terima itu lazim diterima. <strong>Latihan:</strong> Untuk $B$ = “lampu menyala” dan $S$ = “ruangan terang”, tentukan nilai $B \to S$ saat lampu menyala tetapi ruangan tidak terang. <strong>Kunci:</strong> salah, sebab pasangan nilainya B,S.</p>
<h4>Batas Cakupan</h4>
<p>Aturan di sini hanya menetapkan nilai kebenaran implikasi material dalam logika klasik. Bab ini tidak menilai hubungan sebab-akibat, kewajaran janji, atau apakah anteseden cukup masuk akal untuk diucapkan.</p>
<h4>Keterkaitan</h4>
<p>Pola satu-satunya pasangan yang salah menjadi dasar penyusunan empat baris pada subbab B. Setelah itu, pola yang sama akan digunakan untuk menguji janji dan rumus majemuk.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap implikasi salah setiap kali konsekuennya salah. Padahal, saat anteseden juga salah, nilai implikasinya benar. Kesalahan lain ialah membaca tanda panah sebagai hubungan sebab-akibat; simbol $B \to S$ hanya menyatakan hubungan nilai kebenaran menurut definisi yang sedang digunakan.</p>
</details>
<details>
<summary><h3>B. Konstruksi tabel kebenaran empat baris p → q</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dan membaca tabel kebenaran lengkap untuk implikasi dua proposisi. Tabel ini memastikan bahwa setiap kemungkinan pasangan nilai $p$ dan $q$ telah diperiksa tepat satu kali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua proposisi memiliki empat pasangan nilai yang mungkin.</li>
<li>Urutan baris harus konsisten agar kolom hasil mudah diperiksa.</li>
<li>Kolom $p \to q$ ditentukan dari pasangan nilai pada kolom $p$ dan $q$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Huruf $p$ dan $q$ mewakili proposisi yang masing-masing dapat bernilai B atau S. Tabel kebenaran mencantumkan seluruh kemungkinan penetapan nilai tersebut dan nilai rumus yang dihasilkan. Untuk menghindari tertukar, B berarti benar dan S berarti salah; keduanya bukan nama variabel. Tabel menggunakan semantik implikasi material yang didefinisikan pada subbab A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membangun tabel, tulis empat pasangan $(p,q)$: (B,B), (B,S), (S,B), dan (S,S). Isikan kolom hasil dengan menerapkan aturan bahwa $p \to q$ salah hanya pada pasangan (B,S). Tabel lengkapnya adalah:</p>
<table>
<thead><tr><th>$p$</th><th>$q$</th><th>$p \to q$</th></tr></thead>
<tbody>
<tr><td>B</td><td>B</td><td>B</td></tr>
<tr><td>B</td><td>S</td><td>S</td></tr>
<tr><td>S</td><td>B</td><td>B</td></tr>
<tr><td>S</td><td>S</td><td>B</td></tr>
</tbody>
</table>
<p>Kolom $p$ dapat ditulis B, B, S, S, sedangkan kolom $q$ ditulis B, S, B, S. Pola itu mencakup seluruh kombinasi tanpa pengulangan. Penyajian tabel proposisional dan evaluasi rumus dapat dibandingkan dengan pembahasan dalam <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a> dan Rosen (2019).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $p$ berarti “bilangan bulat $n$ habis dibagi 4” dan $q$ berarti “$n$ genap”, untuk $n=12$ kedua proposisi benar sehingga baris yang dipakai adalah B,B dan implikasi benar. Tabel itu menilai bentuk $p \to q$ pada satu penetapan nilai; ia belum membuktikan bahwa implikasi tersebut benar untuk semua bilangan bulat. <strong>Latihan:</strong> Salin tabel dan lingkari baris yang membuat $p \to q$ salah. <strong>Kunci:</strong> baris $p=$B, $q=$S saja. <strong>Latihan lanjutan:</strong> Jika $p=$S dan $q=$B, tentukan hasilnya dan sebutkan alasannya. <strong>Kunci:</strong> B, karena anteseden salah.</p>
<h4>Batas Cakupan</h4>
<p>Tabel ini memuat tepat dua proposisi sederhana dan satu operator implikasi. Tabel untuk rumus yang memiliki lebih banyak variabel memerlukan lebih banyak baris; cara mengevaluasi kolom rumus majemuk dibahas pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Empat baris menjadi rujukan untuk memeriksa kalimat bersyarat pada subbab C. Baris hasilnya juga dapat dibandingkan dengan tabel bentuk ekuivalen $ \neg p \lor q $ pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghilangkan baris S,S hanya karena syarat tidak terjadi; baris itu tetap bagian dari tabel lengkap. Jangan pula menyalin nilai $q$ langsung menjadi nilai implikasi: saat $p=$S dan $q=$S, nilai $p \to q$ tetap B.</p>
</details>
<details>
<summary><h3>C. Verifikasi kasus janji dan pelanggaran syarat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kalimat bersyarat dengan memisahkan terpenuhi atau tidaknya syarat dari terlaksana atau tidaknya konsekuen. Pemeriksaan ini membantu menghindari penilaian berdasarkan kesan tentang janji semata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ubah kalimat menjadi anteseden $p$ dan konsekuen $q$ tanpa mengubah maknanya.</li>
<li>Catat fakta kasus sebagai pasangan nilai $p,q$.</li>
<li>Identifikasi pelanggaran implikasi sebagai keadaan $p$ benar dan $q$ salah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam contoh “Jika formulir diajukan sebelum tenggat, permohonan diproses pada hari yang sama”, tetapkan $p$ = “formulir diajukan sebelum tenggat” dan $q$ = “permohonan diproses pada hari yang sama”. Kalimat itu dimodelkan sebagai $p \to q$. Pelanggaran menurut tabel terjadi jika pemohon memenuhi syarat, tetapi permohonan tidak diproses pada hari yang sama. Jika syarat tidak dipenuhi, model material tidak menyatakan bahwa konsekuen pasti terjadi maupun pasti tidak terjadi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi sebuah kasus melalui empat langkah: tulis proposisi syarat dan hasil; tentukan fakta yang membuat masing-masing bernilai B atau S; bentuk pasangan nilai; lalu cocokkan dengan tabel $p \to q$. Kasus B,B memenuhi implikasi; B,S merupakan satu-satunya pelanggaran; S,B dan S,S tetap menghasilkan B dalam penilaian material. Prosedur ini tidak membuktikan bahwa kebijakan tersebut adil, realistis, atau telah dijalankan dengan benar. Perbedaan antara kondisional formal dan pembacaan kondisional dalam bahasa alami juga menjadi perhatian dalam <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aturan layanan berbunyi, “Jika pelanggan menunjukkan kartu anggota, pelanggan mendapat potongan 10%.” Rani menunjukkan kartu dan tidak mendapat potongan; $p=$B dan $q=$S, sehingga implikasi bernilai S. Dito tidak menunjukkan kartu dan tidak mendapat potongan; $p=$S dan $q=$S, sehingga implikasi bernilai B dalam tabel material. Penilaian kedua tidak membuktikan bahwa layanan mematuhi maksud aturan dalam segala situasi; ia hanya menerapkan definisi logis. <strong>Latihan:</strong> Untuk aturan “Jika suhu turun di bawah 0°C, alarm aktif”, tentukan hasil saat suhu turun di bawah 0°C dan alarm tidak aktif. <strong>Kunci:</strong> salah, pasangan B,S.</p>
<h4>Batas Cakupan</h4>
<p>Contoh janji dipakai untuk memetakan struktur kalimat, bukan untuk memberikan nasihat hukum atau menetapkan tanggung jawab. Kalimat bersyarat yang memuat pengecualian, waktu, atau beberapa syarat perlu diterjemahkan lebih cermat sebelum diuji dengan tabel dua proposisi.</p>
<h4>Keterkaitan</h4>
<p>Kasus janji menghubungkan aturan abstrak subbab A dengan tabel lengkap subbab B. Setelah pasangan nilai dikenali, subbab D memberi cara lain untuk memverifikasi hasil yang sama.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan “syarat tidak dipenuhi” dengan “janji dilanggar”. Pelanggaran pada bentuk $p \to q$ mensyaratkan $p$ benar dan $q$ salah. Jangan pula menyimpulkan bahwa implikasi material menyatakan hubungan sebab-akibat hanya karena kalimatnya memakai kata “jika”.</p>
</details>
<details>
<summary><h3>D. Ekuivalensi implikasi sebagai ¬p ∨ q</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa implikasi $p \to q$ memiliki nilai kebenaran yang sama dengan disjungsi $\neg p \lor q$. Ekuivalensi ini menyediakan cara alternatif untuk menghitung dan memeriksa nilai implikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Negasi $\neg p$ bernilai benar ketika $p$ salah.</li>
<li>Disjungsi $\neg p \lor q$ bernilai salah hanya jika kedua bagiannya salah.</li>
<li>Kedua rumus dibandingkan pada seluruh empat pasangan nilai $p,q$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus $p \to q$ ekuivalen secara logis dengan $\neg p \lor q$, ditulis $p \to q \equiv \neg p \lor q$. Disjungsi $\lor$ bernilai benar jika setidaknya salah satu komponennya benar. Negasi $\neg p$ membalik nilai $p$. Karena itu, ketika $p$ salah, $\neg p$ benar dan disjungsi benar; ketika $p$ benar, nilai disjungsi mengikuti nilai $q$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa ekuivalensi, buat kolom $p$, $q$, $p \to q$, $\neg p$, dan $\neg p \lor q$. Pada baris B,B, kolom hasil kedua rumus bernilai B; pada B,S, keduanya S; pada S,B, keduanya B; dan pada S,S, keduanya B. Kolom $p \to q$ dan $\neg p \lor q$ sama di setiap baris, maka keduanya ekuivalen. Cara hitung langsungnya: negasikan anteseden, lalu lakukan disjungsi dengan konsekuen. Prinsip ini dibahas dalam sumber logika matematika seperti Rosen (2019) dan <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil $p=$ “7 adalah bilangan genap” dan $q=$ “7 lebih besar dari 3”. Nilainya S dan B. Bentuk implikasi $p \to q$ bernilai B; bentuk $\neg p \lor q$ juga bernilai B karena $\neg p$ benar. <strong>Latihan:</strong> Tentukan nilai $\neg p \lor q$ saat $p=$B dan $q=$S, lalu bandingkan dengan $p \to q$. <strong>Kunci:</strong> $\neg p$ bernilai S; S $\lor$ S bernilai S, sama dengan $p \to q$. <strong>Latihan lanjutan:</strong> Sebutkan baris yang membuat kedua rumus salah. <strong>Kunci:</strong> $p=$B dan $q=$S.</p>
<h4>Batas Cakupan</h4>
<p>Ekuivalensi berlaku untuk implikasi material dan operator proposisional klasik yang digunakan di sini. Kesamaan ini tidak menyatakan bahwa pembacaan percakapan sehari-hari atas “jika” selalu dapat diganti begitu saja dengan “atau tidak”.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memberi metode verifikasi kedua setelah aturan satu baris salah dan tabel empat baris. Bentuk $\neg p \lor q$ juga berguna saat implikasi menjadi bagian dari rumus majemuk yang diperiksa pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Hati-hati menempatkan negasi: bentuk yang benar adalah $\neg p \lor q$, bukan $p \lor \neg q$. Ingat pula bahwa disjungsi inklusif bernilai benar jika kedua bagian sama-sama benar; simbol $\lor$ tidak berarti “salah satu saja, tetapi bukan keduanya”.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan konsistensi nilai kebenaran pada rumus majemuk</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi rumus yang memuat implikasi bersama operator lain secara tertib dan menguji konsistensi hasil dengan bentuk ekuivalennya. Fokusnya adalah pengisian kolom demi kolom, bukan penilaian validitas argumen yang lebih luas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hitung jumlah baris berdasarkan banyaknya proposisi sederhana.</li>
<li>Isi kolom dasar untuk setiap variabel sebelum kolom rumus majemuk.</li>
<li>Kerjakan subrumus sesuai tanda kurung dan definisi operator.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus majemuk dibentuk dengan menggabungkan proposisi dan operator seperti $\neg$, $\land$, $\lor$, serta $\to$. Untuk dua variabel $p$ dan $q$, tabel memiliki $2^2=4$ baris. Sebuah rumus konsisten secara perhitungan apabila setiap kolom antara mengikuti nilai kolom sebelumnya dan definisi operatornya. Pemeriksaan ini mendeteksi kekeliruan evaluasi; istilah tersebut di sini tidak berarti bahwa rumus pasti benar pada semua baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh yang diperiksa ialah $(p \to q) \land p$. Buat empat baris untuk $p,q$, hitung $p \to q$, kemudian gabungkan hasilnya dengan $p$ menggunakan $\land$. Secara terpisah, hitung juga $(\neg p \lor q) \land p$. Karena $p \to q \equiv \neg p \lor q$, dua kolom akhir harus sama untuk setiap baris. Hasilnya: B,B menghasilkan B; B,S menghasilkan S; S,B menghasilkan S; S,S menghasilkan S. Untuk rumus dengan lebih banyak variabel, jumlah baris adalah $2^n$ bagi $n$ proposisi sederhana. Praktik evaluasi bertahap ini sejalan dengan pembahasan logika proposisional dalam Huth dan Ryan (2004).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada baris $p=$B, $q=$B, implikasi $p \to q$ bernilai B; karena $p$ juga B, konjungsi $(p \to q) \land p$ bernilai B. Pada baris $p=$B, $q=$S, implikasi bernilai S sehingga konjungsinya S. <strong>Latihan:</strong> Lengkapi nilai $(p \to q) \land p$ untuk $p=$S, $q=$B dan bandingkan dengan $(\neg p \lor q) \land p$. <strong>Kunci:</strong> keduanya S; implikasi bernilai B, tetapi konjungsi dengan $p=$S bernilai S. <strong>Latihan lanjutan:</strong> Untuk $p=$S, $q=$S, tentukan nilai $\neg p \lor q$. <strong>Kunci:</strong> B, sebab $\neg p$ bernilai B.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menggunakan tabel proposisional klasik dengan operator yang telah disebutkan. Pembuktian argumen, kuantor, dan logika dengan lebih dari dua nilai kebenaran berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Pengisian kolom menggabungkan aturan implikasi subbab A, konstruksi tabel subbab B, dan ekuivalensi subbab D. Pemeriksaan kasus seperti pada subbab C dapat menjadi sumber nilai untuk baris tertentu sebelum seluruh tabel disusun.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghitung konjungsi sebelum nilai subrumus implikasi tersedia. Kesalahan lain ialah mengabaikan tanda kurung atau mengganti $\land$ dengan $\lor$ tanpa dasar. Jika dua bentuk ekuivalen menghasilkan kolom akhir berbeda, periksa kembali nilai negasi, urutan operasi, dan baris yang sedang dihitung.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Implikasi dengan anteseden salah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas nilai kebenaran implikasi material ketika antesedennya salah, baik melalui tabel kebenaran maupun penerapannya dalam pembuktian. Pembahasan dibatasi pada logika klasik proposisional; penafsiran janji dan kalimat bersyarat dalam percakapan sehari-hari dapat berbeda.</p>
<details>
<summary><h3>A. Prinsip kebenaran hampa (vacuous truth)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan aturan nilai kebenaran implikasi material dan menjelaskan mengapa implikasi beranteseden salah dinilai benar.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari bagian ini, pembaca dapat menentukan nilai $p \to q$ saat $p$ salah, membedakannya dari nilai $q$, serta menerangkan arti “benar secara hampa” tanpa menganggap bahwa anteseden yang salah membuat konsekuen ikut benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi material hanya salah pada satu baris tabel kebenaran: anteseden benar dan konsekuen salah.</li>
<li>Jika anteseden salah, implikasi bernilai benar, terlepas dari nilai konsekuennya.</li>
<li>Kebenaran hampa merupakan penilaian terhadap keseluruhan pernyataan bersyarat, bukan pernyataan bahwa konsekuennya telah terjadi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam logika proposisional klasik, $p \to q$ dibaca “jika $p$, maka $q$”. Nilai kebenaran implikasi ditentukan oleh pasangan nilai $p$ dan $q$: $p \to q$ salah tepat ketika $p$ benar dan $q$ salah. Oleh sebab itu, untuk $p$ salah, baik saat $q$ benar maupun saat $q$ salah, $p \to q$ bernilai benar. Istilah <em>kebenaran hampa</em> menamai hasil penilaian ini ketika tidak ada keadaan yang memenuhi anteseden.</p>
<p>Tabel ringkasnya: jika $p$ benar dan $q$ benar, implikasi benar; jika $p$ benar dan $q$ salah, implikasi salah; jika $p$ salah dan $q$ benar, implikasi benar; jika $p$ salah dan $q$ salah, implikasi juga benar. Hubungan ekuivalennya adalah $p \to q \equiv \neg p \lor q$. Tabel dan ekuivalensi ini dibahas dalam <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji implikasi, tentukan nilai anteseden terlebih dahulu. Jika anteseden salah, tandai $p \to q$ benar dan berhenti; nilai konsekuen tidak mengubah hasil. Jika anteseden benar, periksa konsekuen: hasilnya sama dengan nilai $q$. Prosedur ini menghindari kekeliruan mencampuradukkan “implikasi benar” dengan “konsekuen benar”.</p>
<p>Contoh evaluasi: tetapkan $p$ sebagai “8 adalah bilangan ganjil” dan $q$ sebagai “8 lebih besar dari 2”. Karena $p$ salah dan $q$ benar, $p \to q$ bernilai benar. Jika $q$ diganti dengan “8 kurang dari 0”, anteseden tetap salah dan implikasi tetap bernilai benar; hal itu tidak menjadikan kalimat “8 kurang dari 0” benar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh operasional: dalam suatu penilaian, $p$ salah dan $q$ salah. Maka $\neg p$ benar, sehingga $\neg p \lor q$ benar dan, berdasarkan ekuivalensi, $p \to q$ benar. Latihan: untuk $p$ = “15 habis dibagi 4” dan $q$ = “15 lebih kecil dari 10”, tentukan nilai $p$, $q$, dan $p \to q$. Ulangi dengan $q$ = “15 bilangan ganjil”. Tuliskan alasan singkat yang menyebutkan apakah nilai $q$ memengaruhi hasil.</p>
<h4>Batas Cakupan</h4>
<p>Aturan ini berlaku bagi implikasi material dalam logika klasik. Aturan tersebut tidak dengan sendirinya menjelaskan hubungan sebab-akibat, niat pembicara, janji, atau hubungan relevansi antara dua kejadian.</p>
<h4>Keterkaitan</h4>
<p>Aturan kebenaran hampa dipakai saat membuktikan pernyataan “jika ... maka ...”, khususnya pada domain atau kasus yang tidak memenuhi anteseden. Ekuivalensi $p \to q \equiv \neg p \lor q$ juga menjadi landasan pengujian dengan tabel kebenaran.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menyimpulkan bahwa $q$ benar hanya karena $p \to q$ benar. Kesimpulan itu tidak sah jika $p$ salah. Kesalahan lain ialah menganggap implikasi salah setiap kali konsekuennya salah; implikasi dengan anteseden salah tetap benar dalam logika material.</p>
</details>
<details>
<summary><h3>B. Landasan aksiomatik dan alasan logis di balik S → B dan S → S</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan ekuivalensi logis yang mendasari kebenaran hampa, lalu membedakan hasil suatu penilaian dari tautologi yang benar pada semua penilaian.</p>
<h4>Tujuan</h4>
<p>Pembaca diharapkan dapat menguraikan $S \to B$ menjadi disjungsi, membuktikan $S \to S$ sebagai tautologi, serta menyebutkan asumsi yang diperlukan agar $S \to B$ bernilai benar karena antesedennya salah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi material dapat ditulis sebagai disjungsi $\neg S \lor B$.</li>
<li>$S \to S$ benar untuk setiap nilai $S$, bukan hanya ketika $S$ salah.</li>
<li>$S \to B$ bukan tautologi tanpa syarat; implikasi itu benar pada penilaian tertentu ketika $S$ salah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $S$ sebagai anteseden dan $B$ sebagai konsekuen. Tanda $\to$ menyatakan implikasi material. Ekuivalensi $S \to B \equiv \neg S \lor B$ menyatakan bahwa kedua formula memiliki nilai kebenaran sama pada setiap penilaian. Ketika $S$ salah, $\neg S$ benar sehingga disjungsi $\neg S \lor B$ benar, apa pun nilai $B$.</p>
<p>Untuk $S \to S$, bentuk ekuivalennya adalah $\neg S \lor S$. Hukum tertium non datur menyatakan bahwa salah satu dari $S$ atau $\neg S$ benar dalam logika klasik; karena itu $\neg S \lor S$ selalu benar. Formula yang selalu benar disebut tautologi. Sebaliknya, $S \to B$ hanya menjadi benar karena anteseden salah pada penilaian yang memenuhi $\neg S$; jika $S$ benar dan $B$ salah, formula tersebut salah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji formula, gunakan aturan penggantian $S \to B$ dengan $\neg S \lor B$. Periksa nilai kedua bagian disjungsi: disjungsi bernilai benar jika setidaknya satu bagiannya benar. Untuk membuktikan $S \to S$ tautologi, susun dua kasus: bila $S$ benar, konsekuen juga benar; bila $S$ salah, anteseden salah. Kedua kasus menghasilkan implikasi benar.</p>
<p>Contoh penilaian: andaikan $S$ salah dan $B$ salah. Maka $\neg S$ benar dan $B$ salah, sehingga $\neg S \lor B$ benar. Jika $S$ benar dan $B$ salah, kedua bagian disjungsi salah sehingga implikasinya salah. Kontras ini menunjukkan mengapa anteseden harus diperiksa sebelum menyatakan bahwa $S \to B$ benar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan $S$ berarti “bilangan 9 genap” dan $B$ berarti “segitiga memiliki empat sisi”. Keduanya salah, tetapi $S \to B$ benar secara material karena $S$ salah. Adapun $S \to S$ tetap benar, termasuk jika nilai $S$ diubah menjadi benar. Latihan: buat tabel empat baris untuk $S \to B$, kemudian buat tabel dua baris untuk $S \to S$. Tandai baris yang menunjukkan kebenaran hampa dan baris yang menunjukkan bahwa $S \to S$ merupakan tautologi.</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini membahas semantik tabel kebenaran klasik dan ekuivalensi formula. “Landasan aksiomatik” di sini tidak berarti bahwa setiap implikasi dengan bentuk $S \to B$ dapat diterima sebagai teorema; kebenarannya tetap bergantung pada nilai proposisi atau pada pembuktian premis yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan antara tautologi dan kebenaran pada satu penilaian membantu membaca pembuktian formal. Pembahasan implikasi, ekuivalensi, dan penalaran proposisional tersedia dalam <a href="https://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a> serta <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyebut $S \to B$ tautologi hanya karena $S$ kebetulan salah pada satu contoh. Tautologi harus benar untuk semua penilaian. Jangan pula menyamakan $S \to S$ dengan klaim bahwa $S$ benar: formula itu menyatakan bahwa sebuah proposisi mengimplikasikan dirinya sendiri, bukan menetapkan nilai proposisi tersebut.</p>
</details>
<details>
<summary><h3>C. Ilustrasi janji tak terpenuhi dalam konteks sehari-hari</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggunakan contoh janji untuk menguji perbedaan antara pembacaan percakapan sehari-hari dan evaluasi implikasi material.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memformalkan kalimat bersyarat sederhana, mengevaluasi nilai materialnya ketika syarat tidak terjadi, serta menjelaskan mengapa penilaian logis itu belum tentu sama dengan penilaian terhadap janji dalam percakapan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kalimat “jika $S$, maka $B$” dapat diberi bentuk proposisional $S \to B$ bila konteksnya memang menyatakan kondisi tersebut.</li>
<li>Jika syarat $S$ tidak terjadi, implikasi material dinilai benar, tanpa menyatakan bahwa janji telah dipenuhi.</li>
<li>Dalam percakapan, pendengar dapat mengharapkan hubungan relevan atau tindakan tertentu yang tidak tercakup dalam tabel kebenaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan seseorang berkata, “Jika kamu mengirimkan formulir sebelum pukul 12.00, saya akan memeriksa berkasmu hari ini.” Tetapkan $S$ = “formulir dikirim sebelum pukul 12.00” dan $B$ = “berkas diperiksa hari ini”. Bentuk material kalimat bersyaratnya ialah $S \to B$. Jika formulir dikirim pukul 13.00, maka $S$ salah. Dalam tabel kebenaran, $S \to B$ benar, baik pemeriksaan terjadi maupun tidak.</p>
<p>Hasil tersebut bukan putusan bahwa pembicara telah menepati janji atau bertindak adil. Dalam pemakaian bahasa, janji dapat membawa harapan bahwa jika syarat tidak terpenuhi, tindakan yang dijanjikan tidak perlu dilakukan; pendengar juga bisa menilai kewajaran pembicara berdasarkan konteks. Kajian tentang perbedaan makna kondisional dalam bahasa dan kondisional material dibahas oleh <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Formalkan kalimat dengan langkah berikut: (1) nyatakan syarat sebagai proposisi $S$; (2) nyatakan hasil sebagai proposisi $B$; (3) tentukan apakah kalimat tersebut dimaksudkan sebagai implikasi material; (4) tetapkan nilai aktual $S$ dan $B$; (5) evaluasi $S \to B$. Jika langkah ketiga tidak dapat dipastikan, jangan langsung menganggap semua nuansa kalimat percakapan sudah terwakili oleh formula.</p>
<p>Perbandingan dua keadaan memperjelas hasil. Formulir dikirim pukul 11.30 dan berkas diperiksa hari itu: $S$ benar, $B$ benar, sehingga implikasi benar. Formulir dikirim pukul 13.00 dan berkas tidak diperiksa: $S$ salah, $B$ salah, sehingga implikasi material tetap benar. Dalam pembacaan janji, keadaan kedua mungkin dinilai sebagai “syarat tidak terpenuhi”, tetapi itu penilaian pragmatis, bukan perubahan tabel kebenaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh kedua: “Jika bus tiba sebelum pukul 08.00, saya akan menunggu di halte.” Bus tiba pukul 08.10 dan penutur tidak menunggu. Dengan $S$ = bus tiba sebelum pukul 08.00 dan $B$ = penutur menunggu, kedua proposisi salah sehingga $S \to B$ benar secara material. Latihan: ubah waktu kedatangan menjadi pukul 07.50 dan tetapkan penutur tetap tidak menunggu. Tentukan nilai $S$, $B$, dan $S \to B$. Setelah itu, jelaskan dalam satu kalimat mengapa hasil logis tersebut dapat berbeda dari penilaian pendengar terhadap janji.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini tidak memberikan aturan etika untuk menilai janji dan tidak menyatakan bahwa setiap kalimat bersyarat sehari-hari harus dibaca sebagai implikasi material. Tujuannya hanya memisahkan evaluasi formula dari maksud, kewajiban, dan implikatur percakapan.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan dua pembacaan ini penting sebelum memakai logika formal untuk menganalisis pernyataan lisan. Pembaca dapat membandingkan tabel kebenaran dari Subbab A dengan pembahasan kondisional bahasa alami pada sumber Edgington yang dirujuk di atas.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menyimpulkan bahwa, karena formula benar, pembicara pasti memenuhi janji. Kesalahan kedua ialah menyimpulkan bahwa, ketika syarat gagal, konsekuen salah. Keduanya tidak mengikuti nilai $S \to B$: pada anteseden salah, formula benar tanpa menentukan nilai $B$.</p>
</details>
<details>
<summary><h3>D. Penafsiran kebenaran hampa dalam pembuktian matematika</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan implikasi beranteseden salah dengan pembuktian pernyataan universal dan pembuktian langsung, termasuk kasus ketika tidak ada objek yang memenuhi syarat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bentuk $P(x) \to Q(x)$ dalam pernyataan universal, mengevaluasi kasus ketika $P(x)$ salah, dan membedakan pembuktian yang sah dari penggunaan kebenaran hampa untuk menghindari kewajiban membuktikan kasus yang memang ada.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan “untuk setiap $x$, jika $P(x)$ maka $Q(x)$” menyatakan $\forall x\,(P(x) \to Q(x))$.</li>
<li>Objek yang tidak memenuhi $P$ tidak menjadi contoh penyangkal bagi implikasi tersebut.</li>
<li>Jika tidak ada objek dalam domain yang memenuhi $P$, pernyataan universal bersyarat itu benar secara hampa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan domainnya bilangan bulat dan pernyataan yang hendak dibuktikan ialah “untuk setiap bilangan bulat $n$, jika $n$ bilangan bulat genap dan ganjil, maka $n^2=7$.” Dengan $P(n)$ menyatakan “$n$ genap dan ganjil” dan $Q(n)$ menyatakan “$n^2=7$”, bentuknya $\forall n\in\mathbb{Z}\,(P(n)\to Q(n))$. Tidak ada bilangan bulat yang sekaligus genap dan ganjil. Maka tidak ada $n$ yang membuat anteseden benar; tiap implikasi bernilai benar.</p>
<p>Dalam pembuktian langsung, asumsi $P(n)$ menjadi titik awal. Jika asumsi itu mustahil dipenuhi di domain yang ditentukan, tidak ada kasus konkret yang harus dilanjutkan menuju $Q(n)$. Ini tidak sama dengan membuktikan bahwa setiap bilangan bulat memiliki sifat $Q$. Keterampilan mengurai pernyataan dan memilih struktur pembuktian dibahas dalam Velleman (2019) dan Rosen (2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa pernyataan universal bersyarat: (1) tulis domain dan kuantor; (2) identifikasi $P(x)$ serta $Q(x)$; (3) cari objek yang memenuhi $P(x)$; (4) jika ada, uji apakah semuanya memenuhi $Q(x)$; (5) jika tidak ada, catat bahwa implikasi benar secara hampa. Untuk menyangkal pernyataan itu, cukup temukan satu objek dengan $P(x)$ benar dan $Q(x)$ salah.</p>
<p>Contoh nonhampa: “untuk setiap bilangan bulat $n$, jika $n$ genap, maka $n^2$ genap.” Ada objek yang memenuhi anteseden, misalnya $n=4$. Pembuktian dapat menulis $n=2k$ untuk suatu bilangan bulat $k$, sehingga $n^2=4k^2=2(2k^2)$ genap. Contoh ini menunjukkan bahwa kebenaran hampa bukan pengganti pembuktian ketika anteseden dapat terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh lain: “setiap bilangan prima yang habis dibagi 6 lebih besar dari 100.” Dalam domain bilangan prima, tidak ada bilangan prima yang habis dibagi 6, sebab bilangan tersebut memiliki pembagi 2 dan 3 serta nilainya lebih besar dari 6. Karena anteseden tidak pernah benar, implikasi universalnya benar secara hampa. Latihan: evaluasi “untuk setiap bilangan bulat $n$, jika $n^2=2$, maka $n$ positif.” Tentukan apakah ada bilangan bulat yang memenuhi anteseden, lalu simpulkan nilai pernyataan universal tersebut. Sebutkan domain dalam jawaban.</p>
<h4>Batas Cakupan</h4>
<p>Penilaian bergantung pada domain yang dinyatakan. Pernyataan tentang bilangan bulat tidak boleh dinilai dengan diam-diam mengganti domain menjadi bilangan real. Bab ini juga tidak mengulas teknik kuantifikasi tingkat lanjut atau teori himpunan secara formal.</p>
<h4>Keterkaitan</h4>
<p>Struktur $\forall x\,(P(x)\to Q(x))$ membawa aturan implikasi proposisional ke dalam pembuktian matematika. Konsep ini mendukung pembuktian langsung, pemeriksaan contoh penyangkal, dan pengenalan kasus yang tidak memenuhi syarat.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa semua objek memenuhi $Q$ hanya karena implikasi universal benar secara hampa. Jangan pula menyebut pernyataan nonhampa tanpa memeriksa domain dan syarat $P$. Sebaliknya, satu contoh dengan $P$ salah tidak dapat menyangkal $\forall x\,(P(x)\to Q(x))$.</p>
</details>
<details>
<summary><h3>E. Batas intuisi bahasa alami versus logika klasik</h3></summary>
<p><strong>Brief:</strong> Subbab ini menandai batas penerapan tabel kebenaran material ketika kalimat bersyarat dipakai untuk menyampaikan sebab, relevansi, prediksi, atau janji.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi kapan tabel implikasi material memadai, mengenali intuisi bahasa alami yang tidak direpresentasikan oleh tabel tersebut, dan menyatakan dengan tepat ruang lingkup kesimpulan logisnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Logika klasik menilai formula berdasarkan nilai benar atau salah proposisi, bukan berdasarkan sebab-akibat atau maksud pembicara.</li>
<li>Kalimat bersyarat dalam bahasa alami dapat menyiratkan relevansi, kemungkinan, bukti, atau hubungan waktu.</li>
<li>Kebenaran hampa tidak membuktikan bahwa konsekuen masuk akal, terjadi, atau disebabkan oleh anteseden.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam logika klasik, $p \to q \equiv \neg p \lor q$ hanya memerlukan nilai kebenaran $p$ dan $q$. Misalnya, “Jika 2 adalah bilangan ganjil, maka Jakarta berada di Pulau Jawa” bernilai benar secara material karena antesedennya salah. Formula itu tidak menyatakan bahwa kedua proposisi berhubungan secara sebab-akibat atau bahwa lokasi Jakarta merupakan akibat dari sifat bilangan 2.</p>
<p>Untuk kalimat indikatif seperti “Jika lampu menyala, sakelar berada pada posisi aktif”, seorang penutur mungkin bermaksud menyatakan hubungan yang relevan berdasarkan rangkaian listrik tertentu. Penilaian terhadap maksud tersebut memerlukan konteks yang tidak terdapat dalam pasangan nilai benar-salah. Pembahasan filsafat mengenai kondisional indikatif dan hubungannya dengan kondisional material tersedia dalam Edgington (2020).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum menerapkan $p \to q$, lakukan tiga pemeriksaan. Pertama, rumuskan $p$ dan $q$ sebagai proposisi yang dapat dinilai benar atau salah. Kedua, tentukan apakah soal menetapkan pembacaan material atau membahas penggunaan kalimat dalam konteks bahasa. Ketiga, bila yang diuji memang implikasi material, gunakan tabel kebenaran; bila yang dipersoalkan sebab atau janji, pisahkan pertanyaan kontekstual itu dari nilai formula.</p>
<p>Contoh pembatasan: dari “jika hujan turun, halaman basah” dan fakta bahwa hujan tidak turun, logika material menyatakan implikasinya benar, apa pun kondisi halaman. Namun, pernyataan itu tidak menjawab apakah halaman basah karena penyiram otomatis. Untuk menjawab sebab, diperlukan informasi tambahan tentang keadaan dan hubungan kausal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalimat “Jika Rina lulus ujian, ia akan mendapat sertifikat” diformalkan sebagai $L \to S$ hanya jika $L$ berarti “Rina lulus ujian” dan $S$ berarti “Rina mendapat sertifikat” dalam konteks yang disepakati. Jika Rina tidak lulus, formula material benar; tetapi belum ada informasi bahwa ia menerima sertifikat. Latihan: evaluasi $L \to S$ saat $L$ salah dan $S$ benar, lalu tulis satu hal yang dapat disimpulkan dari tabel dan satu hal yang tidak dapat disimpulkan tentang proses pemberian sertifikat.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengembangkan semantik alternatif, logika modal, teori kausalitas, atau teori pragmatik secara formal. Tujuannya membatasi klaim: tabel kebenaran menetapkan nilai implikasi material, bukan seluruh makna kalimat bersyarat dalam bahasa Indonesia.</p>
<h4>Keterkaitan</h4>
<p>Pemahaman batas ini melengkapi contoh janji pada Subbab C dan penerapan pembuktian pada Subbab D. Logika formal memberi prosedur evaluasi yang tegas setelah bentuk pernyataannya ditetapkan; analisis bahasa alami membantu menentukan apakah bentuk itu sesuai dengan pertanyaan yang sedang dibahas.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai intuisi percakapan untuk mengubah nilai tabel kebenaran yang sudah ditetapkan dalam soal logika klasik. Sebaliknya, jangan memakai kebenaran material untuk menyimpulkan maksud pembicara, kewajiban moral, hubungan kausal, atau terjadinya konsekuen. Nyatakan selalu apakah kesimpulan yang diberikan bersifat logis atau kontekstual.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Konvers, invers, dan kontraposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji perubahan arah implikasi, negasi anteseden dan konsekuen, serta hubungan logis antara bentuk-bentuk yang dihasilkan. Pembahasan dibatasi pada implikasi proposisional dan nilai kebenarannya; penafsiran kondisional dalam bahasa sehari-hari dapat memerlukan konteks tambahan.</p>
<details>
<summary><h3>A. Konvers q → p dan pembalikan arah</h3></summary>
<p><strong>Brief:</strong> Subbab ini menunjukkan cara membentuk konvers dengan menukar posisi anteseden dan konsekuen, serta menguji apakah penukaran tersebut mempertahankan kebenaran.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari bagian ini, pembaca dapat mengenali konvers dari implikasi $p \to q$, menuliskannya sebagai $q \to p$, dan menentukan nilai kebenarannya tanpa menganggap bahwa implikasi asal dan konvers selalu setara.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anteseden adalah bagian yang dinyatakan oleh $p$; konsekuen dinyatakan oleh $q$.</li>
<li>Konvers diperoleh dengan membalik urutan kedua komponen, bukan dengan menegasikan keduanya.</li>
<li>Konvers dapat memiliki nilai kebenaran berbeda dari implikasi asal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk implikasi $p \to q$, konversnya adalah $q \to p$. Simbol panah tetap menyatakan implikasi, tetapi pernyataan yang menjadi syarat dan akibat bertukar tempat. Misalkan $p$: “bilangan bulat $n$ habis dibagi 4” dan $q$: “bilangan bulat $n$ genap”. Implikasi asal berbunyi, “Jika $n$ habis dibagi 4, maka $n$ genap.” Konversnya berbunyi, “Jika $n$ genap, maka $n$ habis dibagi 4.”</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pola $p \to q$ menjadi $q \to p$. Untuk menilai kebenaran konvers, periksa apakah setiap objek yang memenuhi $q$ juga memenuhi $p$. Pada contoh bilangan bulat, pilih $n=2$: bilangan itu genap, tetapi tidak habis dibagi 4. Jadi konvers tersebut salah. Contoh tandingan yang memenuhi anteseden konvers tetapi tidak memenuhi konsekuennya cukup untuk menggugurkan klaim universal. Sebaliknya, beberapa contoh yang berhasil belum membuktikan bahwa konvers selalu benar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kalimat “Jika suatu bilangan bulat merupakan kelipatan 10, maka angka satuannya 0” memiliki konvers “Jika angka satuan suatu bilangan bulat 0, maka bilangan itu merupakan kelipatan 10.” Keduanya benar untuk bilangan bulat dalam sistem desimal. Latihan: bentuk konvers dari “Jika suatu bilangan bulat habis dibagi 6, maka bilangan itu habis dibagi 3.” Tentukan apakah konversnya benar dan berikan alasannya. Jawaban: “Jika habis dibagi 3, maka habis dibagi 6”; salah, misalnya $n=3$.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas pembuktian konvers melalui induksi atau teori bilangan lanjut. Contoh bilangan mengandaikan domain bilangan bulat dan notasi desimal seperti yang dinyatakan; pergantian domain atau sistem bilangan dapat mengubah penilaian.</p>
<h4>Keterkaitan</h4>
<p>Konvers menjadi salah satu dari empat bentuk yang diturunkan dari $p \to q$. Hubungannya dengan invers dibahas pada Subbab B, sedangkan kesetaraannya dengan kontraposisi dibahas pada Subbab C. Pembedaan implikasi dan konvers juga dibahas dalam sumber <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap $p \to q$ dan $q \to p$ selalu ekuivalen karena keduanya memakai dua proposisi yang sama. Arah panah menentukan klaim yang berbeda. Kesalahan lain ialah menyimpulkan konvers benar hanya karena implikasi asal benar; keduanya harus diuji secara terpisah.</p>
</details>
<details>
<summary><h3>B. Invers ¬p → ¬q dan negasi kedua komponen</h3></summary>
<p><strong>Brief:</strong> Subbab ini membentuk invers dengan menegasikan anteseden dan konsekuen tanpa menukar posisinya, lalu membedakan negasi proposisi dari pembalikan arah implikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menulis invers dari $p \to q$, menentukan arti $\neg p$ dan $\neg q$ dalam konteks yang diberikan, serta menguji invers dengan tabel kebenaran atau contoh tandingan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Negasi mengubah suatu pernyataan menjadi penyangkalannya; negasi bukan sekadar menambahkan kata “tidak” tanpa memperhatikan makna.</li>
<li>Invers mempertahankan urutan komponen: dari $p \to q$ menjadi $\neg p \to \neg q$.</li>
<li>Invers memiliki nilai kebenaran yang sama dengan konvers, tetapi tidak selalu sama dengan implikasi asal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Invers dari implikasi $p \to q$ adalah $\neg p \to \neg q$. Jika $p$ berbunyi “$n$ habis dibagi 4” dan $q$ berbunyi “$n$ genap”, maka $\neg p$ berarti “$n$ tidak habis dibagi 4”, sedangkan $\neg q$ berarti “$n$ tidak genap”. Inversnya ialah “Jika $n$ tidak habis dibagi 4, maka $n$ tidak genap.” Negasi harus diterapkan pada proposisi lengkap sesuai domain, bukan pada kata yang dipilih secara sembarang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperoleh invers, lakukan dua langkah: tulis negasi tepat dari $p$ dan $q$, lalu pertahankan urutan sebelum panah, yakni $\neg p \to \neg q$. Tabel kebenaran menunjukkan bahwa implikasi bernilai salah hanya saat antesedennya benar dan konsekuennya salah. Karena itu, $\neg p \to \neg q$ bernilai salah tepat ketika $p$ salah dan $q$ benar. Kondisi salah yang sama berlaku bagi konvers $q \to p$, sehingga invers dan konvers ekuivalen secara logis: $(\neg p \to \neg q) \equiv (q \to p)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $p$: “$n$ habis dibagi 4” dan $q$: “$n$ genap”, inversnya salah. Ambil $n=2$: pernyataan “tidak habis dibagi 4” benar, sedangkan “tidak genap” salah. Latihan: tulis invers dari “Jika lampu menyala, maka sakelar berada pada posisi hidup.” Jawaban proposisionalnya ialah “Jika lampu tidak menyala, maka sakelar tidak berada pada posisi hidup.” Periksa apakah ini selalu benar: tidak, sebab lampu dapat putus sementara sakelar hidup. Contoh ini menunjukkan bahwa kebenaran invers bergantung pada hubungan yang dinyatakan, bukan pada bentuk kalimatnya saja.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menggunakan negasi proposisi sederhana. Negasi kalimat berkuantor seperti “semua” atau “ada” memerlukan aturan kuantor tersendiri; negasi “semua siswa lulus”, misalnya, bukan “semua siswa tidak lulus”.</p>
<h4>Keterkaitan</h4>
<p>Invers berpasangan ekuivalen dengan konvers, bukan otomatis dengan implikasi asal. Pemahaman tentang negasi dan implikasi proposisional dapat diperkuat melalui <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a> dan <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menulis invers sebagai $q \to p$; bentuk itu adalah konvers. Jangan pula menegasikan implikasi secara keliru sebagai $\neg p \to \neg q$. Negasi seluruh implikasi adalah $\neg(p \to q)$, yang ekuivalen dengan $p \land \neg q$, bukan inversnya.</p>
</details>
<details>
<summary><h3>C. Kontraposisi ¬q → ¬p sebagai padanan logis asal</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan kontraposisi sebagai bentuk yang menukar posisi $p$ dan $q sekaligus menegasikan keduanya, serta membuktikan kesetaraannya dengan implikasi asal.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk kontraposisi dari implikasi, menjelaskan mengapa bentuk itu ekuivalen dengan implikasi asal, dan menggunakan kontraposisi sebagai cara menyusun argumen yang sah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontraposisi dari $p \to q$ ialah $\neg q \to \neg p$.</li>
<li>Urutan berubah dan kedua komponen dinegasikan.</li>
<li>Implikasi asal dan kontraposisinya memiliki nilai kebenaran yang sama pada setiap penilaian $p$ dan $q$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk implikasi $p \to q$, kontraposisinya adalah $\neg q \to \neg p$. Dengan $p$: “$n$ habis dibagi 4” dan $q$: “$n$ genap”, kontraposisinya berbunyi, “Jika $n$ tidak genap, maka $n$ tidak habis dibagi 4.” Bentuk ini mempertahankan klaim implikasi asal, walaupun susunan kalimatnya berbeda. Hubungan tersebut ditulis $(p \to q) \equiv (\neg q \to \neg p)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membentuk kontraposisi, identifikasi $p$ dan $q$, tukar urutannya, lalu negasikan masing-masing: $p \to q$ menjadi $\neg q \to \neg p$. Kesetaraan dapat diperiksa dengan tabel kebenaran. Nilai $p \to q$ salah hanya ketika $p$ benar dan $q$ salah. Pada $\neg q \to \neg p$, kondisi salah juga terjadi ketika $\neg q$ benar dan $\neg p$ salah, yakni ketika $q$ salah dan $p$ benar. Kedua bentuk selalu memiliki nilai kebenaran yang sama. Oleh sebab itu, pembuktian $p \to q$ dapat diganti dengan pembuktian $\neg q \to \neg p$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Implikasi “Jika $n$ habis dibagi 4, maka $n$ genap” benar. Kontraposisinya, “Jika $n$ tidak genap, maka $n$ tidak habis dibagi 4,” juga benar. Latihan: kontraposisikan “Jika suatu bilangan bulat habis dibagi 8, maka bilangan itu genap.” Jawaban: “Jika suatu bilangan bulat tidak genap, maka bilangan itu tidak habis dibagi 8.” Untuk memeriksa struktur, tandai terlebih dahulu konsekuen asal sebagai $q$; negasinya harus menjadi anteseden kontraposisi.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan ini berlaku bagi implikasi material dalam logika proposisional klasik. Kalimat kondisional dalam percakapan dapat menyampaikan sebab, waktu, kebiasaan, atau kemungkinan, sehingga perubahan bentuknya mungkin mengubah nuansa pragmatis walaupun pola proposisionalnya sama.</p>
<h4>Keterkaitan</h4>
<p>Kontraposisi membedakan ekuivalensi logis dari sekadar kemiripan bahasa. Untuk pembahasan kondisional dalam bahasa alami beserta persoalan penafsirannya, lihat <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>; pembahasan logika dan penalaran sistem juga tersedia dalam Huth dan Ryan (2004).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan lazim ialah menukar posisi tanpa menegasikan, sehingga menghasilkan konvers, atau menegasikan tanpa menukar, sehingga menghasilkan invers. Ingat urutan operasi konseptualnya: konsekuen menjadi anteseden, anteseden menjadi konsekuen, lalu keduanya dinegasikan.</p>
</details>
<details>
<summary><h3>D. Transformasi empat serangkai dari satu kalimat nyata</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan implikasi, konvers, invers, dan kontraposisi dari satu contoh yang sama agar perubahan struktur dan perbedaan nilai kebenarannya terlihat langsung.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan empat bentuk yang berkaitan dengan $p \to q$, mempertahankan makna $p$ dan $q$ selama transformasi, serta membandingkan kebenaran tiap bentuk dengan contoh bilangan yang terdefinisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat bentuk yang dibandingkan ialah $p \to q$, $q \to p$, $\neg p \to \neg q$, dan $\neg q \to \neg p$.</li>
<li>Implikasi asal ekuivalen dengan kontraposisi; konvers ekuivalen dengan invers.</li>
<li>Contoh tandingan menilai klaim, sedangkan tabel kebenaran menetapkan hubungan logis umum.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambil kalimat nyata tentang bilangan bulat: “Jika $n$ habis dibagi 4, maka $n$ genap.” Tetapkan $p$: “$n$ habis dibagi 4” dan $q$: “$n$ genap”. Definisi simbol harus dipertahankan pada semua bentuk; jika arti $p$ atau $q$ berubah di tengah transformasi, perbandingan tidak lagi sah. Domain pada contoh ini ialah semua bilangan bulat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transformasinya dapat dicatat sebagai berikut: implikasi asal $p \to q$: “Jika $n$ habis dibagi 4, maka $n$ genap”; konvers $q \to p$: “Jika $n$ genap, maka $n$ habis dibagi 4”; invers $\neg p \to \neg q$: “Jika $n$ tidak habis dibagi 4, maka $n$ tidak genap”; kontraposisi $\neg q \to \neg p$: “Jika $n$ tidak genap, maka $n$ tidak habis dibagi 4.” Implikasi asal dan kontraposisi benar untuk setiap bilangan bulat. Konvers dan invers salah, sebagaimana ditunjukkan oleh $n=2$, yang genap tetapi tidak habis dibagi 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Latihan: gunakan $p$: “bilangan bulat $n$ habis dibagi 5” dan $q$: “angka satuan $n$ adalah 0 atau 5”. Tuliskan empat bentuknya, lalu tentukan bentuk yang benar. Jawaban: asal benar; konvers “jika angka satuan 0 atau 5, maka habis dibagi 5” benar; invers “jika tidak habis dibagi 5, maka angka satuan bukan 0 atau 5” benar; kontraposisi “jika angka satuan bukan 0 atau 5, maka tidak habis dibagi 5” benar. Kesamaan nilai pada contoh khusus ini tidak berarti setiap konvers selalu benar.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai bilangan bulat dalam notasi desimal dan sifat habis dibagi. Ia tidak dimaksudkan untuk mengajarkan kriteria keterbagian secara formal atau menyimpulkan bahwa empat bentuk selalu memiliki nilai yang sama.</p>
<h4>Keterkaitan</h4>
<p>Transformasi empat bentuk merangkum Subbab A–C. Kerangka tabel kebenaran dan implikasi proposisional dapat diperiksa pada Rosen (2019); penataan pernyataan dalam argumen berkaitan dengan pendekatan pembuktian pada Velleman (2019).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan “benar untuk contoh ini” dengan “ekuivalen secara logis”. Pada contoh habis dibagi 5, keempat bentuk kebetulan benar karena karakterisasi angka satuan berlaku dua arah. Untuk menguji klaim universal, gunakan definisi domain dan, bila klaim salah, carilah satu contoh tandingan yang memenuhi anteseden tetapi menggagalkan konsekuen.</p>
</details>
<details>
<summary><h3>E. Latihan translasi simbolik konvers, invers, dan kontraposisi</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih penerjemahan kalimat ke simbol, pembentukan tiga transformasi, dan pemeriksaan agar negasi tidak tertukar dengan pembalikan arah.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menetapkan simbol untuk proposisi majemuk atau sederhana, menerjemahkan konvers, invers, dan kontraposisi, serta menjelaskan dasar jawaban secara singkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan arti $p$ dan $q$ sebelum mengubah kalimat.</li>
<li>Gunakan bentuk baku $q \to p$, $\neg p \to \neg q$, dan $\neg q \to \neg p$.</li>
<li>Periksa cakupan negasi, khususnya pada frasa yang memuat lebih dari satu unsur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Translasi simbolik ialah proses memasangkan kalimat dengan proposisi dan operator logika secara konsisten. Untuk kalimat “Jika berkas dikirim sebelum pukul 17.00, maka berkas tercatat pada hari itu”, tetapkan $p$: “berkas dikirim sebelum pukul 17.00” dan $q$: “berkas tercatat pada hari itu”. Bentuk asal ialah $p \to q$. Negasi $p$ adalah “berkas tidak dikirim sebelum pukul 17.00”; negasi $q$ adalah “berkas tidak tercatat pada hari itu”.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerjakan berurutan: (1) tandai klausa syarat sebagai $p$ dan klausa akibat sebagai $q$; (2) tulis bentuk asal $p \to q$; (3) tukar posisi untuk memperoleh konvers $q \to p$; (4) negasikan keduanya tanpa menukar untuk memperoleh invers $\neg p \to \neg q$; (5) tukar sekaligus negasikan untuk memperoleh kontraposisi $\neg q \to \neg p$. Dalam contoh berkas, konvers menyatakan bahwa pencatatan pada hari itu menjamin pengiriman sebelum pukul 17.00. Pernyataan itu tidak otomatis mengikuti implikasi asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Latihan 1: “Jika bilangan bulat $n$ habis dibagi 9, maka jumlah digitnya habis dibagi 9.” Gunakan $p$: “$n$ habis dibagi 9” dan $q$: “jumlah digit $n$ habis dibagi 9”. Tuliskan tiga transformasi. Jawaban: konvers $q \to p$; invers $\neg p \to \neg q$; kontraposisi $\neg q \to \neg p$. Latihan 2: tentukan negasi kalimat $q$ dengan tepat. Jawaban: “jumlah digit $n$ tidak habis dibagi 9”, bukan “jumlah digit tidak 9”. Untuk uji makna, bilangan 18 memenuhi kedua proposisi; bilangan 12 menunjukkan bahwa konsekuen dapat gagal ketika anteseden gagal, tetapi tidak menjadi contoh tandingan bagi konvers.</p>
<h4>Batas Cakupan</h4>
<p>Latihan ini berfokus pada proposisi yang dapat diperlakukan sebagai satu kesatuan. Kalimat yang mengandung “dan”, “atau”, “semua”, atau “ada” mungkin memerlukan simbol tambahan dan aturan negasi operator yang tidak dikembangkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Ketepatan translasi menjadi prasyarat untuk menyusun pembuktian langsung atau kontraposisi. Uraian tentang bentuk argumen dan penulisan bukti dapat dirujuk pada Velleman (2019); perlakuan formal logika proposisional juga terdapat pada Rosen (2019).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan translasi meliputi menukar $p$ dan $q$ sebelum memastikan arti klausa, menulis $\neg q$ sebagai negasi hanya satu kata, atau memberi tanda negasi pada seluruh implikasi ketika yang diminta adalah invers. Setelah menulis simbol, bacakan kembali kalimatnya untuk memastikan setiap bagian sesuai dengan definisi awal.</p>
</details>
<details>
<summary><h3>F. Membedakan pasangan ekuivalen dan non-ekuivalen</h3></summary>
<p><strong>Brief:</strong> Subbab penutup ini menggunakan tabel kebenaran dan contoh penilaian untuk mengelompokkan pasangan yang ekuivalen dan yang tidak ekuivalen, sekaligus menguatkan batas kesimpulan dari satu contoh.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan apakah dua bentuk memiliki nilai kebenaran sama pada semua kemungkinan, mengenali pasangan ekuivalen di antara empat bentuk, dan menggunakan satu baris tabel atau satu contoh tandingan secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua proposisi ekuivalen jika nilai kebenarannya sama pada setiap kemungkinan nilai komponen.</li>
<li>Pasangan $(p \to q)$ dan $(\neg q \to \neg p)$ ekuivalen; demikian pula $(q \to p)$ dan $(\neg p \to \neg q)$.</li>
<li>Implikasi asal tidak ekuivalen dengan konvers pada semua penilaian, dan tidak ekuivalen dengan invers.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi $A \equiv B$ menyatakan bahwa bentuk $A$ dan $B$ ekuivalen secara logis. Ekuivalensi menuntut kesamaan nilai kebenaran untuk semua kombinasi $p$ dan $q$, bukan hanya untuk satu contoh kalimat. Pada empat bentuk yang dipelajari, hasilnya ialah $(p \to q) \equiv (\neg q \to \neg p)$ dan $(q \to p) \equiv (\neg p \to \neg q)$. Hubungan antara dua kelompok itu tidak menyatakan bahwa anggota kelompok pertama ekuivalen dengan anggota kelompok kedua.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan dua bentuk, buat empat baris nilai $p$ dan $q$: benar-benar, benar-salah, salah-benar, dan salah-salah. Hitung kolom tiap bentuk; pasangan ekuivalen mempunyai kolom akhir yang sama pada semua baris. Contoh pembeda untuk $p \to q$ dan $q \to p$ ialah $p$ benar dan $q$ salah: implikasi asal salah, sedangkan konvers benar. Untuk invers, pada baris yang sama $\neg p \to \neg q$ benar, sehingga implikasi asal dan invers juga berbeda. Satu baris berbeda sudah cukup membuktikan non-ekuivalensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Latihan: kelompokkan pasangan berikut: (1) $p \to q$ dan $\neg q \to \neg p$; (2) $q \to p$ dan $\neg p \to \neg q$; (3) $p \to q$ dan $q \to p$. Jawaban: pasangan (1) dan (2) ekuivalen; pasangan (3) tidak ekuivalen, dengan penilaian $p$ benar dan $q$ salah sebagai pembeda. Latihan lanjutan: jika $p$ salah dan $q$ benar, hitung nilai $p \to q$, $q \to p$, $\neg p \to \neg q$, dan $\neg q \to \neg p$. Jawaban berurutan: benar, salah, salah, benar. Hasil ini kembali memperlihatkan pasangan ekuivalen yang telah disebutkan.</p>
<h4>Batas Cakupan</h4>
<p>Metode tabel ini berlaku untuk proposisi dengan dua komponen dan operator yang telah diperkenalkan. Untuk kalimat bahasa alami yang maknanya berubah menurut konteks, nilai logis harus ditetapkan setelah pembacaan proposisionalnya jelas.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini merangkum hubungan konvers, invers, dan kontraposisi dari seluruh bab serta menyiapkan pembaca untuk membangun argumen. Pembahasan kondisional dan batas pembacaan kondisional bahasa alami tersedia dalam Edgington (2020); logika proposisional sebagai alat pemodelan juga dijelaskan oleh Huth dan Ryan (2004).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyatakan dua bentuk ekuivalen hanya karena sama-sama benar pada satu contoh. Jangan pula menyebut pasangan non-ekuivalen berdasarkan satu kalimat yang tidak menetapkan nilai $p$ dan $q$ dengan jelas. Gunakan tabel untuk membuktikan kesamaan pada seluruh baris atau satu penilaian yang membedakan keduanya untuk membuktikan ketidaksetaraan.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Ekuivalensi implikasi dan kontraposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji kesetaraan implikasi dengan kontraposisinya, lalu membedakan kesetaraan tersebut dari hubungan konvers dan invers. Pembahasan dibatasi pada logika proposisional klasik serta penerapan pembuktian pada bilangan bulat; penalaran tentang implikasi bahasa sehari-hari tidak menjadi fokus.</p>
<details>
<summary><h3>A. Pembuktian kesetaraan (p → q) ≡ (¬q → ¬p) lewat tabel</h3></summary>
<p><strong>Brief:</strong> Subbab ini menunjukkan melalui tabel kebenaran bahwa implikasi dan kontraposisinya selalu bernilai sama. Hasil tabel menjadi landasan untuk mengganti bentuk pernyataan dalam pembuktian.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari bagian ini, pembaca dapat menyusun tabel kebenaran untuk $p \to q$ dan $\neg q \to \neg p$, membandingkan kolom hasilnya, serta menyatakan dengan tepat mengapa kedua rumus ekuivalen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi material hanya bernilai salah ketika anteseden benar dan konsekuen salah.</li>
<li>Negasi membalik nilai kebenaran suatu proposisi.</li>
<li>Kesamaan seluruh nilai dalam dua kolom membuktikan ekuivalensi logis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proposisi $p$ dan $q$, rumus $p \to q$ dibaca “jika $p$, maka $q$”. Kontraposisinya adalah $\neg q \to \neg p$: urutan proposisi ditukar, kemudian masing-masing dinegasikan. Notasi $A \equiv B$ menyatakan bahwa rumus $A$ dan $B$ memiliki nilai kebenaran yang sama untuk setiap penetapan nilai pada proposisi penyusunnya. Ini berbeda dari tanda $\leftrightarrow$ yang dapat dipakai sebagai konektif di dalam suatu rumus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun empat baris untuk pasangan nilai $p$ dan $q$. Hitung $\neg p$ serta $\neg q$, lalu evaluasi kedua implikasi. Ingat bahwa $A \to B$ setara dengan $\neg A \lor B$ dan salah hanya pada baris $A$ benar, $B$ salah. Tabel berikut memperlihatkan hasilnya:</p>
<table>
<thead><tr><th>$p$</th><th>$q$</th><th>$p \to q$</th><th>$\neg q$</th><th>$\neg p$</th><th>$\neg q \to \neg p$</th></tr></thead>
<tbody>
<tr><td>B</td><td>B</td><td>B</td><td>S</td><td>S</td><td>B</td></tr>
<tr><td>B</td><td>S</td><td>S</td><td>B</td><td>S</td><td>S</td></tr>
<tr><td>S</td><td>B</td><td>B</td><td>S</td><td>B</td><td>B</td></tr>
<tr><td>S</td><td>S</td><td>B</td><td>B</td><td>B</td><td>B</td></tr>
</tbody>
</table>
<p>B berarti benar dan S berarti salah. Kolom ketiga dan keenam identik, sehingga $(p \to q) \equiv (\neg q \to \neg p)$. Bentuk aljabar memberi pemeriksaan lain: $p \to q \equiv \neg p \lor q$, sedangkan $\neg q \to \neg p \equiv \neg(\neg q) \lor \neg p \equiv q \lor \neg p$. Dengan hukum komutatif disjungsi, kedua bentuk sama. Uraian implikasi dalam logika formal dapat dibandingkan dengan pembahasan <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan $p$ berarti “bilangan bulat $n$ habis dibagi 4” dan $q$ berarti “$n$ genap”. Pernyataan “jika $n$ habis dibagi 4, maka $n$ genap” berkontraposisi “jika $n$ tidak genap, maka $n$ tidak habis dibagi 4”. Keduanya bernilai sama untuk setiap bilangan bulat $n$. <strong>Latihan:</strong> Buat tabel empat baris bagi $r \to s$ dan $\neg s \to \neg r$. Tuliskan baris yang membuat kedua implikasi bernilai salah dan simpulkan ekuivalensinya.</p>
<h4>Batas Cakupan</h4>
<p>Tabel ini membuktikan kesetaraan untuk implikasi material dalam logika klasik. Tabel tidak dengan sendirinya menetapkan bahwa setiap penggunaan kata “jika” dalam percakapan atau teks ilmiah memiliki perilaku yang sama; konteks dapat memberi syarat tambahan pada suatu kalimat kondisional.</p>
<h4>Keterkaitan</h4>
<p>Kesetaraan pada tabel memungkinkan pembuktian suatu implikasi dilakukan melalui kontraposisinya. Langkah penerapan itu dibahas pada subbab B, sedangkan pasangan konvers dan invers pada subbab C memiliki pola kesetaraan yang berbeda.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menulis konvers $q \to p$ sebagai kontraposisi. Kontraposisi harus memuat negasi pada kedua proposisi sekaligus pertukaran posisi, yakni $\neg q \to \neg p$. Kesalahan lain adalah menyimpulkan ekuivalensi hanya dari beberapa contoh nilai, bukan dari seluruh baris tabel.</p>
</details>
<details>
<summary><h3>B. Strategi pembuktian dengan kontraposisi pada bilangan bulat</h3></summary>
<p><strong>Brief:</strong> Bagian ini menerapkan kesetaraan logis untuk membuktikan implikasi tentang bilangan bulat. Pembaca berlatih mengubah sasaran pembuktian menjadi pernyataan “jika kesimpulan salah, maka hipotesis salah”.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali kapan kontraposisi menyederhanakan pembuktian, menuliskan negasi hipotesis dan kesimpulan dengan benar, serta menyusun argumen yang menggunakan definisi keterbagian atau paritas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan dahulu hipotesis $P(n)$ dan kesimpulan $Q(n)$ secara presisi.</li>
<li>Tulis target kontraposisi $\neg Q(n) \to \neg P(n)$.</li>
<li>Gunakan definisi bilangan genap, ganjil, dan keterbagian sebagai bentuk aljabar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk bilangan bulat $a$ dan $b$, $a \mid b$ berarti terdapat $k \in \mathbb{Z}$ sehingga $b=ak$. Bilangan bulat $n$ genap jika terdapat $k \in \mathbb{Z}$ dengan $n=2k$; bilangan itu ganjil jika $n=2k+1$ untuk suatu $k \in \mathbb{Z}$. Jika teorema berbentuk $\forall n \in \mathbb{Z},\, P(n) \to Q(n)$, kontraposisinya ialah $\forall n \in \mathbb{Z},\, \neg Q(n) \to \neg P(n)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan berikut. Pertama, tetapkan domain serta arti $P$ dan $Q$. Kedua, balik sasaran: andaikan $\neg Q$ benar dan buktikan $\neg P$. Ketiga, ubah asumsi menjadi bentuk yang dapat dihitung menurut definisi. Keempat, simpulkan kontraposisinya telah terbukti, lalu nyatakan bahwa implikasi asal mengikuti karena $(P \to Q) \equiv (\neg Q \to \neg P)$. Hindari membuktikan kebalikan yang berbeda, yaitu $Q \to P$.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh pembuktian:</strong> Jika $n^2$ genap, maka $n$ genap, untuk $n \in \mathbb{Z}$. Buktikan kontraposisinya: jika $n$ ganjil, maka $n^2$ ganjil. Andaikan $n$ ganjil. Berdasarkan definisi, ada $k \in \mathbb{Z}$ sehingga $n=2k+1$. Maka $n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$. Karena $2k^2+2k$ bilangan bulat, $n^2$ ganjil. Ini membuktikan bahwa jika $n^2$ tidak genap, maka $n$ tidak genap; untuk bilangan bulat, “tidak genap” berarti ganjil. Jadi implikasi asal terbukti. Strategi mengubah sasaran pembuktian ini sejalan dengan pendekatan pembuktian dalam <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>. <strong>Latihan:</strong> Buktikan dengan kontraposisi: jika $5 \mid n^2$, maka $5 \mid n$. Petunjuk: untuk negasi kesimpulan, periksa kemungkinan sisa $n$ ketika dibagi 5, lalu tunjukkan kuadratnya tidak bersisa 0.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengandalkan fakta bahwa bilangan bulat yang tidak genap adalah ganjil. Pada domain lain, atau untuk sifat yang tidak memiliki pembagian menjadi dua kemungkinan tersebut, langkah itu tidak otomatis berlaku. Latihan terakhir meminta pembuktian tambahan tentang sisa modulo 5 dan bukan hasil yang dapat diasumsikan tanpa pembenaran.</p>
<h4>Keterkaitan</h4>
<p>Subbab A membenarkan perubahan implikasi menjadi kontraposisinya secara formal. Di sini perubahan itu dipakai untuk memilih jalur aljabar yang lebih mudah; subbab E akan membandingkan jalur tersebut dengan bukti langsung berdasarkan bentuk asumsi dan sasaran.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menulis “andaikan $n$ genap” saat membuktikan kontraposisi teorema pada contoh; asumsi yang benar ialah $n$ ganjil. Jangan pula menyimpulkan bahwa $n^2$ ganjil hanya karena beberapa nilai awal menunjukkannya. Argumen harus berlaku bagi sembarang $n$ dalam domain yang dinyatakan.</p>
</details>
<details>
<summary><h3>C. Kesetaraan konvers dengan invers (q → p) ≡ (¬p → ¬q)</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan konvers suatu implikasi dengan inversnya. Kesetaraan pasangan ini tidak berarti keduanya setara dengan implikasi asal.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk konvers dan invers dari $p \to q$, membuktikan kesetaraan keduanya, serta menjelaskan perbedaannya dari kontraposisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvers menukar anteseden dan konsekuen tanpa negasi.</li>
<li>Invers menegasikan kedua proposisi tanpa menukar urutannya.</li>
<li>Konvers suatu implikasi merupakan kontraposisi dari inversnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dari $p \to q$, konversnya adalah $q \to p$, sedangkan inversnya adalah $\neg p \to \neg q$. Kontraposisi implikasi asal adalah $\neg q \to \neg p$. Nama-nama ini ditentukan relatif terhadap pernyataan asal; pertukaran posisi atau negasi harus diterapkan secara konsisten agar tidak tertukar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan identitas implikasi material: $q \to p \equiv \neg q \lor p$. Untuk invers, $\neg p \to \neg q \equiv \neg(\neg p) \lor \neg q \equiv p \lor \neg q$. Dengan komutativitas disjungsi, $\neg q \lor p \equiv p \lor \neg q$, sehingga $(q \to p) \equiv (\neg p \to \neg q)$. Cara lain ialah menerapkan teorema kontraposisi pada $q \to p$: kontraposisinya tepat $\neg p \to \neg q$. Dalam pembuktian, tentukan dahulu implikasi yang sedang dibicarakan; jangan mengganti arah hanya berdasarkan bunyi kalimat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil $p$: “$n$ habis dibagi 6” dan $q$: “$n$ habis dibagi 3”. Konversnya menyatakan “jika $n$ habis dibagi 3, maka $n$ habis dibagi 6”. Inversnya menyatakan “jika $n$ tidak habis dibagi 6, maka $n$ tidak habis dibagi 3”. Keduanya bernilai sama untuk setiap $n$, meskipun keduanya tidak selalu benar. Konvers dari implikasi asal bukan teorema hanya karena implikasi asal benar. <strong>Latihan:</strong> Untuk “jika suatu bilangan bulat kelipatan 8, maka bilangan itu genap”, tuliskan konvers dan invers. Gunakan rumus pada bagian ini untuk menyatakan hubungan logis di antara dua pernyataan baru tersebut, tanpa mengklaim bahwa keduanya benar.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan yang dibuktikan adalah hubungan antara konvers dan invers untuk setiap pasangan proposisi, bukan penilaian kebenaran suatu klaim matematika tertentu. Benar atau salahnya masing-masing klaim bergantung pada makna proposisi dan domain yang dipakai.</p>
<h4>Keterkaitan</h4>
<p>Pasangan ini mengikuti teorema kontraposisi jika $q \to p$ diperlakukan sebagai implikasi baru. Perbedaan antara pasangan tersebut dan implikasi asal penting saat menilai penalaran; subbab D menggunakan contoh tandingan untuk menguji klaim yang membalik arah tanpa dasar. Rujukan: Velleman (2019)..</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyamakan konvers $q \to p$ dengan kontraposisi $\neg q \to \neg p$. Kesalahan lain adalah menganggap bahwa jika suatu implikasi benar, konversnya juga benar. Kesetaraan konvers dengan invers hanya menyatakan bahwa nilai kebenaran keduanya sama satu sama lain.</p>
</details>
<details>
<summary><h3>D. Uji contoh penyangkal untuk konvers yang keliru</h3></summary>
<p><strong>Brief:</strong> Bagian ini memakai contoh penyangkal untuk membuktikan bahwa suatu konvers tidak berlaku. Satu kasus yang memenuhi hipotesis konvers tetapi menggagalkan kesimpulannya sudah cukup untuk menunjukkan bahwa klaim universal itu salah.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan pengujian klaim universal dari pembuktian, menemukan nilai yang memenuhi anteseden tetapi tidak memenuhi konsekuen, serta menyatakan dengan jelas kesimpulan yang digugurkan oleh contoh penyangkal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvers $q \to p$ diuji sebagai klaim tersendiri, bukan dianggap mengikuti dari $p \to q$.</li>
<li>Contoh penyangkal harus membuat anteseden benar dan konsekuen salah.</li>
<li>Satu contoh membantah klaim untuk semua anggota domain, tetapi tidak membuktikan klaim lain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk membantah pernyataan universal $\forall x \in D,\, Q(x) \to P(x)$, cukup menemukan $a \in D$ sehingga $Q(a)$ benar dan $P(a)$ salah. Pada nilai itu, implikasi konvers bernilai salah. Contoh penyangkal berbeda dari contoh pendukung: beberapa nilai yang cocok dengan suatu klaim tidak membuktikan bahwa klaim berlaku bagi seluruh domain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis klaim asal $P(x) \to Q(x)$, kemudian tulis konversnya $Q(x) \to P(x)$. Cari objek dalam domain yang memenuhi $Q$ tetapi tidak memenuhi $P$. Verifikasi kedua kondisi itu secara terpisah dan simpulkan bahwa konvers gagal. Jika pencarian tidak segera berhasil, periksa definisi, batas domain, nilai kecil, atau kasus batas; kegagalan menemukan contoh bukan bukti bahwa konvers benar. Pembedaan antara bentuk logis kondisional dan penggunaan kondisional dalam bahasa dapat ditelusuri pada <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>; contoh di sini tetap dinilai menurut implikasi material.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk bilangan bulat $n$, pernyataan “jika $n$ habis dibagi 4, maka $n$ genap” benar. Konversnya adalah “jika $n$ genap, maka $n$ habis dibagi 4”. Ambil $n=2$: $n$ genap, tetapi 2 tidak habis dibagi 4. Jadi $n=2$ membuat anteseden konvers benar dan konsekuennya salah; konvers tersebut terbantahkan. Contoh ini tidak menggugurkan implikasi asal. <strong>Latihan:</strong> Uji konvers pernyataan “jika $n$ habis dibagi 10, maka $n$ habis dibagi 5” pada domain bilangan bulat. Jika konvers salah, berikan satu bilangan dan periksa dua syarat contoh penyangkal; jika benar, berikan alasan yang berlaku untuk setiap bilangan bulat.</p>
<h4>Batas Cakupan</h4>
<p>Contoh penyangkal cukup untuk menolak klaim universal, tetapi tidak menjelaskan seluruh struktur himpunan nilai yang memenuhi atau menggagalkan klaim. Untuk klaim dengan domain terbatas, contoh harus benar-benar berada di dalam domain tersebut. Pernyataan tentang implikasi material di sini tidak dimaksudkan sebagai teori lengkap kondisional bahasa alami.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menguatkan perbedaan antara kesetaraan kontraposisi dan dugaan keliru bahwa konvers mengikuti dari implikasi. Bersama subbab C, metode contoh penyangkal membantu menentukan klaim mana yang perlu dibuktikan dan mana yang sudah dapat ditolak dengan satu kasus.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih contoh yang membuat anteseden konvers salah; dalam keadaan itu implikasi material justru bernilai benar dan contoh tersebut tidak membantah klaim. Jangan pula memakai satu contoh yang cocok sebagai bukti universal. Pastikan angka yang dipilih memenuhi domain dan semua syarat yang tercantum.</p>
</details>
<details>
<summary><h3>E. Kriteria memilih bukti langsung versus kontraposisi</h3></summary>
<p><strong>Brief:</strong> Subbab penutup menyajikan kriteria praktis untuk memilih antara bukti langsung dan bukti dengan kontraposisi. Pemilihan metode didasarkan pada bentuk asumsi dan kemudahan menghasilkan kesimpulan, bukan pada perbedaan kekuatan logis.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan hipotesis dan kesimpulan suatu implikasi, membandingkan dua strategi pembuktian yang ekuivalen, lalu memilih jalur yang menghasilkan argumen paling teratur dan paling mudah diverifikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bukti langsung memulai dari $P$ dan menurunkan $Q$.</li>
<li>Bukti kontraposisi memulai dari $\neg Q$ dan menurunkan $\neg P$.</li>
<li>Definisi aljabar, paritas, keterbagian, dan sifat bilangan dapat membuat salah satu asumsi lebih produktif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk membuktikan $P \to Q$ secara langsung, andaikan $P$ benar dan turunkan $Q$. Untuk membuktikannya dengan kontraposisi, andaikan $\neg Q$ benar dan turunkan $\neg P$. Karena $(P \to Q) \equiv (\neg Q \to \neg P)$, kedua pendekatan membuktikan teorema yang sama dalam logika klasik. Bukti kontradiksi memiliki susunan tujuan tersendiri dan tidak perlu disamakan namanya dengan bukti kontraposisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum memilih, tulis satu kalimat formal dengan domain yang jelas. Periksa apakah asumsi $P$ langsung memberi bentuk yang berguna untuk mencapai $Q$. Jika tidak, negasikan $Q$ dengan hati-hati dan periksa apakah asumsi itu memberi bentuk yang lebih kuat untuk meniadakan $P$. Pilih jalur dengan langkah paling transparan, lalu tutup bukti dengan menyebut kesimpulan yang tepat. Sebagai panduan, jika hipotesis menyatakan suatu objek memiliki bentuk tertentu, bukti langsung sering mudah; jika kesimpulan menolak suatu bentuk yang dapat dinyatakan eksplisit, kontraposisi sering menguntungkan. Panduan ini bukan aturan mutlak. Pembahasan tentang struktur bukti dapat dibandingkan dengan Velleman (2019), sedangkan kerangka logika proposisional tersedia dalam <a href="https://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk teorema “jika $n^2$ genap, maka $n$ genap”, pembuktian langsung dapat memerlukan pemeriksaan bagaimana paritas $n^2$ membatasi paritas $n$. Kontraposisi memberi sasaran yang langsung dapat ditulis: jika $n$ ganjil, maka $n^2$ ganjil, lalu gunakan $n=2k+1$. Karena bentuk ganjil segera menghasilkan kuadrat ganjil, kontraposisi lebih ringkas. <strong>Latihan:</strong> Untuk klaim “jika $n$ genap, maka $n^2$ genap”, tulis langkah awal bukti langsung dan bukti kontraposisi. Dalam bukti langsung, gunakan $n=2k$; dalam kontraposisi, gunakan bahwa $n$ tidak genap berarti ganjil. Bandingkan mana yang lebih singkat dan jelaskan alasannya dalam satu atau dua kalimat.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria ini merupakan alat memilih strategi, bukan algoritme yang selalu menentukan satu metode terbaik. Ada teorema yang dapat dibuktikan dengan kedua cara, ada pula yang lebih jelas melalui pendekatan lain. Keabsahan bukti tetap bergantung pada definisi yang tepat dan penalaran yang mencakup seluruh domain.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menetapkan ekuivalensi yang membuat pilihan strategi ini sah. Subbab B menunjukkan penggunaan kontraposisi pada bilangan bulat, sedangkan subbab C dan D mencegah kekeliruan mengubah implikasi menjadi konvers tanpa pembuktian.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memulai bukti kontraposisi dengan mengandaikan $P$; itu adalah langkah awal bukti langsung. Jangan menyimpulkan bahwa suatu metode lebih benar hanya karena lebih singkat. Periksa pula negasi kesimpulan: negasi dari “$n$ habis dibagi 3” adalah “$n$ tidak habis dibagi 3”, bukan “$n$ habis dibagi 3 dengan sisa tertentu” sebelum sifat sisa itu dibuktikan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Biimplikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas biimplikasi sebagai hubungan dua arah antara proposisi, cara menentukan nilai kebenarannya, serta penggunaannya dalam pernyataan klasifikasi. Pembahasan dibatasi pada logika proposisional klasik dan tidak mengulas secara mendalam penafsiran kondisional dalam bahasa sehari-hari.</p>
<details>
<summary><h3>A. Konsep jika dan hanya jika (iff) sebagai konjungsi dua arah</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan makna “jika dan hanya jika” dengan memisahkan tuntutan dari masing-masing arah.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari subbab ini, pembaca dapat menguraikan pernyataan “$p$ jika dan hanya jika $q$” menjadi dua implikasi, lalu menjelaskan mengapa kedua arah itu harus dipenuhi agar pernyataan tersebut benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arah pertama: jika $p$ benar, maka $q$ benar, ditulis $p \to q$.</li>
<li>Arah kedua: jika $q$ benar, maka $p$ benar, ditulis $q \to p$.</li>
<li>Biimplikasi menuntut kedua implikasi tersebut sekaligus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Biimplikasi antara proposisi $p$ dan $q$ adalah pernyataan yang benar tepat ketika $p$ mengimplikasikan $q$ dan $q$ mengimplikasikan $p$. Secara simbolik, “$p$ jika dan hanya jika $q$” ditulis $p \leftrightarrow q$ dan dapat diuraikan menjadi $(p \to q) \land (q \to p)$. Istilah bahasa Inggrisnya ialah “if and only if”, yang lazim disingkat “iff”. Dalam pernyataan ini, $p$ dan $q$ dapat saling dipertukarkan dari segi keterikutan logis: tidak ada arah yang boleh diabaikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji klaim “$p$ iff $q$”, tuliskan dua pertanyaan terpisah: “Apakah setiap keadaan yang membuat $p$ benar juga membuat $q$ benar?” dan “Apakah setiap keadaan yang membuat $q$ benar juga membuat $p$ benar?” Jawaban “ya” untuk keduanya mendukung biimplikasi. Jika salah satu arah gagal, seluruh biimplikasi gagal. Misalnya, untuk klaim “bilangan bulat $n$ genap jika dan hanya jika $n$ habis dibagi 2”, arah pertama menyatakan bahwa bilangan genap habis dibagi 2; arah kedua menyatakan bahwa bilangan bulat yang habis dibagi 2 adalah genap. Konteks domain bilangan bulat perlu dinyatakan agar istilah yang dipakai tidak ambigu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan $p$: “bilangan bulat $n$ merupakan kelipatan 4” dan $q$: “$n$ habis dibagi 4”. Dalam domain bilangan bulat, kedua kalimat menyatakan syarat yang sama, sehingga klaim $p \leftrightarrow q$ dapat diperiksa melalui dua arah. <strong>Latihan:</strong> Untuk bilangan bulat $n$, misalkan $p$: “$n$ genap” dan $q$: “$n$ habis dibagi 2”. Tuliskan $p \to q$ dan $q \to p$ dalam kalimat, lalu tentukan apakah kedua arah benar. Nyatakan domain yang digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini memperkenalkan makna dua arah dalam logika proposisional klasik. Ia belum membahas kesetaraan dua himpunan, pembuktian formal dengan aturan inferensi, ataupun berbagai penafsiran kondisional dalam bahasa alami.</p>
<h4>Keterkaitan</h4>
<p>Penguraian dua arah menjadi dasar untuk membaca tabel kebenaran pada subbab B dan kesetaraan rumus pada subbab C. Untuk pengantar implikasi dan biimplikasi dalam logika diskret, lihat <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah membuktikan hanya $p \to q$, lalu menyimpulkan $p \leftrightarrow q$. Arah balik $q \to p$ bukan pengulangan; arah itu memerlukan alasan tersendiri. Kesalahan lain adalah membaca “jika dan hanya jika” sebagai “jika” saja, sehingga syarat kecukupan diperiksa tetapi syarat keperluan terlewat.</p>
</details>
<details>
<summary><h3>B. Nilai benar biimplikasi saat kedua proposisi senilai</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan nilai kebenaran biimplikasi dengan kesamaan nilai kebenaran kedua komponennya.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan nilai benar atau salah dari $p \leftrightarrow q$ berdasarkan nilai $p$ dan $q$, serta mengenali bahwa “senilai” di sini merujuk pada nilai kebenaran dalam satu baris penilaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Biimplikasi benar ketika kedua proposisi sama-sama benar.</li>
<li>Biimplikasi juga benar ketika kedua proposisi sama-sama salah.</li>
<li>Biimplikasi salah ketika tepat satu proposisi benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam satu penilaian, proposisi $p$ dan $q$ disebut memiliki nilai kebenaran yang sama apabila keduanya bernilai benar atau keduanya bernilai salah. Dengan demikian, $p \leftrightarrow q$ bernilai benar tepat saat nilai kedua komponennya sama. Jika $p$ benar dan $q$ salah, atau sebaliknya, biimplikasi bernilai salah. Istilah “senilai” pada konteks ini tidak boleh disamakan begitu saja dengan kesetaraan logis antarrumus yang dinilai pada seluruh kemungkinan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan nilai dapat diringkas sebagai berikut: $p \leftrightarrow q$ benar jika dan hanya jika nilai $p$ sama dengan nilai $q$. Untuk mengisi tabel, tentukan dahulu pasangan nilai $(p,q)$, kemudian bandingkan kedua komponen. Tabelnya: $p$ benar, $q$ benar menghasilkan biimplikasi benar; $p$ benar, $q$ salah menghasilkan salah; $p$ salah, $q$ benar menghasilkan salah; dan $p$ salah, $q$ salah menghasilkan benar. Aturan ini konsisten dengan bentuk $(p \to q) \land (q \to p)$: pada kasus kedua komponen salah, kedua implikasi tetap benar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan $p$: “8 adalah bilangan genap” dan $q$: “9 adalah bilangan prima”. Kedua proposisi benar, sehingga $p \leftrightarrow q$ benar pada penilaian tersebut. Jika $p$ tetap benar tetapi $q$ diganti dengan “9 adalah bilangan genap”, maka $q$ salah dan biimplikasinya salah. <strong>Latihan:</strong> Lengkapi nilai $p \leftrightarrow q$ untuk pasangan $(B,B)$, $(B,S)$, $(S,B)$, dan $(S,S)$, dengan $B$ berarti benar dan $S$ berarti salah. Setelah itu, jelaskan mengapa kasus $(S,S)$ menghasilkan nilai benar.</p>
<h4>Batas Cakupan</h4>
<p>Aturan ini menentukan nilai biimplikasi dalam logika dua nilai, yaitu benar dan salah. Pembahasan tidak mencakup logika bernilai banyak, ketidakpastian, atau penilaian kebenaran berdasarkan konteks bahasa yang berubah-ubah.</p>
<h4>Keterkaitan</h4>
<p>Aturan kesamaan nilai ini dapat digunakan untuk memeriksa tabel kebenaran dan menjadi jembatan menuju kesetaraan rumus pada subbab C. Rujukan untuk perlakuan nilai kebenaran dan konektif proposisional tersedia pada Rosen (2019).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang kerap muncul adalah mengira biimplikasi hanya benar saat kedua proposisi benar. Kasus ketika keduanya salah juga menghasilkan nilai benar. Kesalahan berikutnya ialah menyebut dua proposisi “senilai” tanpa menyatakan apakah yang dimaksud kesamaan nilai pada satu penilaian atau kesetaraan logis pada semua penilaian.</p>
</details>
<details>
<summary><h3>C. Notasi p ↔ q dan hubungan dengan (p → q) ∧ (q → p)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan notasi biimplikasi dan menunjukkan kesetaraan bentuknya dengan konjungsi dua implikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengubah notasi $p \leftrightarrow q$ menjadi $(p \to q) \land (q \to p)$, serta menggunakan aturan tersebut untuk menghitung nilai kebenaran atau membandingkan bentuk rumus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simbol $p \leftrightarrow q$ dibaca “$p$ jika dan hanya jika $q$”.</li>
<li>Bentuk panjangnya adalah konjungsi dari implikasi maju dan implikasi balik.</li>
<li>Kesetaraan bentuk dapat diperiksa dengan tabel kebenaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Simbol $\leftrightarrow$ merupakan konektif yang membentuk proposisi baru dari dua proposisi. Secara logis, $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$. Simbol $\equiv$ menyatakan kesetaraan logis antara dua bentuk, yakni keduanya memiliki nilai kebenaran yang sama pada setiap penilaian $p$ dan $q$. Karena kedua arah tetap ada setelah pertukaran urutan, $p \leftrightarrow q$ dan $q \leftrightarrow p$ setara secara logis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa hubungan tersebut, buat kolom bagi $p$, $q$, $p \to q$, $q \to p$, dan konjungsinya. Nilai implikasi hanya salah ketika antesedennya benar dan konsekuennya salah. Setelah kolom konjungsi diperoleh, bandingkan dengan kolom $p \leftrightarrow q$. Keduanya harus cocok pada keempat pasangan nilai. Sebagai pemeriksaan alternatif, gunakan rumus $p \leftrightarrow q \equiv (p \land q) \lor (\neg p \land \neg q)$: bentuk ini menyatakan bahwa kedua proposisi sama-sama benar atau sama-sama salah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil $p$ benar dan $q$ salah. Implikasi $p \to q$ bernilai salah, sedangkan $q \to p$ bernilai benar; konjungsi keduanya salah, sama dengan nilai $p \leftrightarrow q$. <strong>Latihan:</strong> Buat tabel lengkap empat baris untuk $p$ dan $q$. Isi kolom $p \leftrightarrow q$, $p \to q$, $q \to p$, serta $(p \to q) \land (q \to p)$. Tandai baris yang menunjukkan nilai salah dan simpulkan apakah dua kolom terakhir yang dibandingkan selalu sama.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan yang dibahas adalah kesetaraan logis antarrumus proposisional, bukan kesamaan susunan simbol. Pembuktian dengan sistem aksioma atau aturan deduksi formal tidak menjadi fokus subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Penguraian ini menerangkan mengapa makna dua arah pada subbab A sejalan dengan tabel nilai pada subbab B. Teknik menggunakan tabel kebenaran dan ekuivalensi proposisional dibahas dalam teks logika matematika, antara lain Rosen (2019) dan <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengganti $\land$ dengan $\lor$ saat menguraikan biimplikasi: kedua implikasi harus benar sekaligus. Jangan pula menyatakan bahwa $p \leftrightarrow q$ berarti $p \to q$ atau $q \to p$; “atau” tidak menuntut terpenuhinya kedua arah. Terakhir, $\equiv$ dalam rumus ini menandai kesetaraan bentuk, sedangkan $\leftrightarrow$ membentuk proposisi yang nilai kebenarannya dinilai.</p>
</details>
<details>
<summary><h3>D. Peran biimplikasi dalam pernyataan klasifikasi</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperlihatkan bagaimana biimplikasi menyatakan kriteria yang perlu dan cukup untuk memasukkan suatu objek ke dalam kelas tertentu.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali klaim klasifikasi berbentuk “objek termasuk kelas $C$ jika dan hanya jika memenuhi syarat $P$”, lalu memisahkannya menjadi syarat perlu dan syarat cukup.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat $P$ cukup untuk klasifikasi $C$ bila $P \to C$ benar.</li>
<li>Syarat $P$ perlu untuk klasifikasi $C$ bila $C \to P$ benar.</li>
<li>Pernyataan “tepat ketika” menyatakan syarat perlu sekaligus cukup.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $C(x)$ menyatakan “objek $x$ termasuk kelas tertentu” dan $P(x)$ menyatakan “objek $x$ memenuhi suatu kriteria”. Pernyataan bahwa kriteria tersebut tepat mengidentifikasi kelas ditulis $C(x) \leftrightarrow P(x)$. Bentuk ini setara dengan $(C(x) \to P(x)) \land (P(x) \to C(x))$. Arah pertama menyatakan bahwa keanggotaan kelas mengharuskan kriteria; arah kedua menyatakan bahwa pemenuhan kriteria menjamin keanggotaan kelas. Keduanya perlu agar tidak ada anggota kelas yang terlewat atau objek di luar kelas yang salah diklasifikasikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa suatu definisi klasifikasi, tentukan domain, rumuskan predikat kelas dan kriteria, lalu uji dua arah secara terpisah. Carilah contoh yang memenuhi kriteria tetapi bukan anggota kelas untuk menguji arah $P \to C$; carilah anggota kelas yang tidak memenuhi kriteria untuk menguji arah $C \to P$. Jika kedua pencarian menghasilkan contoh tandingan, klaim biimplikasi tidak berlaku. Dalam pembuktian, masing-masing arah dapat memerlukan argumen yang berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam domain bilangan bulat, misalkan $C(n)$ berarti “$n$ genap” dan $P(n)$ berarti “terdapat bilangan bulat $k$ sehingga $n=2k$”. Klaim $C(n) \leftrightarrow P(n)$ menyatakan bahwa bentuk $2k$ merupakan kriteria tepat untuk bilangan genap. <strong>Latihan:</strong> Uji klaim “bilangan bulat $n$ positif jika dan hanya jika $n>0$”. Tuliskan predikat kedua arah dan nyatakan domainnya. Lalu uji klaim yang sengaja dibuat lebih lemah: “$n$ genap jika dan hanya jika $n>0$”; berikan satu bilangan bulat yang membantah setidaknya satu arah.</p>
<h4>Batas Cakupan</h4>
<p>Contoh klasifikasi di sini menggunakan predikat pada objek dan bilangan bulat. Bab ini tidak memperkenalkan teori himpunan secara formal, definisi rekursif, atau metode pembuktian khusus untuk semua kelas objek matematika.</p>
<h4>Keterkaitan</h4>
<p>Biimplikasi dalam definisi matematika menuntut pembaca memeriksa dua arah, sesuai penguraian pada subbab A dan C. Pembahasan tentang menyusun bukti dan membaca definisi dapat dilanjutkan melalui Velleman (2019).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan klasifikasi yang umum adalah menganggap satu contoh yang memenuhi kriteria sudah membuktikan biimplikasi. Contoh itu paling jauh hanya mendukung kasus tertentu, bukan semua objek dalam domain. Kesalahan lain ialah menguji satu arah saja atau tidak menyebut domain, padahal kebenaran predikat dan kriteria dapat bergantung pada himpunan objek yang dibicarakan.</p>
</details>
<details>
<summary><h3>E. Membedakan biimplikasi dari implikasi searah</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan tuntutan satu arah pada implikasi dari tuntutan dua arah pada biimplikasi, dengan perhatian pada penulisan dan pemaknaan kalimat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan apakah sebuah kalimat menyatakan $p \to q$ atau $p \leftrightarrow q$, dan dapat menjelaskan konsekuensi ketika arah balik tidak benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi $p \to q$ menuntut hanya bahwa $p$ benar mengharuskan $q$ benar.</li>
<li>Biimplikasi menuntut implikasi maju dan implikasi balik.</li>
<li>Implikasi dapat benar meskipun arah baliknya salah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Implikasi searah ditulis $p \to q$ dan dibaca “jika $p$, maka $q$”. Pernyataan itu tidak dengan sendirinya menyatakan $q \to p$. Sebaliknya, $p \leftrightarrow q$ menggabungkan dua arah melalui konjungsi. Misalnya, jika setiap persegi adalah persegi panjang, pernyataan “jika bangun itu persegi, maka bangun itu persegi panjang” menyatakan implikasi searah. Pernyataan kebalikannya tidak berlaku karena ada persegi panjang yang bukan persegi; karena itu, kedua kategori tersebut tidak dapat disamakan dengan biimplikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membedakan keduanya, tandai anteseden dan konsekuen pada kalimat “jika ..., maka ...”, kemudian tanyakan apakah klaim juga menyatakan kebalikannya. Jika hanya arah pertama yang dinyatakan, gunakan $p \to q$. Jika kedua arah harus benar, gunakan $p \leftrightarrow q$. Untuk membantah biimplikasi, cukup temukan satu arah yang gagal; untuk membantah implikasi $p \to q$, temukan keadaan dengan $p$ benar dan $q$ salah. Jangan menyimpulkan arah balik hanya dari urutan kata “jika” dan “maka”.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan $p$: “suatu bangun adalah persegi” dan $q$: “bangun itu memiliki empat sisi”. Dalam geometri bidang, $p \to q$ benar, tetapi $q \to p$ salah karena, misalnya, persegi panjang bukan persegi. Maka $p \leftrightarrow q$ salah. <strong>Latihan:</strong> Misalkan $p$: “bilangan bulat $n$ habis dibagi 6” dan $q$: “$n$ habis dibagi 3”. Tentukan apakah $p \to q$ benar, apakah $q \to p$ benar, dan apakah $p \leftrightarrow q$ benar. Gunakan $n=3$ untuk menguji kemungkinan arah balik.</p>
<h4>Batas Cakupan</h4>
<p>Perbedaan diuraikan dalam logika proposisional klasik. Kalimat kondisional bahasa sehari-hari dapat memiliki nuansa konteks yang tidak sepenuhnya tertangkap oleh simbolisasi sederhana; pembahasan filosofis tentang kondisional bukan sasaran utama bab ini.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini melengkapi bentuk dua arah pada subbab A dan penggunaan klasifikasi pada subbab D. Untuk membaca perbedaan antara analisis kondisional formal dan pemakaian kondisional indikatif dalam bahasa, lihat <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>; untuk logika dalam pemodelan dan penalaran sistem, lihat <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering dilakukan adalah membalik implikasi tanpa bukti: dari $p \to q$ langsung menyimpulkan $q \to p$. Kesalahan lain ialah mengira bahwa jika $p \to q$ dan $q \to p$ sama-sama ditulis, keduanya otomatis benar; nilai masing-masing tetap harus diperiksa. Gunakan contoh tandingan konkret untuk menguji arah balik, bukan sekadar kemiripan bunyi kedua kalimat.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Tabel kebenaran biimplikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas makna biimplikasi melalui tabel kebenaran, kesetaraan dengan dua implikasi, serta kaitannya dengan XOR. Pembahasan dibatasi pada logika proposisional klasik; penggunaan kalimat bersyarat dalam bahasa sehari-hari dapat memiliki nuansa lain.</p>
<p>Rujukan utama untuk notasi dan tabel kebenaran meliputi <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a> dan <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>. Pembahasan pembuktian kesetaraan dapat dikaitkan dengan <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>, sedangkan perbedaan antara tabel formal dan pemakaian kondisional indikatif dirujuk secara terbatas pada <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<details>
<summary><h3>A. Konstruksi empat baris tabel kebenaran p ↔ q</h3></summary>
<p><strong>Brief:</strong> Bagian ini menyusun tabel kebenaran biimplikasi dari seluruh kemungkinan nilai dua proposisi. Penekanan diberikan pada aturan bahwa biimplikasi benar ketika kedua komponennya memiliki nilai kebenaran yang sama.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyusun tabel kebenaran $p \leftrightarrow q$ secara lengkap dan menentukan nilai kolom biimplikasi pada keempat kombinasi nilai $p$ dan $q$ dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap proposisi sederhana, $p$ dan $q$, memiliki dua kemungkinan nilai: benar (B) atau salah (S).</li>
<li>Dua proposisi menghasilkan empat pasangan nilai, yaitu (B,B), (B,S), (S,B), dan (S,S); tidak ada pasangan yang boleh dilewatkan.</li>
<li>Nilai $p \leftrightarrow q$ adalah B pada pasangan yang nilai komponennya sama dan S pada pasangan yang nilainya berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Biimplikasi $p \leftrightarrow q$ dibaca “$p$ jika dan hanya jika $q$”. Simbol B dan S masing-masing menyatakan benar dan salah; kolom terakhir menyatakan nilai seluruh rumus, bukan nilai salah satu komponennya.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan semua pasangan nilai $p,q$, lalu bandingkan nilainya pada setiap baris: tetapkan $p \leftrightarrow q=\mathrm{B}$ jika $p=q$ dan $p \leftrightarrow q=\mathrm{S}$ jika $p\ne q$. Dengan urutan baris (B,B), (B,S), (S,B), (S,S), kolom hasilnya adalah B, S, S, B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $p$ berarti “berkas memiliki tanda tangan” dan $q$ berarti “berkas memiliki persetujuan”; baris dengan kedua pernyataan benar menghasilkan $p \leftrightarrow q$ bernilai B. Latihan: lengkapi nilai $p \leftrightarrow q$ untuk empat pasangan nilai dan jelaskan mengapa baris (S,S) menghasilkan B.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya mengonstruksi tabel untuk dua proposisi, bukan tabel gabungan dengan banyak variabel; perluasan jumlah variabel dibahas dalam materi tabel kebenaran umum.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah pemahaman nilai kebenaran dan proposisi, sedangkan hasil tabel menjadi dasar untuk menguji pola kesamaan pada Subbab B. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah menganggap biimplikasi benar hanya ketika kedua proposisi benar, padahal pasangan (S,S) juga menghasilkan nilai benar.</p>
</details>
<details>
<summary><h3>B. Pola simetri dan kesamaan nilai kebenaran</h3></summary>
<p><strong>Brief:</strong> Bagian ini membaca pola pada tabel, bukan sekadar menghafal kolom hasil. Perhatian diarahkan pada pertukaran posisi proposisi dan pada makna “sama nilai kebenaran”.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menjelaskan simetri $p \leftrightarrow q$ dan mengidentifikasi dua baris yang membuat biimplikasi benar serta dua baris yang membuatnya salah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menukar $p$ dan $q$ tidak mengubah nilai biimplikasi, sehingga $p \leftrightarrow q$ dan $q \leftrightarrow p$ memiliki tabel yang sama.</li>
<li>Pasangan (B,B) dan (S,S) menyatakan kesamaan nilai, sedangkan (B,S) dan (S,B) menyatakan perbedaan.</li>
<li>Simetri dapat diperiksa dengan membandingkan baris yang saling bertukar nilai, bukan dengan mengandalkan bentuk tulisan semata.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Simetri di sini berarti pertukaran komponen tidak mengubah hasil: $p \leftrightarrow q \equiv q \leftrightarrow p$. Kesamaan nilai adalah relasi pada satu baris penilaian; kesetaraan logis dua rumus menuntut nilai yang sama pada seluruh penilaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa pola, pasangkan baris (B,S) dengan (S,B), lalu bandingkan hasilnya; keduanya S. Pasangkan pula (B,B) dengan (S,S); keduanya B, sehingga tabel menunjukkan simetri dan aturan kesamaan nilai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “lampu menyala” dan “indikator daya aktif” dapat bernilai sama pada suatu pemeriksaan, sehingga biimplikasinya benar pada baris itu, tanpa memastikan kedua kalimat selalu setara. Latihan: tunjukkan baris mana yang tetap sama ketika label $p$ dan $q$ ditukar.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas simetri pada operator biimplikasi, bukan semua sifat simetri dalam relasi matematika; pembahasan relasi berada di luar bab logika proposisional ini.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah tabel empat baris pada Subbab A, sedangkan pemahaman kesamaan nilai membantu membaca contoh penerapan pada Subbab C. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menyimpulkan bahwa dua pernyataan selalu setara secara makna hanya karena keduanya kebetulan memiliki nilai yang sama pada satu keadaan.</p>
</details>
<details>
<summary><h3>C. Contoh kasus syarat penerimaan ganda</h3></summary>
<p><strong>Brief:</strong> Bagian ini menggunakan konteks syarat penerimaan untuk menerjemahkan biimplikasi ke bentuk proposisi. Contoh dipakai untuk melatih pembacaan dua arah dan evaluasi nilai kebenaran, bukan untuk menetapkan kebijakan penerimaan tertentu.</p>
<h4>Tujuan</h4><p>Peserta didik dapat memodelkan pernyataan “diterima jika dan hanya jika memenuhi syarat” dengan biimplikasi dan mengevaluasi hasilnya pada keempat kombinasi nilai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan $p$ sebagai “pemohon diterima” dan $q$ sebagai “pemohon memenuhi syarat akademik yang ditentukan”.</li>
<li>Pernyataan $p \leftrightarrow q$ menyatakan dua arah: diterima jika memenuhi syarat, dan memenuhi syarat jika diterima.</li>
<li>Jika hanya satu arah yang dimaksud, biimplikasi terlalu kuat; gunakan implikasi sesuai arah yang dinyatakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dengan $p$ dan $q$ seperti yang ditetapkan, $p \leftrightarrow q$ bernilai benar tepat ketika status penerimaan dan pemenuhan syarat memiliki nilai yang sama. Frasa “jika dan hanya jika” menandai adanya hubungan dua arah dalam model.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi dahulu arti $p$ dan $q$, tentukan nilai masing-masing menurut kasus, lalu gunakan aturan kesamaan nilai dari Subbab A. Untuk (B,B) hasilnya B; untuk (B,S) atau (S,B) hasilnya S; untuk (S,S) hasilnya B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika pemohon diterima dan memenuhi syarat, maka $p \leftrightarrow q$ bernilai B; jika pemohon memenuhi syarat tetapi tidak diterima, biimplikasi bernilai S. Latihan: tentukan hasil ketika pemohon tidak diterima dan tidak memenuhi syarat, lalu jelaskan apakah itu membuktikan bahwa kebijakan nyata selalu adil.</p>
<h4>Batas Cakupan</h4><p>Contoh ini hanya menguji hubungan logis antara dua pernyataan dan tidak membahas aturan administratif, pengecualian, ataupun sebab penerimaan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah kemampuan menerjemahkan kalimat ke simbol dan membaca tabel, sedangkan pemisahan dua arah akan digunakan untuk verifikasi pada Subbab D. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah membaca “diterima jika memenuhi syarat” sebagai dua arah tanpa memeriksa apakah konteks memang menyatakan “jika dan hanya jika”.</p>
</details>
<details>
<summary><h3>D. Verifikasi kesetaraan (p ↔ q) ≡ (p → q) ∧ (q → p)</h3></summary>
<p><strong>Brief:</strong> Bagian ini memverifikasi bahwa biimplikasi setara dengan konjungsi dua implikasi yang arahnya berlawanan. Verifikasi dilakukan dengan menghitung kolom rumus majemuk untuk setiap baris.</p>
<h4>Tujuan</h4><p>Peserta didik dapat membuktikan kesetaraan $(p \leftrightarrow q) \equiv (p \to q) \land (q \to p)$ melalui tabel kebenaran empat baris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi $p \to q$ hanya salah ketika $p$ benar dan $q$ salah; implikasi $q \to p$ hanya salah ketika $q$ benar dan $p$ salah.</li>
<li>Konjungsi dua implikasi bernilai benar hanya jika kedua implikasi benar pada baris yang sama.</li>
<li>Kolom biimplikasi dan kolom konjungsi dibandingkan baris demi baris untuk menentukan kesetaraan logis.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Simbol $\equiv$ menyatakan kesetaraan logis, yaitu kesamaan nilai kebenaran pada semua penilaian. Rumus $(p \to q) \land (q \to p)$ menuntut terpenuhinya implikasi dari $p$ ke $q$ sekaligus dari $q$ ke $p$.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat kolom $p \to q$, $q \to p$, dan gabungan keduanya dengan $\land$; tambahkan kolom $p \leftrightarrow q$. Untuk urutan (B,B), (B,S), (S,B), (S,S), kedua kolom akhir berturut-turut adalah B, S, S, B, sehingga rumus setara.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada (S,B), $p \to q$ benar tetapi $q \to p$ salah; konjungsi keduanya salah, sama dengan $p \leftrightarrow q$. Latihan: hitung kedua implikasi untuk (B,S), lalu tunjukkan mengapa konjungsinya bernilai salah.</p>
<h4>Batas Cakupan</h4><p>Verifikasi ini menggunakan tabel kebenaran klasik; pembuktian dengan hukum-hukum ekuivalensi simbolis dapat dipelajari pada materi kesetaraan logis lanjutan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah aturan implikasi dan konjungsi, sedangkan bentuk kesetaraan ini menjadi alat untuk menguraikan rumus bersarang pada Subbab E. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menuliskan hanya satu arah implikasi, sebab $p \to q$ saja tidak menyatakan kesetaraan dua arah.</p>
</details>
<details>
<summary><h3>E. Latihan evaluasi rumus biimplikasi bersarang</h3></summary>
<p><strong>Brief:</strong> Bagian ini menggabungkan biimplikasi dengan operator lain dalam rumus yang memiliki lebih dari satu tingkat. Prosedur evaluasi menuntut penetapan nilai subrumus secara berurutan serta penggunaan tanda kurung yang cermat.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengevaluasi rumus biimplikasi bersarang dengan tiga proposisi pada penilaian yang diberikan dan menunjukkan nilai setiap subrumus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Subrumus di dalam tanda kurung dihitung sebelum operator luar, sehingga struktur rumus tidak berubah selama evaluasi.</li>
<li>Nilai implikasi, negasi, konjungsi, dan biimplikasi ditentukan menggunakan aturan masing-masing, bukan berdasarkan intuisi kalimat.</li>
<li>Kolom antara membantu menemukan letak kesalahan jika nilai akhir tidak sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rumus bersarang ialah rumus majemuk yang memuat subrumus sebagai bagian dari rumus yang lebih besar, misalnya $(p \to q) \leftrightarrow \neg r$. Tanda kurung menunjukkan bagian yang dinilai lebih dahulu sebelum nilai akhirnya dipakai pada operator luar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengevaluasi $(p \to q) \leftrightarrow \neg r$, hitung dahulu $p \to q$ dan $\neg r$, kemudian bandingkan kedua hasil itu dengan aturan biimplikasi. Pada penilaian $p=\mathrm{B},q=\mathrm{S},r=\mathrm{B}$, subrumus bernilai S dan S, sehingga rumus keseluruhan bernilai B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada penilaian tersebut, $p \to q$ salah dan $\neg r$ salah; karena kedua subrumus sama nilai, biimplikasi bernilai benar. Latihan: evaluasi rumus yang sama untuk $p=\mathrm{S},q=\mathrm{B},r=\mathrm{S}$ dan tuliskan hasil setiap subrumus sebelum menentukan hasil akhir.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membatasi latihan pada evaluasi rumus proposisional hingga tiga variabel dan tidak membahas kuantor atau pembuktian formal yang lebih panjang.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah tabel biimplikasi dan kesetaraan pada Subbab A–D, sedangkan evaluasi subrumus menjadi bekal untuk menganalisis negasi biimplikasi pada Subbab F. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan umum ialah menerapkan biimplikasi sebelum menentukan nilai kedua subrumus, atau mengabaikan tanda kurung sehingga struktur rumus berubah.</p>
</details>
<details>
<summary><h3>F. Analisis tabel kebenaran untuk negasi biimplikasi (XOR)</h3></summary>
<p><strong>Brief:</strong> Bagian ini menganalisis negasi biimplikasi dan menghubungkannya dengan XOR, yaitu operator yang benar ketika nilai dua proposisi berbeda. Tabel digunakan untuk membedakan XOR dari biimplikasi secara langsung.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyusun kolom $\neg(p \leftrightarrow q)$, mengidentifikasi baris bernilai benar, dan menjelaskan hubungannya dengan operator XOR.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Negasi membalik nilai biimplikasi: baris yang sebelumnya benar menjadi salah dan baris yang sebelumnya salah menjadi benar.</li>
<li>Karena biimplikasi benar saat kedua nilai sama, negasinya benar tepat saat kedua nilai berbeda.</li>
<li>XOR sering ditulis $p \oplus q$ dan mempunyai pola hasil S, B, B, S untuk urutan (B,B), (B,S), (S,B), (S,S).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Negasi biimplikasi ditulis $\neg(p \leftrightarrow q)$ dan setara secara logis dengan XOR, $p \oplus q$. Operator ini bernilai benar apabila nilai $p$ dan $q$ berbeda, serta salah apabila keduanya sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Salin kolom $p \leftrightarrow q$ dari Subbab A, lalu balik setiap nilai untuk memperoleh $\neg(p \leftrightarrow q)$. Hasil empat barisnya adalah S, B, B, S; kolom ini sama dengan kolom $p \oplus q$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika $p$ berarti “kode memakai angka” dan $q$ berarti “kode memakai huruf”, XOR bernilai benar pada model yang menetapkan tepat salah satu ciri itu ada. Latihan: tentukan nilai $\neg(p \leftrightarrow q)$ untuk (B,B) dan (S,B), lalu jelaskan perbedaannya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas XOR sebagai operator proposisional biner dan tidak menguraikan implementasi rangkaian digital atau operasi bit pada komputer.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pemahaman tabel biimplikasi dan negasi, sedangkan XOR memperluas perbandingan antara “nilai sama” dan “nilai berbeda” pada logika proposisional. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menyamakan XOR dengan “setidaknya satu benar”, padahal baris (B,B) membuat XOR salah.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Syarat perlu dan cukup</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membaca syarat perlu dan syarat cukup melalui implikasi serta biimplikasi. Pembahasan dibatasi pada proposisi dan contoh dasar; penilaian kebenaran implikasi tidak dengan sendirinya menjelaskan hubungan sebab-akibat.</p>
<details>
<summary><h3>A. Pengertian syarat perlu (necessary condition) dalam p → q</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan bentuk implikasi dengan makna syarat perlu. Fokusnya adalah mengenali proposisi yang harus benar ketika suatu proposisi lain benar.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat mengidentifikasi q sebagai syarat perlu bagi p dalam implikasi $p \to q$ dan menjelaskan alasannya dengan tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam $p \to q$, kebenaran p menjamin kebenaran q.</li>
<li>Oleh karena itu, q merupakan syarat perlu bagi p: jika p benar, q tidak boleh salah.</li>
<li>Syarat perlu tidak selalu cukup; q dapat benar tanpa p benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam implikasi $p \to q$, q disebut syarat perlu bagi p karena setiap keadaan yang membuat p benar juga harus membuat q benar. Dengan kata lain, p tidak dapat benar tanpa q, tetapi q mungkin benar ketika p salah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji apakah q perlu bagi p, periksa apakah $p \to q$ benar pada semua keadaan yang dibahas. Jika mencari contoh yang membantah hubungan itu, carilah keadaan dengan $p$ benar dan $q$ salah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk bilangan bulat n, “n habis dibagi 4” mengakibatkan “n genap”; jadi, genap merupakan syarat perlu agar n habis dibagi 4. Latihan: tentukan apakah “lebih dari 10” merupakan syarat perlu bagi “lebih dari 20”, lalu tuliskan implikasinya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas syarat perlu pada implikasi, bukan pembuktian formal berbagai teknik; pembuktian lebih lanjut dapat dipelajari melalui <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah pemahaman proposisi dan implikasi; konsep ini menjadi dasar untuk mempelajari syarat cukup pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan yang sering terjadi ialah menyimpulkan bahwa q cukup untuk p hanya karena q merupakan syarat perlu bagi p.</p>
</details>
<details>
<summary><h3>B. Pengertian syarat cukup (sufficient condition) dalam p → q</h3></summary>
<p><strong>Brief:</strong> Subbab ini menafsirkan anteseden implikasi sebagai syarat cukup bagi konsekuennya. Peserta didik membedakan jaminan satu arah dari hubungan dua arah.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menentukan bahwa p merupakan syarat cukup bagi q dalam $p \to q$ dan menguji makna tersebut melalui contoh atau kontra-contoh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam $p \to q$, p menjamin q: setiap kali p benar, q juga benar.</li>
<li>Dengan demikian, p adalah syarat cukup bagi q.</li>
<li>Syarat cukup tidak harus menjadi syarat perlu; q dapat benar melalui keadaan lain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam $p \to q$, p disebut syarat cukup bagi q apabila kebenaran p menjamin kebenaran q. Notasi itu tidak menyatakan bahwa q mengakibatkan p; klaim tersebut memerlukan implikasi terpisah, yaitu $q \to p$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa kecukupan p bagi q, uji apakah tidak ada keadaan dengan p benar dan q salah. Jika ingin mengetahui apakah p juga perlu, periksa arah balik $q \to p$ secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika n bilangan bulat habis dibagi 4, maka n genap; “habis dibagi 4” cukup untuk menjamin “genap”. Latihan: apakah “n genap” cukup untuk menjamin n habis dibagi 4? Berikan satu nilai n yang mendukung jawabanmu.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi kecukupan pada implikasi proposisional; pembahasan sistematis tentang implikasi dan bentuk argumen dapat dirujuk pada <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah pemaknaan anteseden dan konsekuen; berikutnya, subbab C menggabungkan kecukupan dan keperluan dalam satu hubungan dua arah.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan yang sering terjadi ialah menganggap bahwa jika p cukup untuk q, maka q pasti cukup untuk p.</p>
</details>
<details>
<summary><h3>C. Syarat perlu dan cukup (biimplikasi)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyatukan dua arah hubungan syarat. Biimplikasi digunakan ketika setiap proposisi menjadi syarat perlu sekaligus syarat cukup bagi proposisi lainnya.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menuliskan dan menafsirkan biimplikasi sebagai dua implikasi sekaligus serta menyebutkan syarat perlu dan syarat cukupnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Biimplikasi $p \leftrightarrow q$ setara dengan gabungan $(p \to q) \land (q \to p)$.</li>
<li>Jika $p \leftrightarrow q$, p cukup bagi q dan q cukup bagi p.</li>
<li>Dalam hubungan yang sama, p perlu bagi q dan q perlu bagi p.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Biimplikasi $p \leftrightarrow q$ benar tepat ketika p dan q memiliki nilai kebenaran yang sama. Pernyataan ini menyatakan kedua arah, yakni $p \to q$ dan $q \to p$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa klaim “p jika dan hanya jika q”, buktikan arah $p \to q$ dan $q \to p$ secara terpisah. Kedua arah harus berlaku; satu implikasi saja belum cukup untuk menyimpulkan biimplikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk bilangan bulat n, n genap jika dan hanya jika terdapat bilangan bulat k sehingga $n=2k$. Latihan: tuliskan dua implikasi yang membentuk pernyataan “n ganjil jika dan hanya jika $n=2k+1$ untuk suatu bilangan bulat k”.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas biimplikasi dalam logika proposisional, bukan kesetaraan definisi dalam seluruh konteks matematika; pembahasan logika dan bahasa formal tersedia pada <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah pemahaman syarat perlu dan cukup; setelahnya, subbab D menerapkan kedua arah pada keterbagian bilangan bulat.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan yang sering terjadi ialah membuktikan hanya $p \to q$, lalu menyatakan $p \leftrightarrow q$ tanpa memeriksa arah baliknya.</p>
</details>
<details>
<summary><h3>D. Contoh syarat perlu dan cukup pada keterbagian bilangan</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggunakan definisi keterbagian untuk menunjukkan cara membuktikan syarat perlu, syarat cukup, dan biimplikasi. Contoh berfokus pada bilangan bulat dan notasi keterbagian.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menyusun dua arah pembuktian sederhana untuk menguji apakah suatu kondisi keterbagian merupakan syarat perlu dan cukup.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Notasi $a \mid b$ berarti terdapat bilangan bulat k sehingga $b=ak$.</li>
<li>Jika $4 \mid n$, maka $2 \mid n$: keterbagian oleh 2 merupakan syarat perlu bagi keterbagian oleh 4.</li>
<li>Keterbagian oleh 4 tidak menjadi syarat perlu bagi keterbagian oleh 2, sebab ada bilangan genap yang tidak habis dibagi 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk bilangan bulat a dan b, $a \mid b$ berarti ada bilangan bulat k dengan $b=ak$. Pernyataan “n habis dibagi 4 jika dan hanya jika n genap” salah, sebab arah dari genap menuju habis dibagi 4 tidak selalu berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan $4 \mid n \to 2 \mid n$, tulis $n=4k$; maka $n=2(2k)$ dan $2k$ bilangan bulat. Untuk membantah arah balik, gunakan $n=2$: bilangan itu genap, tetapi tidak habis dibagi 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: karena $12=4\cdot3$, 12 habis dibagi 4 dan juga habis dibagi 2; contoh ini selaras dengan arah $4 \mid n \to 2 \mid n$. Latihan: buktikan bahwa jika $6 \mid n$, maka $3 \mid n$, lalu berikan contoh yang menunjukkan bahwa arah baliknya tidak selalu benar.</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada bilangan bulat dan keterbagian dasar, bukan kongruensi atau teori bilangan lanjutan; notasi dan kerangka logikanya dapat diperdalam melalui Rosen (2019).</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah definisi keterbagian dan implikasi; subbab E selanjutnya menerapkan arah logis yang sama untuk menafsirkan frasa bahasa Indonesia.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan yang sering terjadi ialah menganggap beberapa contoh yang memenuhi implikasi sebagai bukti bahwa implikasi berlaku untuk semua bilangan bulat.</p>
</details>
<details>
<summary><h3>E. Memetakan variasi frasa bahasa Indonesia (hanya jika, asal, bila)</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih penerjemahan frasa bersyarat ke bentuk simbolik dengan memperhatikan arah implikasi. Makna frasa ditetapkan berdasarkan konteks kalimat, bukan semata-mata satu kata yang berdiri sendiri.</p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menerjemahkan kalimat dengan “hanya jika”, “asal”, dan “bila” menjadi implikasi serta mengidentifikasi syarat perlu dan syarat cukupnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>“p hanya jika q” umumnya diterjemahkan sebagai $p \to q$; q adalah syarat perlu bagi p.</li>
<li>“p bila q” umumnya berarti “jika q, maka p”, sehingga bentuknya $q \to p$.</li>
<li>“p asal q” lazim dibaca sebagai “p jika q” dalam konteks bersyarat; bentuknya $q \to p$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proposisi p dan q, frasa “p hanya jika q” menempatkan q sebagai konsekuen, yaitu $p \to q$. Sebaliknya, “p bila q” dan “p asal q” biasanya menempatkan q sebagai anteseden, yaitu $q \to p$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai dahulu dua proposisi, lalu tanyakan kondisi mana yang menjamin kondisi lainnya; tulis kondisi penjamin di sebelah kiri tanda $\to$. Setelah itu, uji pembacaan dengan parafrasa “jika …, maka …” agar arah implikasi tidak tertukar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: “Bilangan bulat n genap hanya jika n habis dibagi 2” dipetakan menjadi $p \to q$, dengan p “n genap” dan q “n habis dibagi 2”. Latihan: petakan “Seseorang dapat masuk bila memiliki tiket” menjadi implikasi dan tentukan kondisi yang cukup untuk masuk.</p>
<h4>Batas Cakupan</h4>
<p>Pemetaan ini memakai pembacaan lazim untuk kalimat matematika sederhana, bukan analisis lengkap variasi pragmatik bahasa alami; perbedaan penafsiran kondisional dibahas dalam <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya ialah pemahaman arah implikasi, syarat perlu, dan syarat cukup; keterampilan ini mendukung pembacaan definisi serta teorema matematika pada bab-bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan yang sering terjadi ialah menerjemahkan “p hanya jika q” sebagai $q \to p$, padahal bentuk yang lazim adalah $p \to q$.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Implikasi dalam definisi matematika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membaca definisi sebagai syarat perlu dan cukup, serta membedakannya dari pernyataan yang hanya berlaku satu arah. Pembahasan berfokus pada logika proposisional dan predikat; pembuktian teorema secara mendalam berada di luar cakupan.</p>
<details>
<summary><h3>A. Konvensi definisi matematika sebagai biimplikasi implisit</h3></summary>
<p><strong>Brief:</strong> Dalam matematika, ungkapan “x disebut P jika dan hanya jika memenuhi Q” menetapkan kesetaraan dua kondisi: menjadi P tepat ketika Q berlaku. Konvensi ini membantu pembaca mengenali bahwa definisi bukan sekadar menyatakan satu arah implikasi. Kata “disebut”, “berarti”, dan “didefinisikan sebagai” memberi isyarat adanya penetapan istilah, tetapi hubungan logisnya tetap perlu diperiksa dari redaksi dan konteks. Rosen membahas penggunaan implikasi dan biimplikasi dalam logika proposisional; lihat <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Tujuan</h4><p>Mahasiswa dapat mengubah sedikitnya dua definisi verbal menjadi bentuk biimplikasi dan menyebutkan kedua arah implikasinya dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan “jika”, “hanya jika”, dan “jika dan hanya jika”.</li>
<li>Makna syarat perlu dan syarat cukup dalam definisi.</li>
<li>Peran domain, konteks, dan kuantor dalam membaca definisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Biimplikasi $p\leftrightarrow q$ menyatakan bahwa $p$ dan $q$ memiliki nilai kebenaran yang sama, atau setara dengan $(p\to q)\land(q\to p)$. Dalam definisi, $p$ dapat menyatakan bahwa objek memiliki istilah tertentu, sedangkan $q$ menyatakan syarat yang menetapkan istilah itu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan definisi sebagai “$p$ jika dan hanya jika $q$”, lalu uraikan menjadi dua pemeriksaan: $p\to q$ dan $q\to p$. Pastikan kedua proposisi memakai objek dan domain yang sama, serta tidak menghilangkan syarat seperti “untuk setiap” atau “terdapat”.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Bilangan bulat $n$ genap jika dan hanya jika terdapat $k\in\mathbb Z$ sehingga $n=2k$.” Arah pertama menyatakan bahwa genap mengharuskan bentuk $2k$; arah kedua menyatakan setiap bilangan bulat berbentuk $2k$ adalah genap. Latihan: nyatakan “suatu bilangan bulat ganjil tepat ketika berbentuk $2k+1$” sebagai dua implikasi.</p>
<h4>Batas Cakupan</h4><p>Bab ini memakai semantik biimplikasi klasik dan tidak mengulas secara mendalam perubahan tafsir kondisional dalam bahasa alami; untuk konteks tersebut, lihat <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pemahaman proposisi dan tabel kebenaran; pembahasan ini menjadi dasar untuk menguji definisi dan membangun pembuktian dua arah pada bab pembuktian.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah membaca “$p$ jika $q$” sebagai $p\to q$, padahal bentuk itu menyatakan $q\to p$.</p>
</details>
<details>
<summary><h3>B. Analisis definisi bilangan genap, ganjil, dan prima</h3></summary>
<p><strong>Brief:</strong> Contoh bilangan menunjukkan bahwa definisi harus dibaca bersama domain yang dinyatakan. Definisi genap dan ganjil menggunakan keterbagian oleh 2 pada bilangan bulat, sedangkan definisi prima lazimnya menggunakan bilangan bulat positif yang lebih besar daripada 1. Membatasi domain mencegah ambiguitas, misalnya mengenai apakah bilangan negatif atau nol termasuk dalam pembahasan bilangan prima.</p>
<h4>Tujuan</h4><p>Mahasiswa dapat mengidentifikasi domain dan menguji kebenaran definisi genap, ganjil, serta prima untuk sedikitnya tiga bilangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Genap sebagai kelipatan 2 di $\mathbb Z$.</li>
<li>Ganjil sebagai bilangan yang berselisih satu dari kelipatan 2.</li>
<li>Prima sebagai bilangan bulat positif lebih besar dari 1 dengan tepat dua pembagi positif.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $n\in\mathbb Z$, genap berarti $\exists k\in\mathbb Z\,(n=2k)$, sedangkan ganjil berarti $\exists k\in\mathbb Z\,(n=2k+1)$. Untuk $n\in\mathbb Z^+$ dengan $n>1$, prima berarti pembagi positif $n$ hanya $1$ dan $n$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji genap atau ganjil, cari representasi dengan $k\in\mathbb Z$ atau periksa sisa pembagian oleh 2. Untuk menguji prima, pastikan $n>1$, kemudian periksa apakah ada pembagi positif selain $1$ dan $n$; satu pembagi seperti itu sudah menggugurkan keprimaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $-6=2(-3)$, jadi $-6$ genap menurut definisi pada $\mathbb Z$; $15$ bukan prima karena memiliki pembagi $3$. Latihan: tentukan apakah $0$ genap, ganjil, dan prima menurut domain serta definisi di atas, lalu jelaskan setiap keputusan.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas algoritma faktorisasi bilangan besar ataupun sifat-sifat bilangan prima yang memerlukan teorema.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah operasi bilangan bulat dan keterbagian; selanjutnya, bentuk definisi ini dapat dipakai untuk latihan pembuktian langsung dan pembuktian dengan kontraposisi. Rujukan: Velleman (2019)..</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menyatakan 1 prima karena hanya memiliki satu pembagi positif, padahal definisi mensyaratkan tepat dua pembagi positif dan $n>1$.</p>
</details>
<details>
<summary><h3>C. Membaca dan menguji definisi fungsi serta himpunan bagian</h3></summary>
<p><strong>Brief:</strong> Definisi yang melibatkan himpunan dan fungsi memuat kuantor, sehingga kesetaraan tidak boleh dipisahkan dari syarat “untuk setiap” dan “tepat satu”. Sebuah relasi dari $A$ ke $B$ merupakan fungsi apabila setiap unsur domain $A$ berpasangan dengan satu dan hanya satu unsur kodomain $B$. Himpunan $A$ merupakan bagian dari $B$ apabila setiap unsur $A$ juga unsur $B$.</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menuliskan definisi fungsi dan himpunan bagian dengan kuantor serta menguji satu contoh untuk masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Domain, kodomain, dan relasi sebagai himpunan pasangan terurut.</li>
<li>Syarat keberadaan dan keunikan nilai fungsi.</li>
<li>Makna inklusi $A\subseteq B$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R\subseteq A\times B$ adalah fungsi dari $A$ ke $B$ jika dan hanya jika $\forall a\in A\,\exists! b\in B\,((a,b)\in R)$. Inklusi $A\subseteq B$ berlaku jika dan hanya jika $\forall x\,(x\in A\to x\in B)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk fungsi, periksa setiap masukan: harus memiliki keluaran di $B$ dan tidak boleh memiliki dua keluaran berbeda. Untuk inklusi, ambil unsur sebarang $x\in A$ lalu tunjukkan $x\in B$; untuk menyangkalnya, cukup temukan satu unsur $A$ yang bukan anggota $B$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: relasi $R=\{(1,a),(2,a)\}$ dari $A=\{1,2\}$ ke $B=\{a,b\}$ adalah fungsi, sebab setiap unsur $A$ memiliki tepat satu pasangan di $B$. Latihan: tentukan apakah $\{(1,a),(1,b),(2,a)\}$ merupakan fungsi dari $\{1,2\}$ ke $\{a,b\}$ dan nyatakan syarat yang gagal.</p>
<h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup fungsi parsial, fungsi multivalued, atau variasi konvensi simbol inklusi yang tidak mengubah makna relasi bagian.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah logika predikat, kuantor, dan pasangan terurut; topik ini mendukung pembahasan relasi dan fungsi yang lebih lanjut. Rujukan: Velleman (2019)..</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menganggap relasi sebagai fungsi hanya karena setiap masukan memiliki keluaran, tanpa memeriksa keunikan keluaran.</p>
</details>
<details>
<summary><h3>D. Membedakan definisi dari teorema searah</h3></summary>
<p><strong>Brief:</strong> Definisi menetapkan arti suatu istilah, sedangkan teorema menyatakan hasil yang harus dibuktikan berdasarkan definisi dan asumsi yang telah diterima. Karena itu, satu implikasi yang benar belum tentu cukup untuk mendefinisikan dua kondisi sebagai setara. Dalam penalaran, membalik arah implikasi tanpa bukti dapat menghasilkan kesimpulan keliru. Velleman menguraikan strategi pembuktian dan pentingnya membedakan pernyataan yang hendak dibuktikan dari alasan pendukungnya; lihat <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Tujuan</h4><p>Mahasiswa dapat mengklasifikasikan sedikitnya empat pernyataan sebagai definisi, implikasi searah, atau teorema dua arah beserta alasan singkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi sebagai konvensi penamaan dengan syarat perlu dan cukup.</li>
<li>Teorema sebagai pernyataan yang memerlukan pembuktian.</li>
<li>Perbedaan arah maju dan arah balik.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan $p\to q$ hanya menjamin bahwa $q$ mengikuti dari $p$, sedangkan $p\leftrightarrow q$ menuntut $p\to q$ sekaligus $q\to p$. Teorema searah dapat benar tanpa kebalikannya; definisi yang dinyatakan sebagai kesetaraan mencakup kedua arah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai subjek dan syarat, kemudian tulis arah implikasi sesuai susunan kalimat. Uji kebalikan dengan contoh tandingan; jika kebalikan benar, tetap diperlukan pembuktian sebelum menyimpulkan bahwa teorema itu berlaku dua arah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Jika $n$ kelipatan 4, maka $n$ genap” adalah implikasi searah; kebalikannya salah, sebab $6$ genap tetapi bukan kelipatan 4. Latihan: klasifikasikan “Jika $n$ habis dibagi 6, maka $n$ habis dibagi 3” dan berikan contoh yang menguji arah balik.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak membahas sistem aksiomatik atau pembuktian lengkap teorema keterbagian.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah implikasi, negasi, dan contoh tandingan; selanjutnya, klasifikasi ini menjadi bekal menyusun bukti dua arah tanpa mengasumsikan kesimpulan. Rujukan: <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>, Bab 2.</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah membalik “jika $p$ maka $q$” menjadi “jika $q$ maka $p$” hanya karena arah pertama telah terbukti.</p>
</details>
<details>
<summary><h3>E. Menyusun ulang definisi verbal ke bentuk p ↔ q</h3></summary>
<p><strong>Brief:</strong> Mengubah kalimat ke bentuk simbolik membutuhkan pengenalan objek, istilah yang didefinisikan, syarat, dan kuantor. Simbol biimplikasi menyederhanakan hubungan dua arah, tetapi tidak menggantikan kebutuhan menjelaskan domain atau maksud istilah. Jika kalimat verbal sebenarnya menyatakan teorema, penulisan simbolik harus mempertahankan arah aslinya dan tidak menambahkan arah balik tanpa alasan.</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menyimbolkan tiga kalimat definisi menggunakan $p\leftrightarrow q$ atau bentuk berkuantor yang sesuai serta menerangkan kedua arah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengenali istilah yang diperkenalkan dan syarat pendefinisinya.</li>
<li>Menerjemahkan “tepat ketika” dan “jika dan hanya jika”.</li>
<li>Menetapkan domain variabel dan menempatkan kuantor.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jika $p(x)$ menyatakan “$x$ memiliki istilah yang didefinisikan” dan $q(x)$ menyatakan syaratnya, definisi untuk objek dalam domain $D$ dapat ditulis $\forall x\in D\,(p(x)\leftrightarrow q(x))$. Bentuk ini setara dengan dua pernyataan berkuantor: $\forall x\in D\,(p(x)\to q(x))$ dan $\forall x\in D\,(q(x)\to p(x))$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan domain $D$, definisikan predikat $p$ dan $q$, lalu tulis $\forall x\in D\,(p(x)\leftrightarrow q(x))$. Baca kembali simbol itu sebagai “$x$ disebut $p$ jika dan hanya jika $q$”, kemudian verifikasi arah $p\to q$ dan $q\to p$ secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Bilangan bulat $n$ merupakan kelipatan 5 tepat ketika ada $k\in\mathbb Z$ dengan $n=5k$” menjadi $\forall n\in\mathbb Z\,(5\mid n\leftrightarrow \exists k\in\mathbb Z\,(n=5k))$. Latihan: simbolkan “Himpunan $A$ adalah himpunan kosong jika dan hanya jika tidak memiliki anggota”, dengan kuantor yang tepat.</p>
<h4>Batas Cakupan</h4><p>Latihan dibatasi pada definisi elementer; penerjemahan kalimat bahasa alami yang memiliki konteks percakapan atau tafsir kondisional khusus tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah notasi predikat dan kuantor; keterampilan ini menghubungkan pembacaan definisi dengan pembuktian formal dan pemeriksaan kesetaraan.</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menuliskan $\exists k$ tanpa batas domain yang diperlukan, sehingga syarat definisi berubah makna.</p>
</details>
<p><strong>Rujukan bab:</strong> Konvensi logika proposisional dan biimplikasi dapat dibandingkan dengan pembahasan formal dalam <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>; sifat kondisional dalam bahasa alami dibahas oleh Edgington (2020). Rujukan tambahan untuk definisi, logika, dan pembuktian ialah Rosen (2019) dan Velleman (2019).</p>
</details>
<details>
<summary><h2>Bab 10: Negasi implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas negasi implikasi dalam logika proposisional klasik, dengan fokus pada kondisi tepat yang membuat pernyataan jika-maka salah. Pembahasan kalimat bersyarat dalam bahasa sehari-hari dibatasi pada contoh yang dapat diterjemahkan secara wajar ke bentuk proposisional.</p>
<details>
<summary><h3>A. Penolakan pernyataan jika-maka sebagai kasus tunggal B ∧ ¬S</h3></summary>
<p><strong>Brief:</strong> Bagian ini mengubah penolakan terhadap pernyataan bersyarat menjadi satu kasus yang memenuhi syarat, tetapi tidak menghasilkan akibat yang dijanjikan.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi satu keadaan yang membantah pernyataan jika-maka dengan menyatakan bahwa syaratnya terpenuhi dan akibatnya tidak terjadi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi menyatakan hubungan antara anteseden dan konsekuen, bukan bahwa keduanya selalu terjadi bersamaan.</li>
<li>Penolakan implikasi memerlukan anteseden benar dan konsekuen salah pada keadaan yang sama.</li>
<li>Simbol B mewakili kondisi atau anteseden, sedangkan S mewakili hasil atau konsekuen.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk implikasi “jika B, maka S”, kasus penolaknya ditulis $B \land \neg S$. Di sini $B$ benar menyatakan syarat terpenuhi, sedangkan $\neg S$ menyatakan akibat yang dijanjikan tidak terjadi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa dahulu apakah kondisi $B$ terpenuhi, lalu periksa apakah $S$ gagal; hanya jika keduanya terjadi bersama, klaim tersebut terbantahkan. Dengan kata lain, cari keadaan yang memenuhi $B \land \neg S$, bukan sekadar keadaan ketika $S$ tidak terjadi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: klaim “Jika kartu mahasiswa masih berlaku, pemegangnya dapat memasuki perpustakaan” dibantah oleh satu kasus ketika kartu masih berlaku tetapi pemegangnya ditolak masuk. Latihan: nyatakan kondisi penyangkal untuk klaim “Jika berkas dikirim sebelum tenggat, berkas diterima sistem”.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya membahas penolakan implikasi proposisional, bukan penilaian keadilan atau kelayakan aturan yang dinyatakan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah pemahaman tentang anteseden, konsekuen, dan konjungsi; bagian berikutnya membuktikan bentuk umum aturan ini secara simbolis. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4><p>Menganggap bahwa tidak terjadinya $S$ saja cukup untuk membantah “jika $B$, maka $S$”, padahal $B$ juga harus benar.</p>
</details>
<details>
<summary><h3>B. Pembuktian kesetaraan ¬(p → q) ≡ (p ∧ ¬q)</h3></summary>
<p><strong>Brief:</strong> Bagian ini menunjukkan mengapa negasi implikasi setara dengan konjungsi antara anteseden dan negasi konsekuen.</p>
<h4>Tujuan</h4><p>Pembaca dapat menurunkan dan menjelaskan kesetaraan $\neg(p \to q) \equiv (p \land \neg q)$ menggunakan definisi implikasi dan hukum De Morgan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi material dapat ditulis ulang sebagai disjungsi, yaitu $\neg p \lor q$.</li>
<li>Negasi atas implikasi diterapkan pada keseluruhan pernyataan, bukan hanya pada salah satu komponennya.</li>
<li>Hukum De Morgan mengubah negasi disjungsi menjadi konjungsi negasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Simbol $p \to q$ berarti implikasi dengan anteseden $p$ dan konsekuen $q$. Simbol $\equiv$ menyatakan kesetaraan logis, sementara $\neg$ menyatakan negasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan definisi $p \to q \equiv \neg p \lor q$, sehingga $\neg(p \to q) \equiv \neg(\neg p \lor q) \equiv p \land \neg q$. Langkah kedua memakai hukum De Morgan dan penghapusan negasi ganda pada $p$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk $p$ = “peserta hadir” dan $q$ = “peserta memperoleh sertifikat”, negasi “jika peserta hadir, maka ia memperoleh sertifikat” menjadi “peserta hadir dan tidak memperoleh sertifikat”. Latihan: turunkan bentuk konjungsi yang setara dengan $\neg(r \to s)$.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini berlaku bagi implikasi material dalam logika proposisional; makna bersyarat dalam bahasa alami dapat memerlukan analisis konteks tambahan.</p>
<h4>Keterkaitan</h4><p>Bagian ini menggunakan hukum ekuivalensi proposisional yang dipelajari sebelumnya dan menjadi dasar verifikasi dengan tabel kebenaran pada bagian D; lihat pula <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Kesalahan umum</h4><p>Mendistribusikan negasi secara keliru sehingga memperoleh $\neg p \land q$ atau $\neg p \to \neg q$, bukan $p \land \neg q$.</p>
</details>
<details>
<summary><h3>C. Contoh negasi janji dan aturan akademik nyata</h3></summary>
<p><strong>Brief:</strong> Bagian ini menerapkan bentuk negasi implikasi pada janji dan aturan akademik, dengan membedakan syarat yang dipenuhi dari akibat yang dijanjikan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyusun negasi yang tepat untuk dua kalimat bersyarat kontekstual dan menjelaskan keadaan yang menjadi penyangkalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Janji bersyarat dapat dibaca sebagai implikasi jika syarat dan hasilnya dinyatakan jelas.</li>
<li>Aturan akademik perlu dibaca sesuai cakupan dan ketentuan yang tertulis, bukan diperluas tanpa dasar.</li>
<li>Negasi yang tepat menyebutkan terpenuhinya syarat sekaligus gagalnya hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jika $p$ menyatakan syarat dan $q$ menyatakan konsekuensi, maka negasi klaim bersyarat berbentuk $p \land \neg q$. Rumus tersebut menyatakan kasus pelanggaran terhadap klaim, bukan sekadar keraguan terhadapnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu syarat dan hasil secara terpisah, lalu gabungkan syarat dengan negasi hasil. Untuk aturan akademik, periksa juga subjek, masa berlaku, dan pengecualian yang disebutkan agar bentuk formal tidak mengubah isi aturan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh janji: “Jika saya menerima laporan sebelum Jumat, saya akan membalasnya pada Senin” dinegasikan sebagai “Saya menerima laporan sebelum Jumat dan saya tidak membalasnya pada Senin”. Contoh aturan: “Jika mahasiswa mengumpulkan tugas melalui portal sebelum tenggat, tugas tercatat sebagai terkirim” dapat dibantah oleh tugas yang dikumpulkan melalui portal sebelum tenggat tetapi tidak tercatat terkirim. Latihan: tulis negasi klaim “Jika mahasiswa memenuhi prasyarat, ia dapat mendaftar mata kuliah” tanpa mengubah cakupan klaim.</p>
<h4>Batas Cakupan</h4><p>Contoh ini menerangkan bentuk logis, bukan memberikan tafsir hukum atau menetapkan kebijakan akademik lembaga tertentu.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah kesetaraan pada bagian B; pembahasan kalimat bersyarat dalam bahasa alami dapat dilanjutkan melalui kajian tentang kondisional, misalnya <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Kesalahan umum</h4><p>Mengganti negasi klaim dengan “janji itu tidak ditepati” tanpa menyebut apakah syarat janji benar-benar terpenuhi.</p>
</details>
<details>
<summary><h3>D. Verifikasi tabel kebenaran empat baris ¬(p → q)</h3></summary>
<p><strong>Brief:</strong> Bagian ini memeriksa kesetaraan negasi implikasi melalui empat kemungkinan nilai kebenaran bagi dua proposisi.</p>
<h4>Tujuan</h4><p>Pembaca dapat melengkapi tabel kebenaran $\neg(p \to q)$ dan memastikan bahwa kolomnya sama dengan kolom $p \land \neg q$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua proposisi memiliki empat pasangan nilai kebenaran yang mungkin.</li>
<li>Implikasi hanya salah pada baris ketika anteseden benar dan konsekuen salah.</li>
<li>Negasi implikasi membalik nilai kebenaran kolom implikasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Nilai $T$ berarti benar dan $F$ berarti salah. Kolom $\neg(p \to q)$ diperoleh dengan membalik kolom $p \to q$, sedangkan kolom $p \land \neg q$ bernilai benar hanya jika kedua komponennya benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi kolom $p \to q$ terlebih dahulu, lalu negasikan nilainya; secara terpisah, hitung $p \land \neg q$. Tabel berikut menunjukkan kedua hasil pada setiap baris.</p>
<table><thead><tr><th>p</th><th>q</th><th>p → q</th><th>¬(p → q)</th><th>¬q</th><th>p ∧ ¬q</th></tr></thead><tbody><tr><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td></tr><tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr><tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td></tr><tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td></tr></tbody></table>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada baris $p=T$ dan $q=F$, implikasi salah sehingga negasinya benar; konjungsi $p \land \neg q$ juga benar. Latihan: jelaskan mengapa baris $p=F$ dan $q=F$ tidak membuat negasi implikasi bernilai benar.</p>
<h4>Batas Cakupan</h4><p>Tabel ini mencakup dua proposisi dan semantik klasik biner, bukan sistem logika dengan nilai kebenaran lebih dari dua.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah operasi negasi dan implikasi; tabel kebenaran merupakan pemeriksaan alternatif terhadap pembuktian ekuivalensi pada bagian B. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4><p>Mengisi $p \to q$ sebagai salah setiap kali $p$ dan $q$ berbeda, padahal implikasi juga benar saat keduanya salah.</p>
</details>
<details>
<summary><h3>E. Latihan menegasikan kalimat bersyarat tanpa kata 'tidak benar bahwa'</h3></summary>
<p><strong>Brief:</strong> Bagian ini melatih penyusunan negasi langsung yang menyebut kasus penyangkal, bukan sekadar mengulang kalimat dengan penanda penolakan umum.</p>
<h4>Tujuan</h4><p>Pembaca dapat menulis negasi tiga kalimat bersyarat sebagai kalimat afirmatif tentang syarat yang terpenuhi dan hasil yang gagal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Terjemahkan kalimat ke bentuk “jika p, maka q” sebelum menegasikannya.</li>
<li>Pertahankan subjek, waktu, dan cakupan kuantor dari kalimat asal.</li>
<li>Nyatakan $p$ secara positif dan negasikan hanya $q$ pada bentuk hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Negasi langsung untuk kalimat bersyarat dengan anteseden $p$ dan konsekuen $q$ ialah $p \land \neg q$. Dalam bahasa Indonesia, bentuk ini dapat dinyatakan dengan kata “dan” serta penyangkalan terhadap akibat yang diklaim.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi p dan q, lalu susun “p terjadi dan q tidak terjadi”; sesuaikan tata bahasa tanpa mengubah kondisi. Hindari menegasikan anteseden sebagai pengganti langkah tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Jika suhu turun di bawah nol, air di wadah ini membeku” dinegasikan menjadi “Suhu turun di bawah nol dan air di wadah ini tidak membeku”. Latihan: tulis negasi langsung untuk “Jika kode dimasukkan dengan benar, aplikasi menampilkan halaman utama” dan “Jika anggota membayar iuran, kartu aksesnya aktif”.</p>
<h4>Batas Cakupan</h4><p>Latihan menganggap tiap kalimat dapat diperlakukan sebagai satu implikasi; ambiguitas konteks dan klaim probabilistik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah penerjemahan kalimat ke proposisi pada bagian C; kemampuan ini berguna sebelum mempelajari negasi pernyataan berkuantor. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4><p>Menghasilkan kalimat yang hanya menyatakan akibat tidak terjadi, tanpa memastikan bahwa syarat dalam kalimat asal terjadi.</p>
</details>
<details>
<summary><h3>F. Menghindari kesalahan menegasikan p → q menjadi ¬p → ¬q</h3></summary>
<p><strong>Brief:</strong> Bagian ini membedakan negasi implikasi dari implikasi dengan kedua komponen dinegasikan, yang bukan merupakan bentuk negasi yang setara.</p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan dengan rumus atau contoh mengapa $\neg p \to \neg q$ tidak setara dengan $\neg(p \to q)$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Negasi sebuah pernyataan majemuk menolak keseluruhan hubungan, bukan sekadar mengubah tanda pada p dan q.</li>
<li>Bentuk $\neg p \to \neg q$ adalah implikasi lain yang dikenal sebagai kontraposisi dari $q \to p$, bukan negasi dari $p \to q$.</li>
<li>Bandingkan nilai kebenaran kedua bentuk untuk menemukan baris yang berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Negasi $\neg(p \to q)$ setara dengan $p \land \neg q$. Sebaliknya, $\neg p \to \neg q$ bernilai salah saat $\neg p$ benar dan $\neg q$ salah, yaitu ketika $p=F$ dan $q=T$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa kandidat negasi, sederhanakan dahulu $\neg(p \to q)$ menjadi $p \land \neg q$, kemudian bandingkan dengan kandidat pada nilai p dan q yang sama. Satu baris dengan nilai berbeda cukup membuktikan bahwa keduanya tidak ekuivalen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $p$ berarti “mahasiswa hadir” dan $q$ berarti “mahasiswa mengisi daftar hadir”. Negasi klaim “jika hadir, maka mengisi daftar hadir” ialah “hadir dan tidak mengisi daftar hadir”, bukan “jika tidak hadir, maka tidak mengisi daftar hadir”. Latihan: gunakan nilai $p=F$, $q=T$ untuk membandingkan kedua bentuk tersebut.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas kekeliruan formal pada proposisi; relasi antara implikasi, invers, konvers, dan kontraposisi dapat diperdalam pada bab khusus tentang implikasi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah kesetaraan pada bagian B dan tabel pada bagian D; untuk pembahasan teknik pembuktian dan bentuk pernyataan, lihat <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a> serta <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Kesalahan umum</h4><p>Mengira bahwa menambahkan simbol negasi pada p dan q otomatis menegasikan implikasi, padahal operator negasi harus mencakup seluruh $p \to q$.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Rangkaian implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas implikasi majemuk dalam logika proposisional klasik, termasuk cara membaca, menguji, dan membedakan susunannya. Pembahasan berfokus pada bentuk simbolis dan contoh sederhana; penilaian kebenaran implikasi dalam bahasa sehari-hari dapat memerlukan konteks tambahan.</p>
<details>
<summary><h3>A. Struktur implikasi bersarang p → (q → r) dan (p ∧ q) → r</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperlihatkan dua bentuk implikasi yang berbeda susunan, tetapi ekuivalen secara logis dalam logika proposisional klasik. Kunci pembacaannya adalah memperhatikan cakupan setiap tanda kurung dan memahami bahwa anteseden implikasi boleh berupa proposisi majemuk.</p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan dan memeriksa ekuivalensi $p \to (q \to r)$ dengan $(p \land q) \to r$ menggunakan aturan ekuivalensi atau tabel kebenaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Implikasi $a \to b$ memiliki anteseden $a$ dan konsekuen $b$; kedua bagian itu dapat berupa proposisi tunggal maupun majemuk.</li>
<li>Pada $p \to (q \to r)$, anteseden terluar adalah $p$, sedangkan konsekuen terluarnya adalah implikasi $q \to r$.</li>
<li>Pada $(p \land q) \to r$, kedua syarat $p$ dan $q$ digabungkan sebagai satu anteseden konjungtif.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Implikasi material $a \to b$ bernilai salah hanya ketika $a$ benar dan $b$ salah. Karena $q \to r \equiv \neg q \lor r$, maka $p \to (q \to r) \equiv \neg p \lor \neg q \lor r$, yang sama dengan $(p \land q) \to r$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan kedua bentuk, uraikan implikasi dengan $a \to b \equiv \neg a \lor b$, lalu sederhanakan menggunakan hukum De Morgan. Sebagai pemeriksaan, buat tabel untuk delapan kemungkinan nilai $p,q,r$ dan bandingkan kolom akhir kedua bentuk.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan $p$ berarti “pengguna masuk”, $q$ berarti “kode valid”, dan $r$ berarti “halaman dibuka”. $p \to (q \to r)$ ekuivalen dengan “jika pengguna masuk dan kode valid, halaman dibuka”. Latihan: buktikan ekuivalensi tersebut dengan tabel kebenaran dan tuliskan baris ketika kedua formula bernilai salah.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implikasi kausal atau tafsir kondisional dalam percakapan; untuk konteks bahasa alami, lihat pembahasan kondisional oleh <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah konjungsi, negasi, dan tabel kebenaran; hasilnya menjadi dasar untuk memahami pembacaan rantai pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi adalah menganggap $p \to (q \to r)$ berarti “jika $p$ maka $q$, lalu $r$” tanpa memeriksa bahwa seluruh $q \to r$ merupakan konsekuen dari implikasi terluar.</p>
</details>
<details>
<summary><h3>B. Urutan baca dan hukum asosiatif kanan pada implikasi berantai</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan cara membaca rangkaian implikasi tanpa tanda kurung yang cukup. Tanda panah implikasi tidak boleh diperlakukan seperti operasi asosiatif yang bebas dipindahkan; konvensi pengelompokan harus dinyatakan dan diperiksa.</p>
<h4>Tujuan</h4><p>Pembaca dapat menguraikan $p \to q \to r$ sesuai konvensi pengelompokan kanan dan membedakannya dari pengelompokan kiri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam notasi yang digunakan pada bab ini, rangkaian $p \to q \to r$ dibaca sebagai $p \to (q \to r)$.</li>
<li>Konvensi tersebut disebut pengelompokan atau asosiasi ke kanan; tanda kurung tetap dianjurkan saat terdapat lebih dari satu kemungkinan pembacaan.</li>
<li>Implikasi tidak memenuhi hukum asosiatif umum: $(p \to q) \to r$ tidak selalu ekuivalen dengan $p \to (q \to r)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Asosiasi kanan adalah aturan notasi yang mengelompokkan operator berulang dari kanan, bukan pernyataan bahwa operator implikasi bersifat asosiatif. Dengan demikian, tanpa tanda kurung, $p \to q \to r$ pada konvensi bab ini berarti $p \to (q \to r)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan: tandai implikasi paling kanan sebagai bagian dari konsekuen, tambahkan tanda kurung, lalu identifikasi anteseden dan konsekuen terluar. Jika rumus berasal dari buku atau sistem notasi lain, periksa konvensi yang dinyatakan sumber tersebut sebelum menafsirkan ekspresi tanpa kurung.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam aturan “jika berkas lengkap, maka jika tanda tangan sah, permohonan diproses”, bentuknya $p \to (q \to r)$, bukan otomatis $(p \to q) \to r$. Latihan: tambahkan tanda kurung pada $a \to b \to c \to d$ menurut konvensi kanan, lalu sebutkan anteseden implikasi terluarnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas konvensi simbolis, bukan seluruh variasi notasi dalam perangkat lunak atau teks matematika; untuk penggunaan notasi, cocokkan dengan pengantar logika pada <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah memahami struktur implikasi pada Subbab A; kemampuan mengelompokkan rumus digunakan dalam contoh terapan pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya adalah menyebut implikasi bersifat asosiatif hanya karena suatu buku memakai konvensi pengelompokan kanan.</p>
</details>
<details>
<summary><h3>C. Contoh rantai syarat administratif dan alur program</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerjemahkan rangkaian syarat menjadi simbol logika dan menunjukkan cara membaca implikasi bersarang pada situasi administratif maupun alur program. Model yang digunakan menyatakan hubungan formal antarkondisi, bukan jaminan bahwa aturan tersebut adil, lengkap, atau berlaku di semua institusi.</p>
<h4>Tujuan</h4><p>Pembaca dapat memetakan satu rantai syarat administratif dan satu alur program ke formula implikasi yang tanda kurungnya jelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan arti setiap proposisi sebelum menulis simbol agar syarat dan hasil tidak tertukar.</li>
<li>Kalimat “jika $p$, maka jika $q$, hasilnya $r$” diterjemahkan sebagai $p \to (q \to r)$.</li>
<li>Jika dua syarat harus dipenuhi bersama untuk memperoleh hasil, gunakan $(p \land q) \to r$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $p$ berarti “formulir diterima”, $q$ berarti “dokumen pendukung lengkap”, dan $r$ berarti “berkas masuk tahap verifikasi”. Formula $(p \land q) \to r$ menyatakan implikasi dari pemenuhan kedua syarat tersebut, bukan pernyataan bahwa salah satu syarat saja cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis proposisi atomik, tentukan syarat gabungan dengan $\land$ bila diperlukan, kemudian pasangkan anteseden dan konsekuen menggunakan $\to$. Dalam contoh program, jika $p$ berarti “permintaan diterima”, $q$ berarti “token sah”, dan $r$ berarti “fungsi dijalankan”, model $p \to (q \to r)$ menyatakan bahwa ketika permintaan diterima, token sah mengharuskan fungsi dijalankan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh administratif: “Jika permohonan tercatat dan bukti pembayaran tersedia, berkas diteruskan” menjadi $(p \land q) \to r$. Contoh program: “Jika pengguna terautentikasi, maka jika izin tersedia, data ditampilkan” menjadi $p \to (q \to r)$. Latihan: definisikan proposisi untuk “jika jaringan tersedia dan alamat valid, paket dikirim”, lalu tulis formulanya.</p>
<h4>Batas Cakupan</h4><p>Contoh hanya menguji pemodelan logis dan tidak menetapkan kebijakan administratif atau spesifikasi keamanan program; analisis kebutuhan sistem memerlukan sumber dan ketentuan tersendiri.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah kemampuan membaca pengelompokan kanan pada Subbab B; formulasi yang jelas menjadi masukan bagi pengujian konsistensi di Subbab D. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari adalah menulis $p \land q \to r$ tanpa memastikan cakupan tanda kurung, khususnya ketika notasi atau konvensi yang dipakai tidak dijelaskan.</p>
</details>
<details>
<summary><h3>D. Memeriksa konsistensi dan transitivitas rantai implikasi</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan pemeriksaan konsistensi kumpulan aturan dari penarikan kesimpulan transitif. Sebuah rangkaian implikasi dapat diuji dengan tabel kebenaran atau penalaran ekuivalen; setiap kesimpulan harus mengikuti aturan yang tersedia, bukan hanya tampak masuk akal dari susunan katanya.</p>
<h4>Tujuan</h4><p>Pembaca dapat menguji konsistensi kumpulan implikasi sederhana dan menggunakan transitivitas untuk menyimpulkan $p \to r$ dari $p \to q$ serta $q \to r$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kumpulan formula konsisten jika ada penetapan nilai kebenaran yang membuat semua formula dalam kumpulan itu benar.</li>
<li>Untuk memeriksa konsistensi, cari baris tabel yang memenuhi seluruh formula; jika tidak ada, kumpulan tersebut tidak dapat dipenuhi bersama.</li>
<li>Transitivitas implikasi menyatakan bahwa dari $p \to q$ dan $q \to r$ dapat disimpulkan $p \to r$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Konsistensi berarti satisfiabilitas bersama, bukan berarti setiap formula dalam kumpulan itu benar untuk semua kemungkinan nilai proposisi. Aturan transitivitas dapat ditulis $\{p \to q,\ q \to r\} \models p \to r$, dengan $\models$ menyatakan bahwa kesimpulan mengikuti dari premis.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk transitivitas, andaikan $p$ benar; dari premis pertama diperoleh $q$, lalu dari premis kedua diperoleh $r$, sehingga $p \to r$. Untuk konsistensi, buat tabel nilai bagi semua proposisi, evaluasi setiap formula, kemudian periksa apakah ada baris yang menjadikan semuanya benar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika “anggota aktif” mengakibatkan “dapat mengajukan”, dan “dapat mengajukan” mengakibatkan “masuk antrean”, maka anggota aktif mengakibatkan masuk antrean menurut aturan transitivitas. Latihan: tentukan apakah $\{p \to q,\ q \to r,\ p,\ \neg r\}$ konsisten, dan jelaskan alasan berdasarkan nilai proposisi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pemeriksaan pada logika proposisional klasik dan tidak membahas logika temporal, probabilistik, atau aturan yang berubah menurut waktu; teknik pembuktian formal lebih luas dapat dipelajari melalui <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah tabel kebenaran dan ekuivalensi pada Subbab A; hasil pemeriksaan membantu membedakan aturan yang dapat diturunkan dari susunan yang sekadar tampak berantai.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering muncul adalah menganggap kumpulan premis konsisten hanya karena setiap premis terlihat masuk akal secara terpisah, tanpa mencari satu penetapan nilai yang memenuhi semuanya.</p>
</details>
<details>
<summary><h3>E. Membedakan (p → q) → r dengan p → (q → r)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menekankan bahwa posisi tanda kurung dapat mengubah nilai kebenaran dan makna formula. Kedua bentuk tidak ekuivalen secara umum, meskipun keduanya menggunakan proposisi $p$, $q$, dan $r$ serta simbol implikasi yang sama.</p>
<h4>Tujuan</h4><p>Pembaca dapat menunjukkan dengan satu penetapan nilai kebenaran bahwa $(p \to q) \to r$ dan $p \to (q \to r)$ tidak ekuivalen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada $(p \to q) \to r$, anteseden terluar adalah seluruh formula $p \to q$ dan konsekuennya adalah $r$.</li>
<li>Pada $p \to (q \to r)$, anteseden terluarnya adalah $p$ dan konsekuennya adalah seluruh formula $q \to r$.</li>
<li>Ambil $p$ salah dan $r$ salah; untuk nilai $q$ apa pun, implikasi $p \to q$ benar, sehingga bentuk pertama salah, sedangkan bentuk kedua benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dua formula ekuivalen jika keduanya memiliki nilai kebenaran yang sama pada setiap penetapan nilai proposisi. Sebagai contoh, untuk $p=F$, $q=F$, dan $r=F$, $(p \to q) \to r$ bernilai $F$, sedangkan $p \to (q \to r)$ bernilai $T$.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi tanda kurung bagian dalam terlebih dahulu, kemudian hitung implikasi terluar. Untuk membuktikan ketidaksetaraan, cukup berikan satu baris tabel yang menghasilkan nilai akhir berbeda; untuk membuktikan ekuivalensi, semua baris harus cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Gunakan $p$: “permintaan dikirim”, $q$: “format benar”, dan $r$: “layanan tersedia”. Kedua susunan mengaitkan kondisi-kondisi tersebut secara berbeda karena bagian yang menjadi anteseden terluarnya tidak sama. Latihan: cari seluruh baris tabel yang membuat $(p \to q) \to r$ salah, lalu bandingkan dengan baris yang membuat $p \to (q \to r)$ salah.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini hanya menilai struktur dan kebenaran material, bukan ketepatan hubungan sebab-akibat dalam contoh bahasa sehari-hari; pembahasan sistem logika untuk ilmu komputer tersedia pada <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah pengelompokan pada Subbab B dan evaluasi tabel kebenaran; subbab ini menutup bab dengan menguji perbedaan susunan implikasi yang mudah tertukar.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya adalah menghapus atau memindahkan tanda kurung lalu menganggap nilai formula tidak berubah hanya karena urutan huruf proposisinya tetap sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Implikasi dan aturan sehari-hari</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menerjemahkan aturan sehari-hari menjadi implikasi dan menguji penerapannya pada kasus tertentu. Analisis logis tidak menggantikan penafsiran resmi atas peraturan sekolah, hukum, atau ketentuan transaksi.</p>
<details>
<summary><h3>A. Analisis tata tertib sekolah dan syarat kelulusan</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengajak pembaca membaca aturan sekolah sebagai pernyataan bersyarat, membedakan syarat yang cukup dari syarat yang perlu, serta memeriksa kesimpulan yang dapat ditarik. Contoh tata tertib dan kelulusan dipakai sebagai model logika, bukan sebagai penetapan kebijakan sekolah tertentu.</p>
<h4>Tujuan</h4><p>Pembaca dapat memformalkan sedikitnya dua aturan sekolah sebagai implikasi dan menentukan apakah suatu kasus memenuhi anteseden atau konsekuennya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengenali bentuk “jika ..., maka ...” pada tata tertib dan persyaratan akademik.</li>
<li>Membedakan anteseden, konsekuen, syarat perlu, dan syarat cukup.</li>
<li>Menguji aturan pada contoh, termasuk membedakan implikasi benar dari dugaan sebab-akibat.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk proposisi $p$ “siswa memenuhi seluruh syarat kelulusan” dan $q$ “siswa dinyatakan lulus”, aturan “jika $p$, maka $q$” ditulis $p\to q$. Dalam implikasi material, pernyataan itu salah hanya ketika $p$ benar dan $q$ salah; aturan tersebut sendiri tidak menyatakan bahwa $p$ menyebabkan $q$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan arti setiap proposisi, tulis aturan sebagai $p\to q$, lalu periksa nilai kebenaran $p$ dan $q$ pada kasus yang diberikan. Jika $p$ benar, aturan mengharuskan $q$ benar; jika $p$ salah, bentuk implikasi material tidak cukup untuk menyimpulkan bahwa $q$ salah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Jika semua tugas wajib dikumpulkan, siswa berhak mengikuti penilaian akhir.” Misalkan $p$ berarti semua tugas dikumpulkan dan $q$ berarti berhak mengikuti penilaian; bentuknya $p\to q$. Latihan: tulis sebagai implikasi aturan “siswa lulus apabila memenuhi nilai minimum dan menyelesaikan proyek”, lalu tentukan anteseden dan konsekuennya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan syarat kelulusan yang berlaku di sekolah tertentu; pembahasan tentang ekuivalensi dan negasi aturan dapat dikembangkan pada bab khusus logika proposisional.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah memahami proposisi dan nilai kebenaran; lanjutannya ialah menguji aturan serupa pada ketentuan lalu lintas dan transaksi.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menyimpulkan “tidak memenuhi syarat, maka pasti tidak lulus” dari aturan $p\to q$ saja, sebab implikasi itu tidak menyatakan arah kebalikannya.</p>
<p><a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a> membahas implikasi dalam logika proposisional; <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a> menjadi rujukan untuk ketelitian dalam menyusun dan menilai pernyataan.</p>
</details>
<details>
<summary><h3>B. Ketentuan lalu lintas sebagai pasangan kondisi-sanksi</h3></summary>
<p><strong>Brief:</strong> Ketentuan lalu lintas sering menyandingkan kondisi yang dilarang dengan akibat atau sanksi. Subbab ini memusatkan perhatian pada bentuk logis pasangan tersebut dan pemisahan antara analisis struktur pernyataan dengan penentuan sanksi yang sah.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah dua ketentuan lalu lintas hipotetis menjadi implikasi dan menguji satu kasus tanpa membalik arah aturannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengidentifikasi kondisi pelanggaran dan konsekuensi yang dinyatakan aturan.</li>
<li>Membedakan “jika terjadi pelanggaran, dikenai sanksi” dari “jika tidak dikenai sanksi, tidak terjadi pelanggaran”.</li>
<li>Memeriksa apakah fakta kasus yang tersedia cukup untuk menerapkan aturan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $p$ berarti “pengendara melanggar ketentuan yang dinyatakan” dan $q$ berarti “sanksi yang ditetapkan berlaku”; bentuk “jika pelanggaran terjadi, maka sanksi berlaku” ialah $p\to q$. Notasi ini memodelkan hubungan pernyataan, bukan menetapkan bahwa suatu tindakan tertentu benar-benar melanggar hukum.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kondisi dan akibat secara terpisah, lalu tulis $p\to q$; cocokkan bukti kasus dengan $p$ sebelum menarik konsekuensi $q$. Jika aturan memiliki pengecualian, nyatakan dalam bentuk tambahan, misalnya $p\land r\to q$, dengan $r$ sebagai syarat yang relevan dan terdefinisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: “Jika kendaraan memasuki ruas yang ditutup, pengendara harus mengikuti penanganan yang ditetapkan petugas.” Misalkan $p$ menyatakan kendaraan memasuki ruas tertutup dan $q$ menyatakan pengendara mengikuti penanganan itu; bentuknya $p\to q$. Latihan: buat model simbolik untuk aturan hipotetis tentang pelanggaran batas kecepatan, lalu sebutkan fakta apa yang diperlukan sebelum menerapkannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini bukan panduan hukum dan tidak menetapkan jenis pelanggaran atau sanksi; verifikasi isi aturan melalui naskah resmi dan bahas penafsiran hukumnya pada sumber hukum yang sesuai.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah membedakan anteseden dan konsekuen; lanjutannya ialah memformalkan ketentuan denda serta memeriksa beberapa aturan sekaligus.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap bentuk kebalikan $q\to p$ otomatis benar hanya karena aturan menyatakan $p\to q$.</p>
<p>Rosen (2019) dapat digunakan untuk memeriksa bentuk implikasi dan variasinya; <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a> mendukung pembahasan representasi formal dan penalaran logis.</p>
</details>
<details>
<summary><h3>C. Formulasi aturan denda, diskon, dan kuota belanja</h3></summary>
<p><strong>Brief:</strong> Aturan transaksi dapat memuat ambang nilai, periode, status pelanggan, atau batas jumlah barang. Subbab ini melatih pembaca mengubah ketentuan semacam itu menjadi proposisi dan implikasi, lalu menandai unsur yang harus diperjelas sebelum aturan diterapkan.</p>
<h4>Tujuan</h4><p>Pembaca dapat memformalkan tiga aturan transaksi sederhana, masing-masing terkait denda, diskon, dan kuota, dengan variabel serta syarat yang dinyatakan jelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menguraikan ambang angka dan keterangan waktu menjadi kondisi yang dapat diuji.</li>
<li>Menggabungkan beberapa syarat dengan konjungsi dan memisahkan alternatif dengan disjungsi.</li>
<li>Membedakan nilai batas “lebih dari”, “sekurang-kurangnya”, dan “paling banyak”.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $x$ adalah nilai transaksi dan $p$ menyatakan “$x$ mencapai ambang yang ditentukan”; aturan “jika $p$, maka diskon berlaku” ditulis $p\to q$. Predikat seperti $x\geq 500\,000$ memberi makna terukur pada $p$, sedangkan simbol angka dan satuan harus mengikuti ketentuan yang sedang dimodelkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan variabel, satuan, periode, serta batas inklusif atau eksklusif; rumuskan kondisi, kemudian tulis implikasi menuju akibatnya. Untuk syarat gabungan gunakan, misalnya, $(x\geq a)\land r\to q$; uji nilai batas agar kesalahan pembacaan tanda pertidaksamaan terlihat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: “Jika pembelian minimal Rp500.000 dalam satu transaksi, pelanggan memperoleh potongan 10%.” Dengan $x$ sebagai nilai pembelian, bentuknya $(x\geq500\,000)\to q$. Latihan: formalkan aturan “denda berlaku jika pembayaran melewati tanggal jatuh tempo” dan aturan kuota “maksimal tiga barang per akun”, lalu tentukan informasi yang belum cukup jelas.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan tarif denda, diskon, pajak, atau hak konsumen; pembahasan berhenti pada model logika dan tidak menggantikan syarat transaksi resmi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah implikasi dan operator dasar; lanjutannya ialah menguji kumpulan aturan pada kasus nyata dengan memeriksa semua syarat yang relevan.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengubah “minimal Rp500.000” menjadi $x>500\,000$, padahal “minimal” mencakup nilai tepat Rp500.000.</p>
<p>Rosen (2019) menjadi rujukan notasi dan operator proposisional; <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a> membantu membedakan pembacaan kondisional dalam bahasa sehari-hari dari model formal yang digunakan di sini.</p>
</details>
<details>
<summary><h3>D. Uji kepatuhan kasus nyata terhadap satu set aturan</h3></summary>
<p><strong>Brief:</strong> Satu kasus dapat tunduk pada beberapa aturan sekaligus, sehingga pemeriksaan perlu dilakukan secara sistematis. Subbab ini mengajarkan pencatatan fakta, pencocokan kondisi, dan penarikan kesimpulan terbatas pada aturan yang tersedia.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyusun tabel pemeriksaan untuk satu kasus dengan sedikitnya tiga aturan bersyarat dan menyatakan aturan mana yang terpicu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menginventarisasi fakta kasus dan aturan dalam bentuk proposisi yang berbeda.</li>
<li>Menguji anteseden tiap aturan sebelum memeriksa konsekuennya.</li>
<li>Menggabungkan aturan yang saling terkait tanpa menganggap kesimpulan sementara sebagai fakta awal.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Satu set aturan dapat ditulis $\{p_1\to q_1,\ p_2\to q_2,\ldots\}$, sedangkan fakta kasus dicatat terpisah, misalnya $p_1$ dan $\neg p_2$. Aturan yang antesedennya terpenuhi dapat digunakan untuk memperoleh konsekuen melalui modus ponens: dari $p$ dan $p\to q$, simpulkan $q$.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat kolom aturan, kondisi, fakta pendukung, dan hasil; cocokkan setiap kondisi dengan fakta yang benar-benar diketahui. Terapkan modus ponens hanya jika anteseden terbukti, lalu ulangi pemeriksaan bila konsekuen yang diperoleh memenuhi kondisi aturan lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: aturan R1 menyatakan anggota dengan iuran tertunggak tidak dapat meminjam; R2 menyatakan anggota yang mengembalikan buku tepat waktu dapat meminjam lagi. Untuk kasus anggota yang tidak memiliki tunggakan dan mengembalikan buku tepat waktu, catat fakta per aturan; R2 terpicu, sedangkan ketiadaan tunggakan saja tidak membuktikan semua syarat lain terpenuhi. Latihan: uji tiga aturan hipotetis sebuah perpustakaan pada kasus dengan satu fakta yang belum diketahui, lalu nyatakan kesimpulan yang dapat dan tidak dapat ditarik.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menguji konsistensi penerapan model yang diberikan, bukan memastikan kelengkapan atau keabsahan aturan; analisis kontradiksi formal dapat diperdalam pada bab tentang sistem pembuktian.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah memformalkan implikasi dan menguji antesedennya; lanjutannya ialah mengenali kekurangan bahasa aturan yang dapat menghambat uji kepatuhan.</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan seseorang patuh atau melanggar hanya dari satu kondisi apabila aturan lain yang relevan belum diperiksa atau faktanya belum diketahui.</p>
<p>Huth dan Ryan (2004) relevan untuk penalaran formal atas kumpulan pernyataan; Velleman (2019) dapat mendukung penyusunan kesimpulan yang mengikuti premis secara tertib.</p>
</details>
<details>
<summary><h3>E. Mendeteksi celah atau ambiguitas pada aturan lisan</h3></summary>
<p><strong>Brief:</strong> Aturan yang disampaikan secara lisan kerap mengandalkan konteks, istilah yang tidak terdefinisi, atau pengecualian yang tidak disebutkan. Subbab ini melatih pembaca mengubah ucapan menjadi pernyataan yang dapat diuji sambil menandai bagian yang masih memerlukan klarifikasi.</p>
<h4>Tujuan</h4><p>Pembaca dapat menemukan sekurang-kurangnya dua ambiguitas pada satu aturan lisan dan mengusulkan pertanyaan klarifikasi yang menghasilkan rumusan lebih teruji.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membedakan ambiguitas istilah, batas angka, waktu berlaku, dan pihak yang dikenai aturan.</li>
<li>Mencari syarat tersembunyi atau pengecualian yang tidak dinyatakan.</li>
<li>Membandingkan dua penafsiran yang mungkin tanpa menganggap salah satunya pasti benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Aturan lisan seperti “kalau terlambat, ada konsekuensi” belum menetapkan arti “terlambat” maupun “konsekuensi”. Setelah istilah diperjelas, model dapat ditulis $p\to q$, tetapi pilihan definisi untuk $p$ dan $q$ perlu disepakati sebelum pengujian.</p>
<h4>Rumus &amp; prosedur</h4><p>Garisbawahi istilah yang tidak terukur, tentukan siapa dan kapan aturan berlaku, lalu tanyakan batas serta pengecualiannya. Setelah klarifikasi, tetapkan proposisi $p$ dan $q$, tulis $p\to q$, dan uji dengan contoh batas serta contoh pengecualian yang dinyatakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Belanja banyak mendapat diskon.” Kata “banyak” dan besaran diskon belum terdefinisi, sehingga kondisi belum dapat diuji; klarifikasi dapat menanyakan ambang nilai, jenis barang, periode, dan besar potongan. Latihan: analisis aturan lisan “siswa yang rajin mendapat penghargaan”; rumuskan dua kemungkinan arti “rajin” dan satu pertanyaan untuk membedakannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menganalisis kejelasan dan struktur aturan, bukan menetapkan maksud pembicara atau menyelesaikan sengketa penafsiran tanpa bukti tambahan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah mengidentifikasi proposisi dan anteseden; lanjutannya ialah pembahasan bahasa alami, semantik kondisional, dan analisis wacana dalam kajian logika yang lebih lanjut.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti istilah kabur dengan definisi pilihan sendiri lalu memperlakukan hasilnya sebagai maksud pasti pembicara.</p>
<p>Edgington (2020) membahas kondisional dalam bahasa alami; Rosen (2019) menyediakan kerangka proposisional untuk memeriksa bentuk implikasi setelah istilahnya diperjelas.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Mengubah kalimat menjadi implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca mengenali hubungan syarat dan akibat, lalu menyatakannya dengan bentuk $p \to q$. Translasi yang benar perlu mempertahankan makna kalimat, bukan sekadar mencocokkan kata tertentu dengan simbol.</p>
<p>Dalam logika proposisional, implikasi material bernilai salah hanya ketika antesedennya benar dan konsekuennya salah. Pemakaian “jika” dalam bahasa sehari-hari dapat memiliki nuansa yang lebih kaya daripada hubungan formal tersebut; karena itu, tentukan dahulu cakupan dan maksud kalimat. Landasan notasi dan tabel kebenaran dapat ditelaah pada <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a> dan <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<details>
<summary><h3>A. Menemukan frasa penanda syarat dalam bahasa Indonesia</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas cara mengenali ungkapan yang memperkenalkan syarat, termasuk variasi susunan kalimat. Penanda bahasa membantu menemukan calon anteseden, tetapi tidak menggantikan pemeriksaan hubungan makna antarklausa.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi klausa bersyarat dan klausa hasil pada sedikitnya empat dari lima kalimat kondisional yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penanda eksplisit: “jika”, “apabila”, “bila”, dan “kalau”.</li>
<li>Susunan terbalik: akibat dapat disebut lebih dahulu, sedangkan syarat muncul pada bagian akhir.</li>
<li>Ungkapan “hanya jika”, “dengan syarat”, dan “asalkan” perlu dibaca menurut arah hubungan yang dinyatakannya.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Klausa syarat menyatakan keadaan yang menjadi dasar klausa lain, sedangkan klausa hasil menyatakan apa yang berlaku menurut hubungan kalimat. Jika keduanya dinyatakan sebagai proposisi, tulis calon syarat sebagai $p$ dan calon hasil sebagai $q$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai semua klausa, lingkari penanda hubungan, lalu tanyakan “keadaan apa yang diasumsikan?” dan “apa yang dinyatakan berlaku jika keadaan itu terjadi?”. Jangan menetapkan arah hanya dari posisi klausa di awal atau akhir kalimat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Apabila lampu menyala, ruangan menjadi terang”; syaratnya lampu menyala dan hasilnya ruangan menjadi terang. Latihan: identifikasi syarat dan hasil dalam “Jadwal berubah jika kereta terlambat”.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengenali penanda dan klausa, bukan menganalisis semua nuansa pragmatis kondisional; pembahasan kondisional bahasa alami lebih lanjut tersedia pada <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pemahaman tentang proposisi; hasil identifikasi menjadi masukan untuk menentukan anteseden dan konsekuen pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap kalimat yang memuat kata “jika” otomatis menyatakan implikasi tanpa memeriksa klausa dan maksud hubungannya.</p>
</details>
<details>
<summary><h3>B. Menentukan arah anteseden dan konsekuen tanpa tertukar</h3></summary>
<p><strong>Brief:</strong> Subbab ini memusatkan perhatian pada arah implikasi. Pembaca berlatih membedakan syarat yang menjadi anteseden dari pernyataan yang menjadi konsekuen, termasuk ketika kalimat disusun dengan urutan yang tidak biasa.</p>
<h4>Tujuan</h4><p>Pembaca dapat menetapkan anteseden dan konsekuen dengan benar serta menuliskan implikasinya untuk sedikitnya empat dari lima kalimat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anteseden adalah proposisi di sebelah kiri tanda panah; konsekuen berada di sebelah kanan.</li>
<li>Dalam “jika $p$, maka $q$”, arah formalnya ialah $p \to q$.</li>
<li>“$q$ jika $p$” juga menyatakan $p \to q$, meskipun klausa hasil ditulis lebih dahulu.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pada implikasi $p \to q$, $p$ disebut anteseden dan $q$ disebut konsekuen. Urutan kiri ke kanan menunjukkan arah hubungan formal, bukan urutan waktu atau urutan penyebutan dalam kalimat.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah kalimat menjadi bentuk “jika [syarat], maka [hasil]” tanpa mengubah isi klausa; kemudian tulis $p \to q$. Untuk “hanya jika”, tanyakan apa yang harus benar agar klausa pertama berlaku: syarat yang diperlukan itu menjadi konsekuen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Seseorang dapat masuk hanya jika memiliki tiket” menjadi “Jika seseorang dapat masuk, ia memiliki tiket”; dengan $p$ = dapat masuk dan $q$ = memiliki tiket, bentuknya $p \to q$. Latihan: formalkan “Rina lulus jika memperoleh nilai minimal 70”.</p>
<h4>Batas Cakupan</h4><p>Fokusnya ialah arah implikasi sederhana dan ungkapan “hanya jika”; hubungan ekuivalen dan syarat perlu-cukup secara menyeluruh dibahas pada bab terkait.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah kemampuan mengenali klausa syarat pada Subbab A; penetapan arah ini diperlukan untuk formalisasi pada Subbab C. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4><p>Menerjemahkan “$p$ hanya jika $q$” sebagai $q \to p$ karena mengira frasa “hanya jika” selalu menunjuk anteseden.</p>
</details>
<details>
<summary><h3>C. Formalisasi kalimat tunggal dan majemuk ke lambang p → q</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengubah klausa berbahasa Indonesia menjadi proposisi simbolik. Kalimat tunggal dapat langsung menjadi satu huruf proposisi, sedangkan klausa majemuk perlu mempertahankan penghubung logis di dalam anteseden atau konsekuen.</p>
<h4>Tujuan</h4><p>Pembaca dapat mendefinisikan simbol proposisi dan memformalkan kalimat kondisional tunggal maupun majemuk secara konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan arti setiap huruf sebelum menulis rumus.</li>
<li>Kurung memperjelas batas klausa yang memuat negasi, konjungsi, atau disjungsi.</li>
<li>Kalimat “jika $p$ dan $r$, maka $q$” memiliki anteseden majemuk $(p \land r)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Huruf proposisi seperti $p$, $q$, dan $r$ mewakili kalimat deklaratif yang dapat dinilai benar atau salah. Simbol $\land$, $\lor$, dan $\neg$ menyatakan “dan”, “atau” inklusif, dan “tidak”; rumus bersarang mempertahankan bentuk klausa asal.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan batas klausa, beri simbol pada setiap proposisi sederhana, susun penghubung internal dengan tanda kurung, lalu hubungkan anteseden dan konsekuen memakai $\to$. Periksa kembali bahwa negasi atau kata “dan” tidak berpindah cakupan ketika kalimat ditulis ulang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Jika berkas lengkap dan formulir ditandatangani, permohonan diproses”; dengan $p$ = berkas lengkap, $q$ = formulir ditandatangani, dan $r$ = permohonan diproses, bentuknya $(p \land q) \to r$. Latihan: formalkan “Jika alarm tidak berbunyi, petugas memeriksa sensor atau sumber daya”.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menggunakan penghubung proposisional dasar dan tidak membahas kuantor atau struktur predikat; notasi proposisional dasar dijelaskan dalam teks logika diskret.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah penentuan arah pada Subbab B; hasil formalisasi menjadi bahan pemeriksaan kesetaraan pada Subbab D. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4><p>Menghilangkan tanda kurung sehingga tidak jelas apakah konjungsi menjadi bagian anteseden atau bagian konsekuen.</p>
</details>
<details>
<summary><h3>D. Memeriksa kesetaraan makna hasil translasi dengan kalimat asal</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyediakan pemeriksaan agar rumus simbolik tetap mewakili kalimat sumber. Kesamaan bentuk kata bukan ukuran utama; yang diperiksa ialah klausa, arah, cakupan, dan kondisi ketika pernyataan dinilai salah.</p>
<h4>Tujuan</h4><p>Pembaca dapat menguji hasil translasi dengan parafrasa dan kasus batas serta menemukan ketidakcocokan arah atau cakupan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parafrasakan kembali rumus $p \to q$ sebagai “jika $p$, maka $q$”.</li>
<li>Pastikan setiap proposisi simbolik mempunyai padanan yang jelas pada kalimat asal.</li>
<li>Uji kasus $p$ benar dan $q$ salah: implikasi material bernilai salah pada kasus ini.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Translasi memadai apabila struktur proposisional yang dimaksud dalam kalimat asal dipertahankan oleh rumus. Untuk implikasi material, tabel kebenaran menetapkan $p \to q$ setara dengan $\neg p \lor q$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa: cocokkan arti $p$ dan $q$, pastikan arah panah, baca ulang rumus sebagai kalimat, lalu uji baris $p = \mathrm{B}$ dan $q = \mathrm{S}$. Bila hasilnya tidak sesuai maksud proposisional yang dituju, revisi pembagian klausa atau simbolnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Jika berkas lengkap, permohonan diproses” diterjemahkan menjadi $p \to q$; kasus berkas lengkap tetapi permohonan tidak diproses membuat implikasi material salah. Latihan: periksa apakah “Permohonan diproses hanya jika berkas lengkap” memiliki bentuk yang sama dengan contoh.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini menilai translasi ke logika proposisional klasik, bukan menetapkan kebenaran faktual atau menuntaskan perdebatan tentang kondisional bahasa alami.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah formalisasi pada Subbab C; kebiasaan memeriksa makna ini diterapkan pada latihan Subbab E dan uji balik Subbab F. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4><p>Menganggap kalimat asal dan rumus selalu sepadan sepenuhnya dalam semua konteks hanya karena sama-sama memuat kata “jika”.</p>
</details>
<details>
<summary><h3>E. Latihan translasi berbagai ragam kalimat kondisional</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengonsolidasikan keterampilan melalui variasi susunan, penanda syarat, dan klausa majemuk. Setiap latihan menuntut pembaca menjelaskan arti simbol agar jawaban dapat dinilai berdasarkan struktur, bukan tebakan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menerjemahkan sekurang-kurangnya lima dari enam kalimat kondisional dengan arah dan cakupan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kalimat dengan “jika”, “apabila”, dan “asalkan”.</li>
<li>Kalimat dengan klausa hasil di depan: “q apabila p”.</li>
<li>Pola “p hanya jika q” dan “q jika p”.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap soal, nyatakan secara eksplisit arti tiap huruf proposisi sebelum menulis rumus. Notasi $p \to q$ dipakai untuk implikasi dari anteseden $p$ ke konsekuen $q$, sementara penghubung dalam klausa tetap ditulis di dalam rumus.</p>
<h4>Rumus &amp; prosedur</h4><p>Kerjakan berurutan: pisahkan klausa, kenali syarat dan hasil, tetapkan huruf, pertahankan negasi atau penghubung, lalu baca rumus kembali. Jika kalimat memakai “hanya jika”, ubah dahulu ke parafrasa “jika ... maka ...” agar arah tidak tertukar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Kartu aktif asalkan saldo mencukupi”; dengan $p$ = saldo mencukupi dan $q$ = kartu aktif, bentuk yang dimaksud ialah $p \to q$. Latihan: formalkan “Nilai akhir diumumkan jika semua tugas terkumpul dan ujian selesai”, lalu jelaskan arti setiap simbol.</p>
<h4>Batas Cakupan</h4><p>Latihan terbatas pada kalimat yang dapat dimodelkan dengan proposisi dan penghubung dasar; soal yang memerlukan kuantor, modalitas, atau analisis wacana berada di luar bab ini.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah materi Subbab A–D; kemampuan yang diperoleh dipakai untuk membaca kalimat dari rumus pada Subbab F. Rujukan: Rosen (2019)..</p>
<h4>Kesalahan umum</h4><p>Menulis rumus tanpa mendefinisikan simbol sehingga pembaca tidak dapat memeriksa apakah rumus mempertahankan arti klausa asal.</p>
</details>
<details>
<summary><h3>F. Uji balik simbolik ke kalimat natural</h3></summary>
<p><strong>Brief:</strong> Subbab penutup membalik proses translasi: dari rumus menuju kalimat Indonesia yang jelas. Tujuannya bukan menemukan satu-satunya redaksi, melainkan menghasilkan kalimat yang mempertahankan definisi simbol, arah implikasi, dan cakupan penghubung.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah rumus implikasi sederhana dan majemuk menjadi kalimat natural yang sesuai dengan definisi simbol tanpa membalik arah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baca $p \to q$ sebagai “jika $p$, maka $q$”.</li>
<li>Terjemahkan anteseden dan konsekuen majemuk sesuai tanda kurung.</li>
<li>Pertahankan negasi pada proposisi yang tepat.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Uji balik adalah pembacaan rumus simbolik menjadi kalimat deklaratif dengan padanan makna yang telah ditetapkan. Contohnya, $(p \land r) \to \neg q$ dibaca “Jika $p$ dan $r$, maka tidak $q$”.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari tanda panah, tulis anteseden setelah “jika” dan konsekuen setelah “maka”; kemudian uraikan tanda kurung, negasi, serta penghubung di dalam kedua bagian. Cocokkan hasil bacaan dengan definisi masing-masing huruf dan periksa bahwa tidak ada klausa yang tertukar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika $p$ berarti “koneksi tersedia” dan $q$ berarti “data terkirim”, maka $p \to q$ menjadi “Jika koneksi tersedia, data terkirim”. Latihan: dengan $r$ = “pintu terkunci” dan $s$ = “petugas datang”, nyatakan $(r \lor s) \to \neg s$ dalam kalimat natural.</p>
<h4>Batas Cakupan</h4><p>Uji balik ini tidak menyimpulkan kebenaran rumus ataupun hubungan sebab-akibat; penilaian kebenaran memerlukan interpretasi dan aturan semantik yang sesuai.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pemahaman notasi dan definisi simbol dari Subbab C; keterampilan ini menutup siklus translasi dan mendukung pembuktian proposisional pada materi berikutnya, sejalan dengan pendekatan formal dalam <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Kesalahan umum</h4><p>Membaca konsekuen sebagai syarat atau memindahkan negasi ke seluruh kalimat ketika negasi hanya melekat pada satu proposisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Implikasi berkuantor sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pernyataan umum yang berbentuk “untuk setiap objek, jika syarat tertentu terpenuhi, maka sifat lain berlaku”. Pembahasan dibatasi pada satu kuantor universal dan predikat sederhana; kuantor bertingkat, relasi kompleks, serta teknik pembuktian formal mendalam menjadi materi lanjutan.</p>
<details>
<summary><h3>A. Pengenalan pola 'untuk setiap x, jika P(x) maka Q(x)'</h3></summary>
<p><strong>Brief:</strong> Bagian ini menghubungkan implikasi proposisional yang telah dikenal dengan pernyataan yang mencakup setiap anggota suatu himpunan. Siswa mengidentifikasi syarat dan kesimpulan, menentukan domain pembicaraan, serta membedakan pernyataan umum dari contoh yang hanya berlaku pada satu objek. Pola ini penting karena banyak sifat matematika dinyatakan sebagai aturan yang berlaku bagi semua objek yang memenuhi syarat tertentu, bukan sebagai klaim bahwa semua objek memiliki sifat yang sama.</p>
<h4>Tujuan</h4><p>Siswa dapat menguraikan pernyataan “untuk setiap x, jika P(x) maka Q(x)” menjadi domain, syarat P, dan kesimpulan Q secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Domain menentukan objek apa yang mungkin menjadi nilai variabel $x$, misalnya bilangan bulat atau bilangan asli.</li>
<li>$P(x)$ menyatakan syarat yang diperiksa pada objek $x$, sedangkan $Q(x)$ menyatakan konsekuensi yang diklaim apabila syarat itu terpenuhi.</li>
<li>Aturan berlaku untuk seluruh anggota domain; objek yang tidak memenuhi $P(x)$ tidak menjadi contoh untuk menguji konsekuensi $Q(x)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk domain $D$, pernyataan universal bersyarat ditulis $\forall x\in D\,(P(x)\to Q(x))$, dibaca “untuk setiap $x$ di $D$, jika $P(x)$ maka $Q(x)$”. Simbol $\to$ menyatakan implikasi, sementara $\forall$ menyatakan bahwa klaim diperiksa untuk seluruh anggota domain.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membaca kalimat, tentukan domain, tandai bagian “jika” sebagai anteseden $P(x)$ dan bagian “maka” sebagai konsekuen $Q(x)$, lalu pastikan keduanya menyatakan sifat pada objek yang sama. Sebagai pola pemeriksaan, tanyakan apakah setiap anggota domain yang memenuhi $P$ juga memenuhi $Q$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Untuk setiap bilangan bulat $x$, jika $x$ kelipatan 4 maka $x$ genap”; syaratnya kelipatan 4 dan kesimpulannya genap. Latihan: Nyatakan domain, $P(x)$, dan $Q(x)$ pada kalimat “Setiap bilangan asli yang lebih besar dari 1 memiliki kuadrat lebih besar dari 1”.</p>
<h4>Batas Cakupan</h4><p>Bagian ini belum membahas kuantor eksistensial atau negasi dengan urutan kuantor yang lebih kompleks; lihat Rosen untuk pengantar kuantifikasi dalam logika diskret.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pengertian proposisi dan implikasi, sedangkan bagian berikutnya menerapkan pola tersebut pada sifat bilangan bulat dan keterbagian.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menganggap kalimat tersebut menyatakan bahwa $P(x)$ benar bagi setiap anggota domain, padahal klaimnya hanya menghubungkan $P(x)$ dengan $Q(x)$.</p>
<p>Rujukan: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
</details>
<details>
<summary><h3>B. Contoh sifat bilangan bulat dan keterbagian</h3></summary>
<p><strong>Brief:</strong> Bagian ini menggunakan domain bilangan bulat agar pembaca dapat menerjemahkan aturan matematika yang konkret ke bentuk implikasi berkuantor. Contoh dipilih untuk menonjolkan peran syarat, bukan untuk memperkenalkan pembuktian keterbagian yang panjang. Siswa perlu mengenali bahwa definisi seperti “$a$ membagi $b$” memberikan makna tepat bagi predikat dan memungkinkan klaim diperiksa dengan contoh maupun penalaran umum.</p>
<h4>Tujuan</h4><p>Siswa dapat menuliskan dua sifat sederhana bilangan bulat dalam bentuk $\forall x\in\mathbb Z\,(P(x)\to Q(x))$ dan menjelaskan arti predikatnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bilangan genap dapat dinyatakan sebagai bilangan bulat yang berbentuk $2k$ untuk suatu $k\in\mathbb Z$; bilangan ganjil berbentuk $2k+1$.</li>
<li>Jika $a,b\in\mathbb Z$ dan $a\mid b$, maka menurut definisi terdapat $k\in\mathbb Z$ sehingga $b=ak$.</li>
<li>Contoh aturan: bilangan bulat yang habis dibagi 4 adalah genap; objek yang memenuhi syarat ialah bilangan bulat tertentu, bukan sembarang bilangan real.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat $a,b$, notasi $a\mid b$ berarti ada $k\in\mathbb Z$ sehingga $b=ak$. Contohnya, $\forall x\in\mathbb Z\,(4\mid x\to 2\mid x)$ menyatakan bahwa setiap bilangan bulat yang habis dibagi 4 juga habis dibagi 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menilai contoh, substitusikan nilai yang memenuhi syarat dan periksa kesimpulannya; untuk alasan umum, gunakan definisi keterbagian dan bentuk aljabar yang sesuai. Jika $4\mid x$, tulis $x=4k$; maka $x=2(2k)$, sehingga $2\mid x$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil $x=12$; karena $12=4\cdot3$, $x$ memenuhi syarat, dan $12=2\cdot6$ memenuhi kesimpulan. Latihan: Tuliskan dalam notasi berkuantor kalimat “Setiap bilangan bulat yang habis dibagi 6 juga habis dibagi 3”, lalu tentukan domain, $P(x)$, dan $Q(x)$.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membahas algoritma pembagian, kongruensi, atau pembuktian seluruh teorema keterbagian; lihat buku teks teori bilangan atau bab terkait untuk materi tersebut.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pola implikasi pada bagian A dan pemahaman bilangan bulat, sedangkan bagian C menekankan cara membaca notasi secara intuitif.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa jika $x$ genap maka $x$ habis dibagi 4; arah implikasi pada contoh hanya dari keterbagian 4 menuju keterbagian 2.</p>
<p>Rujukan: <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
</details>
<details>
<summary><h3>C. Membaca notasi ∀x (P(x) → Q(x)) secara intuitif</h3></summary>
<p><strong>Brief:</strong> Notasi formal dapat terasa padat karena simbol kuantor, predikat, dan implikasi muncul bersamaan. Bagian ini membangun kebiasaan membacanya kembali sebagai kalimat biasa tanpa menghilangkan domain dan hubungan syarat-kesimpulan. Penekanan diberikan pada pemaknaan implikasi sebagai aturan bersyarat: fokus pengujian berada pada kasus yang memenuhi anteseden, bukan pada kasus yang tidak memenuhi syarat.</p>
<h4>Tujuan</h4><p>Siswa dapat membaca notasi $\forall x\in D\,(P(x)\to Q(x))$ dengan kalimat yang mempertahankan domain, cakupan kuantor, dan arah implikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bacaan bertahap: “untuk setiap $x$ dalam domain $D$”, kemudian “jika $P(x)$, maka $Q(x)$”.</li>
<li>Kuantor $\forall x$ mencakup rumus yang mengikutinya; tanda kurung membantu menunjukkan bahwa implikasi merupakan bagian dari klaim universal.</li>
<li>Nilai $x$ yang tidak memenuhi $P(x)$ tidak membantah aturan bersyarat tersebut; nilai itu tidak mengaktifkan syarat yang diperiksa.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kalimat $\forall x\in D\,(P(x)\to Q(x))$ berarti setiap anggota $D$ yang memenuhi $P$ juga memenuhi $Q$. Kurung memperlihatkan bahwa kuantor mengikat variabel dalam kedua predikat, sedangkan $P(x)\to Q(x)$ menyatakan implikasi untuk suatu nilai $x$.</p>
<h4>Rumus &amp; prosedur</h4><p>Bacalah dari kiri ke kanan: sebutkan “untuk setiap”, nyatakan domain, lalu baca anteseden dan konsekuen. Saat menguji suatu nilai, evaluasi $P(x)$ dan $Q(x)$; satu-satunya pola yang menggugurkan implikasi ialah $P(x)$ benar dan $Q(x)$ salah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $\forall x\in\mathbb Z\,(x&gt;0\to x^2&gt;0)$ dibaca “untuk setiap bilangan bulat, jika bilangan itu positif maka kuadratnya positif”. Latihan: Bacalah $\forall n\in\mathbb Z\,(n\text{ genap}\to n^2\text{ genap})$ dengan kalimat lengkap dan jelaskan apa yang perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Penjelasan ini memakai implikasi dalam logika klasik dan belum menguraikan berbagai teori tentang kondisional dalam bahasa sehari-hari; pembahasan filosofi kondisional dapat dilihat pada Edgington.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pengenalan kuantor dan implikasi pada bagian A, sedangkan bagian D memakai makna ini untuk menyusun penyangkal.</p>
<h4>Kesalahan umum</h4><p>Jangan membaca notasi sebagai “setiap $x$ memenuhi $P(x)$ dan $Q(x)$”, karena bentuk tersebut lebih kuat dan berbeda dari implikasi berkuantor.</p>
<p>Rujukan: <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a> serta <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
</details>
<details>
<summary><h3>D. Menemukan contoh penyangkal berupa P(x) ∧ ¬Q(x)</h3></summary>
<p><strong>Brief:</strong> Pernyataan universal gugur apabila ditemukan satu anggota domain yang memenuhi syarat, tetapi gagal memenuhi kesimpulan. Bentuk ini mengubah pencarian penyangkal menjadi langkah yang terarah: cari $x$ dengan $P(x)$ benar dan $Q(x)$ salah. Bagian ini membedakan penyangkal dari contoh yang sekadar tidak memenuhi syarat, dan memberi latihan memeriksa klaim sederhana secara efisien.</p>
<h4>Tujuan</h4><p>Siswa dapat menentukan bentuk logis penyangkal pernyataan universal bersyarat dan memberikan satu nilai yang memenuhi kedua kondisi penyangkal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Negasi dari $\forall x\in D\,(P(x)\to Q(x))$ setara dengan adanya $x\in D$ yang membuat $P(x)\to Q(x)$ salah.</li>
<li>Implikasi salah tepat ketika antesedennya benar dan konsekuennya salah; karena itu penyangkal memenuhi $P(x)\land\neg Q(x)$.</li>
<li>Nilai yang membuat $P(x)$ salah bukan penyangkal, sekalipun nilai tersebut juga tidak memenuhi $Q(x)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Suatu penyangkal bagi $\forall x\in D\,(P(x)\to Q(x))$ ialah nilai $a\in D$ sehingga $P(a)\land\neg Q(a)$ benar. Secara ekuivalen, negasi klaim universal tersebut ditulis $\exists x\in D\,(P(x)\land\neg Q(x))$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mencari penyangkal, pilih nilai dalam domain yang memenuhi $P$, lalu uji apakah $Q$ gagal; jika ya, nilai itu membantah klaim. Contohnya, klaim “setiap bilangan bulat positif lebih besar dari 2 adalah prima” dibantah oleh $x=4$: positif dan lebih besar dari 2, tetapi bukan prima.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk klaim $\forall x\in\mathbb Z\,(x\text{ genap}\to 4\mid x)$, ambil $x=6$; $x$ genap, tetapi $4\nmid6$, sehingga $P(6)\land\neg Q(6)$. Latihan: Uji klaim “untuk setiap bilangan bulat $x$, jika $x$ ganjil maka $x^2$ genap”; jika salah, berikan penyangkal dan tuliskan kedua bagiannya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini berfokus pada penyangkal satu variabel dan tidak membahas pencarian saksi bagi rumus dengan banyak kuantor atau domain tak terbatas secara sistematis.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah tabel kebenaran implikasi dan pembacaan notasi pada bagian C, sedangkan keterampilan ini menjadi dasar untuk memahami pembuktian dengan kontraposisi dan negasi kuantor.</p>
<h4>Kesalahan umum</h4><p>Nilai $x$ yang membuat $P(x)$ salah tidak membantah implikasi, sebab penyangkal harus memenuhi $P(x)$ sekaligus membuat $Q(x)$ salah.</p>
<p>Rujukan: Rosen (2019) dan Velleman (2019).</p>
</details>
<details>
<summary><h3>E. Batas transisi menuju logika predikat penuh (Rumpun 02)</h3></summary>
<p><strong>Brief:</strong> Implikasi berkuantor sederhana merupakan jembatan dari logika proposisional menuju logika predikat. Pembaca mulai melihat variabel, domain, dan predikat sebagai unsur penting, tetapi pola yang dipakai di bab ini masih terbatas pada satu kuantor universal yang membawahi satu implikasi. Rumpun 02 memperluas cakupan tersebut ke pengolahan kuantor, relasi, negasi, dan struktur pernyataan yang lebih beragam.</p>
<h4>Tujuan</h4><p>Siswa dapat mengidentifikasi unsur logika predikat yang telah digunakan dalam bab ini dan menyebutkan sekurang-kurangnya dua hal yang belum dicakup.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Variabel $x$ merujuk pada anggota domain, sementara $P(x)$ dan $Q(x)$ adalah predikat yang nilai kebenarannya bergantung pada nilai tersebut.</li>
<li>Bentuk yang dipelajari ialah satu kuantor universal dengan pola $\forall x\,(P(x)\to Q(x))$; susunan kuantor yang lebih rumit belum menjadi fokus.</li>
<li>Logika predikat penuh memerlukan perhatian pada cakupan kuantor, variabel bebas dan terikat, serta interaksi antara kuantor universal dan eksistensial.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Predikat adalah ungkapan terbuka seperti $P(x)$ yang menjadi pernyataan setelah nilai variabel ditentukan atau variabel dikuantifikasi. Dalam bab ini, bentuk $\forall x\in D\,(P(x)\to Q(x))$ menyajikan pengenalan terbatas terhadap logika predikat, bukan uraian lengkap seluruh sistemnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat berpindah ke rumus yang lebih kompleks, tandai setiap kuantor dan variabel yang dicakupnya sebelum membaca hubungan antarpredikat. Jangan mengubah urutan kuantor secara sembarang, karena $\forall x\,\exists y\,R(x,y)$ umumnya tidak bermakna sama dengan $\exists y\,\forall x\,R(x,y)$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $\forall x\in\mathbb Z\,(2\mid x\to 2\mid x^2)$ masih mengikuti pola satu kuantor dan dua predikat sederhana. Latihan: Sebutkan dua unsur baru yang tampak pada $\forall x\in\mathbb Z\,\exists y\in\mathbb Z\,(y=x+1)$ dibandingkan dengan pola bab ini.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan aturan inferensi logika predikat penuh, pembuktian dengan banyak kuantor, atau semantik formal relasi; materi tersebut dilanjutkan pada Rumpun 02.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah bagian A–D, terutama pemahaman domain dan penyangkal, sedangkan materi lanjutan ialah logika predikat dalam Rumpun 02 serta pembahasan formal di Rosen dan Huth–Ryan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap satu contoh nilai cukup untuk membuktikan klaim universal, dan jangan menganggap kuantor dapat dipindahkan melewati kuantor lain tanpa mengubah makna.</p>
<p>Rujukan: Rosen (2019) dan Huth dan Ryan (2004).</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Kesalahan umum implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekeliruan dalam membaca, mengubah, dan menegasikan implikasi proposisional berdasarkan semantik tabel kebenaran. Pembahasan dibatasi pada implikasi material; penggunaan kalimat bersyarat dalam bahasa sehari-hari dapat memerlukan konteks tambahan.</p>
<details>
<summary><h3>A. Kekeliruan membalik arah implikasi (p → q dianggap q → p)</h3></summary>
<p><strong>Brief:</strong> Implikasi menyatakan hubungan berarah: kebenaran anteseden menjamin kebenaran konsekuen. Menukar posisi kedua proposisi menghasilkan pernyataan lain, bukan penulisan ulang yang setara.</p>
<h4>Tujuan</h4><p>Peserta didik dapat membedakan $p \to q$ dari $q \to p$ dan menunjukkan dengan satu penilaian kebenaran bahwa keduanya tidak ekuivalen.</p>
<h4>Poin bahasan</h4><ul>
<li>Pada $p \to q$, $p$ adalah anteseden dan $q$ adalah konsekuen; urutan tersebut menentukan arah klaim.</li>
<li>Konvers dari $p \to q$ ialah $q \to p$. Konvers tidak otomatis memiliki nilai kebenaran yang sama dengan pernyataan asal.</li>
<li>Untuk membantah bahwa kedua bentuk selalu setara, cukup temukan keadaan ketika $p$ salah dan $q$ benar: implikasi asal benar, sedangkan konvers salah.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Implikasi material $p \to q$ bernilai salah hanya ketika $p$ benar dan $q$ salah. Karena itu, $p \to q$ dan $q \to p$ adalah bentuk yang berbeda, meskipun keduanya dapat kebetulan sama nilai kebenarannya pada keadaan tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa pembalikan, tandai dahulu anteseden dan konsekuen, lalu tulis konvers dengan menukar keduanya. Uji pasangan nilai $p=S$ dan $q=B$: pada pasangan ini $p \to q$ benar, tetapi $q \to p$ salah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Jika suatu bilangan habis dibagi 4, bilangan itu genap” tidak dapat dibalik menjadi “Jika suatu bilangan genap, bilangan itu habis dibagi 4”; 6 menjadi contoh penyangkal. Latihan: berikan contoh penyangkal untuk pembalikan “Jika sebuah bangun adalah persegi, bangun itu adalah persegi panjang.”</p>
<h4>Batas Cakupan</h4><p>Bagian ini menguji kesetaraan bentuk proposisional, bukan membahas apakah hubungan sebab-akibat dalam kalimat bahasa alami dapat dibalik; pembacaan kalimat bersyarat dibahas lebih lanjut dalam <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pengenalan proposisi dan tabel kebenaran; pemahaman konvers ini menjadi dasar untuk membandingkan invers dan kontraposisi pada bagian berikutnya.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menganggap bahwa karena $p \to q$ benar, maka $q \to p$ juga benar tanpa menguji arah kebalikannya.</p>
</details>
<details>
<summary><h3>B. Menyamakan konvers dan invers dengan pernyataan asal</h3></summary>
<p><strong>Brief:</strong> Konvers dan invers diperoleh melalui operasi yang berbeda atas anteseden dan konsekuen. Keduanya tidak boleh disamakan begitu saja dengan implikasi asal; bentuk yang selalu ekuivalen dengan implikasi asal adalah kontraposisinya.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menuliskan konvers, invers, dan kontraposisi dari suatu implikasi serta mengidentifikasi pasangan yang ekuivalen secara logis.</p>
<h4>Poin bahasan</h4><ul>
<li>Konvers menukar posisi proposisi: dari $p \to q$ menjadi $q \to p$.</li>
<li>Invers menegasikan kedua proposisi tanpa menukar posisinya: dari $p \to q$ menjadi $\neg p \to \neg q$.</li>
<li>Kontraposisi menukar posisi sekaligus menegasikan kedua proposisi: dari $p \to q$ menjadi $\neg q \to \neg p$; bentuk ini ekuivalen dengan implikasi asal.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dua pernyataan disebut ekuivalen secara logis jika nilai kebenarannya sama pada setiap penilaian proposisi. Dalam notasi, $p \to q \equiv \neg q \to \neg p$, sedangkan konvers dan invers tidak selalu ekuivalen dengan $p \to q$.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat empat kolom bentuk turunan dengan urutan tetap: asal $p \to q$, konvers $q \to p$, invers $\neg p \to \neg q$, dan kontraposisi $\neg q \to \neg p$. Untuk membuktikan ekuivalensi, bandingkan kolom nilai kebenaran pada semua kemungkinan nilai $p$ dan $q$, bukan hanya satu contoh.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari “Jika lampu menyala, rangkaian tertutup” diperoleh konvers “Jika rangkaian tertutup, lampu menyala” dan invers “Jika lampu tidak menyala, rangkaian tidak tertutup”; keduanya dapat gagal jika ada sumber listrik atau lampu rusak. Latihan: tulis kontraposisi pernyataan “Jika bilangan bulat habis dibagi 10, angka satuannya 0”, lalu jelaskan pasangan ekuivalennya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas hubungan formal antara empat bentuk implikasi, bukan pembuktian matematika atas isi proposisi tertentu; notasi dan penalaran formal sejalan dengan pembahasan logika dalam <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah kemampuan menegasikan proposisi dan membaca implikasi; setelah bagian ini, peserta didik dapat menelusuri mengapa negasi implikasi hanya memiliki satu kondisi salah.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menyebut invers sebagai kontraposisi atau menyimpulkan bahwa konvers dan invers selalu ekuivalen dengan pernyataan asal.</p>
</details>
<details>
<summary><h3>C. Lupa kondisi tunggal penyalah implikasi (B → S)</h3></summary>
<p><strong>Brief:</strong> Untuk implikasi material, hanya satu kombinasi nilai yang membuat pernyataan salah: anteseden benar dan konsekuen salah. Mengingat kondisi tunggal ini mencegah penilaian berdasarkan kesan bahasa sehari-hari.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menentukan nilai kebenaran $p \to q$ pada keempat kemungkinan pasangan nilai $p$ dan $q$, serta menunjukkan satu-satunya baris yang membuatnya salah.</p>
<h4>Poin bahasan</h4><ul>
<li>Jika $p$ benar dan $q$ salah, implikasi $p \to q$ salah karena klaim bahwa $q$ mengikuti dari $p$ tidak terpenuhi.</li>
<li>Jika $p$ salah, implikasi material dinilai benar, baik $q$ benar maupun salah; hal ini disebut kebenaran vakum.</li>
<li>Jika $p$ dan $q$ sama-sama benar, implikasi bernilai benar karena tidak ada pelanggaran terhadap klaim bersyarat.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Huruf $B$ berarti benar dan $S$ berarti salah, sehingga kondisi tunggal penyalah implikasi ditulis $B \to S$. Tabel ringkasnya adalah $B \to B=B$, $B \to S=S$, $S \to B=B$, dan $S \to S=B$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ekuivalensi $p \to q \equiv \neg p \lor q$: implikasi salah hanya jika $\neg p$ salah dan $q$ salah, yakni saat $p$ benar serta $q$ salah. Saat menilai contoh, tentukan nilai anteseden dan konsekuen terlebih dahulu; jangan menyimpulkan nilai implikasi hanya dari nilai salah satu bagian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Jika suatu bilangan bulat merupakan kelipatan 6, maka bilangan itu genap” salah untuk 9 hanya apabila anteseden benar dan konsekuen salah; pada 9 antesedennya salah, sehingga implikasi material bernilai benar. Latihan: tentukan nilai “Jika 8 adalah bilangan ganjil, maka 8 lebih kecil dari 10” dengan memeriksa kedua komponennya.</p>
<h4>Batas Cakupan</h4><p>Nilai vakum merupakan hasil definisi implikasi material dalam logika proposisional dan tidak berarti bahwa kalimat bersyarat dengan anteseden yang tidak terpenuhi selalu terasa benar dalam percakapan sehari-hari; lihat pembahasan pengantar logika formal pada <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pemahaman nilai benar dan salah; kondisi ini menjadi kunci untuk menurunkan rumus negasi implikasi pada bagian D.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menganggap implikasi salah setiap kali salah satu komponennya salah, padahal jika antesedennya salah, implikasi material tetap benar.</p>
</details>
<details>
<summary><h3>D. Menyamakan negasi implikasi dengan implikasi ternegasi</h3></summary>
<p><strong>Brief:</strong> Menegasikan seluruh pernyataan $p \to q$ tidak sama dengan menegasikan hanya salah satu komponennya atau menaruh negasi pada kedua komponen dalam bentuk implikasi baru. Letak tanda negasi dan cakupan operator harus ditulis dengan jelas.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengubah negasi $p \to q$ ke bentuk konjungsi yang ekuivalen dan membedakannya dari implikasi yang komponennya dinegasikan.</p>
<h4>Poin bahasan</h4><ul>
<li>Negasi dari seluruh implikasi ditulis $\neg(p \to q)$; tanda kurung menunjukkan bahwa yang disangkal ialah pernyataan utuh.</li>
<li>Dengan ekuivalensi $p \to q \equiv \neg p \lor q$, diperoleh $\neg(p \to q) \equiv p \land \neg q$.</li>
<li>Bentuk $\neg p \to \neg q$ adalah invers, bukan negasi dari implikasi asal; bentuk itu dapat benar pada keadaan ketika $p \to q$ salah.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Negasi suatu proposisi bernilai benar tepat ketika proposisi asal bernilai salah. Maka $\neg(p \to q)$ menyatakan bahwa $p$ benar dan $q$ salah, sedangkan $\neg p \to \neg q$ tetap merupakan implikasi dengan anteseden $\neg p$ dan konsekuen $\neg q$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menegasikan implikasi, pertahankan tanda kurung pada bentuk awal, gunakan $\neg(p \to q) \equiv \neg(\neg p \lor q)$, lalu terapkan hukum De Morgan sehingga diperoleh $p \land \neg q$. Periksa hasilnya dengan kondisi tunggal penyalah: negasi harus benar persis ketika $p=B$ dan $q=S$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: negasi “Jika suatu bilangan habis dibagi 4, maka bilangan itu genap” ialah “Ada bilangan yang habis dibagi 4 dan tidak genap”, bukan “Jika bilangan tidak habis dibagi 4, maka bilangan itu tidak genap.” Latihan: tulis negasi formal dan negasi dalam bahasa biasa dari “Jika suatu bilangan positif, kuadratnya positif.”</p>
<h4>Batas Cakupan</h4><p>Bagian ini berfokus pada negasi proposisional; negasi pernyataan berkuantor seperti “untuk semua” dan “ada” memerlukan aturan kuantor yang dibahas dalam materi logika predikat.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah tabel kebenaran implikasi dan hukum De Morgan; hasilnya dapat dipakai untuk menyusun bantahan langsung terhadap klaim bersyarat. Rujukan: Edgington (2020)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah mengubah $\neg(p \to q)$ menjadi $\neg p \to \neg q$, padahal bentuk pertama ekuivalen dengan $p \land \neg q$.</p>
</details>
<details>
<summary><h3>E. Daftar periksa koreksi cepat untuk setiap kesalahan</h3></summary>
<p><strong>Brief:</strong> Daftar periksa ini menyatukan cara mengenali kesalahan arah, bentuk turunan, kondisi salah, dan negasi. Gunakan urutannya setiap kali memeriksa argumen atau mengoreksi solusi implikasi.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menggunakan daftar periksa berurutan untuk menemukan dan memperbaiki sedikitnya empat jenis kekeliruan implikasi dalam latihan.</p>
<h4>Poin bahasan</h4><ul>
<li>Tandai anteseden $p$ dan konsekuen $q$ sebelum mengubah kalimat menjadi simbol; pastikan urutan klaim tidak tertukar.</li>
<li>Labeli bentuk turunan: konvers $q \to p$, invers $\neg p \to \neg q$, dan kontraposisi $\neg q \to \neg p$; hanya kontraposisi yang ekuivalen dengan pernyataan asal.</li>
<li>Uji implikasi dengan baris tunggal $B \to S$; jika negasi yang diminta, pastikan hasilnya tepat $p \land \neg q$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Daftar periksa adalah urutan pemeriksaan yang membantu menguji bentuk simbolik dan nilai kebenaran, bukan aturan baru yang menggantikan definisi. Simbol utama yang diperiksa ialah $p \to q$, $\neg q \to \neg p$, dan $\neg(p \to q) \equiv p \land \neg q$.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah koreksi cepat: (1) identifikasi $p$ dan $q$; (2) salin arah implikasi asal; (3) beri nama setiap bentuk yang ditukar atau dinegasikan; (4) uji kondisi $p=B, q=S$; dan (5) jika diminta negasi, tulis $p \land \neg q$ serta cocokkan maknanya dengan kalimat. Jika klaim menyatakan dua bentuk ekuivalen, bandingkan seluruh baris tabel kebenaran atau gunakan hukum ekuivalensi yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk “Jika kartu anggota berlaku, pemilik dapat meminjam buku”, cek bahwa “Jika pemilik dapat meminjam buku, kartu anggota berlaku” adalah konvers, bukan kesimpulan yang otomatis benar. Latihan: koreksi solusi yang menulis negasi kalimat “Jika hujan, jalan basah” sebagai “Jika tidak hujan, jalan tidak basah”; tuliskan bentuk simbolik yang benar dan jelaskan jenis kekeliruannya.</p>
<h4>Batas Cakupan</h4><p>Daftar ini berlaku untuk implikasi proposisional material dan tidak menggantikan pemeriksaan asumsi, definisi, atau bukti pada soal matematika; untuk pembahasan sistem logika dalam ilmu komputer, lihat <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah seluruh konsep pada subbab A–D; keterampilan ini dapat diterapkan pada penyusunan bukti langsung, kontraposisi, dan analisis argumen dalam bab atau buku lanjutan.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah memeriksa kalimat berdasarkan kemiripan kata, tetapi melewatkan arah implikasi, cakupan negasi, atau pasangan nilai yang benar-benar membuatnya salah.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Latihan tabel implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan dan pemeriksaan tabel kebenaran untuk implikasi, biimplikasi, negasi implikasi, serta rumus yang ekuivalen. Fokusnya adalah logika proposisional klasik dengan dua nilai kebenaran, benar (B) dan salah (S).</p>
<details>
<summary><h3>A. Latihan empat baris dasar p → q dan turunannya</h3></summary>
<p><strong>Brief:</strong> Bagian ini menguatkan cara membaca implikasi pada setiap pasangan nilai p dan q, lalu membentuk kolom turunan tanpa mengubah urutan baris.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengisi tabel p → q, ¬p, ¬q, dan p ∧ ¬q secara benar pada keempat kombinasi nilai p dan q.</p>
<h4>Poin bahasan</h4><ul><li>Urutan empat pasangan nilai: (B,B), (B,S), (S,B), (S,S).</li><li>Implikasi p → q hanya salah ketika p benar dan q salah.</li><li>Kolom turunan dihitung dari kolom asal, bukan dari perkiraan makna kalimat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Implikasi p → q dibaca “jika p, maka q”. Nilai ¬p adalah kebalikan nilai p; konjungsi p ∧ ¬q benar hanya jika p benar dan q salah.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ekuivalensi p → q ≡ ¬p ∨ q. Isi p dan q menurut urutan baku, hitung negasi, lalu evaluasi setiap operator sesuai prioritas tanda kurung.</p>
<table><thead><tr><th>p</th><th>q</th><th>¬p</th><th>¬q</th><th>p ∧ ¬q</th><th>p → q</th></tr></thead><tbody><tr><td>B</td><td>B</td><td>S</td><td>S</td><td>S</td><td>B</td></tr><tr><td>B</td><td>S</td><td>S</td><td>B</td><td>B</td><td>S</td></tr><tr><td>S</td><td>B</td><td>B</td><td>S</td><td>S</td><td>B</td></tr><tr><td>S</td><td>S</td><td>B</td><td>B</td><td>S</td><td>B</td></tr></tbody></table>
<h4>Contoh &amp; latihan</h4><p>Misalkan p berarti “lampu dinyalakan” dan q berarti “ruangan terang”. Jika lampu tidak dinyalakan, baris p=S, q=B tetap memberi p → q bernilai B menurut definisi tabel. Latihan: lengkapi kolom ¬p ∨ q untuk keempat baris dan bandingkan dengan p → q.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membahas penafsiran kondisional dalam percakapan sehari-hari; pembahasan lanjut tentang kalimat bersyarat dibedakan dari definisi formal proposisional.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah mengenali proposisi dan operator dasar; tabel ini menjadi landasan untuk biimplikasi dan negasi implikasi pada bagian berikutnya. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah menganggap p → q salah ketika p salah, padahal pada tabel kebenaran klasik baris tersebut bernilai benar.</p>
</details>
<details>
<summary><h3>B. Latihan tabel kebenaran biimplikasi p ↔ q</h3></summary>
<p><strong>Brief:</strong> Bagian ini membandingkan nilai kedua proposisi untuk menentukan nilai biimplikasi, kemudian menghubungkannya dengan dua implikasi searah.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyusun tabel p ↔ q dan membuktikan melalui empat baris bahwa p ↔ q ekuivalen dengan (p → q) ∧ (q → p).</p>
<h4>Poin bahasan</h4><ul><li>Biimplikasi benar ketika p dan q memiliki nilai sama.</li><li>Biimplikasi salah ketika tepat satu dari p dan q bernilai benar.</li><li>Setiap arah implikasi diperiksa tersendiri sebelum hasil konjungsi ditentukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>p ↔ q dibaca “p jika dan hanya jika q”. Secara tabel, nilainya benar bila p dan q sama; secara rumus, p ↔ q ≡ (p → q) ∧ (q → p).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun empat pasangan (B,B), (B,S), (S,B), (S,S); hitung p → q dan q → p, lalu ambil konjungsinya. Kolom terakhir harus bernilai B, S, S, B.</p>
<table><thead><tr><th>p</th><th>q</th><th>p → q</th><th>q → p</th><th>p ↔ q</th></tr></thead><tbody><tr><td>B</td><td>B</td><td>B</td><td>B</td><td>B</td></tr><tr><td>B</td><td>S</td><td>S</td><td>B</td><td>S</td></tr><tr><td>S</td><td>B</td><td>B</td><td>S</td><td>S</td></tr><tr><td>S</td><td>S</td><td>B</td><td>B</td><td>B</td></tr></tbody></table>
<h4>Contoh &amp; latihan</h4><p>Misalkan p berarti “bilangan n genap” dan q berarti “n habis dibagi 2”; dalam aritmetika bilangan bulat, kedua pernyataan setara sehingga biimplikasinya benar untuk setiap n. Latihan: isi tabel p ↔ q dengan memakai kolom (p ∧ q) ∨ (¬p ∧ ¬q), lalu cocokkan hasilnya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membatasi ekuivalensi pada nilai kebenaran proposisi; pembuktian kesetaraan predikat dengan variabel dan kuantor dibahas pada materi logika predikat.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah tabel implikasi empat baris; hasil bagian ini dipakai saat mengenali rumus ekuivalen pada bagian E. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan p ↔ q dengan p → q saja, sebab biimplikasi mensyaratkan kedua arah implikasi benar.</p>
</details>
<details>
<summary><h3>C. Latihan tabel kebenaran negasi implikasi ¬(p → q)</h3></summary>
<p><strong>Brief:</strong> Bagian ini menempatkan negasi pada seluruh implikasi, membedakannya dari negasi pada salah satu komponennya, dan menguji bentuk ekuivalennya.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menentukan nilai ¬(p → q) pada empat pasangan nilai serta menunjukkan bahwa bentuk tersebut ekuivalen dengan p ∧ ¬q.</p>
<h4>Poin bahasan</h4><ul><li>Tanda kurung menunjukkan bahwa seluruh p → q dinegasikan.</li><li>Negasi implikasi hanya benar pada kasus p benar dan q salah.</li><li>Identitas ¬(p → q) ≡ p ∧ ¬q dapat diverifikasi lewat kolom tabel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>¬(p → q) berarti “tidak benar bahwa jika p maka q”. Notasi ini berbeda dari (¬p) → q maupun p → (¬q), karena cakupan negasinya meliputi seluruh implikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dahulu p → q, kemudian balik nilainya untuk memperoleh ¬(p → q). Sebagai pemeriksaan alternatif, hitung p ∧ ¬q dan pastikan kedua kolom hasil identik.</p>
<table><thead><tr><th>p</th><th>q</th><th>p → q</th><th>¬(p → q)</th><th>p ∧ ¬q</th></tr></thead><tbody><tr><td>B</td><td>B</td><td>B</td><td>S</td><td>S</td></tr><tr><td>B</td><td>S</td><td>S</td><td>B</td><td>B</td></tr><tr><td>S</td><td>B</td><td>B</td><td>S</td><td>S</td></tr><tr><td>S</td><td>S</td><td>B</td><td>S</td><td>S</td></tr></tbody></table>
<h4>Contoh &amp; latihan</h4><p>Jika p adalah “berkas memenuhi format” dan q adalah “berkas diterima”, maka ¬(p → q) terjadi hanya pada keadaan berkas memenuhi format tetapi tidak diterima, sesuai model proposisionalnya. Latihan: buat kolom ¬(¬p → q) dan tentukan pada baris mana kolom itu benar.</p>
<h4>Batas Cakupan</h4><p>Analisis ini memakai negasi klasik dengan dua nilai; nuansa pemakaian kalimat “jika” dalam bahasa alami tidak disimpulkan hanya dari tabel formal.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi implikasi dan negasi; identitas yang diperoleh membantu penyederhanaan rumus pada bagian E. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menghapus tanda kurung lalu membaca ¬(p → q) sebagai (¬p) → q, padahal keduanya memiliki tabel berbeda.</p>
</details>
<details>
<summary><h3>D. Pembahasan sistematis dan verifikasi baris kunci</h3></summary>
<p><strong>Brief:</strong> Bagian ini menyajikan metode kerja yang konsisten untuk menghindari kesalahan urutan operator, serta cara memeriksa baris yang menentukan kebenaran suatu klaim.</p>
<h4>Tujuan</h4><p>Peserta didik dapat memverifikasi tabel rumus majemuk dengan kolom antara dan menjelaskan mengapa satu baris tertentu menjadi penentu ekuivalensi atau ketidaksetaraan.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan jumlah baris melalui 2<sup>n</sup> untuk n variabel.</li><li>Penggunaan kolom antara bagi subrumus yang berulang atau bertingkat.</li><li>Verifikasi baris kunci: contoh tandingan cukup untuk membantah ekuivalensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dua rumus X dan Y ekuivalen jika nilai kebenarannya sama pada setiap baris. Untuk n variabel proposisional, tabel lengkap memuat 2<sup>n</sup> kemungkinan penetapan nilai.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis variabel dengan urutan baris tetap, tambahkan kolom untuk setiap subrumus dalam tanda kurung, lalu evaluasi operator dari bagian terdalam. Untuk menguji X ≡ Y, bandingkan kolom akhir; satu baris berbeda sudah menjadi contoh tandingan.</p>
<table><thead><tr><th>p</th><th>q</th><th>¬p</th><th>¬p ∨ q</th><th>p → q</th><th>cocok?</th></tr></thead><tbody><tr><td>B</td><td>B</td><td>S</td><td>B</td><td>B</td><td>Ya</td></tr><tr><td>B</td><td>S</td><td>S</td><td>S</td><td>S</td><td>Ya</td></tr><tr><td>S</td><td>B</td><td>B</td><td>B</td><td>B</td><td>Ya</td></tr><tr><td>S</td><td>S</td><td>B</td><td>B</td><td>B</td><td>Ya</td></tr></tbody></table>
<h4>Contoh &amp; latihan</h4><p>Pada verifikasi p → q ≡ ¬p ∨ q, baris p=B dan q=S merupakan baris kunci karena kedua sisi sama-sama salah di sana; tiga baris lain juga harus cocok agar ekuivalensi terbukti. Latihan: bandingkan ¬(p ↔ q) dengan (p ∧ ¬q) ∨ (¬p ∧ q), lalu jelaskan fungsi kolom antara.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak mengembangkan algoritme otomatis pembangkit tabel; pembuktian formal dengan sistem deduksi dapat dipelajari dalam buku logika atau metode pembuktian.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah tabel satu dan dua variabel; keterampilan verifikasi ini menjadi dasar latihan rumus ekuivalen dan evaluasi tiga variabel. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan dua rumus ekuivalen setelah hanya memeriksa satu baris yang cocok adalah keliru; kecocokan harus berlaku pada seluruh baris.</p>
</details>
<details>
<summary><h3>E. Latihan membangun rumus ekuivalen dari tabel kebenaran</h3></summary>
<p><strong>Brief:</strong> Bagian ini bergerak dari tabel yang sudah diketahui menuju rumus, dengan memanfaatkan baris bernilai benar atau identitas implikasi yang telah dipelajari.</p>
<h4>Tujuan</h4><p>Peserta didik dapat membentuk satu rumus dari pola tabel dua variabel dan menguji kesetaraannya dengan tabel asal pada setiap baris.</p>
<h4>Poin bahasan</h4><ul><li>Kelompokkan baris yang kolom hasilnya bernilai benar.</li><li>Nyatakan tiap baris sebagai konjungsi literal, misalnya p ∧ ¬q.</li><li>Gabungkan kelompok dengan disjungsi dan verifikasi hasilnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Literal ialah variabel proposisional atau negasinya. Baris p=B, q=S dinyatakan oleh p ∧ ¬q; disjungsi beberapa bentuk baris mencakup semua penetapan yang membuat tabel bernilai benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris benar, tulis konjungsi literal yang sesuai, lalu hubungkan semua konjungsi dengan ∨. Sederhanakan bila memungkinkan dan pastikan kolom rumus baru sama dengan kolom target.</p>
<table><thead><tr><th>p</th><th>q</th><th>Target T</th><th>Bentuk baris</th></tr></thead><tbody><tr><td>B</td><td>B</td><td>S</td><td>p ∧ q</td></tr><tr><td>B</td><td>S</td><td>B</td><td>p ∧ ¬q</td></tr><tr><td>S</td><td>B</td><td>S</td><td>¬p ∧ q</td></tr><tr><td>S</td><td>S</td><td>B</td><td>¬p ∧ ¬q</td></tr></tbody></table>
<p>Dari baris benar pada contoh, diperoleh T ≡ (p ∧ ¬q) ∨ (¬p ∧ ¬q), yang dapat disederhanakan menjadi ¬q. Pemeriksaan tabel tetap diperlukan untuk memastikan bentuk sederhana mewakili semua baris target.</p>
<h4>Contoh &amp; latihan</h4><p>Pola target di atas bernilai benar tepat ketika q salah, sehingga rumus hasilnya ialah ¬q. Latihan: bangun rumus untuk kolom yang benar pada baris (B,B) dan (S,S), lalu sederhanakan dan verifikasi.</p>
<h4>Batas Cakupan</h4><p>Latihan ini membahas pembentukan rumus proposisional dari tabel berhingga, bukan minimalisasi rangkaian digital atau optimasi biaya perangkat keras.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah konjungsi, disjungsi, dan negasi; bagian ini menerapkan ekuivalensi implikasi serta mempersiapkan evaluasi rumus lebih panjang. Rujukan: Huth &amp; Ryan (2004)..</p>
<h4>Kesalahan umum</h4><p>Dalam menulis bentuk baris, literal harus mengikuti nilai variabel pada baris tersebut; misalnya q=S ditulis ¬q, bukan q.</p>
</details>
<details>
<summary><h3>F. Latihan evaluasi tiga variabel dengan implikasi berantai</h3></summary>
<p><strong>Brief:</strong> Bagian penutup memperluas evaluasi menjadi tiga variabel dan menekankan bahwa tanda kurung menentukan pengelompokan implikasi berantai.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyusun tabel delapan baris dan mengevaluasi (p → q) ∧ (q → r) serta implikasi berantai p → (q → r) dengan kolom antara.</p>
<h4>Poin bahasan</h4><ul><li>Tiga variabel menghasilkan 2<sup>3</sup> atau delapan kemungkinan nilai.</li><li>Evaluasi rumus bertingkat dilakukan dari subrumus di dalam tanda kurung.</li><li>Perbandingan tabel menunjukkan bahwa bentuk berkurung berbeda dapat menghasilkan rumus yang ekuivalen atau tidak, sesuai operatornya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rumus (p → q) ∧ (q → r) menyatakan bahwa kedua implikasi berurutan benar. Rumus p → (q → r) memiliki cakupan berbeda dan, berdasarkan p → q ≡ ¬p ∨ q, ekuivalen dengan (p ∧ q) → r.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan urutan baris p: B pada empat baris pertama lalu S pada empat baris berikutnya; susun q dan r secara bergantian teratur. Hitung p → q, q → r, lalu konjungsi keduanya; untuk rumus kedua, hitung q → r terlebih dahulu sebelum implikasi terluar.</p>
<table><thead><tr><th>p</th><th>q</th><th>r</th><th>p → q</th><th>q → r</th><th>(p → q) ∧ (q → r)</th></tr></thead><tbody><tr><td>B</td><td>B</td><td>B</td><td>B</td><td>B</td><td>B</td></tr><tr><td>B</td><td>B</td><td>S</td><td>B</td><td>S</td><td>S</td></tr><tr><td>B</td><td>S</td><td>B</td><td>S</td><td>B</td><td>S</td></tr><tr><td>B</td><td>S</td><td>S</td><td>S</td><td>B</td><td>S</td></tr><tr><td>S</td><td>B</td><td>B</td><td>B</td><td>B</td><td>B</td></tr><tr><td>S</td><td>B</td><td>S</td><td>B</td><td>S</td><td>S</td></tr><tr><td>S</td><td>S</td><td>B</td><td>B</td><td>B</td><td>B</td></tr><tr><td>S</td><td>S</td><td>S</td><td>B</td><td>B</td><td>B</td></tr></tbody></table>
<h4>Contoh &amp; latihan</h4><p>Dalam rantai “jika p maka q” dan “jika q maka r”, baris p=B, q=S, r=B membuat implikasi pertama salah, sehingga konjungsi kedua syarat bernilai salah. Latihan: buat kolom p → (q → r), bandingkan dengan (p ∧ q) → r, lalu uji apakah kolomnya selalu sama.</p>
<h4>Batas Cakupan</h4><p>Bagian ini berhenti pada tiga variabel proposisional; rangkaian premis yang lebih panjang dan validitas argumen dibahas pada bab penalaran atau inferensi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah evaluasi implikasi dua variabel dan penggunaan tanda kurung; keterampilan ini menjadi jembatan menuju tabel kebenaran rumus majemuk yang lebih kompleks.</p>
<h4>Kesalahan umum</h4><p>Jangan menilai p → q → r tanpa menetapkan pengelompokan; tuliskan tanda kurung agar pembaca mengetahui subrumus yang dievaluasi terlebih dahulu.</p>
</details>
<p><strong>Rujukan akademik:</strong> Prinsip tabel kebenaran, ekuivalensi, dan implikasi proposisional selaras dengan pembahasan dalam <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a> dan <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>. Untuk konteks logika dalam ilmu komputer, lihat <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth &amp; Ryan (2004)</a>; pembahasan kondisional indikatif tersedia dalam <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
</details>
<details>
<summary><h2>Bab 17: Soal cerita bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menerjemahkan aturan bersyarat dalam cerita ke dalam logika proposisional, lalu menguji fakta terhadap aturan tersebut. Pembahasan dibatasi pada proposisi bernilai benar atau salah; nuansa waktu, sebab-akibat, dan pengecualian dibahas hanya sebagai batas model.</p>
<details>
<summary><h3>A. Strategi membaca aturan multi-syarat dari teks panjang</h3></summary>
<p><strong>Brief:</strong> Pembaca memisahkan informasi faktual, aturan, pengecualian, dan simpulan yang diminta sebelum menulis simbol. Strategi ini mencegah satu kalimat panjang atau kata penghubung yang ambigu mengubah makna aturan.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengelompokkan sedikitnya tiga aturan dan fakta dari satu teks cerita, serta menandai anteseden dan konsekuen setiap aturan dengan tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baca teks utuh untuk mengenali konteks, pihak yang dibicarakan, dan pertanyaan akhir; jangan langsung menerjemahkan kata “jika” secara terpisah.</li>
<li>Garisbawahi penanda syarat seperti “jika”, “apabila”, dan “dengan syarat”, serta penanda konsekuensi seperti “maka” atau “harus”. Catat pula negasi, kuantitas, dan pengecualian.</li>
<li>Pisahkan kalimat yang menyatakan aturan umum dari kalimat yang menyatakan keadaan tertentu. Aturan “jika P maka Q” tidak menyatakan bahwa P benar atau bahwa Q hanya terjadi jika P benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Aturan bersyarat sederhana ditulis $P\to Q$, dengan $P$ sebagai anteseden dan $Q$ sebagai konsekuen. Dalam logika proposisional klasik, implikasi material bernilai salah hanya ketika $P$ benar dan $Q$ salah; pembacaan ini tidak dengan sendirinya menyatakan hubungan sebab-akibat.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel kerja berisi kutipan aturan, syarat, akibat, negasi atau pengecualian, serta fakta yang diketahui. Pecah klausa majemuk secara hati-hati, tetapkan lingkup kata “tidak”, kemudian cocokkan bentuknya dengan $P\to Q$, $P\land R\to Q$, atau bentuk lain yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Aturan klub berbunyi, “Jika anggota mengembalikan buku tepat waktu dan tidak merusaknya, ia boleh meminjam buku baru.” Pisahkan syarat tepat waktu dan tidak rusak dari akibat boleh meminjam; latihan: tandai syarat, akibat, dan pengecualian dalam aturan tertulis “Jika formulir lengkap, petugas memproses permohonan, kecuali pemohon belum membayar biaya.”</p>
<h4>Batas Cakupan</h4><p>Subbab ini belum membahas kuantor formal atau tafsir mendalam kondisional bahasa alami; pengantar implikasi dapat ditinjau pada <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a> dan persoalan kondisional indikatif pada <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah mengenali proposisi, negasi, konjungsi, dan disjungsi; hasil pemetaan teks pada subbab ini menjadi bahan untuk menetapkan simbol pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menganggap aturan “jika P maka Q” juga menyatakan “jika Q maka P”, padahal arah implikasi tidak boleh dibalik tanpa premis tambahan.</p>
</details>
<details>
<summary><h3>B. Menyusun model simbolik p, q, r dan implikasinya</h3></summary>
<p><strong>Brief:</strong> Bagian ini mengubah klausa dalam cerita menjadi variabel proposisional yang memiliki arti tetap, kemudian menyusun hubungan antarvariabel sesuai struktur syarat. Model yang baik dapat dibaca kembali sebagai kalimat asal tanpa mengubah maknanya.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mendefinisikan $p$, $q$, dan $r$ secara eksplisit serta membentuk representasi simbolik yang ekuivalen dengan sedikitnya dua aturan dalam cerita.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan satu proposisi atomik untuk setiap klausa yang dapat dinilai benar atau salah, misalnya $p$: “Nara menyerahkan formulir lengkap”, $q$: “Nara membayar biaya”, dan $r$: “permohonan Nara diproses”.</li>
<li>Gunakan konjungsi bila semua syarat harus terpenuhi: “jika formulir lengkap dan biaya dibayar, permohonan diproses” menjadi $(p\land q)\to r$.</li>
<li>Gunakan disjungsi bila teks menyatakan pilihan yang cukup, tetapi pastikan apakah “atau” bersifat inklusif atau eksklusif dalam konteks sebelum memodelkannya.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Variabel proposisional seperti $p$, $q$, dan $r$ mewakili kalimat deklaratif yang memiliki nilai benar atau salah dalam konteks cerita. Ekspresi seperti $(p\land q)\to r$ menyatakan bahwa gabungan kedua syarat cukup untuk mengharuskan akibat menurut aturan yang dimodelkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kamus simbol, terjemahkan tiap aturan satu per satu, lalu baca hasilnya kembali dalam bahasa biasa untuk memeriksa arah dan lingkupnya. Jika antesedennya $p\land q$, implikasi salah hanya pada keadaan $p$ dan $q$ benar sementara $r$ salah; bentuk ekuivalennya ialah $\neg(p\land q)\lor r$.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan $p$: “peserta hadir”, $q$: “peserta membawa kartu”, dan $r$: “peserta menerima sertifikat”. Aturan “peserta menerima sertifikat jika hadir dan membawa kartu” menjadi $(p\land q)\to r$; latihan: definisikan variabel dan simbolkan “jika suhu melewati batas atau alarm aktif, teknisi memeriksa mesin”.</p>
<h4>Batas Cakupan</h4><p>Model proposisional memperlakukan setiap klausa sebagai satu unit dan tidak menguraikan objek atau kuantitas; pembuktian serta ketelitian dalam mendefinisikan pernyataan dapat diperdalam melalui <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah hasil pengelompokan teks pada subbab A; model simbolik ini dipakai untuk menguji kombinasi fakta dan aturan pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah memberi arti berbeda kepada simbol yang sama dalam satu model, atau menulis $p\to q$ ketika teks menyatakan bahwa $q$ merupakan syarat bagi $p$.</p>
</details>
<details>
<summary><h3>C. Menguji skenario faktual terhadap seluruh aturan</h3></summary>
<p><strong>Brief:</strong> Setelah model terbentuk, setiap fakta ditempatkan sebagai nilai proposisi dan diuji terhadap semua aturan yang berlaku. Pengujian menyeluruh diperlukan karena suatu skenario dapat memenuhi satu aturan, tetapi melanggar aturan lain.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengevaluasi sekurang-kurangnya tiga aturan bersyarat pada satu skenario dan menunjukkan aturan mana yang benar, salah, atau belum dapat dipastikan dari fakta.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Catat fakta eksplisit sebagai nilai benar atau salah; jangan menyamakan informasi yang tidak disebutkan dengan fakta yang salah.</li>
<li>Untuk tiap implikasi $A\to B$, periksa apakah anteseden $A$ benar. Jika benar, konsekuen $B$ wajib benar agar aturan terpenuhi.</li>
<li>Jika anteseden salah, implikasi material dinilai benar secara logis; ini tidak berarti akibat benar-benar terjadi atau aturan memberikan penjelasan faktual tentang akibat tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Skenario faktual adalah penetapan nilai benar atau salah pada variabel model, misalnya $p=1$, $q=1$, dan $r=0$. Evaluasi dilakukan pada setiap rumus aturan; untuk implikasi, pola salahnya ialah anteseden benar dan konsekuen salah.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kolom untuk fakta, setiap anteseden, setiap konsekuen, dan nilai akhir aturan. Untuk $(p\land q)\to r$, hitung $p\land q$ terlebih dahulu, kemudian bandingkan hasilnya dengan $r$; ulangi langkah tersebut untuk seluruh aturan tanpa mengabaikan fakta yang belum diketahui.</p>
<h4>Contoh &amp; latihan</h4><p>Aturan layanan ialah $(p\land q)\to r$: jika dokumen lengkap ($p$) dan biaya dibayar ($q$), permohonan diproses ($r$). Pada skenario $p=1$, $q=1$, $r=0$, aturan bernilai salah; latihan: evaluasi aturan itu ketika $p=1$, $q=0$, $r=0$, dan jelaskan mengapa nilai aturan tidak membuktikan bahwa permohonan diproses.</p>
<h4>Batas Cakupan</h4><p>Pengujian ini menganggap nilai fakta telah ditetapkan dan aturan bersifat klasik; semantik formal kondisional dalam logika komputasi dapat dibandingkan secara pengantar melalui <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah model proposisional yang konsisten pada subbab B; hasil evaluasi menjadi dasar untuk membedakan kepatuhan, pelanggaran, dan ketidakcukupan informasi pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menyebut akibat benar hanya karena aturan bernilai benar ketika antesedennya salah, padahal nilai benar implikasi tersebut tidak menetapkan nilai konsekuennya.</p>
</details>
<details>
<summary><h3>D. Menarik simpulan kepatuhan dan pelanggaran secara sah</h3></summary>
<p><strong>Brief:</strong> Bagian ini membatasi simpulan pada hal yang sungguh didukung oleh fakta dan aturan. Pembedaan antara “aturan terpenuhi”, “aturan dilanggar”, dan “fakta belum cukup” mencegah klaim yang lebih kuat daripada model.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyatakan status satu skenario terhadap seluruh aturan serta membenarkan simpulannya dengan menyebut fakta dan bentuk logis yang relevan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan skenario patuh terhadap kumpulan aturan hanya jika setiap implikasi yang dimodelkan bernilai benar pada penetapan fakta tersebut.</li>
<li>Nyatakan pelanggaran aturan $A\to B$ apabila bukti menunjukkan $A$ benar dan $B$ salah; kutip kedua nilai itu sebagai alasan, bukan hanya menyebut akibat tidak terjadi.</li>
<li>Jika nilai anteseden atau konsekuen belum diketahui, jangan memaksakan putusan. Bedakan “tidak diketahui” dari “salah” dan sebutkan informasi tambahan yang diperlukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Simpulan sah ialah simpulan yang mengikuti dari premis menurut aturan inferensi yang berlaku, bukan sekadar simpulan yang terdengar masuk akal. Kontraposisi $P\to Q$ adalah $\neg Q\to\neg P$ dan ekuivalen secara klasik, sedangkan konvers $Q\to P$ tidak ekuivalen.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan fakta dan aturan, uji setiap implikasi, lalu tulis status beserta alasan dalam pola “aturan ke-$i$ terpenuhi/dilanggar/belum dapat ditentukan karena …”. Jika hendak menyimpulkan fakta baru, tunjukkan premis dan inferensi yang mengizinkannya; misalnya $P\to Q$ bersama $P$ mengizinkan $Q$.</p>
<h4>Contoh &amp; latihan</h4><p>Aturan menyatakan, “Jika peserta lulus ujian, peserta menerima sertifikat.” Fakta bahwa seseorang menerima sertifikat saja tidak cukup untuk menyimpulkan ia lulus; latihan: dari aturan yang sama, tentukan simpulan yang sah jika diketahui peserta tidak menerima sertifikat, dengan asumsi implikasi klasik berlaku.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menilai konsekuensi logis dalam model, bukan menetapkan sanksi, niat, sebab, atau putusan hukum; pembahasan pembuktian formal lebih luas tersedia pada Velleman (2019).</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah hasil evaluasi aturan pada subbab C; setelah simpulan diuji, subbab E meninjau keterbatasan yang mungkin membuat simpulan model tidak memadai bagi cerita nyata.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah mengafirmasi konsekuen, yaitu menyimpulkan $P$ dari $P\to Q$ dan $Q$, tanpa premis yang menjamin arah balik.</p>
</details>
<details>
<summary><h3>E. Refleksi batas model proposisional pada soal cerita nyata</h3></summary>
<p><strong>Brief:</strong> Soal cerita sering memuat ketidakpastian, konteks, perubahan waktu, dan makna kewajiban yang tidak tertangkap oleh nilai benar-salah sederhana. Refleksi ini membantu pembaca menggunakan model sebagai alat analisis terbatas, bukan sebagai pengganti seluruh penafsiran bahasa.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyebutkan sedikitnya dua batas model proposisional dan menjelaskan bagaimana batas tersebut memengaruhi simpulan pada satu cerita bersyarat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kalimat yang sama dapat ditafsirkan berbeda menurut konteks, terutama kata “jika”, “kecuali”, “hanya jika”, dan “kecuali apabila”; penetapan simbol harus menyatakan tafsir yang dipakai.</li>
<li>Implikasi material tidak merepresentasikan dengan sendirinya sebab-akibat, kebiasaan, relevansi, kemungkinan, atau hubungan waktu antara syarat dan akibat.</li>
<li>Model proposisional tidak mengungkap struktur subjek dan objek di dalam satu klausa. Pernyataan “setiap siswa yang hadir membawa kartu” memerlukan cakupan kuantor jika hendak dianalisis secara rinci.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Batas model adalah aspek makna atau informasi cerita yang tidak direpresentasikan oleh variabel dan konektif yang dipilih. Jika klausa $p$ menggabungkan beberapa kondisi atau berubah menurut waktu, simbol tunggal dapat menyembunyikan perbedaan yang diperlukan bagi simpulan.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah evaluasi, tanyakan apakah arti setiap proposisi stabil, apakah ada konteks atau waktu yang terlewat, dan apakah pembacaan material cocok dengan tujuan cerita. Bila tidak, nyatakan asumsi secara terbuka atau pilih kerangka yang lebih sesuai; jangan mengubah tabel kebenaran untuk menutupi ketidakjelasan bahasa.</p>
<h4>Contoh &amp; latihan</h4><p>Kalimat “Jika jalan basah, hujan turun” mungkin dimaksudkan sebagai dugaan sebab, tetapi jalan dapat basah karena penyiraman; implikasi proposisional saja tidak menerangkan penyebabnya. Latihan: sebutkan dua informasi konteks yang perlu ditambahkan agar aturan parkir “jika izin aktif, kendaraan boleh masuk” dapat dinilai dalam kasus izin kedaluwarsa atau sistem gerbang gagal.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya mengenali keterbatasan dan tidak mengembangkan logika modal, temporal, deontik, atau semantik kondisional; pengantar perdebatan kondisional indikatif dapat dibaca pada Edgington (2020), sedangkan kerangka logika komputasi dibahas oleh Huth dan Ryan (2004).</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah kemampuan mengevaluasi dan membatasi simpulan pada subbab A–D; pemahaman batas ini menyiapkan pembaca untuk mempelajari logika predikat atau logika modal pada materi lanjutan.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah memperlakukan implikasi material sebagai penjelasan kausal atau janji bahwa akibat akan terjadi setiap kali syarat tampak terpenuhi dalam kehidupan nyata.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus jaminan produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan dan pemodelan logis atas klausul garansi tertulis melalui contoh hipotetis; pembahasan tidak menentukan hak hukum konsumen. Fokusnya ialah membedakan syarat, pengecualian, dan kesimpulan yang benar-benar didukung oleh informasi yang tersedia.</p>
<details>
<summary><h3>A. Membaca klausul syarat dan pengecualian garansi tertulis</h3></summary>
<p><strong>Brief:</strong> Pembaca memecah klausul garansi menjadi unsur yang dapat diperiksa, bukan langsung menyimpulkan bahwa setiap kerusakan ditanggung atau ditolak. Perhatikan siapa yang berjanji, produk yang dicakup, jangka waktu, jenis kerusakan, bukti yang diminta, dan pengecualian yang dinyatakan secara eksplisit.</p>
<h4>Tujuan</h4><p>Setelah subbab ini, pembaca dapat menandai sekurang-kurangnya empat unsur klausul garansi dan membedakan syarat cakupan dari pengecualian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi subjek garansi, misalnya produsen atau penjual, serta objek dan masa berlakunya.</li>
<li>Pisahkan kondisi yang harus dipenuhi untuk memperoleh layanan dari keadaan yang secara eksplisit dikecualikan.</li>
<li>Catat istilah yang belum terukur, seperti “pemakaian wajar”, dan jangan menafsirkannya sebagai fakta yang sudah terbukti.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Klausul adalah pernyataan atau rangkaian pernyataan yang menetapkan cakupan, syarat, dan pengecualian jaminan. Misalkan $W$ berarti “produk masih dalam masa garansi”, $D$ berarti “kerusakan termasuk jenis yang ditanggung”, dan $E$ berarti “kerusakan timbul dari sebab yang dikecualikan”.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca teks dari awal hingga akhir, lalu susun daftar fakta, syarat, dan pengecualian secara terpisah. Bentuk awal cakupan dapat ditulis $W \land D \land \neg E$; bentuk ini hanya model sementara dan harus disesuaikan dengan kata-kata klausul, bukan dianggap sebagai aturan hukum universal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: kartu garansi menyatakan kerusakan komponen ditanggung selama 12 bulan, kecuali kerusakan akibat cairan. Tandai masa, jenis kerusakan, dan pengecualian; latihan: dari klausul pilihan dalam bahan ajar, temukan satu syarat yang dapat dibuktikan dan satu istilah yang masih memerlukan penjelasan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menafsirkan keberlakuan hukum suatu klausul; pembahasan penalaran kondisional dapat dibandingkan dengan <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Pemecahan klausul menjadi fakta dan syarat menjadi prasyarat untuk pemodelan proposisional pada subbab B dan pengujian kasus pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menganggap penyebutan satu syarat sebagai bukti bahwa semua syarat lain telah terpenuhi.</p>
</details>
<details>
<summary><h3>B. Merumuskan klaim garansi sebagai implikasi dan biimplikasi</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerjemahkan kalimat garansi ke bentuk simbolik dengan menjaga arah hubungan antarkondisi. Simbol membantu menguji kesimpulan, tetapi tidak menggantikan pemeriksaan makna bahasa dan konteks klausul.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah satu klausul bersyarat menjadi implikasi dan menjelaskan mengapa implikasi itu tidak otomatis setara dengan biimplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bedakan anteseden, yaitu syarat pada bagian “jika”, dari konsekuen pada bagian “maka”.</li>
<li>Maknai implikasi $p \to q$ sebagai “jika $p$, maka $q$”; implikasi hanya salah ketika $p$ benar dan $q$ salah.</li>
<li>Gunakan biimplikasi $p \leftrightarrow q$ hanya apabila kedua arah hubungan memang dinyatakan atau dapat dibenarkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $p$ berarti “semua syarat klaim yang tercantum terpenuhi” dan $q$ berarti “klaim memenuhi kriteria garansi menurut klausul yang dimodelkan”. Implikasi $p \to q$ menyatakan kecukupan $p$ bagi $q$, sedangkan $p \leftrightarrow q$ setara dengan $(p \to q) \land (q \to p)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan makna setiap proposisi, pertahankan urutan “jika ... maka ...”, kemudian uji arah balik secara terpisah. Contohnya, kalimat “jika syarat terpenuhi, klaim diproses” memberi $p \to q$, tetapi belum menyatakan $q \to p$ ataupun bahwa pemrosesan pasti berakhir dengan penggantian produk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: “Jika formulir dan bukti pembelian lengkap, pemeriksaan klaim dapat dimulai” dimodelkan $p \to q$. Latihan: tuliskan proposisi untuk “klaim disetujui hanya jika produk masih dalam masa garansi”, lalu jelaskan arah implikasinya.</p>
<h4>Batas Cakupan</h4><p>Model ini menyederhanakan bahasa alami dan tidak membahas semua tafsir kondisional; rujukan pengantar logika dapat dilihat pada <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Subbab A menyediakan unsur klausul yang akan menjadi proposisi, sedangkan subbab C memakai tabel kebenaran dan fakta kasus untuk menguji modelnya.</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah membalik $p \to q$ menjadi $q \to p$ tanpa dasar, seolah-olah syarat yang cukup pasti juga merupakan syarat yang perlu.</p>
</details>
<details>
<summary><h3>C. Menguji empat skenario klaim konsumen (termasuk anteseden salah)</h3></summary>
<p><strong>Brief:</strong> Empat skenario berikut menguji konsistensi penalaran menggunakan satu model yang sama. Untuk tujuan latihan, tetapkan $p$ sebagai “syarat garansi terpenuhi” dan $q$ sebagai “klaim disetujui menurut aturan hipotetis”; klausa utama ialah $p \to q$.</p>
<h4>Tujuan</h4><p>Pembaca dapat menilai empat kombinasi nilai kebenaran $p$ dan $q$ serta mengenali bahwa anteseden salah tidak membuktikan konsekuen benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kasus 1: $p$ benar dan $q$ benar; implikasi konsisten dengan hasil ini.</li>
<li>Kasus 2: $p$ benar dan $q$ salah; implikasi dilanggar dalam model, sehingga perlu diperiksa apakah ada syarat terlewat atau keputusan bertentangan dengan aturan.</li>
<li>Kasus 3: $p$ salah dan $q$ benar; implikasi tetap benar secara material, tetapi kasus ini tidak membuktikan bahwa syarat tidak diperlukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Anteseden adalah proposisi di sebelah kiri tanda panah pada $p \to q$, sedangkan konsekuen berada di sebelah kanan. Dalam tabel kebenaran implikasi material, hanya kombinasi $p$ benar dan $q$ salah yang menghasilkan nilai salah.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat bukti untuk $p$ dan hasil keputusan untuk $q$, lalu cocokkan dengan empat baris tabel kebenaran. Jangan menyimpulkan $q$ hanya dari $\neg p$, dan jangan menyimpulkan $\neg p$ hanya dari $\neg q$ tanpa bentuk argumen serta premis tambahan yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: produk masih dalam masa garansi, kerusakan tercakup, dan tidak ditemukan pengecualian; jika klaim tetap ditolak, kasusnya menyerupai $p$ benar, $q$ salah dan alasan penolakan perlu ditelaah. Latihan: buat satu kasus $p$ salah, $q$ benar, lalu jelaskan mengapa nilai implikasinya tidak membuktikan bahwa syarat $p$ tidak relevan.</p>
<h4>Batas Cakupan</h4><p>Empat baris ini menguji logika proposisional dasar, bukan menilai bukti faktual atau menentukan keputusan hukum; pembahasan kondisional bahasa alami dapat dibandingkan dengan <a href="https://plato.stanford.edu/entries/conditionals/">Edgington (2020)</a>.</p>
<h4>Keterkaitan</h4><p>Subbab B menetapkan simbol dan arah implikasi, sementara subbab D menggunakan hasil pengujian untuk merumuskan keputusan yang beralasan.</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa implikasi salah pada semua kasus dengan anteseden salah; kekeliruan itu bertentangan dengan tabel kebenaran material yang digunakan di sini.</p>
</details>
<details>
<summary><h3>D. Menyusun keputusan klaim yang sah secara logis</h3></summary>
<p><strong>Brief:</strong> Keputusan yang sah secara logis menghubungkan klausul, fakta yang didukung bukti, dan kesimpulan tanpa melompati langkah. Bedakan keputusan pemeriksaan administratif, seperti meminta dokumen tambahan, dari kesimpulan substantif tentang cakupan garansi.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyusun argumen klaim dengan premis yang dinyatakan, bukti yang relevan, dan kesimpulan yang mengikuti bentuk inferensi valid.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan premis aturan secara akurat, misalnya $p \to q$, dan nyatakan fakta kasus secara terpisah.</li>
<li>Gunakan modus ponens: dari $p \to q$ dan $p$, simpulkan $q$; periksa bahwa fakta $p$ benar-benar didukung bukti.</li>
<li>Untuk menolak melalui modus tollens, diperlukan $p \to q$ dan $\neg q$ agar dapat disimpulkan $\neg p$; kesimpulan ini bergantung pada ketepatan aturan dan makna proposisi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Argumen valid adalah argumen yang tidak mungkin memiliki semua premis benar sekaligus kesimpulan salah. Bentuk modus ponens ialah $p \to q,\ p \therefore q$, sedangkan modus tollens ialah $p \to q,\ \neg q \therefore \neg p$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis aturan, bukti untuk setiap fakta, dan kesimpulan dalam tiga bagian; tandai fakta yang belum diketahui sebagai belum terverifikasi, bukan sebagai salah. Jika klausul memuat pengecualian, modelkan syarat lengkapnya sebelum menarik kesimpulan, misalnya $(W \land D \land \neg E) \to q$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: aturan menyatakan bahwa klaim dengan bukti pembelian dan kerusakan tercakup dapat diterima untuk pemeriksaan; dokumen lengkap dan jenis kerusakan terkonfirmasi mendukung langkah pemeriksaan, tetapi belum membuktikan bahwa semua prosedur lain telah selesai. Latihan: tulis premis dan kesimpulan untuk kasus ketika aturan berlaku, tetapi satu syarat belum terverifikasi; tentukan apakah keputusan yang tepat adalah menerima, menolak, atau meminta verifikasi lanjutan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menilai validitas bentuk argumen, bukan kebenaran faktual premis atau kewenangan pengambil keputusan; bentuk pembuktian dan inferensi dibahas dalam <a href="http://staff.ustc.edu.cn/~huangwc/book/LogicInCS.pdf">Huth dan Ryan (2004)</a>.</p>
<h4>Keterkaitan</h4><p>Pengujian skenario pada subbab C menghasilkan bahan evaluasi, sedangkan subbab E merangkum pemeriksaan bahasa dan konsistensi sebelum keputusan disampaikan.</p>
<h4>Kesalahan umum</h4><p>Kekeliruan afirmasi konsekuen terjadi saat $p \to q$ dan $q$ dipakai untuk menyimpulkan $p$ tanpa premis tambahan.</p>
</details>
<details>
<summary><h3>E. Ringkasan audit klausul garansi agar bebas ambiguitas</h3></summary>
<p><strong>Brief:</strong> Audit ringkas memastikan istilah dan arah syarat dalam klausul cukup jelas untuk dimodelkan dan diuji. “Bebas ambiguitas” di sini berarti sasaran penyuntingan bahasa, bukan jaminan bahwa setiap sengketa atau tafsir telah tertutup.</p>
<h4>Tujuan</h4><p>Pembaca dapat menerapkan daftar periksa sedikitnya lima unsur untuk menemukan bagian klausul yang perlu diperjelas atau dikonfirmasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pastikan produk, pihak yang memberi garansi, tanggal mulai, lama perlindungan, dan cara menghitung masa berlaku disebut jelas.</li>
<li>Tentukan jenis kerusakan yang dicakup, bukti yang diminta, saluran pengajuan, dan tahapan penanganan klaim.</li>
<li>Uraikan pengecualian dengan istilah yang dapat diperiksa; hindari kata umum tanpa definisi atau contoh batas penerapannya.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Audit klausul adalah pemeriksaan sistematis terhadap kejelasan proposisi, hubungan syarat, dan batas cakupan. Untuk daftar periksa, gunakan $W$ (masa berlaku), $D$ (jenis kerusakan tercakup), $E$ (pengecualian berlaku), dan $B$ (bukti lengkap), lalu pastikan tiap simbol mempunyai arti yang tidak tumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca kembali setiap “jika”, “hanya jika”, “kecuali”, dan “dan/atau”; tulis proposisi serta arah implikasinya, kemudian uji dengan satu contoh yang memenuhi syarat dan satu yang terkena pengecualian. Jika dua pembaca dapat memberi nilai berbeda pada fakta yang sama karena istilah tidak terukur, tandai klausul untuk klarifikasi, bukan memilih tafsir tanpa dasar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: ganti frasa “kerusakan akibat penggunaan tidak semestinya” dengan kriteria yang lebih terukur dan prosedur pemeriksaannya, jika memang sesuai kebijakan penerbit garansi. Latihan: audit satu klausul pendek dan laporkan lima unsur yang jelas, satu istilah ambigu, serta pertanyaan klarifikasi yang netral.</p>
<h4>Batas Cakupan</h4><p>Daftar periksa ini merupakan alat belajar logika dan penyuntingan, bukan pendapat hukum atau pengganti pemeriksaan oleh pihak yang berwenang; prinsip pemodelan dan evaluasi argumen dapat ditinjau kembali pada Rosen (2019) dan <a href="users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum pembacaan klausul, pemodelan kondisional, pengujian empat skenario, dan penyusunan keputusan agar dapat diterapkan sebagai satu alur audit.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang harus dihindari ialah menganggap kata “hanya jika” setara dengan “jika dan hanya jika”, padahal yang pertama menyatakan satu arah implikasi.</p>
</details>
</details>