<h1>Bahasa dan Penulisan Bukti Matematis</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Buku ini berfokus pada bahasa, struktur, notasi, urutan langkah, justifikasi eksplisit, keterbacaan, dan telaah sejawat dalam penulisan bukti matematis. Metode pembuktian langsung dan kontraposisi dibahas pada Buku 15, pembuktian kontradiksi pada Buku 16, contoh penyangkal, analisis kasus, dan bukti konstruktif pada Buku 17, induksi matematis pada Buku 18 dan Buku 19, serta dasar logika proposisional dan predikat pada Rumpun 01 dan Rumpun 02.</p>

<p><strong>Posisi dalam Rumpun 03. Pembuktian Matematis:</strong> Buku 14 merupakan pintu masuk bagi seluruh teknik pembuktian pada Buku 15 hingga Buku 19. Pembaca yang menguasai tata cara merumuskan klaim, membuka definisi, memperkenalkan variabel, menyambung langkah secara deduktif, dan menulis alasan tiap langkah siap menerapkan berbagai strategi bukti secara tertib.</p>

<details>
<summary><h2>Bab 1: Hakikat Bukti Matematis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bukti sebagai argumen yang menghubungkan asumsi dan definisi dengan kesimpulan melalui alasan yang dapat diperiksa. Fokusnya adalah memahami serta menulis bukti pendek, bukan mempelajari seluruh metode pembuktian.</p>

<details>
<summary><h3>A. Bukti sebagai argumen deduktif yang sahih</h3></summary>

<p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Setelah mempelajari subbab ini, pembaca dapat menjelaskan arti bukti deduktif dan membedakan langkah yang beralasan dari pernyataan yang hanya terdengar meyakinkan. Pembaca juga dapat memeriksa apakah kesimpulan memang mengikuti premisnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bukti terdiri atas klaim-klaim yang tersusun dan didukung alasan.</li>
<li>Kesahihan bergantung pada hubungan logis antarlangkah, bukan pada banyaknya contoh.</li>
<li>Definisi dan hasil terdahulu menjadi dasar yang perlu dinyatakan dengan tepat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Argumen deduktif adalah rangkaian pernyataan yang berangkat dari premis dan menggunakan aturan penalaran yang sah untuk mencapai kesimpulan. Argumen sahih apabila tidak mungkin premis-premisnya benar sementara kesimpulannya salah. Jika premis ditulis $P_1,\ldots,P_n$ dan kesimpulan $Q$, bentuk hubungannya dinyatakan $\{P_1,\ldots,P_n\}\models Q$. Bukti matematis menguraikan hubungan tersebut dengan bahasa, definisi, dan hasil yang diizinkan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menilai sebuah argumen: (1) tandai premis dan klaim akhir; (2) periksa alasan untuk setiap langkah; (3) pastikan alasan itu berlaku pada objek yang sedang dibahas; (4) pastikan kesimpulan benar-benar mengikuti langkah sebelumnya. Kalimat “jelas” atau “terbukti” bukan alasan pengganti.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $n$ bilangan bulat genap. Berdasarkan definisi, ada $k\in\mathbb Z$ sehingga $n=2k$. Maka $n^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb Z$, definisi genap menyatakan bahwa $n^2$ genap. Kesimpulan diperoleh dari definisi dan kesamaan yang sah.</li>
<li><strong>Latihan 1:</strong> Apakah “$4$ genap karena $2$ dan $4$ sama-sama bilangan genap” merupakan bukti bahwa $4$ genap? <strong>Kunci:</strong> Kesimpulannya benar, tetapi alasan itu belum membuktikan klaim; kesamaan sifat dua bilangan tidak menjelaskan mengapa $4$ genap. Gunakan $4=2\cdot2$ dan definisi bilangan genap.</li>
<li><strong>Latihan 2:</strong> Identifikasi premis dan kesimpulan: “Jika $m$ kelipatan $6$, maka $m$ kelipatan $3$.” <strong>Kunci:</strong> Premisnya $m=6k$ untuk suatu $k\in\mathbb Z$; kesimpulannya $m=3(2k)$, sehingga $m$ kelipatan $3$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas standar umum kesahihan argumen. Penyusunan bukti dengan metode langsung atau kontraposisi dibahas dalam Buku 15; kontradiksi dalam Buku 16; penyangkal, kasus, dan konstruktif dalam Buku 17; induksi dalam Buku 18–19. Pengembangan logika formal proposisional dan predikat berada pada Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Gagasan premis, kesimpulan, serta pemeriksaan alasan menjadi dasar untuk menghubungkan klaim dalam subbab B dan membaca bukti pada subbab E. Pembahasan sejalan dengan pengantar pembuktian dan pernyataan matematis dalam Hammack, R. (2018), <em>Book of Proof</em>, Bab 1–4; Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Hammack, R. (2018), Book of Proof, Bab 1–4; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menganggap klaim benar sebagai bukti bagi dirinya sendiri; perbaikannya adalah menuliskan alasan dari definisi atau hasil yang diketahui. Kesalahan kedua ialah melompati hubungan antara dua baris; tambahkan penjelasan yang menyatakan aturan atau definisi yang dipakai.</p>

<p><strong>Catatan:</strong> Penilaian bukti menitikberatkan keterlacakan alasan, bukan gaya bahasa yang rumit.</p>

</details>

<details>
<summary><h3>B. Menghubungkan premis menuju klaim akhir</h3></summary>

<p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi premis dan klaim akhir suatu pernyataan serta menyusun jembatan berupa definisi atau fakta yang relevan. Pembaca dapat menjelaskan alasan bagi setiap langkah utama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Premis menunjukkan apa yang boleh digunakan dalam argumen.</li>
<li>Definisi menerjemahkan istilah matematika menjadi bentuk yang dapat diolah.</li>
<li>Kalimat penutup harus menyatakan klaim yang diminta, bukan klaim yang sekadar berkaitan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Premis adalah asumsi yang diterima selama pembuktian, sedangkan klaim akhir adalah pernyataan yang hendak diturunkan. Untuk pernyataan “jika $P$, maka $Q$”, tugas argumen ialah menunjukkan bahwa dari $P$ dapat diperoleh $Q$. Misalnya, “$a$ kelipatan $b$” berarti ada $k\in\mathbb Z$ sehingga $a=bk$; bentuk definisi ini menjadi jembatan menuju kesimpulan tentang kelipatan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan kerja berikut: (1) salin klaim yang harus dibuktikan; (2) tandai syarat yang diberikan; (3) uraikan istilah penting dengan definisinya; (4) cari fakta yang mengubah bentuk premis menjadi bentuk klaim; (5) tulis simpulan dengan istilah yang sama seperti target. Urutan ini merupakan alat perencanaan umum, bukan metode bukti tersendiri.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Buktikan bahwa jumlah dua kelipatan $5$ merupakan kelipatan $5$. Misalkan $a$ dan $b$ kelipatan $5$. Berdasarkan definisi, terdapat $r,s\in\mathbb Z$ sehingga $a=5r$ dan $b=5s$. Maka $a+b=5r+5s=5(r+s)$. Karena $r+s\in\mathbb Z$, definisi kelipatan $5$ menunjukkan bahwa $a+b$ kelipatan $5$. Jembatannya ialah pemfaktoran dan sifat tertutup bilangan bulat terhadap penjumlahan.</li>
<li><strong>Latihan 1:</strong> Jika $a=4r$ dan $b=4s$ untuk bilangan bulat $r,s$, tulis alasan bahwa $a+b$ kelipatan $4$. <strong>Kunci:</strong> $a+b=4r+4s=4(r+s)$. Karena $r+s\in\mathbb Z$, menurut definisi kelipatan, $a+b$ kelipatan $4$.</li>
<li><strong>Latihan 2:</strong> Lengkapi jembatan: $x=7k$ dengan $k\in\mathbb Z$; tunjukkan $x$ kelipatan $7$. <strong>Kunci:</strong> Definisi kelipatan $7$ menyatakan bilangan berbentuk $7$ kali suatu bilangan bulat. Karena $x=7k$ dan $k\in\mathbb Z$, maka $x$ kelipatan $7$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Perhatian subbab ini adalah alur premis menuju target, bukan pemilihan metode pembuktian. Teknik langsung dan kontraposisi dibahas dalam Buku 15, sedangkan pembahasan formal tentang implikasi dan kuantor termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Kebiasaan membuat jembatan definisional akan dipakai dalam contoh bilangan bulat pada subbab C dan saat merancang bukti tiga baris pada subbab F. Untuk pembahasan penguraian pernyataan dan perancangan bukti, lihat Hammack, R. (2018), <em>Book of Proof</em>, Bab 1–4; Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Hammack, R. (2018), Book of Proof, Bab 1–4; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah langsung mengulang target sebagai alasan, misalnya “jumlahnya kelipatan karena merupakan kelipatan.” Perbaikannya adalah menuliskan bentuk $a=5r$ dan $b=5s$, lalu menunjukkan bagaimana bentuk tersebut menghasilkan $5(r+s)$.</p>

<p><strong>Catatan:</strong> Pembaca sebaiknya dapat menunjuk fungsi setiap baris sebelum menilai bukti sudah lengkap.</p>

</details>

<details>
<summary><h3>C. Contoh bukti mini pada sifat bilangan bulat</h3></summary>

<p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Pembaca dapat menerjemahkan istilah dasar bilangan bulat ke bentuk aljabar dan menurunkan kesimpulan sederhana dari bentuk itu. Pembaca juga dapat menyebutkan sifat bilangan bulat yang digunakan dalam setiap contoh.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bilangan genap berbentuk $2k$ dan bilangan ganjil berbentuk $2k+1$, dengan $k\in\mathbb Z$.</li>
<li>Bentuk definisi membuat sifat yang akan dibuktikan terlihat secara aljabar.</li>
<li>Keanggotaan hasil operasi dalam $\mathbb Z$ perlu diperiksa saat memakai definisi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan bulat $n$ disebut genap jika terdapat $k\in\mathbb Z$ sehingga $n=2k$, dan disebut ganjil jika terdapat $k\in\mathbb Z$ sehingga $n=2k+1$. Bilangan $a$ disebut kelipatan $d$ jika $a=dk$ untuk suatu $k\in\mathbb Z$. Simbol $\mathbb Z$ menyatakan himpunan bilangan bulat. Dalam bukti, variabel saksi seperti $k$ harus dinyatakan sebagai bilangan bulat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk sifat sederhana: (1) nyatakan objek yang memenuhi premis; (2) tulis bentuknya menurut definisi; (3) lakukan operasi aljabar yang diperlukan; (4) nyatakan bahwa parameter baru masih bilangan bulat; (5) cocokkan hasil dengan definisi klaim akhir. Contohnya, jumlah dua bilangan genap berbentuk $2r+2s=2(r+s)$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Buktikan bahwa hasil kali bilangan genap dan bilangan bulat adalah genap. Misalkan $a$ genap dan $b\in\mathbb Z$. Ada $k\in\mathbb Z$ sehingga $a=2k$. Maka $ab=(2k)b=2(kb)$. Karena hasil kali dua bilangan bulat $kb$ merupakan bilangan bulat, definisi genap menunjukkan bahwa $ab$ genap.</li>
<li><strong>Latihan 1:</strong> Buktikan bahwa jumlah dua bilangan genap genap. <strong>Kunci:</strong> Misalkan $a=2r$ dan $b=2s$, dengan $r,s\in\mathbb Z$. Maka $a+b=2r+2s=2(r+s)$. Karena $r+s\in\mathbb Z$, jumlah tersebut genap.</li>
<li><strong>Latihan 2:</strong> Jika $n$ ganjil, tunjukkan bahwa $n+2$ ganjil. <strong>Kunci:</strong> Karena $n$ ganjil, ada $k\in\mathbb Z$ sehingga $n=2k+1$. Maka $n+2=2k+3=2(k+1)+1$. Karena $k+1\in\mathbb Z$, menurut definisi, $n+2$ ganjil.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada penggunaan definisi dan sifat dasar operasi bilangan bulat. Subbab ini tidak membahas pembuktian dengan kontradiksi, pembagian kasus, induksi, atau pembuktian ketunggalan; topik tersebut termasuk Buku 16–19 sesuai cakupannya.</p>

<h4>Keterkaitan</h4>
<p>Contoh aljabar ini menerapkan hubungan premis dan target dari subbab B, lalu menjadi bahan untuk membaca struktur bukti pada subbab E. Sifat bilangan bulat dipakai sebagai ilustrasi bahasa bukti, sejalan dengan Hammack, R. (2018), <em>Book of Proof</em>, Bab 1–4; Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Hammack, R. (2018), Book of Proof, Bab 1–4; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menulis $a=2k$ tanpa menyatakan $k\in\mathbb Z$, sehingga penggunaan definisi tidak lengkap. Kesalahan lain ialah menyimpulkan bentuk $2q$ genap tanpa memastikan $q$ bilangan bulat; nyatakan keutuhan parameter itu secara jelas.</p>

<p><strong>Catatan:</strong> Contoh sengaja memakai definisi elementer agar perhatian tertuju pada susunan alasan.</p>

</details>

<details>
<summary><h3>D. Perbedaan bukti, contoh uji, dan intuisi visual</h3></summary>

<p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Pembaca dapat menggolongkan suatu alasan sebagai bukti, contoh uji, atau intuisi visual serta menjelaskan keterbatasannya. Pembaca dapat menyebutkan informasi tambahan yang dibutuhkan sebelum suatu ilustrasi mendukung kesimpulan umum.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Satu contoh yang memenuhi sifat hanya menunjukkan sifat pada objek tersebut.</li>
<li>Contoh penyangkal dapat menggugurkan klaim yang menyatakan sesuatu berlaku untuk semua objek.</li>
<li>Gambar dan pola visual membantu menemukan ide, tetapi perlu dihubungkan dengan alasan umum.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bukti adalah argumen yang membenarkan klaim sesuai cakupan asumsi. Contoh uji ialah pemeriksaan klaim pada satu atau beberapa objek tertentu; hasilnya tidak dengan sendirinya mencakup semua objek. Untuk klaim universal $\forall x\in S,\ P(x)$, satu objek $a\in S$ dengan $P(a)$ benar tidak membuktikan klaim, sedangkan satu contoh dengan $P(a)$ salah cukup menunjukkan klaim universal itu salah. Intuisi visual adalah dukungan pemahaman yang bersumber dari gambar atau pola, bukan otomatis argumen lengkap.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Saat menilai dukungan bagi klaim: (1) periksa apakah klaim berlaku untuk satu objek atau semua objek; (2) tentukan apakah alasan mencakup seluruh cakupan tersebut; (3) gunakan contoh untuk menguji dugaan; (4) cari alasan yang menjelaskan kasus umum; (5) bila gambar dipakai, nyatakan hubungan matematis yang diwakilinya. Contoh uji berguna untuk menemukan kesalahan, bukan menggantikan bukti umum.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim “setiap bilangan ganjil lebih besar dari $5$” salah, sebab $3$ adalah bilangan ganjil dan $3\not>5$. Ini merupakan contoh penyangkal terhadap klaim universal. Sebaliknya, memeriksa $7$, $9$, dan $11$ tidak membuktikan bahwa semua bilangan ganjil lebih besar dari $5$.</li>
<li><strong>Latihan 1:</strong> Apakah pengujian $2^2=4$ dan $3^2=9$ membuktikan bahwa kuadrat bilangan bulat selalu tidak negatif? <strong>Kunci:</strong> Tidak. Pengujian itu memeriksa dua kasus saja. Untuk alasan umum, gunakan bahwa untuk setiap $n\in\mathbb Z$, $n^2=n\cdot n\geq0$ berdasarkan sifat urutan bilangan real.</li>
<li><strong>Latihan 2:</strong> Sebuah gambar menunjukkan tiga segitiga yang jumlah sudutnya $180^\circ$. Apakah gambar itu membuktikan sifat tersebut untuk semua segitiga? <strong>Kunci:</strong> Tidak dengan sendirinya; gambar menampilkan beberapa bentuk tertentu. Untuk bukti umum diperlukan alasan geometris yang berlaku bagi segitiga sembarang, beserta asumsi geometri yang digunakan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini menjelaskan peran contoh dan gambar dalam membaca bukti, bukan mengajarkan metode khusus untuk membuktikan klaim atau membuat penyangkal secara sistematis. Pembahasan penyangkal dan pembagian kasus lebih lanjut termasuk Buku 17; metode lain dibatasi pada Buku 15–19, sementara logika formal pada Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Pembedaan ini membantu pembaca mengevaluasi contoh bilangan bulat pada subbab C dan menemukan celah dalam bukti pendek pada subbab E. Pembahasan tentang contoh, dugaan, dan standar pembenaran terkait dengan Hammack, R. (2018), <em>Book of Proof</em>, Bab 1–4; Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Hammack, R. (2018), Book of Proof, Bab 1–4; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menganggap banyak contoh sebagai bukti universal; perbaikannya adalah mencari alasan yang mencakup setiap objek. Kesalahan kedua ialah memperlakukan gambar berskala sebagai kebenaran pasti; nyatakan asumsi dan hubungan geometris yang mendukung kesimpulan.</p>

<p><strong>Catatan:</strong> Contoh tetap bernilai sebagai alat eksplorasi meskipun belum menjadi bukti.</p>

</details>

<details>
<summary><h3>E. Membaca struktur bukti pendek</h3></summary>

<p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Pembaca dapat memetakan premis, definisi yang dipakai, langkah perantara, dan kesimpulan dalam bukti pendek. Pembaca dapat menemukan baris yang belum memiliki alasan atau yang tidak mendukung target.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kalimat pembuka biasanya menetapkan objek dan asumsi yang digunakan.</li>
<li>Langkah perantara mengubah informasi awal menjadi bentuk yang mendukung target.</li>
<li>Kalimat akhir menghubungkan hasil perantara dengan definisi atau klaim yang diminta.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Struktur bukti adalah susunan fungsi pernyataan dalam suatu argumen: asumsi, pengembangan, dan simpulan. Untuk menelaahnya, beri label $P$ pada premis, $R_1,\ldots,R_m$ pada hasil perantara, dan $Q$ pada klaim akhir. Urutan yang baik menunjukkan alasan sehingga $P$ mendukung $R_1$, rangkaian hasil mendukung langkah berikutnya, dan akhirnya diperoleh $Q$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bacalah bukti dengan langkah: (1) garis bawahi target; (2) lingkari asumsi; (3) tandai istilah yang bergantung pada definisi; (4) tulis alasan di samping setiap persamaan atau simpulan; (5) periksa bahwa objek dan variabel tidak berubah makna; (6) bandingkan kalimat akhir dengan target. Jika satu baris tak dapat dijustifikasi, bukti perlu diperbaiki atau diperjelas.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> “Misalkan $n$ genap. Maka $n=2k$ untuk suatu $k\in\mathbb Z$. Jadi $3n=6k=2(3k)$. Karena $3k\in\mathbb Z$, $3n$ genap.” Strukturnya: asumsi genap; definisi memberi $n=2k$; manipulasi aljabar memberi bentuk $2(3k)$; keutuhan $3k$ memungkinkan penerapan definisi genap sebagai simpulan.</li>
<li><strong>Latihan 1:</strong> Pada bukti di atas, baris mana yang menggunakan definisi bilangan genap? <strong>Kunci:</strong> Baris $n=2k$ menggunakan definisi pada asumsi; simpulan bahwa $3n$ genap menggunakan definisi lagi setelah ditunjukkan $3n=2(3k)$ dan $3k\in\mathbb Z$.</li>
<li><strong>Latihan 2:</strong> Nilai celah pada kalimat: “$a=5r$ dan $b=5s$, maka $a+b$ kelipatan $5$.” <strong>Kunci:</strong> Kesimpulan benar, tetapi alasan antara belum ditampilkan. Lengkapi dengan $a+b=5r+5s=5(r+s)$ dan nyatakan $r+s\in\mathbb Z$; barulah definisi kelipatan $5$ dapat diterapkan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengajarkan cara menelaah struktur argumen pendek, bukan cara menguasai bentuk bukti khusus. Pembuktian langsung dan kontraposisi termasuk Buku 15, kontradiksi Buku 16, penyangkal atau kasus Buku 17, dan induksi Buku 18–19.</p>

<h4>Keterkaitan</h4>
<p>Kemampuan membaca struktur menjadi landasan penulisan mandiri pada subbab F dan membantu menerapkan ukuran kesahihan dari subbab A. Penelaahan susunan bukti selaras dengan pembahasan argumen dan bukti dalam Hammack, R. (2018), <em>Book of Proof</em>, Bab 1–4; Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Hammack, R. (2018), Book of Proof, Bab 1–4; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca sering menerima persamaan tanpa memeriksa apakah perubahan aljabarnya sah; perbaikannya adalah menguji setiap kesetaraan. Kesalahan lain ialah menganggap bukti lengkap karena kalimat akhirnya cocok dengan target; periksa juga apakah semua langkah sebelumnya beralasan.</p>

<p><strong>Catatan:</strong> Menuliskan fungsi tiap baris merupakan cara praktis untuk menemukan bagian yang perlu diperjelas.</p>

</details>

<details>
<summary><h3>F. Menulis bukti pendek tiga baris dan memeriksa alasannya</h3></summary>

<p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Pembaca dapat menulis bukti sederhana dengan asumsi, langkah yang mengolah definisi, dan kesimpulan. Pembaca dapat mengaudit bukti sendiri dengan memastikan tiap baris memiliki fungsi dan alasan yang memadai.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Baris pertama menetapkan objek serta asumsi yang sesuai dengan klaim.</li>
<li>Baris kedua memperlihatkan perubahan atau perhitungan yang relevan.</li>
<li>Baris terakhir menarik simpulan dan menyebutkan alasan yang mengesahkannya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bukti pendek adalah argumen tertulis yang cukup lengkap untuk ditelusuri, meskipun singkat. Skema kerja yang dapat dipakai ialah “asumsi; bentuk menurut definisi dan olah; simpulan menurut definisi.” Skema ini bukan aturan jumlah kalimat yang kaku. Misalnya, untuk membuktikan bahwa $n+2$ genap ketika $n$ genap, bentuk $n=2k$ menghasilkan $n+2=2(k+1)$ dengan $k+1\in\mathbb Z$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun dan periksa bukti dengan langkah: (1) tulis ulang target dalam bentuk yang tepat; (2) tetapkan objek yang memenuhi premis; (3) gunakan definisi untuk memperoleh bentuk aljabar; (4) ubah bentuk tersebut sampai sesuai dengan definisi target; (5) cek bahwa parameter baru tetap berada pada himpunan yang diperlukan; (6) baca ulang untuk memastikan tidak ada klaim tanpa alasan. Tambahkan kalimat bila tiga baris belum cukup.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Buktikan bahwa jika $n$ genap, maka $n+2$ genap. Misalkan $n$ genap, sehingga $n=2k$ untuk suatu $k\in\mathbb Z$. Maka $n+2=2k+2=2(k+1)$, dan $k+1\in\mathbb Z$. Jadi, berdasarkan definisi bilangan genap, $n+2$ genap. Bukti ini terdiri atas asumsi, pengolahan definisi, dan simpulan; pemenggalan kalimatnya dapat disesuaikan.</li>
<li><strong>Latihan 1:</strong> Tulis bukti singkat bahwa jika $n$ genap, maka $n-4$ genap. <strong>Kunci:</strong> Misalkan $n$ genap, sehingga $n=2k$ untuk suatu $k\in\mathbb Z$. Maka $n-4=2k-4=2(k-2)$, dengan $k-2\in\mathbb Z$. Jadi, menurut definisi, $n-4$ genap.</li>
<li><strong>Latihan 2:</strong> Perbaiki bukti “Jika $a,b$ genap, maka $a+b$ genap. Misalkan keduanya genap. Jadi jumlahnya genap.” <strong>Kunci:</strong> Karena $a$ dan $b$ genap, ada $r,s\in\mathbb Z$ sehingga $a=2r$ dan $b=2s$. Maka $a+b=2r+2s=2(r+s)$, dan $r+s\in\mathbb Z$. Berdasarkan definisi genap, $a+b$ genap.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Latihan ini membangun keterampilan menulis argumen pendek dari definisi dan aljabar sederhana. Ia tidak menggantikan pembelajaran metode langsung atau kontraposisi dalam Buku 15, kontradiksi dalam Buku 16, penyangkal/kasus/konstruktif dalam Buku 17, induksi dalam Buku 18–19, atau logika formal pada Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Latihan menulis merangkum gagasan tentang premis dan kesimpulan pada subbab B serta pemeriksaan struktur pada subbab E. Untuk dasar penulisan dan pembacaan bukti, rujuk Hammack, R. (2018), <em>Book of Proof</em>, Bab 1–4; Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Hammack, R. (2018), Book of Proof, Bab 1–4; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang lazim ialah mengejar keringkasan sampai alasan penting hilang, terutama keutuhan parameter seperti $k+1\in\mathbb Z$. Sebaliknya, pengulangan definisi yang tidak membantu dapat dipangkas; pertahankan langkah yang diperlukan untuk menghubungkan asumsi dengan target.</p>

<p><strong>Catatan:</strong> Bukti dianggap ringkas apabila setiap kalimat bekerja dan tidak ada lompatan yang menghalangi pemeriksaan.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Pernyataan, Kalimat Terbuka, dan Klaim Matematis</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca merumuskan klaim dengan domain, istilah, dan kuantor yang jelas. Pembaca juga belajar membedakan pernyataan yang nilai kebenarannya sudah tetap dari kalimat yang masih bergantung pada variabel, serta menyunting klaim agar layak diperiksa dan dibuktikan.</p>

<details>
<summary><h3>A. Merumuskan klaim matematis secara taksa-bebas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyunting klaim informal menjadi kalimat matematis yang menyebutkan domain, syarat, dan kesimpulan secara jelas. Pembaca juga dapat menjelaskan bagaimana definisi istilah yang dipakai menentukan makna klaim.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menetapkan himpunan tempat objek yang dibicarakan berasal, misalnya bilangan bulat $\mathbb{Z}$ atau bilangan asli $\mathbb{N}$.</li>
  <li>Mengganti kata yang tidak terukur seperti “besar”, “dekat”, atau “sering” dengan syarat matematis yang dapat diperiksa.</li>
  <li>Menjelaskan istilah seperti “genap”, “kelipatan”, dan “habis dibagi” melalui definisi yang sesuai.</li>
  <li>Memisahkan syarat dari kesimpulan agar pembaca mengetahui tepatnya apa yang diklaim.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Klaim matematis yang taksa-bebas menyatakan objek yang dibicarakan, domainnya, dan kondisi yang harus dipenuhi. Sebagai contoh, “setiap kelipatan 4 adalah genap” dapat dirumuskan sebagai “untuk setiap $n\in\mathbb{Z}$, jika $4\mid n$, maka $2\mid n$.” Simbol $\mathbb{Z}$ menyatakan himpunan bilangan bulat, sedangkan $a\mid b$ berarti terdapat bilangan bulat $k$ sehingga $b=ak$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan berikut: 1. Tentukan domain objek. 2. Nyatakan syarat yang dikenakan pada objek. 3. Nyatakan kesimpulan yang diklaim. 4. Periksa apakah setiap istilah memiliki arti yang terdefinisi. 5. Uji rumusan itu dengan membaca ulang siapa atau apa yang harus memenuhi klaim tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Tinjau klaim “setiap kelipatan 4 adalah genap.” Rumusan lengkapnya ialah: “Untuk setiap $n\in\mathbb{Z}$, jika $4\mid n$, maka $2\mid n$.” Untuk memeriksa klaim, ambil sembarang $n\in\mathbb{Z}$ dengan $4\mid n$. Berdasarkan definisi pembagian, ada $k\in\mathbb{Z}$ sehingga $n=4k$. Karena $n=2(2k)$ dan $2k\in\mathbb{Z}$, definisi pembagian memberi $2\mid n$. Jadi, klaim tersebut benar.</li>
  <li><strong>Latihan 1:</strong> Sunting klaim “bilangan yang bisa dibagi dua adalah genap” agar domain dan istilahnya jelas. <strong>Kunci:</strong> “Untuk setiap $n\in\mathbb{Z}$, jika terdapat $k\in\mathbb{Z}$ sehingga $n=2k$, maka $n$ disebut genap.” Rumusan ini menetapkan domain sebagai bilangan bulat dan memberi syarat yang mendefinisikan istilah genap.</li>
  <li><strong>Latihan 2:</strong> Ubah klaim “jumlah dua bilangan ganjil selalu genap” menjadi rumusan dengan domain yang jelas, lalu periksa klaimnya. <strong>Kunci:</strong> Rumusannya: “Untuk setiap $a,b\in\mathbb{Z}$, jika $a$ dan $b$ ganjil, maka $a+b$ genap.” Karena $a$ dan $b$ ganjil, terdapat $r,s\in\mathbb{Z}$ sehingga $a=2r+1$ dan $b=2s+1$. Maka $a+b=2(r+s+1)$, dengan $r+s+1\in\mathbb{Z}$, sehingga $a+b$ genap.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas ketepatan bahasa, domain, dan definisi dalam perumusan klaim. Subbab ini tidak mengajarkan metode pembuktian langsung atau kontraposisi yang menjadi materi Buku 15, pembuktian kontradiksi di Buku 16, pembuktian dengan contoh penyangkal, kasus, atau konstruktif di Buku 17, maupun induksi di Buku 18–19; pembahasan formal logika proposisional dan predikat juga berada di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar bagi subbab B, yang membedakan klaim bernilai kebenaran tetap dari kalimat terbuka. Ketepatan rumusan juga mendukung pembelajaran penulisan dan pembacaan bukti dalam subbab-subbab berikutnya serta materi Buku 15–19. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 1–2; Chartrand et al. (2018), Mathematical Proofs, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menganggap kata “bilangan” sudah cukup jelas, padahal domainnya mungkin bilangan bulat, rasional, atau real. Perbaikannya adalah menyatakan domain, misalnya mengganti “setiap bilangan” dengan “setiap $n\in\mathbb{Z}$”. Pembaca juga dapat mencampur syarat dan kesimpulan; pisahkan keduanya dengan rumusan “jika ..., maka ...”.</p>

<p><strong>Catatan:</strong> Pastikan contoh dalam naskah selalu menyatakan domain sebelum memakai istilah yang maknanya bergantung pada jenis bilangan.</p>

</details>

<details>
<summary><h3>B. Membedakan pernyataan tertutup dan kalimat bervariabel</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan apakah suatu kalimat memiliki nilai kebenaran yang tetap atau masih bergantung pada nilai variabel. Pembaca juga dapat mengubah kalimat terbuka menjadi pernyataan dengan memberikan nilai variabel atau menyatakan kuantornya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pernyataan tertutup memiliki nilai benar atau salah yang tidak bergantung pada penetapan variabel bebas.</li>
  <li>Kalimat terbuka mengandung variabel bebas sehingga nilai kebenarannya dapat berubah menurut nilai variabel tersebut.</li>
  <li>Penetapan nilai variabel mengubah kalimat terbuka menjadi pernyataan yang dapat dinilai benar atau salah.</li>
  <li>Penggunaan kuantor mengikat variabel dan menghasilkan pernyataan, asalkan domain kuantornya ditentukan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pernyataan tertutup adalah kalimat matematika yang memiliki nilai kebenaran tertentu tanpa memerlukan penetapan nilai variabel bebas. Kalimat terbuka adalah kalimat yang nilai kebenarannya bergantung pada nilai satu atau lebih variabel bebas. Pada kalimat $x+2=5$, simbol $x$ adalah variabel bebas; jika $x=3$, kalimat itu benar, sedangkan jika $x=1$, kalimat itu salah. Simbol $\forall x\in S$ menyatakan “untuk setiap $x$ dalam himpunan $S$”, sedangkan $\exists x\in S$ menyatakan “ada setidaknya satu $x$ dalam $S$”.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengklasifikasikan kalimat, lakukan langkah-langkah berikut: 1. Tandai variabel yang muncul. 2. Periksa apakah setiap variabel telah diberi nilai atau diikat oleh kuantor. 3. Jika masih ada variabel bebas, kalimat itu terbuka. 4. Jika tidak ada variabel bebas, tentukan nilai kebenarannya jika diminta. Sebagai contoh, $x^2\geq 0$ adalah kalimat terbuka, sedangkan $\forall x\in\mathbb{R},\,x^2\geq 0$ adalah pernyataan tertutup.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Klasifikasikan $x+2=5$ dan $\exists x\in\mathbb{Z}\,(x+2=5)$. Kalimat pertama terbuka karena nilai kebenarannya bergantung pada $x$: benar jika $x=3$ dan salah jika $x=0$. Kalimat kedua tertutup karena variabel $x$ diikat oleh kuantor $\exists$. Pernyataan kedua benar karena $x=3$ adalah bilangan bulat yang memenuhi persamaan.</li>
  <li><strong>Latihan 1:</strong> Tentukan apakah $n$ adalah bilangan genap merupakan pernyataan tertutup atau kalimat terbuka, lalu berikan dua penetapan nilai dengan hasil berbeda. <strong>Kunci:</strong> Kalimat itu terbuka karena nilai kebenarannya bergantung pada $n$. Untuk $n=4$, kalimat benar; untuk $n=5$, kalimat salah.</li>
  <li><strong>Latihan 2:</strong> Klasifikasikan $\forall n\in\mathbb{Z},\,n^2\geq 0$ dan tentukan nilai kebenarannya. <strong>Kunci:</strong> Kalimat tersebut merupakan pernyataan tertutup karena $n$ diikat oleh kuantor universal. Pernyataan itu benar: untuk setiap bilangan bulat $n$, kuadrat $n^2$ tidak negatif.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas perbedaan kalimat tertutup dan terbuka pada tingkat pengenalan notasi. Analisis struktur formal logika proposisional dan predikat, termasuk aturan penalaran berbasis kuantor, merupakan cakupan Rumpun 01–02 dan tidak dikembangkan di sini.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan penetapan domain dan istilah pada subbab A. Pemahaman tentang variabel bebas diperlukan sebelum membahas kuantor yang sering tersirat dalam klaim teorema pada subbab C. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 1–2; Chartrand et al. (2018), Mathematical Proofs, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menganggap setiap kalimat yang memuat variabel sebagai kalimat terbuka, meskipun variabel itu sudah diikat oleh kuantor. Periksa apakah variabel masih bebas: $x>0$ terbuka, sedangkan $\exists x\in\mathbb{R}\,(x>0)$ tertutup.</p>

<p><strong>Catatan:</strong> Gunakan contoh berpasangan yang hanya berbeda pada penambahan kuantor agar perubahan status kalimat terlihat jelas.</p>

</details>

<details>
<summary><h3>C. Peran kuantor implisit dalam klaim teorema</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan kuantor yang tersirat dalam kalimat teorema berbahasa sehari-hari. Pembaca juga dapat membedakan klaim universal dan eksistensial dengan menyebutkan domain objek yang dikuantifikasi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kalimat teorema yang memakai bentuk “jika ... maka ...” sering dimaksudkan berlaku untuk semua objek dalam domain tertentu.</li>
  <li>Kata “ada” atau “terdapat” menandai klaim eksistensial, sedangkan kata “setiap” atau “semua” menandai klaim universal.</li>
  <li>Urutan kuantor dapat mengubah makna; klaim “untuk setiap ... ada ...” tidak otomatis bermakna sama dengan “ada ... untuk setiap ...”.</li>
  <li>Domain perlu dinyatakan agar lingkup kuantor tidak bergantung pada dugaan pembaca.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kuantor implisit adalah kuantor yang tidak ditulis secara eksplisit dalam kalimat, tetapi dipahami dari bentuk dan konteks klaim. Kalimat “jumlah dua bilangan genap adalah genap” biasanya menyatakan bahwa untuk semua $a,b\in\mathbb{Z}$, jika $a$ dan $b$ genap, maka $a+b$ genap. Notasi $\forall a,b\in\mathbb{Z}$ berarti “untuk setiap pasangan bilangan bulat $a,b$”; kata “jika” menyatakan syarat, bukan kuantor baru.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengungkap kuantor implisit, lakukan langkah-langkah berikut: 1. Garisbawahi kata seperti “setiap”, “suatu”, atau “ada”. 2. Tentukan objek yang dikenai kata tersebut. 3. Tetapkan domain objek itu. 4. Tuliskan klaim dengan kuantor eksplisit dan pertahankan hubungan antara syarat dan kesimpulan. Contoh pola: “Setiap $x\in S$ yang memenuhi $P(x)$ juga memenuhi $Q(x)$” menjadi “$\forall x\in S,\;P(x)\Rightarrow Q(x)$”.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Uraikan kuantor dalam klaim “setiap bilangan bulat yang habis dibagi 6 habis dibagi 3”. Rumusan eksplisitnya adalah $\forall n\in\mathbb{Z},\,(6\mid n\Rightarrow 3\mid n)$. Maknanya: ambil sembarang bilangan bulat $n$; jika $6\mid n$, maka $3\mid n$. Untuk memeriksa klaim, dari $6\mid n$ diperoleh $n=6k$ untuk suatu $k\in\mathbb{Z}$. Karena $n=3(2k)$ dan $2k\in\mathbb{Z}$, maka $3\mid n$. Jadi, klaim itu benar.</li>
  <li><strong>Latihan 1:</strong> Tuliskan dengan kuantor eksplisit klaim “kuadrat setiap bilangan real tidak negatif”, lalu tentukan apakah klaimnya benar. <strong>Kunci:</strong> Rumusannya $\forall x\in\mathbb{R},\,x^2\geq 0$. Klaim itu benar karena kuadrat bilangan real selalu tidak negatif.</li>
  <li><strong>Latihan 2:</strong> Tuliskan dengan kuantor eksplisit klaim “ada bilangan bulat yang kuadratnya 9”, lalu tentukan apakah klaimnya benar. <strong>Kunci:</strong> Rumusannya $\exists n\in\mathbb{Z}\,(n^2=9)$. Klaim itu benar karena $n=3$ memenuhi persamaan $n^2=9$; $n=-3$ juga memenuhi.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pengungkapan kuantor yang tersirat dalam bahasa klaim dan penetapan domainnya. Pembahasan tidak mencakup teori formal logika predikat di Rumpun 01–02 maupun pengajaran metode pembuktian khusus di Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan pembedaan kalimat terbuka dan tertutup dari subbab B. Kejelasan kuantor juga menjadi syarat untuk mengenali klaim yang salah pada subbab D dan menyunting klaim pada subbab E. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 1–2; Chartrand et al. (2018), Mathematical Proofs, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat membaca “bilangan yang memenuhi syarat” sebagai klaim untuk satu bilangan tertentu, padahal kalimat teorema biasanya berlaku untuk semua bilangan dalam domain. Perbaikannya adalah menulis kuantor dan domainnya, misalnya $\forall n\in\mathbb{Z}$.</p>

<p><strong>Catatan:</strong> Beri konteks yang cukup sebelum menyatakan bahwa suatu kuantor tersirat, terutama jika kebiasaan bahasa dapat menghasilkan lebih dari satu tafsir.</p>

</details>

<details>
<summary><h3>D. Contoh klaim yang tampak benar tetapi salah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa lingkup sebuah klaim dan mengenali bahwa satu kasus yang memenuhi syarat tetapi tidak memenuhi kesimpulan cukup untuk menunjukkan bahwa klaim universal salah. Pembaca juga dapat menjelaskan letak kesalahan pada klaim yang tampak meyakinkan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Klaim universal dapat tampak benar setelah diuji pada beberapa nilai, tetapi tetap salah jika ada satu nilai yang melanggarnya.</li>
  <li>Rumusan yang memakai “semua” atau “setiap” perlu dibaca dengan cermat, termasuk domain dan syaratnya.</li>
  <li>Pola bilangan yang tampak teratur pada beberapa contoh belum membuktikan bahwa pola itu berlaku untuk seluruh domain.</li>
  <li>Memeriksa klaim yang salah membantu memperbaiki rumusan sebelum klaim tersebut dijadikan sasaran pembuktian.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Klaim universal berbentuk “untuk setiap $x\in S$, berlaku $P(x)$” adalah salah jika terdapat setidaknya satu $a\in S$ sehingga $P(a)$ salah. Secara notasi, negasi klaim $\forall x\in S\,P(x)$ adalah $\exists x\in S\,\neg P(x)$. Di sini, $S$ adalah domain, $P(x)$ adalah sifat yang diklaim, dan $\neg P(x)$ berarti bahwa sifat tersebut tidak berlaku.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa klaim universal: 1. Tetapkan domain yang disebutkan dalam klaim. 2. Pilih nilai yang memenuhi syarat klaim. 3. Hitung atau evaluasi kesimpulannya dengan teliti. 4. Jika kesimpulan gagal pada nilai tersebut, klaim universal itu salah. Pemeriksaan ini hanya menguji kebenaran klaim; penyusunan dan klasifikasi metode pembuktian berada di luar subbab ini.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Klaim “untuk setiap bilangan bulat $n\geq 0$, $n^2+n+41$ adalah bilangan prima” tampak meyakinkan untuk beberapa nilai awal. Namun, ambil $n=40$, yang memenuhi domain $n\geq 0$. Diperoleh $n^2+n+41=40^2+40+41=1681=41^2$. Karena $41^2$ merupakan bilangan komposit, kesimpulan klaim gagal pada $n=40$. Jadi, klaim universal tersebut salah.</li>
  <li><strong>Latihan 1:</strong> Periksa klaim “setiap bilangan ganjil lebih besar dari 1 adalah bilangan prima”. Nyatakan apakah klaim benar atau salah dan berikan pemeriksaan yang mendukung jawaban. <strong>Kunci:</strong> Klaim salah. Bilangan $9$ adalah bilangan bulat ganjil yang lebih besar dari 1, tetapi $9=3\cdot 3$ sehingga bukan bilangan prima.</li>
  <li><strong>Latihan 2:</strong> Periksa klaim “untuk setiap bilangan bulat $n$, $n^2>n$”. Nyatakan apakah klaim benar atau salah dan jelaskan pemeriksaan Anda. <strong>Kunci:</strong> Klaim salah. Untuk $n=1$, diperoleh $n^2=1$, sehingga $n^2>n$ menjadi $1>1$, yang salah. Bahkan, untuk $n=0$ diperoleh $0>0$, yang juga salah.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini menggunakan nilai tertentu untuk menguji klaim universal dan menjelaskan mengapa klaim tersebut gagal. Pembahasan tidak mengembangkan strategi umum pembuktian dengan contoh penyangkal, kasus, atau konstruktif, karena strategi tersebut merupakan cakupan Buku 17. Metode pembuktian lainnya tetap berada pada Buku 15–16 dan Buku 18–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan pembacaan kuantor dari subbab C. Hasil pemeriksaan klaim yang salah menjadi masukan bagi penyuntingan rumusan pada subbab E dan telaah naskah bukti di bab-bab berikutnya dalam rumpun pembuktian matematis. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 1–2; Chartrand et al. (2018), Mathematical Proofs, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menganggap klaim universal benar karena beberapa nilai awal memenuhi klaim. Perbaikannya adalah membedakan pemeriksaan sejumlah contoh dari klaim yang mencakup seluruh domain; satu nilai yang gagal sudah cukup untuk menolak klaim universal. Pembaca juga dapat memilih nilai yang tidak termasuk domain, sehingga domain harus diperiksa terlebih dahulu.</p>

<p><strong>Catatan:</strong> Pilih contoh yang menunjukkan kegagalan melalui perhitungan sederhana dan pastikan nilai yang digunakan memenuhi semua syarat klaim.</p>

</details>

<details>
<summary><h3>E. Menyunting rumusan klaim agar layak dibuktikan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memperbaiki klaim yang kabur atau tidak lengkap dengan menetapkan domain, kuantor, syarat, dan kesimpulan. Pembaca juga dapat menilai apakah kalimat hasil suntingan memiliki makna yang cukup jelas untuk dijadikan sasaran pembuktian.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mengganti ungkapan kabur seperti “bilangan besar” atau “hasilnya bagus” dengan kondisi yang dapat diperiksa.</li>
  <li>Menghapus kata yang tidak diperlukan tanpa mengubah cakupan klaim.</li>
  <li>Menambahkan domain, kuantor, dan definisi istilah yang belum dinyatakan.</li>
  <li>Memeriksa apakah rumusan akhir menyatakan tepat satu klaim, bukan mencampur beberapa kesimpulan yang berbeda.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumusan klaim layak dibuktikan jika objek yang dibicarakan, domain, syarat, dan kesimpulannya cukup jelas sehingga kebenarannya dapat dinilai. Sebagai contoh, kalimat “bilangan ganjil tambah bilangan ganjil hasilnya genap” dapat disunting menjadi “Untuk setiap $a,b\in\mathbb{Z}$, jika $a$ dan $b$ ganjil, maka $a+b$ genap.” Simbol $a,b$ menyatakan bilangan bulat yang dipilih, dan kuantor $\forall$ tersirat dalam frasa “untuk setiap”.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan daftar periksa berikut: 1. Apakah domain setiap objek sudah disebutkan? 2. Apakah kuantor atau cakupan kata seperti “setiap” dan “ada” sudah jelas? 3. Apakah semua istilah khusus memiliki definisi yang dapat digunakan? 4. Apakah syarat dan kesimpulan dapat dipisahkan? 5. Apakah pembaca dapat menentukan nilai kebenaran klaim tanpa menebak makna kata yang kabur?</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Sunting kalimat “bilangan yang cukup besar jika dikalikan dirinya sendiri menjadi lebih besar” menjadi klaim matematis yang jelas. Kata “cukup besar” tidak menyebut batas, dan domain bilangan juga tidak dinyatakan. Salah satu suntingan yang tepat ialah: “Untuk setiap bilangan bulat $n\geq 2$, berlaku $n^2>n$.” Klaim ini benar. Karena $n\geq 2$, maka $n>0$ dan $n-1>0$. Oleh sebab itu, $n^2-n=n(n-1)>0$, sehingga $n^2>n$.</li>
  <li><strong>Latihan 1:</strong> Sunting kalimat “semua bilangan yang habis dibagi tiga juga habis dibagi enam” menjadi klaim yang memiliki domain dan kuantor jelas. Nyatakan apakah hasil suntingan benar atau salah. <strong>Kunci:</strong> Rumusan jelasnya: “Untuk setiap $n\in\mathbb{Z}$, jika $3\mid n$, maka $6\mid n$.” Klaim ini salah. Untuk $n=3$, berlaku $3\mid 3$, tetapi $6\nmid 3$ karena tidak ada $k\in\mathbb{Z}$ sehingga $3=6k$.</li>
  <li><strong>Latihan 2:</strong> Sunting kalimat “ada bilangan genap yang merupakan prima” menjadi klaim dengan domain eksplisit dan tentukan nilai kebenarannya. <strong>Kunci:</strong> Rumusannya: “Ada $n\in\mathbb{Z}$ sehingga $n$ genap dan $n$ prima.” Dalam konvensi bilangan prima sebagai bilangan bulat positif yang memiliki tepat dua pembagi positif, klaim ini benar dengan $n=2$: bilangan 2 genap dan hanya memiliki pembagi positif 1 dan 2.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penyuntingan bahasa klaim, penetapan domain dan kuantor, serta pemeriksaan keterujian makna. Subbab ini tidak membahas cara memilih atau menyusun metode pembuktian; metode langsung dan kontraposisi dibahas di Buku 15, kontradiksi di Buku 16, contoh penyangkal, kasus, dan konstruktif di Buku 17, serta induksi di Buku 18–19. Logika proposisional dan predikat merupakan materi Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan semua keterampilan bab: ketepatan bahasa dari subbab A, klasifikasi kalimat dari subbab B, kuantor dari subbab C, dan pemeriksaan klaim dari subbab D. Rumusan yang telah disunting menjadi titik awal yang jelas untuk penulisan bukti pada bagian-bagian berikutnya dalam rumpun ini. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 1–2; Chartrand et al. (2018), Mathematical Proofs, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat mengganti kata kabur dengan syarat baru tanpa menyadari bahwa makna klaim berubah. Perbaikannya adalah membandingkan rumusan awal dan hasil suntingan, lalu mencatat setiap perubahan domain atau syarat. Kesalahan lain ialah menulis klaim yang hanya benar untuk sebagian objek tetapi memakai kata “setiap”; periksa cakupan kuantor sebelum menetapkan rumusan akhir.</p>

<p><strong>Catatan:</strong> Sertakan alasan singkat untuk setiap perubahan redaksional agar pembaca dapat membedakan penjernihan makna dari perubahan isi klaim.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Definisi sebagai Titik Tolak Pembuktian</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca mengenali komponen definisi dan menerjemahkannya menjadi pernyataan yang dapat dipakai dalam bukti. Fokusnya ialah memahami cakupan kata “jika”, membuka definisi menjadi bentuk aljabar, lalu menutupnya kembali dengan alasan yang tepat.</p>

<details>
<summary><h3>A. Anatomi definisi matematis yang presisi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi objek, domain, syarat, dan notasi dalam sebuah definisi. Pembaca juga dapat membedakan definisi yang menyatakan kesetaraan dari pernyataan yang hanya menyatakan satu arah implikasi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Objek yang sedang didefinisikan harus disebutkan, misalnya bilangan bulat atau pasangan bilangan.</li>
  <li>Domain menentukan himpunan tempat objek dan variabel berada.</li>
  <li>Syarat dalam definisi perlu ditulis secara eksplisit, termasuk kuantor seperti “ada” atau “untuk setiap”.</li>
  <li>Simbol kesetaraan definisional seperti $\iff$ menegaskan bahwa dua deskripsi berlaku dalam kedua arah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk $a,b\in\mathbb{Z}$, bilangan $a$ membagi $b$, ditulis $a\mid b$, jika dan hanya jika terdapat $k\in\mathbb{Z}$ sehingga $b=ak$. Simbol $\mathbb{Z}$ menyatakan himpunan bilangan bulat, $\mid$ menyatakan “membagi”, dan $\exists k\in\mathbb{Z}$ menyatakan bahwa ada bilangan bulat $k$ yang memenuhi persamaan tersebut.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membaca definisi dengan cermat, lakukan langkah berikut:</p>
<ol>
  <li>Tentukan objek yang dibahas dan domain variabelnya.</li>
  <li>Tandai syarat yang menjadi kriteria, termasuk kuantor dan variabel bantu.</li>
  <li>Tulis kembali kriteria tersebut sebagai persamaan atau pernyataan yang dapat digunakan.</li>
  <li>Periksa apakah definisi menyatakan satu arah atau kesetaraan dua arah.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Tunjukkan bahwa $5\mid 35$ berdasarkan definisi. Menurut definisi, cukup mencari $k\in\mathbb{Z}$ sehingga $35=5k$. Ambil $k=7$. Karena $7\in\mathbb{Z}$ dan $35=5\cdot 7$, definisi memberi $5\mid 35$.</li>
  <li><strong>Latihan 1:</strong> Berdasarkan definisi, apakah $7\mid 28$? <strong>Kunci:</strong> Ya. Pilih $k=4$, yang merupakan bilangan bulat. Karena $28=7\cdot 4$, definisi memberi $7\mid 28$.</li>
  <li><strong>Latihan 2:</strong> Berdasarkan definisi $a\mid b$, tentukan apakah $0\mid 0$ dan apakah $0\mid 5$. <strong>Kunci:</strong> Untuk $0\mid 0$, pilih $k=0$ sehingga $0=0\cdot 0$; jadi $0\mid 0$. Untuk $0\mid 5$, persamaan yang diperlukan ialah $5=0\cdot k$. Ruas kanan bernilai $0$ untuk setiap $k\in\mathbb{Z}$, sehingga tidak ada $k$ yang memenuhi; jadi $0\nmid 5$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas struktur dan pembacaan definisi, bukan teori logika proposisional atau predikat yang menjadi cakupan Rumpun 01–02. Subbab ini juga belum mengajarkan metode pembuktian langsung atau kontraposisi, yang dibahas dalam Buku 15.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan bagi Subbab B tentang kata “jika” dan Subbab C tentang definisi bilangan. Pembacaan definisi yang presisi juga mendukung penulisan bukti dalam Buku 15–19 pada Rumpun 03. Sumber: Hammack, R. (2018), Book of Proof, Bab 4; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca kadang mengabaikan domain dan menganggap faktor pengali boleh berupa bilangan real. Perbaikannya ialah menyertakan syarat $k\in\mathbb{Z}$ setiap kali menggunakan definisi $a\mid b$.</p>

<p><strong>Catatan:</strong> Pastikan contoh naskah selalu menyebutkan domain variabel sebelum menggunakan definisi.</p>

</details>

<details>
<summary><h3>B. Membedah konvensi 'jika' pada definisi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan arti logis “P jika Q” dari definisi yang dimaksudkan sebagai kriteria lengkap. Pembaca dapat menulis ulang definisi dengan “jika dan hanya jika” ketika kedua arah memang berlaku.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Dalam pemakaian logis, “P jika Q” menyatakan bahwa Q mengakibatkan P.</li>
  <li>Kalimat definisi yang hanya memakai “jika” dapat menimbulkan ketidakjelasan tentang arah sebaliknya.</li>
  <li>Penulisan “P jika dan hanya jika Q” menegaskan kesetaraan dua arah.</li>
  <li>Jika suatu sumber memakai “jika” sebagai singkatan konvensional untuk definisi, pembaca perlu memeriksa konteks dan pernyataan lengkapnya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk pernyataan $P$ dan $Q$, frasa “$P$ jika $Q$” berarti $Q\Rightarrow P$. Frasa “$P$ jika dan hanya jika $Q$” berarti $(P\Rightarrow Q)\land(Q\Rightarrow P)$, yang ditulis $P\iff Q$. Simbol $\Rightarrow$ menyatakan implikasi, $\land$ menyatakan “dan”, serta $\iff$ menyatakan kesetaraan dua arah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menafsirkan kata “jika” di dalam definisi:</p>
<ol>
  <li>Misalkan $P$ adalah nama sifat yang didefinisikan dan $Q$ adalah kriteria yang diberikan.</li>
  <li>Terjemahkan “$P$ jika $Q$” sebagai $Q\Rightarrow P$.</li>
  <li>Periksa apakah definisi juga menetapkan $P\Rightarrow Q$.</li>
  <li>Jika kedua arah merupakan kriteria definisional, tulis $P\iff Q$ agar tidak ambigu.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Definisikan “$n$ merupakan kelipatan 4” dengan kriteria yang lengkap. Misalkan $n\in\mathbb{Z}$. Kriteria lengkapnya ialah $n$ merupakan kelipatan 4 jika dan hanya jika terdapat $k\in\mathbb{Z}$ sehingga $n=4k$. Arah dari persamaan menuju istilah mengikuti definisi: jika $n=4k$ untuk suatu $k\in\mathbb{Z}$, maka $n$ merupakan kelipatan 4. Arah sebaliknya juga termasuk dalam kriteria: jika $n$ merupakan kelipatan 4, maka menurut definisi terdapat $k\in\mathbb{Z}$ dengan $n=4k$.</li>
  <li><strong>Latihan 1:</strong> Terjemahkan “$n$ genap jika $n=2k$ untuk suatu $k\in\mathbb{Z}$” menjadi definisi dua arah. <strong>Kunci:</strong> Untuk $n\in\mathbb{Z}$, $n$ genap jika dan hanya jika terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Bentuk simboliknya ialah $n$ genap $\iff \exists k\in\mathbb{Z}\ (n=2k)$.</li>
  <li><strong>Latihan 2:</strong> Kalimat “$x$ positif jika $x>0$” ditulis sebagai kriteria lengkap. <strong>Kunci:</strong> Untuk $x\in\mathbb{R}$, $x$ positif jika dan hanya jika $x>0$. Jika hanya dibaca menurut arti logis kata “jika”, kalimat semula menyatakan bahwa $x>0$ mengakibatkan $x$ positif; arah kebalikannya belum dinyatakan secara eksplisit.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya membahas bahasa dan arah pernyataan dalam definisi. Pembahasan tidak mencakup teknik pembuktian implikasi atau kesetaraan, yang menjadi materi Buku 15, maupun teori formal implikasi dan bikondisional dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab A menyediakan istilah dan struktur yang diperlukan untuk membaca “jika” secara cermat. Subbab C menerapkan pembedaan ini pada definisi bilangan genap, ganjil, dan habis dibagi. Sumber: Hammack, R. (2018), Book of Proof, Bab 4; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca sering menganggap “P jika Q” otomatis menyatakan kedua arah. Perbaikannya ialah menulis $P\iff Q$ hanya apabila kedua arah memang termasuk dalam definisi atau telah dibuktikan.</p>

<p><strong>Catatan:</strong> Gunakan istilah “kriteria lengkap” ketika naskah bermaksud menyatakan kesetaraan dua arah.</p>

</details>

<details>
<summary><h3>C. Menerjemahkan definisi bilangan genap, ganjil, dan habis dibagi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah pernyataan tentang bilangan genap, ganjil, dan habis dibagi menjadi persamaan dengan variabel bilangan bulat. Pembaca dapat menjelaskan arti variabel bantu dalam setiap terjemahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bilangan bulat $n$ genap tepat ketika $n=2k$ untuk suatu $k\in\mathbb{Z}$.</li>
  <li>Bilangan bulat $n$ ganjil tepat ketika $n=2k+1$ untuk suatu $k\in\mathbb{Z}$.</li>
  <li>Untuk $a,b\in\mathbb{Z}$, pernyataan $a\mid b$ diterjemahkan menjadi $b=ak$ untuk suatu $k\in\mathbb{Z}$.</li>
  <li>Variabel bantu $k$ boleh berbeda dari satu definisi atau pernyataan ke pernyataan lain.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk $n\in\mathbb{Z}$, $n$ genap jika dan hanya jika terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Bilangan $n$ ganjil jika dan hanya jika terdapat $k\in\mathbb{Z}$ sehingga $n=2k+1$. Untuk $a,b\in\mathbb{Z}$, $a\mid b$ jika dan hanya jika terdapat $k\in\mathbb{Z}$ sehingga $b=ak$. Simbol $\mathbb{Z}$ menyatakan bilangan bulat; $k$ ialah bilangan bulat yang menjadi pengali atau parameter dalam bentuk yang ditetapkan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Terjemahkan istilah dengan urutan berikut:</p>
<ol>
  <li>Catat domain bilangan yang dibahas.</li>
  <li>Ganti “genap” dengan bentuk $2k$ dan “ganjil” dengan bentuk $2k+1$.</li>
  <li>Ganti “$a$ membagi $b$” dengan persamaan $b=ak$.</li>
  <li>Nyatakan bahwa variabel bantu yang dipakai merupakan bilangan bulat.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Terjemahkan pernyataan “$18$ genap, $21$ ganjil, dan $7\mid 35$” ke bentuk definisi. Untuk $18$, tulis $18=2\cdot 9$ dengan $9\in\mathbb{Z}$, sehingga $18$ genap. Untuk $21$, tulis $21=2\cdot 10+1$ dengan $10\in\mathbb{Z}$, sehingga $21$ ganjil. Untuk $7\mid 35$, tulis $35=7\cdot 5$ dengan $5\in\mathbb{Z}$, sehingga $7\mid 35$.</li>
  <li><strong>Latihan 1:</strong> Terjemahkan “$n$ ganjil” ke bentuk berkuantor dan tunjukkan bahwa $13$ memenuhi bentuk tersebut. <strong>Kunci:</strong> Bentuk berkuantornya ialah $\exists k\in\mathbb{Z}\ (n=2k+1)$. Untuk $n=13$, pilih $k=6$. Karena $6\in\mathbb{Z}$ dan $13=2\cdot 6+1$, bilangan $13$ memenuhi definisi bilangan ganjil.</li>
  <li><strong>Latihan 2:</strong> Terjemahkan $4\mid 28$ ke bentuk persamaan dan tentukan nilai pengali yang memenuhi. <strong>Kunci:</strong> Menurut definisi, diperlukan $k\in\mathbb{Z}$ sehingga $28=4k$. Pilih $k=7$, yang merupakan bilangan bulat; persamaan tersebut terpenuhi. Jadi, $4\mid 28$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada penerjemahan definisi, bukan pembuktian sifat umum bilangan genap, ganjil, atau habis dibagi. Metode pembuktian langsung dan kontraposisi dibahas dalam Buku 15; logika berkuantor dibahas dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab B menjelaskan bagaimana membaca kriteria dua arah yang dipakai di sini. Subbab D menunjukkan cara membuka dan menutup definisi tersebut di dalam rangkaian langkah bukti. Sumber: Hammack, R. (2018), Book of Proof, Bab 4; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menuliskan $n=2k+1$ tanpa menyebutkan bahwa $k$ bilangan bulat. Perbaikannya ialah menulis “terdapat $k\in\mathbb{Z}$” agar syarat definisi tetap utuh.</p>

<p><strong>Catatan:</strong> Pertahankan domain bilangan bulat secara eksplisit dalam contoh dan latihan pada subbab ini.</p>

</details>

<details>
<summary><h3>D. Membuka dan menutup definisi di dalam langkah bukti</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan kapan suatu istilah dikeluarkan menjadi persamaan dan kapan persamaan itu diterjemahkan kembali menjadi istilah. Pembaca dapat menuliskan alasan untuk kedua tindakan tersebut secara jelas dalam urutan langkah yang dapat diperiksa.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Membuka definisi berarti mengganti istilah dengan bentuk yang diberikan oleh definisi.</li>
  <li>Variabel bantu yang diperkenalkan saat membuka definisi harus disertai domainnya.</li>
  <li>Menutup definisi berarti mengenali bahwa hasil yang diperoleh memenuhi bentuk definisional.</li>
  <li>Alasan pada tiap baris perlu menunjukkan apakah langkah memakai definisi, persamaan, atau operasi aljabar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jika $a$ dan $b$ genap, definisi memberi bilangan bulat $r$ dan $s$ sehingga $a=2r$ dan $b=2s$. Jika suatu bilangan bulat $m$ dapat ditulis sebagai $m=2t$ untuk $t\in\mathbb{Z}$, definisi bilangan genap memberi kesimpulan bahwa $m$ genap. Huruf $r$, $s$, dan $t$ ialah variabel bantu yang nilainya berada dalam $\mathbb{Z}$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menata pemakaian definisi di dalam bukti:</p>
<ol>
  <li>Identifikasi istilah pada syarat atau sasaran yang akan dipakai.</li>
  <li>Buka istilah tersebut dengan menuliskan bentuk definisional dan domain variabel bantunya.</li>
  <li>Lakukan perubahan aljabar dengan menyebutkan hubungan yang digunakan.</li>
  <li>Jika hasil memenuhi suatu definisi, nyatakan hubungan itu dan tutup langkah dengan istilah yang bersesuaian.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Jika $a$ dan $b$ bilangan bulat genap, tunjukkan bahwa $a+b$ genap. Karena $a$ genap, terdapat $r\in\mathbb{Z}$ sehingga $a=2r$ (definisi bilangan genap). Karena $b$ genap, terdapat $s\in\mathbb{Z}$ sehingga $b=2s$ (definisi bilangan genap). Maka $a+b=2r+2s=2(r+s)$ (substitusi dan pemfaktoran). Karena $r,s\in\mathbb{Z}$, berlaku $r+s\in\mathbb{Z}$. Jadi, $a+b$ berbentuk $2t$ untuk bilangan bulat $t=r+s$, sehingga $a+b$ genap (definisi bilangan genap).</li>
  <li><strong>Latihan 1:</strong> Jika $a$ genap dan $b$ ganjil, tuliskan pembuktian bahwa $a+b$ ganjil dengan membuka dan menutup definisi. <strong>Kunci:</strong> Karena $a$ genap, terdapat $r\in\mathbb{Z}$ sehingga $a=2r$. Karena $b$ ganjil, terdapat $s\in\mathbb{Z}$ sehingga $b=2s+1$. Maka $a+b=2r+(2s+1)=2(r+s)+1$. Karena $r+s\in\mathbb{Z}$, ekspresi tersebut berbentuk $2k+1$ untuk $k=r+s\in\mathbb{Z}$. Jadi, $a+b$ ganjil menurut definisi.</li>
  <li><strong>Latihan 2:</strong> Jika $a\mid b$ dan $b\mid c$, tuliskan pembuktian bahwa $a\mid c$ dengan menampilkan variabel bantu dan alasan penutup. <strong>Kunci:</strong> Dari $a\mid b$, terdapat $r\in\mathbb{Z}$ sehingga $b=ar$. Dari $b\mid c$, terdapat $s\in\mathbb{Z}$ sehingga $c=bs$. Dengan substitusi, $c=(ar)s=a(rs)$. Karena $r,s\in\mathbb{Z}$, maka $rs\in\mathbb{Z}$. Jadi, $c=a(rs)$ untuk suatu bilangan bulat $rs$, sehingga $a\mid c$ menurut definisi.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini melatih penempatan definisi, alasan per baris, dan hubungan antarpernyataan; subbab ini tidak mengembangkan metode pembuktian langsung sebagai teknik umum, karena materi tersebut menjadi cakupan Buku 15. Pembuktian kontradiksi, contoh penyangkal, dan induksi matematis dibahas dalam Buku 16–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab C menyediakan bentuk definisional yang dipakai dalam latihan di sini. Subbab E membahas kerusakan alur bukti ketika definisi dibalik atau dicampur. Sumber: Hammack, R. (2018), Book of Proof, Bab 4; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca kadang menulis $a=2r$ lalu $b=2s$ tanpa menyatakan asal $r$ dan $s$. Perbaikannya ialah mengaitkan masing-masing variabel dengan definisi yang tepat dan menuliskan bahwa keduanya bilangan bulat.</p>

<p><strong>Catatan:</strong> Sajikan contoh dengan alasan di dekat langkah yang didukungnya, bukan dikumpulkan sebagai catatan terpisah di akhir.</p>

</details>

<details>
<summary><h3>E. Kesalahan memutar balik atau mencampur definisi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali penggunaan arah definisi yang tidak sah dan membedakan istilah yang memiliki kriteria berbeda. Pembaca dapat memperbaiki langkah yang keliru dengan menuliskan kembali definisi yang relevan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kesetaraan definisional tidak membenarkan penggantian suatu istilah dengan kriteria lain yang hanya tampak serupa.</li>
  <li>Kesimpulan dari bentuk definisional perlu mempertahankan variabel bantu dan domain yang disyaratkan.</li>
  <li>Urutan dalam pernyataan membagi harus dijaga: $a\mid b$ terkait dengan bentuk $b=ak$.</li>
  <li>Kelipatan 2 dan kelipatan 4 memiliki kriteria berbeda, meskipun kedua definisi memakai bilangan bulat sebagai pengali.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk $n\in\mathbb{Z}$, $n$ genap berarti terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Untuk $a,b\in\mathbb{Z}$, $a\mid b$ berarti terdapat $k\in\mathbb{Z}$ sehingga $b=ak$. Mengubah $b=ak$ menjadi $a=bk$ atau mengganti pengali $2$ dengan $4$ bukanlah penerapan definisi yang sama. Simbol $\mid$ dibaca dengan urutan “$a$ membagi $b$”.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa atau memperbaiki penggunaan definisi:</p>
<ol>
  <li>Garisbawahi istilah yang digunakan pada klaim.</li>
  <li>Tulis kembali bentuk definisi istilah tersebut secara tepat.</li>
  <li>Cocokkan urutan variabel, konstanta pengali, domain, dan variabel bantu.</li>
  <li>Jika bentuk yang diperoleh tidak cocok, perbaiki langkah atau ubah klaim sesuai informasi yang benar-benar tersedia.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Periksa langkah “$6$ genap, maka terdapat $k\in\mathbb{Z}$ sehingga $6=4k$.” Langkah ini keliru karena definisi bilangan genap menggunakan bentuk $6=2k$, bukan $6=4k$. Bentuk yang sesuai ialah $6=2\cdot 3$ dengan $3\in\mathbb{Z}$, sehingga $6$ genap. Bentuk $6=4k$ tidak memiliki solusi $k\in\mathbb{Z}$ karena akan mengharuskan $k=3/2$.</li>
  <li><strong>Latihan 1:</strong> Perbaiki alasan berikut: “$3\mid 12$ karena $3=12\cdot 4$.” <strong>Kunci:</strong> Definisi $3\mid 12$ mengharuskan persamaan $12=3k$ untuk suatu $k\in\mathbb{Z}$. Persamaan yang benar ialah $12=3\cdot 4$, dengan $4\in\mathbb{Z}$. Jadi, alasan yang tepat ialah $3\mid 12$ karena $12=3\cdot 4$.</li>
  <li><strong>Latihan 2:</strong> Seorang penulis menyatakan, “$n$ ganjil, maka ada $k\in\mathbb{Z}$ sehingga $n=2k$.” Perbaiki penggunaan definisinya dan terapkan pada $n=9$. <strong>Kunci:</strong> Definisi bilangan ganjil mensyaratkan $n=2k+1$ untuk suatu $k\in\mathbb{Z}$, bukan $n=2k$. Untuk $n=9$, pilih $k=4$. Karena $9=2\cdot 4+1$ dan $4\in\mathbb{Z}$, bilangan $9$ ganjil.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mendiagnosis kesalahan penulisan yang berasal dari pencampuran definisi atau pertukaran urutan simbol. Subbab ini tidak mengajarkan metode umum untuk membangun contoh penyangkal, yang menjadi cakupan Buku 17, ataupun strategi pembuktian kontradiksi dan induksi dalam Buku 16, 18, dan 19.</p>

<h4>Keterkaitan</h4>
<p>Subbab D menunjukkan pemakaian definisi yang tertata; subbab ini memperlihatkan cara mengaudit pemakaian tersebut. Kebiasaan pemeriksaan ini mendukung telaah bukti dan penulisan argumen pada Buku 15–19 dalam Rumpun 03. Sumber: Hammack, R. (2018), Book of Proof, Bab 4; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat membalik urutan dalam $a\mid b$ dan memakai persamaan $a=bk$. Perbaikannya ialah selalu membaca $a\mid b$ sebagai “$a$ membagi $b$” dan menerjemahkannya menjadi $b=ak$ untuk suatu $k\in\mathbb{Z}$.</p>

<p><strong>Catatan:</strong> Saat menyunting, minta penulis menyertakan alasan definisional pada setiap perubahan istilah menjadi persamaan atau sebaliknya.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Aksioma, Postulat, dan Asumsi Kerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menyatakan dasar yang dipakai dalam penalaran matematis dan cara membedakannya dari kesimpulan yang masih harus dibuktikan. Perhatian utamanya adalah ketepatan bahasa: pembaca perlu mengetahui dasar setiap langkah dan batas berlakunya asumsi.</p>

<details>
<summary><h3>A. Kedudukan aksioma sebagai pangkal rantai deduksi</h3></summary>

<p><strong>Brief:</strong> Aksioma menjadi titik awal yang diterima dalam suatu kerangka matematika, sedangkan teorema diperoleh melalui penalaran dari dasar tersebut. Penulisan yang baik memperlihatkan hubungan antara premis, aturan yang digunakan, dan kesimpulan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan fungsi aksioma dalam rantai deduksi dan mengidentifikasi dasar yang menopang sebuah pernyataan. Pembaca juga dapat menuliskan hubungan dasar dan kesimpulan tanpa menyebut kesimpulan sebagai aksioma.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Aksioma diterima sebagai pangkal dalam sistem yang sedang digunakan.</li>
<li>Definisi menetapkan arti istilah, sedangkan aksioma menetapkan pernyataan dasar.</li>
<li>Teorema dan akibatnya memerlukan alasan yang terhubung dengan dasar yang tersedia.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Aksioma</strong> adalah pernyataan dasar yang diterima tanpa pembuktian di dalam kerangka tertentu. <strong>Deduksi</strong> adalah penurunan kesimpulan dari pernyataan yang telah tersedia dengan aturan penalaran yang sah. Secara skematis, jika $A_1,\ldots,A_n$ adalah dasar dan aturan inferensi yang dipakai dinyatakan sebagai $\mathcal{R}$, penulisan $A_1,\ldots,A_n\vdash P$ menyatakan bahwa $P$ dapat diturunkan dari dasar tersebut. Simbol ini merangkum hubungan penurunan, bukan menggantikan penjelasan langkah-langkahnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyusun rantai deduksi: (1) nyatakan kerangka atau himpunan bilangan yang digunakan; (2) tulis aksioma, definisi, atau hasil terdahulu yang relevan; (3) jelaskan operasi atau aturan pada setiap transisi; (4) nyatakan kesimpulan sesuai cakupan premis. Aksioma bukan kesimpulan yang diperoleh di akhir rantai.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Dalam aritmetika bilangan bulat, gunakan sifat distributif $a(b+c)=ab+ac$. Untuk $a=3$, $b=4$, dan $c=2$, diperoleh $3(4+2)=3\cdot4+3\cdot2=12+6=18$. Langkah pertama memakai sifat distributif; langkah berikutnya memakai perhitungan perkalian dan penjumlahan bilangan bulat. Pernyataan yang sedang dibenarkan ialah kesamaan hasil, bukan sifat distributif itu sendiri.</li>
<li><strong>Latihan 1:</strong> Tentukan apakah “$a+0=a$” dipakai sebagai dasar atau harus dijelaskan sebagai akibat dari dasar yang disebutkan. <strong>Kunci:</strong> Jawabannya bergantung pada kerangka. Jika identitas penjumlahan ditetapkan sebagai aksioma, pernyataan itu menjadi dasar; jika tidak, penulis perlu menyebutkan sifat atau definisi yang menurunkannya.</li>
<li><strong>Latihan 2:</strong> Pada langkah $2(x+1)=2x+2$, sebutkan dasar yang relevan. <strong>Kunci:</strong> Sifat distributif perkalian terhadap penjumlahan, dengan $a=2$, $b=x$, dan $c=1$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kedudukan dasar deduksi dan pelaporan alasan, bukan pengembangan metode pembuktian langsung, kontraposisi, atau kontradiksi. Struktur logika formal dibahas di Rumpun 01–02; metode pembuktian tersebut berada dalam Buku 15–16.</p>

<h4>Keterkaitan</h4>
<p>Gagasan pangkal deduksi membantu pembaca memeriksa apakah suatu langkah bergantung pada aksioma, definisi, atau hasil sebelumnya. Pembedaan itu menjadi landasan untuk mencatat asumsi secara tertib pada Subbab C–D. Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics</em>, Bab 1; Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menyebut setiap pernyataan yang dianggap benar sebagai aksioma; perbaikannya, jelaskan statusnya dalam kerangka yang sedang digunakan. Kesalahan kedua ialah melompat dari premis ke kesimpulan tanpa alasan; perbaikannya, namai sifat atau hasil yang membenarkan transisi tersebut.</p>

<p><strong>Catatan:</strong> Sebutan aksioma selalu dibaca relatif terhadap sistem yang sedang dibahas.</p>

</details>

<details>
<summary><h3>B. Sifat-sifat dasar bilangan bulat dan bilangan real</h3></summary>

<p><strong>Brief:</strong> Langkah aljabar dalam bukti bergantung pada sifat operasi yang berlaku pada himpunan bilangan tertentu. Penulis perlu menyebutkan sifat tersebut, terutama ketika operasi dilakukan pada kedua ruas atau ketika bentuk aljabar diubah.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali sifat penjumlahan dan perkalian yang digunakan dalam manipulasi aljabar dasar. Pembaca dapat mencocokkan satu kesetaraan dengan alasan yang sesuai dan menyebutkan himpunan tempat pernyataan itu berlaku.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Sifat komutatif dan asosiatif mengatur pertukaran serta pengelompokan suku.</li>
<li>Sifat distributif menghubungkan perkalian dengan penjumlahan.</li>
<li>Identitas dan invers bergantung pada operasi serta himpunan yang digunakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk $a,b,c\in\mathbb{R}$, sifat komutatif menyatakan $a+b=b+a$ dan $ab=ba$; sifat asosiatif menyatakan $(a+b)+c=a+(b+c)$ dan $(ab)c=a(bc)$; sifat distributif menyatakan $a(b+c)=ab+ac$. Identitas penjumlahan adalah $0$, sebab $a+0=a$, dan identitas perkalian adalah $1$, sebab $a\cdot1=a$. Setiap bilangan real $a$ memiliki invers penjumlahan $-a$ dengan $a+(-a)=0$; invers perkalian $a^{-1}$ hanya ada untuk $a\ne0$, dengan $aa^{-1}=1$. Sifat-sifat ini juga berlaku untuk bilangan bulat jika semua operasi dan unsur yang muncul tetap di dalam bilangan bulat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Saat memberi alasan pada aljabar: (1) periksa himpunan bilangan dan syaratnya; (2) identifikasi operasi yang berubah; (3) pilih sifat yang tepat, seperti distributif atau identitas; (4) untuk mengalikan atau membagi kedua ruas, nyatakan bahwa operasi dilakukan pada kedua ruas dan perhatikan syarat pembagi tidak nol; (5) pertahankan kesetaraan di setiap baris.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk $x,y\in\mathbb{R}$, $2(x+y)+3=2x+2y+3$ berdasarkan sifat distributif. Dengan asosiatif penjumlahan, bentuk itu dapat ditulis $2x+(2y+3)$. Tidak ada pembagian dengan variabel atau perubahan himpunan bilangan dalam langkah tersebut.</li>
<li><strong>Latihan 1:</strong> Beri alasan pada $5+(x+2)=(5+x)+2$. <strong>Kunci:</strong> Sifat asosiatif penjumlahan, dengan $a=5$, $b=x$, dan $c=2$.</li>
<li><strong>Latihan 2:</strong> Apakah $a/a=1$ berlaku untuk setiap $a\in\mathbb{R}$? <strong>Kunci:</strong> Tidak untuk $a=0$, sebab pembagian dengan nol tidak terdefinisi. Untuk $a\ne0$, kesetaraan itu mengikuti sifat invers perkalian.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menyajikan sifat operasi sebagai sumber alasan dalam penulisan aljabar. Pembahasan tidak mengembangkan pembuktian langsung atau kontraposisi dalam Buku 15, kontradiksi dalam Buku 16, maupun teori logika formal pada Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Daftar sifat operasi menyediakan alasan yang dapat dikutip ketika melacak langkah aljabar, terutama pada Subbab F. Pembatasan himpunan dan syarat seperti $a\ne0$ juga membantu membedakan pernyataan yang selalu berlaku dari yang berlaku dengan prasyarat. Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics</em>, Bab 1; Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membagi dengan variabel tanpa memastikan variabel itu tidak nol; perbaikannya, tulis syarat sebelum pembagian. Kesalahan lain ialah menyebut “aturan aljabar” tanpa nama sifat; perbaikannya, sebutkan sifat spesifik dan unsur yang menggantikannya.</p>

<p><strong>Catatan:</strong> Alasan aljabar harus cocok dengan operasi dan himpunan bilangan yang dinyatakan.</p>

</details>

<details>
<summary><h3>C. Asumsi sementara dalam argumen bersyarat</h3></summary>

<p><strong>Brief:</strong> Dalam pernyataan bersyarat, asumsi berfungsi sebagai premis yang cakupannya terbatas pada pembahasan implikasi tersebut. Penulis perlu membedakan asumsi yang sedang dipakai dari fakta umum atau kesimpulan yang hendak diperoleh.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menandai premis suatu argumen bersyarat dan menjelaskan kapan premis itu mulai serta berhenti digunakan. Pembaca dapat menuliskan ulang klaim bersyarat dengan asumsi yang terlihat jelas.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kalimat “jika $P$, maka $Q$” menetapkan $P$ sebagai premis untuk menurunkan $Q$.</li>
<li>Asumsi sementara bukan berarti pernyataan itu telah dibuktikan benar secara mutlak.</li>
<li>Kesimpulan harus tetap berada dalam cakupan premis yang dinyatakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk pernyataan $P$ dan $Q$, klaim bersyarat “jika $P$, maka $Q$” ditulis $P\Rightarrow Q$. Dalam penulisan argumen, frasa “andaikan $P$” atau “dengan asumsi $P$” menandai bahwa $P$ dipakai sebagai premis sementara untuk memperoleh hasil dalam lingkup tersebut. Notasi $\Rightarrow$ di sini menyatakan hubungan bersyarat; subbab ini berfokus pada cara menyajikan asumsi dalam teks, bukan pada pengembangan teori logika proposisional.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menulis argumen bersyarat: (1) nyatakan bentuk klaim, misalnya “jika $P$, maka $Q$”; (2) tandai awalnya, misalnya “andaikan $P$”; (3) turunkan langkah yang diperlukan sambil tetap merujuk pada asumsi itu; (4) nyatakan hasil yang diperoleh sebagai $Q$ di bawah premis $P$. Jangan menghapus premis ketika merangkum hasil.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim: jika $n$ bilangan bulat genap, maka $n^2$ genap. Andaikan $n$ genap. Menurut definisi bilangan genap, terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Maka $n^2=(2k)^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb{Z}$, definisi genap memberi bahwa $n^2$ genap. Seluruh kesimpulan ini berada di bawah asumsi bahwa $n$ genap.</li>
<li><strong>Latihan 1:</strong> Dalam klaim “jika $x>2$, maka $x+1>3$”, tandai asumsi sementara. <strong>Kunci:</strong> Asumsinya ialah $x>2$. Dari kedua ruas dapat ditambah $1$, sehingga $x+1>3$; hasil ditulis sebagai konsekuensi asumsi itu.</li>
<li><strong>Latihan 2:</strong> Apakah “andaikan $m$ ganjil” menyatakan bahwa semua bilangan bulat $m$ ganjil? <strong>Kunci:</strong> Tidak. Frasa itu membatasi argumen pada nilai $m$ yang memenuhi asumsi, atau menjadi premis dalam klaim bersyarat yang sedang dibahas.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengajarkan penandaan premis dalam argumen bersyarat, bukan metode pembuktian langsung atau kontraposisi Buku 15 dan bukan metode kontradiksi Buku 16. Penjelasan formal tentang implikasi termasuk cakupan Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Asumsi bersyarat menjadi bahan yang harus diberi batas jelas pada Subbab D. Contoh bilangan genap juga menunjukkan bahwa sifat operasi dari Subbab B dapat dipakai setelah premis dan definisi dinyatakan. Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics</em>, Bab 1; Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis kesimpulan seolah-olah berlaku tanpa premis; perbaikannya, gunakan frasa “dengan asumsi $P$” atau nyatakan kembali bentuk bersyarat. Kesalahan kedua ialah mencampur asumsi dengan kesimpulan; perbaikannya, tandai keduanya secara terpisah.</p>

<p><strong>Catatan:</strong> Asumsi yang sah untuk satu argumen tidak otomatis menjadi fakta tanpa syarat.</p>

</details>

<details>
<summary><h3>D. Menandai asumsi agar pembaca tahu cakupannya</h3></summary>

<p><strong>Brief:</strong> Asumsi dapat kehilangan batasnya jika penulis tidak menyebutkan awal, jangkauan, dan akhir pemakaiannya. Penandaan yang konsisten membantu pembaca mengikuti argumen tanpa mengira bahwa syarat lokal berlaku untuk seluruh pembahasan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengedit paragraf matematis sehingga awal dan jangkauan asumsi terlihat. Pembaca dapat membedakan premis lokal, kondisi pada variabel, dan fakta yang sudah tersedia sebelumnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan ungkapan pembuka yang eksplisit, seperti “tetapkan” atau “andaikan”.</li>
<li>Sebutkan domain variabel dan syaratnya ketika pertama kali diperlukan.</li>
<li>Tutup lingkup asumsi dengan kesimpulan bersyarat atau penanda peralihan yang jelas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Cakupan asumsi</strong> ialah bagian argumen tempat sebuah premis sementara digunakan. Misalnya, “tetapkan $x\in\mathbb{R}$ dengan $x>0$” menetapkan dua hal: domain $x$ adalah bilangan real dan syarat lokalnya adalah positif. Frasa “di bawah asumsi tersebut” merujuk pada premis yang telah disebutkan, tetapi penulis perlu memastikan rujukannya tidak ambigu. Jika terdapat beberapa variabel, gunakan notasi berbeda dan nyatakan domain masing-masing.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa penandaan asumsi dengan langkah berikut: (1) tulis subjek atau variabel yang dibatasi; (2) sebutkan domain dan syaratnya; (3) tandai tempat syarat mulai dipakai; (4) pastikan setiap kesimpulan lokal tetap terkait dengan syarat itu; (5) saat beralih ke kasus atau klaim lain, nyatakan premis baru secara eksplisit. Hindari kata “jelas” sebagai pengganti penjelasan cakupan.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Kurang jelas: “Misalkan $x>0$. Maka $x^2>0$. Jadi, untuk semua bilangan real, kuadratnya positif.” Perbaikan: “Tetapkan $x\in\mathbb{R}$ dengan $x>0$. Karena hasil kali dua bilangan positif positif, $x^2=x\cdot x>0$. Jadi, setiap bilangan real positif memiliki kuadrat positif.” Perbaikan menghindari kesimpulan keliru tentang semua bilangan real, karena $0^2=0$.</li>
<li><strong>Latihan 1:</strong> Perbaiki “Ambil $a\ne0$. Maka $1/a$ terdefinisi. Semua bilangan memiliki kebalikan.” <strong>Kunci:</strong> “Untuk setiap $a\in\mathbb{R}$ dengan $a\ne0$, invers perkalian $1/a$ terdefinisi. Pernyataan ini tidak mencakup $a=0$.”</li>
<li><strong>Latihan 2:</strong> Identifikasi cakupan pada “Untuk $n$ genap, tulis $n=2k$ dengan $k\in\mathbb{Z}$.” <strong>Kunci:</strong> Premis lokalnya adalah $n$ bilangan genap; definisi genap menjamin adanya bilangan bulat $k$. Pernyataan itu tidak menyatakan representasi tersebut bagi setiap bilangan bulat.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Fokus subbab ini adalah penyuntingan dan jangkauan asumsi, bukan teknik pembuktian berdasarkan kasus dalam Buku 17. Pernyataan kuantor dan struktur formalnya berada dalam Rumpun 02; bab ini memakai notasi tersebut secara terbatas untuk memperjelas bahasa.</p>

<h4>Keterkaitan</h4>
<p>Penandaan cakupan memperjelas premis bersyarat yang dibahas pada Subbab C dan mencegah alasan aljabar Subbab B diterapkan di luar syaratnya. Kebiasaan ini juga mendukung pembacaan bukti pada bab-bab metode berikutnya. Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics</em>, Bab 1; Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai “misalkan” tanpa menyebut domain variabel; perbaikannya, tulis domain pada kemunculan pertama. Kesalahan lain ialah memperluas kesimpulan lokal menjadi klaim universal; perbaikannya, cocokkan kata “semua” dengan premis yang benar-benar tersedia.</p>

<p><strong>Catatan:</strong> Penanda asumsi yang baik mengurangi ambiguitas tanpa menambah kerumitan notasi.</p>

</details>

<details>
<summary><h3>E. Membedakan aksioma dari pernyataan yang masih perlu dibuktikan</h3></summary>

<p><strong>Brief:</strong> Status sebuah kalimat tidak ditentukan oleh kemudahannya atau oleh seberapa sering kalimat itu digunakan. Penulis perlu mengidentifikasi apakah kalimat tersebut merupakan aksioma, definisi, teorema terdahulu, hipotesis, atau kesimpulan yang sedang dibuktikan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengelompokkan pernyataan berdasarkan perannya dalam argumen dan menyebutkan bukti yang diperlukan. Pembaca dapat menghindari penggunaan hasil yang belum ditetapkan sebagai dasar bagi dirinya sendiri.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Aksioma diterima dalam kerangka, sedangkan teorema harus diturunkan.</li>
<li>Definisi menetapkan makna istilah dan tidak dengan sendirinya membuktikan klaim tentang objek.</li>
<li>Hipotesis berlaku sebagai premis lokal, sedangkan kesimpulan merupakan sasaran argumen.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Hipotesis</strong> adalah premis yang diberikan atau diasumsikan dalam klaim tertentu. <strong>Kesimpulan</strong> adalah pernyataan yang hendak diperoleh dari premis. <strong>Teorema</strong> adalah pernyataan yang telah dibuktikan berdasarkan dasar yang diakui. <strong>Definisi</strong> menetapkan arti suatu istilah, misalnya bilangan bulat $n$ disebut genap jika terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Label-label ini menandai fungsi kalimat, bukan tingkat kebenaran intuitifnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa status suatu kalimat: (1) tanyakan apakah kerangka menetapkannya sebagai dasar; (2) jika tidak, periksa apakah kalimat itu mendefinisikan istilah; (3) jika bukan, tentukan apakah ia premis, hasil terdahulu, atau sasaran; (4) bila menjadi sasaran, jangan menggunakannya sebagai alasan sebelum dibuktikan; (5) cantumkan rujukan atau bukti bagi hasil terdahulu yang dipakai.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim “jumlah dua bilangan genap adalah genap” bukan definisi bilangan genap. Untuk membuktikannya, misalkan $a$ dan $b$ genap. Berdasarkan definisi, ada $k,m\in\mathbb{Z}$ sehingga $a=2k$ dan $b=2m$. Maka $a+b=2k+2m=2(k+m)$. Karena $k+m\in\mathbb{Z}$, definisi genap menunjukkan $a+b$ genap. Definisi dipakai sebagai dasar istilah; klaim jumlahnya diperoleh melalui argumen.</li>
<li><strong>Latihan 1:</strong> Kelompokkan kalimat “$n$ genap jika ada $k\in\mathbb{Z}$ dengan $n=2k$.” <strong>Kunci:</strong> Definisi bilangan genap, bukan teorema tentang jumlah atau hasil operasi.</li>
<li><strong>Latihan 2:</strong> Dalam pembuktian klaim $P\Rightarrow Q$, apakah $Q$ boleh dipakai sebagai alasan sebelum diturunkan? <strong>Kunci:</strong> Tidak, kecuali $Q$ telah tersedia sebagai hasil terdahulu yang sah dan konteksnya sesuai. Jika $Q$ adalah sasaran, penggunaannya sebagai premis akan mengandaikan hal yang perlu dibuktikan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengajarkan klasifikasi status pernyataan dan tidak menguraikan metode untuk membuktikan klaim tertentu. Pembuktian langsung dan kontraposisi termasuk Buku 15, kontradiksi Buku 16, sedangkan penalaran formal proposisional dan predikat termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Klasifikasi ini menguatkan Subbab A dengan membedakan pangkal deduksi dari hasil yang diturunkan. Ia juga membantu pembaca menilai alasan pada latihan aljabar di Subbab F dan menjaga definisi tidak disamakan dengan bukti. Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics</em>, Bab 1; Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menganggap klaim sederhana sebagai aksioma; perbaikannya, periksa apakah klaim itu telah ditetapkan dalam kerangka. Kesalahan kedua ialah memakai definisi seolah-olah telah membuktikan sifat yang lebih luas; perbaikannya, tunjukkan langkah yang menghubungkan definisi dengan klaim.</p>

<p><strong>Catatan:</strong> Status suatu pernyataan harus dinyatakan menurut perannya dalam argumen yang sedang ditulis.</p>

</details>

<details>
<summary><h3>F. Latihan melacak dasar aksioma pada langkah aljabar</h3></summary>

<p><strong>Brief:</strong> Pelacakan alasan mengubah deretan kesetaraan menjadi argumen yang dapat diperiksa. Setiap baris perlu menunjukkan operasi yang dilakukan dan dasar yang mengizinkannya, termasuk syarat domain atau ketaksamaan yang relevan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat memberi alasan yang tepat pada setiap langkah dalam manipulasi aljabar sederhana. Pembaca dapat menemukan langkah yang memerlukan syarat tambahan atau tidak mengikuti kesetaraan sebelumnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Perubahan bentuk dapat memakai sifat operasi, definisi, atau substitusi.</li>
<li>Operasi yang sama pada kedua ruas harus diterapkan dengan benar.</li>
<li>Pembagian, pencoretan, dan penggunaan invers memerlukan pemeriksaan syarat nol.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Alasan langkah</strong> adalah sifat, definisi, atau hasil yang membenarkan perubahan dari satu baris ke baris berikutnya. Contohnya, $a(b+c)=ab+ac$ diberi alasan sifat distributif; dari $x=y$ diperoleh $x+c=y+c$ dengan menambahkan bilangan yang sama pada kedua ruas. Sebuah rantai $E_1=E_2=\cdots=E_n$ sah bila setiap kesetaraan berurutan dapat dibenarkan dan syarat yang diperlukan dinyatakan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengaudit rantai aljabar: (1) salin setiap baris secara terpisah; (2) tandai bagian yang berubah; (3) tulis alasan tepat di samping perubahan; (4) periksa apakah operasi mempertahankan kesetaraan; (5) cek syarat seperti penyebut tidak nol; (6) pastikan bentuk akhir menjawab klaim yang dimaksud. Jika satu langkah tidak dapat diberi alasan, jangan melewatinya.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk $x\in\mathbb{R}$, buktikan $3(x+2)-x=2x+6$. Rantai: $3(x+2)-x=3x+6-x$ (distributif); $=3x-x+6$ (komutatif dan asosiatif penjumlahan); $=2x+6$ (pengelompokan suku sejenis dan definisi pengurangan). Semua langkah berlaku bagi setiap real $x$ dan tidak memerlukan pembagian.</li>
<li><strong>Latihan 1:</strong> Beri alasan: $4(a-1)=4a-4$. <strong>Kunci:</strong> Sifat distributif, dengan $b=a$ dan $c=-1$: $4(a+(-1))=4a+4(-1)=4a-4$.</li>
<li><strong>Latihan 2:</strong> Periksa rantai $x(x+1)=x^2+x$, lalu bagi dengan $x$ sehingga $x+1=x+1$. Apa syaratnya? <strong>Kunci:</strong> Langkah pembagian sah hanya jika $x\ne0$. Jika $x=0$, pembagian dengan $x$ tidak terdefinisi; kesetaraan awal tetap benar tanpa syarat tersebut, tetapi langkah pembagian memerlukan syarat tambahan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Latihan ini membatasi diri pada dasar sifat aljabar dan pemeriksaan syarat, bukan pembuktian dengan induksi Buku 18–19 atau metode Buku 15–17. Simbol dan istilah logika hanya digunakan untuk mencatat hubungan premis dan kesimpulan, bukan untuk mengajarkan sistem formal Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Pelacakan langkah menerapkan sifat pada Subbab B, penandaan premis pada Subbab C–D, serta pembedaan status pernyataan pada Subbab E. Kebiasaan menuliskan alasan juga memudahkan pembaca memeriksa bukti dalam buku-buku berikutnya tanpa mencampur dasar aljabar dengan metode pembuktian. Sumber: Rosen, K. H. (2019), <em>Discrete Mathematics</em>, Bab 1; Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memberi satu alasan untuk beberapa perubahan yang berbeda; perbaikannya, pecah rantai menjadi transisi yang jelas. Kesalahan lain ialah mencoret faktor nol atau membagi dengan ekspresi yang mungkin nol; perbaikannya, nyatakan syarat terlebih dahulu atau gunakan langkah yang tidak memerlukan pembagian.</p>

<p><strong>Catatan:</strong> Alasan yang singkat tetap harus cukup spesifik untuk diperiksa pembaca.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Teorema, Lemma, Proposisi, dan Akibat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memberi nama, menyusun, dan menghubungkan klaim matematika agar pembaca dapat mengenali fungsi setiap hasil dalam sebuah tulisan. Fokusnya adalah arsitektur teks dan ketepatan penyajian, bukan metode pembuktian tertentu.</p>

<details>
<summary><h3>A. Fungsi teorema utama dalam arsitektur bab</h3></summary>

<p><strong>Brief:</strong> Teorema utama menyatakan hasil sentral yang ingin ditegakkan oleh suatu bagian atau bab. Penempatan dan perumusannya membantu pembaca memahami arah pembahasan sebelum mengikuti rincian teknis.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat membedakan klaim sentral dari klaim pendukung dan menulis pernyataan teorema yang memuat asumsi serta kesimpulan secara lengkap. Mahasiswa juga dapat mengatur urutan pengantar, pernyataan, bukti, dan pembahasan sesudahnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Teorema utama menjadi titik tujuan argumentasi, bukan sekadar klaim yang diberi judul paling besar.</li>
<li>Asumsi harus dinyatakan sebelum atau di dalam pernyataan teorema, dengan objek dan notasi yang terdefinisi.</li>
<li>Susunan teks yang lazim ialah motivasi singkat, pernyataan teorema, bukti, lalu interpretasi atau penggunaan hasil.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Teorema</strong> adalah pernyataan matematika yang disajikan sebagai hasil penting dan disertai pembuktian dalam teks. Secara skematis, bentuknya dapat ditulis: “Jika $H$ berlaku bagi objek $x$, maka $C$ berlaku bagi $x$,” dengan $H$ sebagai asumsi dan $C$ sebagai kesimpulan. Notasi ini hanya menggambarkan susunan klaim; kebenaran teorema tetap bergantung pada bukti yang sah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sebelum menulis teorema, lakukan langkah berikut: 1) tentukan satu hasil utama yang hendak dinyatakan; 2) sebutkan domain, objek, dan syarat yang diperlukan; 3) rumuskan kesimpulan secara eksplisit; 4) periksa apakah setiap istilah telah didefinisikan; 5) letakkan bukti setelah pernyataan dan rujuk kembali nomor teorema saat hasil digunakan. Jika hasil membutuhkan beberapa klaim pendukung, nyatakan hubungan itu dalam urutan yang mencerminkan ketergantungan logisnya.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $a,b\in\mathbb{R}$ dan $a=b$. <strong>Teorema 1.</strong> Jika $a=b$, maka $a+3=b+3$. <strong>Bukti.</strong> Dari kesamaan $a=b$, tambahkan bilangan yang sama, yaitu $3$, pada kedua ruas. Diperoleh $a+3=b+3$. Pernyataan ini memiliki asumsi dan kesimpulan yang jelas, sedangkan bukti menerangkan hubungan keduanya.</li>
<li><strong>Latihan 1:</strong> Perbaiki pernyataan “Teorema: Hasilnya selalu positif.” <strong>Kunci:</strong> Pernyataan itu tidak menyebut objek, syarat, atau hasil yang dimaksud. Salah satu bentuk yang lengkap ialah: “Untuk setiap bilangan real $x$, jika $x&gt;0$, maka $x+1&gt;0$.”</li>
<li><strong>Latihan 2:</strong> Susun urutan yang tepat untuk sebuah hasil utama: bukti, pernyataan, motivasi, penggunaan. <strong>Kunci:</strong> Urutan yang mudah diikuti ialah motivasi, pernyataan teorema, bukti, lalu penggunaan. Motivasi boleh dihilangkan bila tidak diperlukan, tetapi pernyataan harus mendahului bukti.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas fungsi dan penempatan teorema, bukan teknik membuktikan teorema. Metode langsung dan kontraposisi dibahas dalam Buku 15, kontradiksi dalam Buku 16, penyangkal, kasus, dan konstruktif dalam Buku 17, serta induksi dalam Buku 18–19; logika proposisional dan predikat berada di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Teorema utama menjadi simpul yang menghubungkan definisi, lemma pendukung, dan akibat dalam satu bagian. Pembahasan struktur hasil matematis dan komunikasi tertulis dapat dikaitkan dengan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 14–16, serta Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 14–16; Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menyebut hasil sebagai teorema tanpa menjelaskan objek atau syaratnya; perbaikannya adalah menyatakan domain dan asumsi secara eksplisit. Kesalahan kedua ialah memberi motivasi panjang sebelum pembaca mengetahui klaim yang akan dibuktikan; letakkan konteks secukupnya dan segera tampilkan pernyataan inti.</p>

<p><strong>Catatan:</strong> Penomoran teorema sebaiknya konsisten dalam satu bab atau mengikuti kebijakan penomoran seluruh buku.</p>

</details>

<details>
<summary><h3>B. Merancang lemma bantu untuk memecah bukti panjang</h3></summary>

<p><strong>Brief:</strong> Lemma adalah hasil pendukung yang dibuktikan untuk membantu memperoleh hasil lain, biasanya teorema utama. Pemakaian lemma yang baik membagi argumentasi panjang menjadi bagian yang memiliki tujuan jelas dan dapat dirujuk kembali.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat mengenali langkah antara yang layak dijadikan lemma dan merumuskan klaim bantu secara mandiri. Mahasiswa dapat menjelaskan bagaimana lemma digunakan tanpa mengulang seluruh isinya dalam bukti hasil utama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Lemma berguna ketika satu fakta antara memiliki bukti cukup panjang, dipakai berulang, atau memiliki makna mandiri.</li>
<li>Pernyataan lemma harus berdiri sendiri dengan asumsi yang cukup, bukan menyembunyikan syarat yang hanya disebut dalam bukti utama.</li>
<li>Urutan lemma mengikuti kebutuhan pembuktian; setiap rujukan harus menunjuk hasil yang sudah dibuktikan atau dinyatakan sebelumnya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Lemma</strong> adalah pernyataan yang dibuktikan sebagai alat untuk menetapkan hasil lain. Misalnya, jika lemma $L$ dan asumsi $H$ bersama-sama memberi kesimpulan $C$, maka arsitektur argumen dapat diringkas sebagai $H\Rightarrow L$ dan $(H\land L)\Rightarrow C$. Notasi tersebut hanya menunjukkan ketergantungan antarklaim, bukan menggantikan uraian bukti.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk merancang lemma: 1) tandai bagian bukti utama yang memiliki sasaran antara yang dapat dinyatakan sebagai kalimat lengkap; 2) tulis semua asumsi yang diperlukan bagian itu; 3) buktikan lemma secara terpisah; 4) dalam bukti utama, sebutkan tepat bagian lemma yang digunakan; 5) pastikan tidak ada ketergantungan melingkar. Jangan memecah bukti pada setiap baris: lemma seharusnya mengurangi beban pembaca, bukan menambah judul tanpa manfaat.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> <strong>Lemma.</strong> Jika $n$ bilangan bulat genap, maka $n^2$ genap. <strong>Bukti.</strong> Karena $n$ genap, terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Maka $n^2=4k^2=2(2k^2)$; karena $2k^2\in\mathbb{Z}$, definisi bilangan genap memberi bahwa $n^2$ genap. <strong>Penggunaan.</strong> Dalam hasil yang menyatakan kuadrat bilangan genap memiliki sifat tertentu, penulis dapat merujuk lemma ini daripada mengulang perhitungan.</li>
<li><strong>Latihan 1:</strong> Dalam bukti panjang, fakta “jumlah dua bilangan genap adalah genap” digunakan tiga kali. Apa pilihan penyajian yang tepat? <strong>Kunci:</strong> Nyatakan dan buktikan fakta itu sebagai lemma jika pengulangan membuat bukti utama terputus-putus. Setelah itu, rujuk lemma pada setiap penggunaan; jangan menyalin bukti yang sama tiga kali.</li>
<li><strong>Latihan 2:</strong> Sebuah lemma menggunakan syarat $x&gt;0$, tetapi syarat itu tidak tercantum dalam pernyataannya. Apa perbaikannya? <strong>Kunci:</strong> Tambahkan syarat tersebut ke pernyataan lemma, misalnya “Untuk setiap $x\in\mathbb{R}$ dengan $x&gt;0$, ...”, atau jelaskan secara eksplisit bahwa syarat itu merupakan asumsi tetap yang berlaku pada bagian tersebut.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemecahan dan penautan klaim dalam teks, bukan cara membuktikan isi lemma. Bukti langsung atau kontraposisi termasuk Buku 15, kontradiksi Buku 16, penyangkal, kasus, dan konstruktif Buku 17, serta induksi Buku 18–19; simbol dan struktur logika formal dibahas di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Lemma menghubungkan rincian lokal dengan hasil utama dan dapat dirujuk dalam beberapa teorema. Pengorganisasian hasil serta keterbacaan bukti berkaitan dengan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 14–16, dan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 14–16; Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Lemma yang hanya mengulang satu langkah rutin dapat membuat tulisan terpecah; gabungkan langkah itu dalam bukti utama jika lebih jelas. Sebaliknya, lemma dengan asumsi tersembunyi membuat bukti tidak dapat diperiksa; tuliskan syaratnya pada pernyataan dan pastikan pembuktiannya menggunakan hanya syarat tersebut.</p>

<p><strong>Catatan:</strong> Label “lemma” menunjukkan peran dalam tulisan, bukan tingkat kebenaran yang lebih rendah daripada teorema.</p>

</details>

<details>
<summary><h3>C. Merumuskan akibat langsung (korolari) secara ringkas</h3></summary>

<p><strong>Brief:</strong> Korolari menyatakan hasil yang mengikuti secara dekat dari teorema atau lemma yang baru dibuktikan. Penyajiannya ringkas, tetapi tetap harus menyebut syarat yang diperlukan dan menunjukkan hasil mana yang menjadi dasarnya.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat mengenali kapan suatu klaim layak disajikan sebagai korolari dan menuliskan hubungan ketergantungannya secara terang. Mahasiswa dapat menghindari pengulangan bukti yang tidak perlu tanpa membuat dasar kesimpulan menjadi kabur.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Korolari lazimnya diperoleh dengan menerapkan teorema yang telah tersedia pada objek atau kondisi tertentu.</li>
<li>Keringkasan bukan alasan untuk menghilangkan asumsi, definisi, atau rujukan yang diperlukan pembaca.</li>
<li>Jika penalaran tambahan cukup panjang atau memerlukan gagasan baru, hasil itu mungkin lebih tepat diberi label proposisi atau teorema.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Korolari</strong> atau <strong>akibat langsung</strong> adalah klaim yang diperoleh dengan mudah dari hasil terdahulu, biasanya melalui substitusi, pembatasan kasus yang sudah dicakup, atau penggabungan sederhana dengan definisi. Jika Teorema $T$ menyatakan $H\Rightarrow C$, lalu suatu pilihan khusus $x=x_0$ memenuhi $H$, korolari dapat menyatakan kesimpulan $C$ untuk $x_0$ dan merujuk $T$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menulis korolari: 1) identifikasi teorema atau lemma yang menjadi dasar; 2) tentukan penerapan khusus yang menghasilkan klaim baru; 3) pertahankan seluruh syarat yang masih diperlukan; 4) tuliskan rujukan secara spesifik; 5) berikan satu atau dua kalimat alasan jika penerapan tidak langsung terlihat. Jika alasan memerlukan rangkaian panjang, evaluasi kembali label dan struktur hasil.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> <strong>Teorema.</strong> Untuk setiap $x\in\mathbb{R}$, jika $x&gt;0$, maka $x^2&gt;0$. <strong>Korolari.</strong> Jika $a&gt;0$, maka $(a+1)^2&gt;0$. <strong>Alasan.</strong> Karena $a&gt;0$, berlaku $a+1&gt;0$; terapkan teorema pada $x=a+1$. Klaim ini membutuhkan satu pengamatan sederhana, sehingga hubungan dengan teorema tetap tampak.</li>
<li><strong>Latihan 1:</strong> Dari teorema “untuk setiap $x\in\mathbb{R}$, $x^2\geq 0$”, rumuskan korolari untuk $x=5$. <strong>Kunci:</strong> “Korolari. $5^2\geq0$.” Dasarnya adalah penerapan teorema pada bilangan real $x=5$; dapat ditambahkan bahwa $25\geq0$.</li>
<li><strong>Latihan 2:</strong> Teorema menyatakan bahwa setiap anggota himpunan $S$ memiliki sifat $P$. Tulis akibat untuk anggota khusus $u\in S$. <strong>Kunci:</strong> “Korolari. Jika $u\in S$, maka $u$ memiliki sifat $P$. Hal ini langsung mengikuti dari teorema dengan memilih anggota $u$.” Syarat $u\in S$ tidak boleh dihilangkan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Fokus subbab ini ialah keringkasan dan atribusi hasil yang diturunkan, bukan pembuktian dengan metode tertentu. Teknik langsung atau kontraposisi dirujuk ke Buku 15, kontradiksi ke Buku 16, penyangkal, kasus, dan konstruktif ke Buku 17, induksi ke Buku 18–19, serta logika proposisional dan predikat ke Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Korolari memperlihatkan cara hasil utama menghasilkan kesimpulan turunan dan membuat arsitektur bagian lebih mudah dipindai. Praktik penulisan hasil dan rujukan ini terkait dengan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 14–16, serta Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 14–16; Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memberi label korolari pada klaim yang membutuhkan argumentasi baru yang panjang; sajikan sebagai proposisi atau hasil tersendiri. Kesalahan lain ialah menulis “jelas” tanpa menyebut penerapan teorema; tambahkan rujukan dan alasan singkat yang menunjukkan hubungan tersebut.</p>

<p><strong>Catatan:</strong> Istilah “korolari” dan “akibat” dapat dipakai konsisten sesuai kebijakan istilah naskah.</p>

</details>

<details>
<summary><h3>D. Peran proposisi dan konjektur dalam teks ilmiah</h3></summary>

<p><strong>Brief:</strong> Proposisi menyatakan hasil yang penting bagi alur tulisan, tetapi tidak selalu menjadi tujuan sentralnya. Konjektur menyatakan dugaan matematis yang belum dibuktikan dalam konteks tulisan, sehingga status epistemiknya harus dibedakan secara tegas dari hasil yang sudah terbukti.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat memilih label proposisi untuk hasil antara yang memiliki isi mandiri dan menggunakan label konjektur hanya untuk pernyataan yang belum ditetapkan. Mahasiswa dapat memberi keterangan status bukti agar pembaca tidak menyamakan dugaan dengan teorema.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Proposisi ialah hasil yang dibuktikan, biasanya memiliki kepentingan tersendiri atau mendukung struktur pembahasan.</li>
<li>Konjektur ialah dugaan yang diajukan berdasarkan bukti, pola, atau motivasi, tetapi belum memiliki pembuktian yang diterima dalam teks.</li>
<li>Label tidak mengukur kebenaran secara mutlak; ia menjelaskan peran dan status klaim dalam naskah tertentu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Proposisi</strong> adalah pernyataan matematika yang dibuktikan dan disajikan sebagai hasil, umumnya dengan cakupan atau peran yang lebih terbatas daripada teorema utama. <strong>Konjektur</strong> adalah pernyataan yang diajukan sebagai dugaan dan belum dibuktikan di dalam karya yang sedang dibaca. Secara editorial, tulis “Proposisi” disertai bukti, sedangkan “Konjektur” disertai penanda status, misalnya “belum dibuktikan di sini”.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memilih label: 1) tentukan apakah klaim telah dibuktikan dalam naskah atau dirujuk pada sumber yang dapat diperiksa; 2) jika terbukti dan berfungsi sebagai hasil pendukung atau mandiri, pertimbangkan “proposisi”; 3) jika belum terbukti, jangan menyajikannya sebagai teorema atau proposisi; 4) nyatakan alasan, bukti parsial, atau status terbuka secara terpisah; 5) gunakan sistem penomoran dan rujukan yang sama seperti hasil lain.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> <strong>Proposisi.</strong> Jika $m,n\in\mathbb{Z}$ genap, maka $m+n$ genap. <strong>Bukti.</strong> Ada $r,s\in\mathbb{Z}$ sehingga $m=2r$ dan $n=2s$. Maka $m+n=2(r+s)$, dengan $r+s\in\mathbb{Z}$, sehingga $m+n$ genap. Hasil ini terbukti dan dapat diberi label proposisi jika mendukung hasil yang lebih luas. Sebaliknya, dugaan bahwa suatu pola bilangan prima selalu berlanjut tidak boleh diberi label proposisi sebelum bukti tersedia.</li>
<li><strong>Latihan 1:</strong> Sebuah klaim telah dibuktikan dan digunakan sebagai hasil sampingan penting. Pilih label yang wajar: konjektur atau proposisi. <strong>Kunci:</strong> Proposisi, karena klaim tersebut sudah dibuktikan. Bila klaim itu menjadi hasil sentral tulisan, label teorema utama juga dapat dipertimbangkan.</li>
<li><strong>Latihan 2:</strong> Penulis menemukan pola pada lima contoh, tetapi belum mempunyai bukti umum. Bagaimana klaim harus disajikan? <strong>Kunci:</strong> Nyatakan sebagai konjektur atau dugaan, jelaskan bahwa pengamatan hanya mencakup lima contoh, dan jangan menyimpulkan bahwa pola berlaku untuk semua kasus.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengatur status dan label klaim dalam penulisan, bukan mengembangkan teknik membuktikan atau menyangkalnya. Metode pembuktian dan keluarga teknik terkait berada di Buku 15–19, sementara dasar formal proposisi dan predikat dibahas di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Proposisi dapat menjadi lemma bagi teorema utama, sedangkan konjektur dapat menandai masalah yang masih terbuka dan memotivasi penelitian lanjutan. Pembedaan status klaim dalam tulisan berkaitan dengan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 14–16, dan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 14–16; Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menyebut dugaan sebagai teorema hanya karena banyak contoh mendukungnya; nyatakan statusnya sebagai konjektur. Kesalahan kedua ialah memakai label proposisi tanpa bukti atau rujukan; sertakan bukti, atau jelaskan secara jujur bahwa pembuktian belum tersedia.</p>

<p><strong>Catatan:</strong> Istilah “proposisi” di sini berarti jenis hasil matematis, bukan proposisi dalam pengertian logika formal.</p>

</details>

<details>
<summary><h3>E. Latihan memberi label dan menyusun hierarki klaim</h3></summary>

<p><strong>Brief:</strong> Penulis perlu menentukan apakah suatu klaim berfungsi sebagai teorema, lemma, proposisi, korolari, atau konjektur. Latihan hierarki membantu memastikan label selaras dengan peran klaim dan alur ketergantungan yang benar-benar muncul dalam teks.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat mengelompokkan klaim berdasarkan status dan fungsinya serta menyusun urutan yang menunjukkan ketergantungan secara jelas. Mahasiswa dapat memperbaiki label yang menyesatkan dan menambahkan rujukan antarhasil.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Teorema ditentukan oleh kedudukan sebagai hasil utama, bukan semata-mata oleh panjang bukti.</li>
<li>Lemma, proposisi, dan korolari dibedakan terutama berdasarkan fungsi dalam teks, sedangkan konjektur dibedakan berdasarkan status pembuktiannya.</li>
<li>Hierarki klaim harus sejalan dengan urutan bukti dan rujukan; klaim tidak boleh bergantung pada hasil yang belum tersedia.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Hierarki klaim</strong> adalah susunan hasil berdasarkan hubungan penggunaannya dalam naskah. Contoh skematisnya ialah lemma $L_1$ dan $L_2$ digunakan untuk membuktikan teorema $T$, lalu $T$ menghasilkan korolari $C$. Proposisi $P$ dapat berada di samping rangkaian itu sebagai hasil pendukung atau mandiri. Konjektur $K$ dicatat sebagai dugaan, bukan sebagai simpul yang telah terbukti.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pemeriksaan berikut: 1) tandai setiap klaim sebagai terbukti, belum terbukti, atau dirujuk; 2) identifikasi klaim yang menjadi tujuan utama; 3) kelompokkan hasil antara yang diperlukan sebagai lemma; 4) tempatkan hasil mandiri yang terbukti sebagai proposisi bila sesuai; 5) turunkan korolari hanya dari hasil yang telah dibuktikan; 6) gambar atau tulis hubungan “digunakan untuk membuktikan” dan periksa bahwa urutannya tidak melingkar. Setelah itu, cocokkan label dengan kebutuhan pembaca, bukan dengan kesan bahwa satu label lebih bergengsi.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Dalam tulisan, fakta $L$: “jumlah dua bilangan genap adalah genap” digunakan untuk membuktikan $T$: “jumlah berhingga bilangan genap adalah genap” melalui pengulangan argumen; setelah itu, $C$: “jumlah tiga bilangan genap adalah genap” dinyatakan sebagai penerapan $T$. Jika dugaan $K$: “pola serupa berlaku untuk bilangan dalam struktur lain” belum dibuktikan, susunannya ialah $L$ (lemma), $T$ (teorema utama), $C$ (korolari), dan $K$ (konjektur). Label bergantung pada peran di dalam tulisan, bukan pada bunyi kalimat semata.</li>
<li><strong>Latihan 1:</strong> Sebuah klaim terbukti, menjadi sasaran utama bab, dan memiliki dua hasil bantu. Susun label yang sesuai. <strong>Kunci:</strong> Beri label lemma pada dua hasil bantu jika keduanya dibuktikan untuk mendukung sasaran. Beri label teorema pada klaim sentral, lalu rujuk lemma yang digunakan dalam buktinya.</li>
<li><strong>Latihan 2:</strong> Sebuah klaim mengikuti hanya dengan menerapkan teorema yang baru dibuktikan pada satu nilai khusus. Klaim lain diduga benar, tetapi belum dibuktikan. Beri label keduanya. <strong>Kunci:</strong> Klaim pertama dapat diberi label korolari dengan menyebut teorema dasarnya. Klaim kedua harus diberi label konjektur dan dinyatakan belum terbukti; jangan memasukkannya sebagai akibat yang sudah sah.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Latihan ini menilai organisasi dan pelabelan klaim, bukan validitas teknik pembuktian yang dipakai untuk menetapkannya. Metode langsung atau kontraposisi tetap berada di Buku 15, kontradiksi di Buku 16, penyangkal, kasus, dan konstruktif di Buku 17, induksi di Buku 18–19, serta logika proposisional dan predikat di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Hierarki klaim menyatukan fungsi teorema, lemma, proposisi, korolari, dan konjektur yang dibahas pada Subbab A–D. Pengaturan struktur dan keterbacaan tulisan matematika dapat dirujuk pada Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 14–16, serta Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 14–16; Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menentukan label sebelum memahami ketergantungan klaim; buat peta penggunaan terlebih dahulu. Kesalahan lain ialah menyusun korolari sebelum teorema yang menjadi dasarnya atau menyebut konjektur sebagai hasil terbukti; urutkan berdasarkan bukti dan nyatakan status setiap klaim dengan akurat.</p>

<p><strong>Catatan:</strong> Dalam penyuntingan akhir, periksa kembali bahwa setiap rujukan nomor hasil mengarah ke pernyataan yang benar.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Memisahkan Hipotesis dan Kesimpulan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca mengenali syarat yang diberikan dan pernyataan yang harus dibuktikan, termasuk ketika keduanya tidak ditandai dengan kata “jika” dan “maka”. Perhatian khusus diberikan pada pernyataan biimplikasi, yang menuntut dua arah pembuktian, serta pada risiko menukar hipotesis dengan kesimpulan.</p>

<details>
<summary><h3>A. Mengidentifikasi bagian 'jika' dan bagian 'maka'</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menandai hipotesis dan kesimpulan dalam pernyataan bersyarat berbentuk “jika ..., maka ...”. Pembaca juga dapat menuliskan struktur pernyataan tersebut dengan notasi yang konsisten.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hipotesis adalah syarat yang diasumsikan berlaku dalam pernyataan bersyarat.</li>
<li>Kesimpulan adalah pernyataan yang harus berlaku ketika hipotesis dipenuhi.</li>
<li>Dalam bentuk “jika $P$, maka $Q$”, $P$ merupakan hipotesis dan $Q$ merupakan kesimpulan.</li>
<li>Penanda “jika” dan “maka” menunjukkan urutan logis, bukan urutan yang boleh ditukar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pernyataan bersyarat berbentuk “jika $P$, maka $Q$” ditulis $P \Rightarrow Q$. Simbol $P$ menyatakan hipotesis atau syarat, sedangkan $Q$ menyatakan kesimpulan atau hal yang dituju. Notasi ini hanya menandai hubungan bersyarat; untuk menulis pembuktian, penulis tetap perlu menjelaskan alasan yang menghubungkan $P$ dengan $Q$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengurai pernyataan bersyarat, lakukan langkah berikut.</p>
<ol>
<li>Temukan syarat yang diperkenalkan oleh kata “jika”.</li>
<li>Temukan pernyataan yang mengikuti kata “maka”.</li>
<li>Tulis syarat sebagai hipotesis $P$ dan pernyataan tujuan sebagai kesimpulan $Q$.</li>
<li>Periksa kembali bahwa bentuk yang tercatat adalah $P \Rightarrow Q$, bukan $Q \Rightarrow P$.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Pernyataan: “Jika bilangan bulat $n$ habis dibagi $6$, maka $n$ habis dibagi $3$.” Hipotesisnya adalah “$n$ habis dibagi $6$”, dan kesimpulannya adalah “$n$ habis dibagi $3$”. Untuk melihat hubungan keduanya, dari hipotesis terdapat bilangan bulat $k$ sehingga $n=6k$. Karena $n=3(2k)$ dan $2k$ bilangan bulat, $n$ habis dibagi $3$. Jadi, pembuktian memakai syarat yang diberikan untuk membenarkan kesimpulan.</li>
<li><strong>Latihan 1:</strong> Pada pernyataan “Jika $x&gt;5$, maka $x&gt;2$”, tentukan hipotesis dan kesimpulannya. <strong>Kunci:</strong> Hipotesisnya adalah $x&gt;5$ dan kesimpulannya adalah $x&gt;2$. Bentuknya ialah $P \Rightarrow Q$, dengan $P$ berupa $x&gt;5$ dan $Q$ berupa $x&gt;2$.</li>
<li><strong>Latihan 2:</strong> Pada pernyataan “Jika suatu segitiga sama sisi, maka ketiga sisinya sama panjang”, tentukan hipotesis dan kesimpulannya. <strong>Kunci:</strong> Hipotesisnya adalah “segitiga itu sama sisi”. Kesimpulannya adalah “ketiga sisinya sama panjang”.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pengenalan hipotesis dan kesimpulan serta notasi ringkasnya. Subbab ini tidak mengajarkan metode pembuktian langsung atau kontraposisi yang menjadi cakupan Buku 15, pembuktian kontradiksi yang menjadi cakupan Buku 16, atau teori formal implikasi dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan bagi Subbab B, yang mengurai bentuk bersyarat tanpa penanda “jika” dan “maka”. Pemisahan syarat dan tujuan juga menjadi persiapan untuk menyusun bukti pada Buku 15 serta membaca struktur pernyataan dalam Rumpun 01–02. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 1–2; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menganggap bagian yang disebut lebih dahulu selalu merupakan hipotesis. Perbaikannya adalah mencari fungsi tiap bagian: syarat yang diasumsikan menjadi hipotesis, sedangkan pernyataan yang dituju menjadi kesimpulan.</p>

<p><strong>Catatan:</strong> Gunakan penandaan visual yang konsisten untuk hipotesis dan kesimpulan pada contoh naskah.</p>

</details>

<details>
<summary><h3>B. Mengenali bentuk tersamar pernyataan bersyarat</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah kalimat bersyarat yang tidak memakai susunan “jika ..., maka ...” menjadi bentuk hipotesis dan kesimpulan. Pembaca dapat menentukan arah hubungan dengan memperhatikan kata penghubung yang digunakan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>“$P$ hanya jika $Q$” menyatakan bahwa $Q$ merupakan syarat bagi $P$, sehingga arahnya $P \Rightarrow Q$.</li>
<li>“$P$ jika $Q$” menyatakan bahwa $Q$ menjadi syarat bagi $P$, sehingga arahnya $Q \Rightarrow P$.</li>
<li>“$P$ setiap kali $Q$” atau “$P$ kapan pun $Q$ terjadi” menyatakan $Q \Rightarrow P$.</li>
<li>Frasa “semua objek yang memenuhi $P$ memiliki sifat $Q$” dapat dibaca sebagai pernyataan bersyarat dari $P$ ke $Q$.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk dua pernyataan $P$ dan $Q$, bentuk “$P$ hanya jika $Q$” berarti $P \Rightarrow Q$, sedangkan bentuk “$P$ jika $Q$” berarti $Q \Rightarrow P$. Simbol $P$ dan $Q$ masing-masing menyatakan pernyataan yang dihubungkan; posisi atau fungsi kata “jika” menentukan arah syarat dan tujuan, bukan sekadar urutan kalimat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan prosedur berikut untuk mengurai bentuk tersamar.</p>
<ol>
<li>Garisbawahi kata penghubung, misalnya “hanya jika”, “jika”, atau “setiap kali”.</li>
<li>Tentukan pernyataan mana yang menjadi syarat berdasarkan makna kata penghubung.</li>
<li>Tulis ulang kalimat dalam bentuk “Jika [syarat], maka [tujuan]”.</li>
<li>Catat hasilnya sebagai $P \Rightarrow Q$ dengan $P$ sebagai hipotesis dan $Q$ sebagai kesimpulan.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Pernyataan: “Suatu bilangan bulat genap hanya jika bilangan itu habis dibagi $2$.” Misalkan $E$ berarti “bilangan bulat itu genap” dan $D$ berarti “bilangan itu habis dibagi $2$”. Frasa “$E$ hanya jika $D$” berarti $E \Rightarrow D$. Jadi, hipotesisnya adalah bilangan itu genap dan kesimpulannya adalah bilangan itu habis dibagi $2$. Berdasarkan definisi bilangan genap, bilangan tersebut berbentuk $n=2k$ untuk suatu bilangan bulat $k$, sehingga habis dibagi $2$.</li>
<li><strong>Latihan 1:</strong> Uraikan “$x$ positif jika $x&gt;3$” menjadi bentuk “jika ..., maka ...”. <strong>Kunci:</strong> Bentuknya adalah “Jika $x&gt;3$, maka $x$ positif.” Hipotesisnya $x&gt;3$ dan kesimpulannya $x&gt;0$; kesimpulan mengikuti karena setiap bilangan yang lebih besar dari $3$ juga lebih besar dari $0$.</li>
<li><strong>Latihan 2:</strong> Uraikan “Setiap persegi adalah persegi panjang” menjadi bentuk bersyarat dan tentukan bagiannya. <strong>Kunci:</strong> Bentuk bersyaratnya adalah “Jika suatu bangun merupakan persegi, maka bangun itu merupakan persegi panjang.” Hipotesisnya adalah bangun tersebut persegi; kesimpulannya adalah bangun tersebut persegi panjang.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pembacaan bahasa sehari-hari dan penentuan arah hipotesis-kesimpulan. Subbab ini tidak membahas tabel kebenaran atau formalitas logika predikat yang menjadi cakupan Rumpun 01–02, dan tidak mengajarkan metode pembuktian dalam Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan identifikasi dasar pada Subbab A dan menyiapkan pencatatan tujuan bukti pada Subbab C. Ketelitian membaca kalimat juga membantu pembaca memahami pernyataan teorema sebelum mempelajari metode pembuktian pada Buku 15. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 1–2; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khas adalah membaca “$P$ hanya jika $Q$” sebagai $Q \Rightarrow P$. Perbaikannya adalah menulis ulang frasa itu sebagai “Jika $P$, maka $Q$” sebelum menetapkan hipotesis dan kesimpulan.</p>

<p><strong>Catatan:</strong> Berikan contoh pasangan kalimat yang berbeda arah agar fungsi “jika” dan “hanya jika” terlihat jelas.</p>

</details>

<details>
<summary><h3>C. Menuliskan daftar 'Diketahui' dan 'Akan dibuktikan'</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyajikan informasi awal sebagai daftar “Diketahui” dan sasaran sebagai “Akan dibuktikan”. Pembaca dapat memastikan bahwa daftar tersebut tidak mencampur syarat dengan hasil yang hendak ditunjukkan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bagian “Diketahui” mencatat hipotesis dan definisi yang relevan dengan soal.</li>
<li>Bagian “Akan dibuktikan” mencatat kesimpulan yang diminta, bukan kesimpulan antara yang belum diperoleh.</li>
<li>Setiap simbol dalam daftar perlu diberi arti atau diperkenalkan melalui kalimat yang jelas.</li>
<li>Susunan tersebut membantu pembaca memeriksa apakah setiap langkah bukti berangkat dari informasi yang sah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk pernyataan bersyarat $P \Rightarrow Q$, daftar “Diketahui” memuat $P$ beserta batasan objek yang dinyatakan, sedangkan “Akan dibuktikan” memuat $Q$. Simbol $P$ menyatakan hipotesis, $Q$ menyatakan kesimpulan, dan tanda $\Rightarrow$ menyatakan bahwa $Q$ harus mengikuti dari $P$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun kerangka awal bukti dengan langkah berikut.</p>
<ol>
<li>Tetapkan objek yang dibicarakan, misalnya bilangan bulat $n$.</li>
<li>Salin semua syarat soal ke bagian “Diketahui” tanpa mengubah maknanya.</li>
<li>Salin sasaran soal ke bagian “Akan dibuktikan”.</li>
<li>Periksa bahwa sasaran tidak sudah diasumsikan sebagai salah satu syarat.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Soal: “Buktikan bahwa jika bilangan bulat $n$ genap, maka $n^2$ genap.” Kerangka awalnya adalah:<br><em>Diketahui:</em> $n \in \mathbb{Z}$ dan $n$ genap.<br><em>Akan dibuktikan:</em> $n^2$ genap.<br>Untuk melengkapi bukti, karena $n$ genap, terdapat $k \in \mathbb{Z}$ sehingga $n=2k$. Maka $n^2=(2k)^2=2(2k^2)$. Karena $2k^2 \in \mathbb{Z}$, definisi bilangan genap memberi bahwa $n^2$ genap. Kerangka tersebut memisahkan syarat soal dari sasaran sebelum alasan pembuktian ditulis.</li>
<li><strong>Latihan 1:</strong> Untuk soal “Jika $a$ dan $b$ bilangan bulat genap, buktikan bahwa $a+b$ genap”, tuliskan bagian “Diketahui” dan “Akan dibuktikan”. <strong>Kunci:</strong> <em>Diketahui:</em> $a,b \in \mathbb{Z}$, $a$ genap, dan $b$ genap. <em>Akan dibuktikan:</em> $a+b$ genap. Bagian “Diketahui” mencatat sifat kedua bilangan, sedangkan bagian “Akan dibuktikan” mencatat sifat jumlahnya.</li>
<li><strong>Latihan 2:</strong> Untuk soal “Jika $x&gt;0$, buktikan bahwa $x+2&gt;2$”, tuliskan bagian “Diketahui” dan “Akan dibuktikan”. <strong>Kunci:</strong> <em>Diketahui:</em> $x&gt;0$. <em>Akan dibuktikan:</em> $x+2&gt;2$. Syarat $x&gt;0$ tidak boleh dicantumkan sebagai sasaran; sasaran yang diminta adalah ketaksamaan $x+2&gt;2$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pengorganisasian informasi awal dan sasaran bukti. Contoh pembuktian digunakan untuk memperlihatkan hubungan kerangka dengan isi bukti, bukan untuk mengajarkan metode langsung atau kontraposisi yang menjadi cakupan Buku 15; pembuktian kontradiksi, konstruktif, kasus, dan induksi dibahas dalam Buku 16–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan hasil penguraian kalimat pada Subbab A dan B, lalu menyiapkan pembahasan kewajiban dua arah pada Subbab D. Kerangka “Diketahui” dan “Akan dibuktikan” dapat digunakan ketika membaca teorema pada Buku 15–19. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 1–2; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca kadang memasukkan kesimpulan ke bagian “Diketahui”, sehingga sasaran seolah-olah telah diasumsikan. Perbaikannya adalah menyalin syarat dari soal ke bagian “Diketahui” dan menyalin kalimat setelah kata “buktikan” ke bagian “Akan dibuktikan”.</p>

<p><strong>Catatan:</strong> Pastikan setiap contoh latihan memberi batasan domain seperti $n \in \mathbb{Z}$ jika batasan itu diperlukan.</p>

</details>

<details>
<summary><h3>D. Pernyataan biimplikasi dan kewajiban dua arah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menguraikan pernyataan “jika dan hanya jika” menjadi dua pernyataan bersyarat. Pembaca dapat mencatat kedua arah tersebut sebagai dua sasaran bukti yang terpisah.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Biimplikasi menghubungkan dua pernyataan dengan arah dari $P$ ke $Q$ dan dari $Q$ ke $P$.</li>
<li>Menetapkan satu arah saja belum memenuhi tuntutan “jika dan hanya jika”.</li>
<li>Setiap arah memiliki hipotesis dan kesimpulannya sendiri.</li>
<li>Daftar “Diketahui” dan “Akan dibuktikan” perlu dibuat terpisah untuk masing-masing arah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pernyataan “$P$ jika dan hanya jika $Q$” ditulis $P \Leftrightarrow Q$ dan menyatakan dua implikasi, yaitu $P \Rightarrow Q$ serta $Q \Rightarrow P$. Simbol $P$ dan $Q$ adalah pernyataan yang dihubungkan; $\Leftrightarrow$ menandai kewajiban untuk membuktikan kedua arah, bukan hanya salah satunya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan $P \Leftrightarrow Q$, tuliskan dua sasaran berikut.</p>
<ol>
<li>Arah pertama: “Jika $P$, maka $Q$”, dengan $P$ sebagai hipotesis dan $Q$ sebagai kesimpulan.</li>
<li>Arah kedua: “Jika $Q$, maka $P$”, dengan $Q$ sebagai hipotesis dan $P$ sebagai kesimpulan.</li>
<li>Periksa bahwa kedua arah telah dibahas sebelum menyatakan biimplikasi terbukti.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk bilangan bulat $n$, pernyataan “$n$ genap jika dan hanya jika terdapat $k \in \mathbb{Z}$ sehingga $n=2k$” merupakan pernyataan definisional. Arah pertama: diketahui $n$ genap; menurut definisi bilangan genap, terdapat $k \in \mathbb{Z}$ sehingga $n=2k$. Arah kedua: diketahui terdapat $k \in \mathbb{Z}$ sehingga $n=2k$; menurut definisi yang sama, $n$ genap. Kedua arah tercatat, sehingga tuntutan biimplikasi terpenuhi.</li>
<li><strong>Latihan 1:</strong> Uraikan “$P$ jika dan hanya jika $Q$” menjadi dua kalimat bersyarat. <strong>Kunci:</strong> Kedua kalimatnya adalah “Jika $P$, maka $Q$” dan “Jika $Q$, maka $P$”. Arah pertama membuktikan $P \Rightarrow Q$, sedangkan arah kedua membuktikan $Q \Rightarrow P$.</li>
<li><strong>Latihan 2:</strong> Tuliskan dua kewajiban pembuktian untuk “$n$ habis dibagi $4$ jika dan hanya jika $n=4k$ untuk suatu $k \in \mathbb{Z}$”. <strong>Kunci:</strong> Kewajiban pertama: jika $n$ habis dibagi $4$, maka terdapat $k \in \mathbb{Z}$ sehingga $n=4k$. Kewajiban kedua: jika terdapat $k \in \mathbb{Z}$ sehingga $n=4k$, maka $n$ habis dibagi $4$. Kedua arah mengikuti definisi “habis dibagi $4$”.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas struktur bahasa biimplikasi dan kewajiban menulis dua arah. Subbab ini tidak mengembangkan teori ekuivalensi formal dalam Rumpun 01–02 atau metode pembuktian khusus yang dibahas dalam Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperluas kerangka pada Subbab C dengan dua sasaran pembuktian. Subbab E membahas risiko menukar arah ketika menuliskan sasaran tersebut; gagasan dua arah ini juga menjadi prasyarat membaca pernyataan teorema di Buku 15–19. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 1–2; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khas adalah membuktikan $P \Rightarrow Q$ lalu langsung menyatakan $P \Leftrightarrow Q$. Perbaikannya adalah menambahkan kewajiban kedua, $Q \Rightarrow P$, dan mencatat alasan untuk arah itu secara terpisah.</p>

<p><strong>Catatan:</strong> Sajikan dua arah biimplikasi dalam paragraf atau butir terpisah agar tidak tampak sebagai satu kewajiban.</p>

</details>

<details>
<summary><h3>E. Mencegah tertukarnya hipotesis dengan kesimpulan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa apakah hipotesis dan kesimpulan telah ditempatkan pada arah yang benar. Pembaca dapat membedakan pernyataan bersyarat dari pernyataan yang diperoleh dengan menukar kedua bagiannya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Urutan $P \Rightarrow Q$ tidak sama dengan $Q \Rightarrow P$.</li>
<li>Menukar hipotesis dan kesimpulan menghasilkan pernyataan bersyarat lain yang perlu dinilai tersendiri.</li>
<li>Label “Diketahui” dan “Akan dibuktikan” harus mengikuti bunyi soal, bukan kemudahan pembuktian.</li>
<li>Pemeriksaan arah dapat dilakukan dengan menulis ulang setiap klaim dalam bentuk “Jika ..., maka ...”.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk pernyataan $P$ dan $Q$, pernyataan asal adalah $P \Rightarrow Q$, sedangkan pernyataan yang dibalik adalah $Q \Rightarrow P$. Dalam bentuk asal, $P$ adalah hipotesis dan $Q$ adalah kesimpulan; dalam bentuk yang dibalik, keduanya bertukar fungsi. Kesamaan isi atau kebenaran kedua bentuk tidak boleh diasumsikan hanya karena simbolnya sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pemeriksaan berikut sebelum menulis atau menilai bukti.</p>
<ol>
<li>Salin kalimat yang diminta untuk dibuktikan.</li>
<li>Tandai bagian yang mengikuti “jika” sebagai hipotesis dan bagian yang mengikuti “maka” sebagai kesimpulan.</li>
<li>Bandingkan urutan itu dengan bagian “Diketahui” dan “Akan dibuktikan”.</li>
<li>Jika urutannya berubah, nyatakan bahwa klaim yang sedang diperiksa adalah arah sebaliknya, bukan klaim asal.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim asal: “Jika bilangan bulat $n$ habis dibagi $4$, maka $n$ genap.” Hipotesisnya adalah $4$ membagi $n$, dan kesimpulannya adalah $n$ genap. Klaim yang tertukar ialah “Jika $n$ genap, maka $n$ habis dibagi $4$.” Kedua kalimat tersebut memiliki arah berbeda. Untuk melihat bahwa klaim kedua tidak boleh dianggap sebagai klaim asal, ambil $n=2$: bilangan ini genap, tetapi tidak habis dibagi $4$. Jadi, arah asal tidak boleh diganti dengan arah sebaliknya tanpa pembuktian tersendiri.</li>
<li><strong>Latihan 1:</strong> Pada klaim “Jika $m$ kelipatan $5$, maka $m$ kelipatan $10”, tunjukkan klaim yang diperoleh dengan menukar hipotesis dan kesimpulan. Apakah klaim baru otomatis mengikuti dari klaim asal? <strong>Kunci:</strong> Klaim yang ditukar adalah “Jika $m$ kelipatan $10$, maka $m$ kelipatan $5$.” Klaim baru tidak otomatis mengikuti dari klaim asal karena arah implikasinya berbeda. Klaim baru benar: jika $m=10k$ untuk suatu $k \in \mathbb{Z}$, maka $m=5(2k)$ dan $2k \in \mathbb{Z}$, sehingga $m$ kelipatan $5$. Kebenaran klaim baru memerlukan alasan untuk arah itu sendiri.</li>
<li><strong>Latihan 2:</strong> Seorang siswa menulis “Diketahui: $x+1&gt;4$; Akan dibuktikan: $x&gt;3$” untuk soal “Jika $x&gt;3$, maka $x+1&gt;4$.” Jelaskan pertukaran yang terjadi dan tuliskan susunan yang sesuai dengan soal. <strong>Kunci:</strong> Siswa menukar hipotesis dengan kesimpulan. Susunan yang sesuai adalah <em>Diketahui:</em> $x&gt;3$; <em>Akan dibuktikan:</em> $x+1&gt;4$. Dari $x&gt;3$, penambahan $1$ pada kedua ruas menghasilkan $x+1&gt;4$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemeriksaan arah pernyataan dan dampak pertukaran hipotesis-kesimpulan. Satu pemeriksaan numerik digunakan untuk menunjukkan bahwa arah sebaliknya tidak boleh diasumsikan; penyusunan metode contoh penyangkal secara sistematis menjadi cakupan Buku 17. Teori formal implikasi dan ekuivalensi tetap menjadi cakupan Rumpun 01–02, sedangkan metode pembuktian khusus dibahas dalam Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menutup urutan bab dengan menerapkan kembali pembedaan pada Subbab A–D, terutama pemeriksaan dua arah untuk biimplikasi. Ketelitian tersebut mendukung penulisan bukti pada Buku 15–19 dan pembacaan bahasa simbolik dalam Rumpun 01–02. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 1–2; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menganggap bahwa keberhasilan membuktikan satu arah sudah membenarkan arah sebaliknya. Perbaikannya adalah menulis kedua bentuk secara terpisah dan meminta alasan tersendiri untuk setiap arah.</p>

<p><strong>Catatan:</strong> Tandai dengan jelas ketika sebuah contoh beralih dari pernyataan asal ke arah sebaliknya.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Kata Sambung dan Frasa Transisi Bukti</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas fungsi kata transisi untuk menandai asumsi, hubungan antarlangkah, dan penutupan dalam paragraf bukti. Fokusnya ialah ketepatan bahasa dan keterlacakan alasan, bukan pengembangan metode pembuktian khusus.</p>

<details>
<summary><h3>A. Pemakaian 'Misalkan' dan 'Andaikan' yang tepat</h3></summary>

<p><strong>Brief:</strong> Kata “misalkan” dan “andaikan” memperkenalkan asumsi atau objek yang akan dibahas. Keduanya harus diikuti keterangan yang jelas tentang cakupan asumsi dan kaitannya dengan tujuan paragraf.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan asumsi yang berasal dari pernyataan soal dengan asumsi sementara yang dipakai pada suatu bagian bukti. Pembaca juga dapat menulis kalimat pembuka yang menyebut objek dan syaratnya secara lengkap.</p>

<h4>Poin bahasan</h4>
<ul>
<li>“Misalkan” lazim dipakai untuk menetapkan objek yang memenuhi syarat dalam pernyataan.</li>
<li>“Andaikan” menonjolkan asumsi yang sedang dipakai dalam suatu penalaran; jangan biarkan cakupannya tidak jelas.</li>
<li>Setelah kata pembuka, nyatakan syarat dan variabel secara eksplisit, lalu gunakan notasi yang sama pada langkah berikutnya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Asumsi adalah syarat yang diterima untuk keperluan paragraf atau bukti. Misalnya, $3\mid a$ berarti ada bilangan bulat $k$ sehingga $a=3k$. Untuk himpunan, $A\subseteq B$ menyatakan bahwa setiap anggota $A$ merupakan anggota $B$. Kata “misalkan” tidak mengubah arti notasi; kata itu hanya menandai pengenalan objek atau syarat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun pembuka dengan urutan: (1) pilih kata pembuka, (2) sebut objek, (3) nyatakan syaratnya, (4) jelaskan tujuan pemakaian asumsi. Contoh kerangka: “Misalkan $3\mid a$. Akan diturunkan bentuk yang diperlukan tentang $a$.” Untuk asumsi yang bersifat sementara, sebutkan ruang lingkupnya, misalnya “Andaikan untuk paragraf ini bahwa ...”. Jangan menyajikan asumsi sementara seolah-olah sudah menjadi fakta umum.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $3\mid a$ dan $5\mid b$. Berdasarkan definisi keterbagian, terdapat bilangan bulat $k$ dan $l$ sehingga $a=3k$ dan $b=5l$. Selain itu, misalkan $A\subseteq B$; maka setiap anggota $A$ juga anggota $B$. Pembuka ini jelas karena setiap syarat dilekatkan pada objek yang tepat dan langsung dijelaskan makna notasinya.</li>
<li><strong>Latihan 1:</strong> Perbaiki “Misalkan terbagi 3.” <strong>Kunci:</strong> “Misalkan $3\mid a$. Dengan demikian, terdapat bilangan bulat $k$ sehingga $a=3k$.”</li>
<li><strong>Latihan 2:</strong> Tulis pembuka untuk $A\subseteq B$. <strong>Kunci:</strong> “Misalkan $A\subseteq B$. Artinya, setiap anggota $A$ juga merupakan anggota $B$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pilihan frasa dan penetapan asumsi, bukan pembuktian langsung atau kontraposisi dalam Buku 15, kontradiksi dalam Buku 16, ataupun strategi penyangkal, kasus, dan konstruktif dalam Buku 17. Notasi dan bentuk pernyataan logika formal tetap berada dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Ketepatan pembuka membantu pembaca mengenali titik awal penalaran dan mencegah pergantian asumsi tanpa penanda. Keterampilan ini mendukung penyusunan paragraf pada subbab B dan D. Rujukan penulisan: Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2; Hammack, R. (2018), <em>Book of Proof</em>, Bab 4. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis “Misalkan $3\mid a$” lalu memakai bilangan bulat pengali tanpa memperkenalkannya; perbaiki dengan menyatakan keberadaan $k$ dan persamaan $a=3k$. Kesalahan kedua ialah memakai “andaikan” tanpa memberi tahu apakah asumsi berlaku untuk satu kalimat atau seluruh paragraf; nyatakan cakupannya.</p>

<p><strong>Catatan:</strong> Setiap asumsi yang diperkenalkan perlu tetap dapat dilacak sampai penggunaannya selesai.</p>

</details>

<details>
<summary><h3>B. Pemakaian 'Akibatnya', 'Maka', dan 'Oleh karena itu'</h3></summary>

<p><strong>Brief:</strong> Ketiga frasa ini menandai hubungan antara alasan yang telah ditulis dan kesimpulan yang menyusul. Pemilihannya harus membuat hubungan tersebut mudah diperiksa, bukan menggantikan alasan yang hilang.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat memilih transisi yang sesuai dengan fungsi kalimat berikutnya dan menuliskan alasan penghubungnya. Setiap kesimpulan dalam contoh dapat ditelusuri ke fakta sebelumnya tanpa bergantung pada kata transisi saja.</p>

<h4>Poin bahasan</h4>
<ul>
<li>“Akibatnya” menekankan bahwa hasil berikut merupakan konsekuensi dari fakta yang baru disebutkan.</li>
<li>“Maka” memberi penanda ringkas untuk menyatakan hasil setelah alasan yang memadai.</li>
<li>“Oleh karena itu” cocok untuk merangkum rangkaian alasan; jangan menggunakannya sebagai pengganti penjelasan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Transisi inferensial ialah ungkapan bahasa yang menunjukkan bahwa suatu kalimat mengikuti fakta sebelumnya. Jika $3\mid a$, definisinya memberi bilangan bulat $k$ dengan $a=3k$. Jika $5\mid b$, terdapat bilangan bulat $l$ dengan $b=5l$. Kesimpulan yang memakai fakta itu perlu menyebut hubungan yang benar-benar didukung oleh definisi tersebut.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pola: fakta terdahulu, alasan penghubung, lalu kesimpulan. Prosedur: (1) identifikasi fakta yang tersedia, (2) tentukan aturan atau definisi yang menghubungkannya dengan hasil, (3) tulis hasil, (4) pilih “akibatnya”, “maka”, atau “oleh karena itu” sesuai penekanan. Misalnya, dari $A\subseteq B$ dan $x\in A$, gunakan definisi inklusi untuk menyimpulkan $x\in B$; kata “maka” tidak menghapus keperluan menyebut definisi itu.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $3\mid a$ dan $5\mid b$. Terdapat bilangan bulat $k,l$ dengan $a=3k$ dan $b=5l$. Akibatnya, $a+b=3k+5l$. Jika juga $A\subseteq B$ dan $x\in A$, definisi inklusi memberikan $x\in B$. Setiap transisi di sini menghubungkan fakta yang dinyatakan dengan hasil yang dapat diperiksa.</li>
<li><strong>Latihan 1:</strong> Lengkapi: $A\subseteq B$ dan $x\in A$. “..., $x\in B$.” <strong>Kunci:</strong> “Maka, $x\in B$, berdasarkan definisi $A\subseteq B$.”</li>
<li><strong>Latihan 2:</strong> Tulis hubungan dari $3\mid a$ menuju bentuk $a=3k$. <strong>Kunci:</strong> “Karena $3\mid a$, terdapat bilangan bulat $k$ sehingga $a=3k$. Oleh karena itu, $a$ dapat ditulis sebagai tiga kali bilangan bulat.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengatur transisi antarkalimat, bukan mengajarkan metode langsung atau kontraposisi Buku 15 maupun kontradiksi Buku 16. Strategi penyangkal, kasus, konstruktif, dan induksi dalam Buku 17–19 tidak dibahas. Bentuk formal logika termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Transisi yang tepat membuat urutan alasan terlihat dan menyiapkan penutupan yang dibahas pada subbab C. Pembaca tetap harus memeriksa kebenaran hubungan matematis, bukan hanya kelancaran bunyi kalimat. Rujukan penulisan: Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2; Hammack, R. (2018), <em>Book of Proof</em>, Bab 4. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis “oleh karena itu” sebelum kesimpulan yang tidak mengikuti fakta sebelumnya; tambahkan alasan penghubung atau ubah kesimpulan. Kesalahan kedua ialah mengulang transisi pada setiap kalimat; gunakan kata sambung hanya ketika hubungan perlu ditandai.</p>

<p><strong>Catatan:</strong> Transisi menandai hubungan, sedangkan definisi dan alasanlah yang membenarkannya.</p>

</details>

<details>
<summary><h3>C. Pemakaian 'Dengan demikian' dan 'Terbukti' sebagai penutup</h3></summary>

<p><strong>Brief:</strong> Penutup merangkum bahwa sasaran paragraf telah dicapai. “Dengan demikian” menghubungkan hasil akhir dengan rangkaian alasan, sedangkan “terbukti” menandai selesainya pembuktian yang memang telah memenuhi sasaran.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menulis kalimat penutup yang menyatakan kembali kesimpulan secara tepat dan sejalan dengan tujuan. Pembaca juga dapat menghindari penggunaan “terbukti” sebelum seluruh klaim yang diperlukan sudah didukung.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Penutup harus merujuk pada kesimpulan yang benar-benar sudah diturunkan.</li>
<li>“Dengan demikian” menandai simpulan; sebutkan isi simpulan, bukan hanya frasanya.</li>
<li>“Terbukti” digunakan setelah alasan lengkap dan sasaran yang dibuktikan jelas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kalimat penutup adalah kalimat yang menyatakan capaian akhir suatu paragraf atau bukti. Untuk $A\subseteq B$, sasaran yang relevan dapat dinyatakan sebagai “setiap anggota $A$ merupakan anggota $B$”. Untuk keterbagian, $3\mid a$ berarti $a=3k$ bagi suatu bilangan bulat $k$. Penutup tidak memperluas klaim melampaui syarat yang telah ditetapkan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun penutup dengan langkah berikut: (1) cocokkan hasil akhir dengan sasaran, (2) pastikan setiap bagian sasaran telah dibahas, (3) nyatakan kesimpulan dengan istilah atau notasi yang konsisten, (4) tambahkan “dengan demikian” atau “terbukti” jika membantu pembaca. Pola: alasan terakhir; “Dengan demikian, [sasaran].” Untuk penutup bukti: “[rangkuman alasan]. Jadi, pernyataan yang dimaksud terbukti.” Hindari penutup yang hanya berbunyi “Terbukti.”</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $A\subseteq B$. Ambil sebarang $x\in A$. Berdasarkan definisi inklusi, $x\in B$. Karena $x$ dipilih sebarang dari $A$, setiap anggota $A$ berada di $B$. Dengan demikian, $A\subseteq B$ sesuai makna inklusi yang digunakan. Penutup menyatakan kembali sasaran dan didukung oleh alasan tentang anggota sebarang.</li>
<li><strong>Latihan 1:</strong> Tutup paragraf: $3\mid a$, sehingga $a=3k$ untuk suatu bilangan bulat $k$. <strong>Kunci:</strong> “Dengan demikian, $a$ dapat dinyatakan sebagai tiga kali suatu bilangan bulat, sesuai definisi $3\mid a$.”</li>
<li><strong>Latihan 2:</strong> Perbaiki penutup “Terbukti” setelah menunjukkan $x\in A$ dan $A\subseteq B$. <strong>Kunci:</strong> “Karena $A\subseteq B$ dan $x\in A$, diperoleh $x\in B$. Dengan demikian, keanggotaan $x$ dalam $B$ terbukti.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penutupan paragraf, tidak menentukan strategi pembuktian. Metode langsung dan kontraposisi berada di Buku 15, kontradiksi di Buku 16, strategi lain di Buku 17, serta induksi di Buku 18–19; logika formal berada di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Penutup yang baik menyambungkan alasan dalam subbab B dengan sasaran yang telah dibuka melalui “misalkan” pada subbab A. Ia juga memudahkan penyunting memeriksa apakah paragraf selesai tanpa klaim tambahan. Rujukan penulisan: Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2; Hammack, R. (2018), <em>Book of Proof</em>, Bab 4. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis “terbukti” sebelum alasan terakhir; tempatkan penanda sesudah kesimpulan. Kesalahan kedua ialah menutup dengan klaim lebih luas daripada yang dibahas; batasi kalimat pada sasaran awal.</p>

<p><strong>Catatan:</strong> Penutup yang efektif menyebutkan hasil, bukan sekadar menandai bahwa tulisan berhenti.</p>

</details>

<details>
<summary><h3>D. Kata sambung paralel: 'Di sisi lain', 'Selanjutnya', 'Serupa'</h3></summary>

<p><strong>Brief:</strong> Kata sambung paralel mengatur dua bagian yang memiliki hubungan tertentu. “Di sisi lain” memperkenalkan sisi pembahasan lain, “selanjutnya” mengurutkan langkah, dan “serupa” menunjukkan kemiripan yang perlu dijelaskan batasnya.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat memilih transisi sesuai hubungan antara dua kalimat atau paragraf. Pembaca dapat menambahkan keterangan yang membuat perbandingan, urutan, atau kemiripan itu dapat diperiksa.</p>

<h4>Poin bahasan</h4>
<ul>
<li>“Di sisi lain” tidak otomatis berarti pertentangan; jelaskan sisi berbeda yang sedang dibahas.</li>
<li>“Selanjutnya” menandai langkah berikutnya dalam urutan, bukan alasan matematis.</li>
<li>“Serupa” harus diikuti penjelasan mengenai bagian yang sama dan bagian yang berbeda.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Transisi paralel ialah penanda hubungan penyajian antara dua bagian yang setara, berurutan, atau dibandingkan. Misalnya, $3\mid a$ dan $5\mid b$ memakai bentuk definisi keterbagian yang serupa, tetapi pengalinya berbeda. Demikian pula, $A\subseteq B$ dan $C\subseteq D$ sama-sama dapat dijelaskan melalui keanggotaan, tanpa menyatakan bahwa himpunan-himpunan itu sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan empat langkah: (1) tentukan hubungan kedua bagian, (2) pilih penanda yang cocok, (3) nyatakan apa yang sejajar atau berbeda, (4) periksa bahwa frasa tidak menyatakan hubungan yang lebih kuat daripada faktanya. Pola “Selanjutnya” cocok untuk urutan. Pola “Serupa” cocok untuk menerapkan penjelasan yang sama pada objek baru setelah syarat objek itu disebut. Gunakan “di sisi lain” hanya bila memang ada sisi lain yang relevan.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $3\mid a$ dan $5\mid b$. Untuk $a$, terdapat bilangan bulat $k$ sehingga $a=3k$. Serupa, untuk $b$, terdapat bilangan bulat $l$ sehingga $b=5l$; koefisien pengali berbeda, tetapi bentuk penjelasannya sama. Selanjutnya, jika $A\subseteq B$ dan $x\in A$, definisi inklusi memberi $x\in B$. Contoh ini membedakan kemiripan bentuk dari kesamaan objek.</li>
<li><strong>Latihan 1:</strong> Lengkapi kalimat tentang $A\subseteq B$ dan $C\subseteq D$. <strong>Kunci:</strong> “Serupa, setiap anggota $C$ merupakan anggota $D$, berdasarkan $C\subseteq D$.”</li>
<li><strong>Latihan 2:</strong> Tulis transisi untuk menguraikan $3\mid a$, lalu $5\mid b$. <strong>Kunci:</strong> “Pertama, dari $3\mid a$ terdapat $k\in\mathbb{Z}$ dengan $a=3k$. Selanjutnya, dari $5\mid b$ terdapat $l\in\mathbb{Z}$ dengan $b=5l$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Fokus subbab ini ialah pengaturan bahasa untuk langkah paralel, bukan pembuktian dengan kasus dalam Buku 17. Tidak dibahas pula metode langsung atau kontraposisi Buku 15, kontradiksi Buku 16, induksi Buku 18–19, maupun logika formal Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Transisi paralel berguna ketika satu definisi diterapkan pada beberapa objek atau ketika paragraf memuat tahap yang berurutan. Hubungannya dengan subbab B terletak pada keharusan menyatakan alasan, sedangkan subbab E membahas penanda yang tidak memberi informasi cukup. Rujukan penulisan: Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2; Hammack, R. (2018), <em>Book of Proof</em>, Bab 4. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memakai “di sisi lain” tanpa benar-benar membahas sisi berbeda; gantilah dengan penanda urutan jika hanya berpindah langkah. Kesalahan kedua ialah menulis “serupa” tanpa menyebut keserupaannya; nyatakan struktur yang sama dan syarat yang berubah.</p>

<p><strong>Catatan:</strong> Penanda paralel memperjelas susunan, tetapi tidak membuktikan kesimpulan dengan sendirinya.</p>

</details>

<details>
<summary><h3>E. Menghindari transisi hampa seperti 'jelas terlihat'</h3></summary>

<p><strong>Brief:</strong> Ungkapan seperti “jelas terlihat” sering memberi kesan bahwa alasan telah diberikan, padahal pembaca belum diberi langkah yang dapat diperiksa. Penggantinya ialah pernyataan fakta, definisi, atau hubungan yang menjelaskan mengapa kesimpulan berlaku.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali transisi hampa dan menggantinya dengan alasan eksplisit. Dalam hasil revisi, setiap kesimpulan lokal didukung oleh fakta yang tertulis atau rujukan jelas pada definisi yang digunakan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>“Jelas” dan “terlihat” tidak menjelaskan sumber suatu kesimpulan.</li>
<li>Nyatakan fakta penghubung, misalnya pengali bilangan bulat atau konsekuensi definisi inklusi.</li>
<li>Jika langkah memang singkat, tulis alasan ringkas alih-alih menuntut pembaca menebaknya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Transisi hampa ialah frasa penghubung yang tidak menyebut alasan matematis bagi kesimpulan yang menyusul. Misalnya, dari $3\mid a$ dapat dinyatakan bahwa ada $k\in\mathbb{Z}$ dengan $a=3k$; inilah alasan yang dapat diperiksa. Dari $A\subseteq B$ dan $x\in A$ dapat disimpulkan $x\in B$ berdasarkan definisi inklusi, bukan karena “jelas terlihat”.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk merevisi frasa hampa: (1) tandai kesimpulan setelah frasa itu, (2) tanyakan fakta mana yang mendukungnya, (3) tulis definisi atau hubungan yang dipakai, (4) pastikan alasan tersebut cukup. Pola revisi: “Jelas terlihat bahwa [kesimpulan]” menjadi “Karena [fakta dan alasan], maka [kesimpulan].” Bila alasan tidak dapat ditemukan, kesimpulan perlu diperiksa, bukan sekadar diperhalus bahasanya.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Kalimat mentah: “Jelas terlihat bahwa $x\in B$.” Revisi: “Karena $A\subseteq B$ dan $x\in A$, definisi inklusi menyatakan bahwa setiap anggota $A$ merupakan anggota $B$. Jadi, $x\in B$.” Pada keterbagian, jangan menulis “jelas $a=3k$”; tulis, “Karena $3\mid a$, terdapat $k\in\mathbb{Z}$ sehingga $a=3k$.”</li>
<li><strong>Latihan 1:</strong> Revisi “Jelas $b=5l$” jika diketahui $5\mid b$. <strong>Kunci:</strong> “Karena $5\mid b$, berdasarkan definisi keterbagian terdapat bilangan bulat $l$ sehingga $b=5l$.”</li>
<li><strong>Latihan 2:</strong> Revisi “Terlihat bahwa $x\in B$” jika diketahui $A\subseteq B$ dan $x\in A$. <strong>Kunci:</strong> “Dari $A\subseteq B$, setiap anggota $A$ merupakan anggota $B$. Karena $x\in A$, diperoleh $x\in B$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas mutu alasan yang dituliskan dan pilihan bahasa, bukan metode pembuktian baru. Metode langsung atau kontraposisi, kontradiksi, strategi penyangkal/kasus/konstruktif, induksi, serta logika formal masing-masing berada di Buku 15–19 dan Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Penghilangan transisi hampa memperkuat semua subbab sebelumnya: asumsi menjadi jelas, hubungan antarlangkah terbaca, dan penutup dapat diverifikasi. Kebiasaan ini juga membantu penyunting menemukan celah penalaran sebelum memperbaiki gaya kalimat. Rujukan penulisan: Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2; Hammack, R. (2018), <em>Book of Proof</em>, Bab 4. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah mengira kata “jelas” merupakan alasan; ganti dengan definisi atau fakta penghubung. Kesalahan kedua ialah menghapus frasa itu tetapi membiarkan lompatan penalaran; lengkapi langkah yang hilang sebelum menyunting gaya.</p>

<p><strong>Catatan:</strong> Pembaca seharusnya dapat memeriksa alasan tanpa harus menebak maksud penulis.</p>

</details>

<details>
<summary><h3>F. Latihan menyambung langkah mentah menjadi paragraf bukti</h3></summary>

<p><strong>Brief:</strong> Subbab ini melatih penyusunan langkah-langkah singkat menjadi paragraf yang runtut dan dapat diperiksa. Penyambungan dilakukan dengan menjaga syarat, notasi, alasan, dan sasaran tetap konsisten.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah catatan mentah menjadi paragraf yang memiliki pembuka, urutan alasan, dan penutup. Hasil akhir harus mempertahankan semua fakta yang diberikan serta tidak menambahkan kesimpulan yang tidak didukung.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kelompokkan catatan menurut peran: asumsi, definisi, langkah penghubung, dan hasil.</li>
<li>Pilih transisi berdasarkan hubungan antarlangkah, bukan sekadar variasi kata.</li>
<li>Periksa kembali apakah setiap kesimpulan bersumber dari fakta yang telah disebutkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Langkah mentah adalah catatan singkat yang memuat fakta matematis tanpa susunan kalimat lengkap. Paragraf bukti menyajikan fakta itu dalam urutan yang membuat alasan dan kesimpulan dapat diikuti. Notasi $3\mid a$ dan $5\mid b$ masing-masing berarti ada pengali bilangan bulat yang menghasilkan $a$ dan $b$; $A\subseteq B$ berarti setiap anggota $A$ berada di $B$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ikuti prosedur: (1) baca sasaran dan data, (2) pilih kalimat pembuka dengan “misalkan”, (3) uraikan definisi yang diperlukan, (4) sambungkan hasil dengan “maka”, “akibatnya”, atau penanda urutan yang tepat, (5) tulis penutup yang kembali pada sasaran, (6) hapus pengulangan dan transisi hampa. Pemeriksaan akhir: setiap kata ganti memiliki rujukan, setiap simbol telah dikenalkan, dan setiap “oleh karena itu” diikuti kesimpulan yang beralasan.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Langkah mentah: $A\subseteq B$; $x\in A$; definisi inklusi; $x\in B$. Paragraf: “Misalkan $A\subseteq B$, dan ambil $x\in A$. Berdasarkan definisi inklusi, setiap anggota $A$ merupakan anggota $B$. Karena $x\in A$, maka $x\in B$. Dengan demikian, dari $A\subseteq B$ dan $x\in A$ diperoleh $x\in B$.” Urutan ini menyebut asumsi, alasan, lalu hasil tanpa menambah klaim.</li>
<li><strong>Latihan 1:</strong> Sambungkan: $3\mid a$; definisi keterbagian; $a=3k$. <strong>Kunci:</strong> “Misalkan $3\mid a$. Berdasarkan definisi keterbagian, terdapat bilangan bulat $k$ sehingga $a=3k$. Dengan demikian, $a$ merupakan tiga kali suatu bilangan bulat.”</li>
<li><strong>Latihan 2:</strong> Sambungkan: $5\mid b$; $A\subseteq B$; $b=5l$; anggota $A$ berada di $B$. <strong>Kunci:</strong> “Misalkan $5\mid b$ dan $A\subseteq B$. Dari $5\mid b$, terdapat bilangan bulat $l$ sehingga $b=5l$. Selanjutnya, berdasarkan $A\subseteq B$, setiap anggota $A$ merupakan anggota $B$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Latihan ini hanya mengolah bahasa dan urutan penyajian fakta yang sudah tersedia. Latihan tidak mengajarkan metode langsung/kontraposisi Buku 15, kontradiksi Buku 16, penyangkal/kasus/konstruktif Buku 17, induksi Buku 18–19, atau logika formal Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Latihan menggabungkan pembuka pada subbab A, transisi pada subbab B dan D, penutup pada subbab C, serta penyuntingan pada subbab E. Kebiasaan menulis ulang langkah mentah membantu menghasilkan uraian yang konsisten tanpa mengaburkan isi matematis. Rujukan penulisan: Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2; Hammack, R. (2018), <em>Book of Proof</em>, Bab 4. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menyusun kalimat yang lancar tetapi tidak menyertakan definisi penghubung; tambahkan alasan tepat di dekat kesimpulan. Kesalahan kedua ialah mengubah simbol atau objek di tengah paragraf; pertahankan notasi awal atau jelaskan perubahan sebelum memakainya.</p>

<p><strong>Catatan:</strong> Penyuntingan bahasa harus mempertahankan, bukan menggantikan, ketepatan alasan matematis.</p>

</details>
</details>

<details>
<summary><h2>Bab 8: Pemilihan Notasi dan Pengenalan Lambang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memilih dan memperkenalkan notasi agar setiap lambang memiliki arti yang jelas serta tetap konsisten sepanjang bukti. Pembaca berlatih memeriksa semesta variabel, benturan nama, indeks, tanda kurung, dan notasi himpunan dalam draf bukti.</p>

<details>
<summary><h3>A. Prinsip hemat dan lazim dalam memilih simbol</h3></summary>

<p><strong>Brief:</strong> Pilih notasi yang ringkas, lazim, dan mudah dibedakan; jangan menukar kejelasan dengan keringkasan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat memilih simbol yang sesuai untuk objek dalam suatu argumen dan menjelaskan arti setiap simbol saat pertama kali digunakan. Pembaca juga dapat memperbaiki notasi yang berlebihan atau mudah tertukar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gunakan simbol yang lazim untuk objek yang dimaksud, seperti $n$ untuk bilangan bulat dan $A,B$ untuk himpunan, kecuali konteks memerlukan pilihan lain.</li>
  <li>Gunakan satu simbol untuk satu objek yang sama sepanjang bukti, dan hindari memperkenalkan simbol yang tidak diperlukan.</li>
  <li>Pilih huruf yang mudah dibedakan secara visual, misalnya $i$ dan $j$ untuk indeks serta $x$ dan $y$ untuk unsur.</li>
  <li>Jelaskan pilihan simbol yang tidak lazim sebelum menggunakannya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Notasi hemat</strong> adalah penggunaan lambang secukupnya tanpa menghilangkan informasi yang diperlukan untuk membaca argumen. Jika $n$ dan $m$ bilangan bulat genap, penulisan $n=2k$ dan $m=2\ell$, dengan $k,\ell\in\mathbb{Z}$, memberi nama berbeda kepada faktor bilangan bulat yang menyatakan ke-genapan masing-masing. Simbol $\mathbb{Z}$ menyatakan himpunan bilangan bulat, sedangkan $k$ dan $\ell$ menyatakan unsur yang dipilih dari himpunan tersebut.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memilih notasi, lakukan pemeriksaan berikut:</p>
<ol>
  <li>Tentukan jenis objek yang akan diberi nama, misalnya bilangan, himpunan, fungsi, atau indeks.</li>
  <li>Pilih simbol yang mudah dibedakan dan sesuai dengan kebiasaan bidang tersebut.</li>
  <li>Nyatakan arti simbol saat pertama kali muncul.</li>
  <li>Periksa apakah simbol itu dipakai kembali untuk objek berbeda; jika ya, ganti salah satu nama.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Misalkan $n$ dan $m$ bilangan bulat genap. Maka terdapat $k,\ell\in\mathbb{Z}$ sehingga $n=2k$ dan $m=2\ell$. Oleh karena itu, $n+m=2k+2\ell=2(k+\ell)$. Karena $k+\ell\in\mathbb{Z}$, jumlah $n+m$ merupakan bilangan bulat genap. Notasi $k$ dan $\ell$ dipakai agar faktor untuk $n$ tidak tertukar dengan faktor untuk $m$.</li>
  <li><strong>Latihan 1:</strong> Perbaiki kalimat berikut agar faktor-faktornya tidak memakai nama yang sama: “Misalkan $a=3r$ dan $b=3r$, dengan $a$ dan $b$ kelipatan tiga.” <strong>Kunci:</strong> Misalkan $a$ dan $b$ kelipatan tiga. Terdapat $r,s\in\mathbb{Z}$ sehingga $a=3r$ dan $b=3s$. Nama $r$ dan $s$ memungkinkan faktor untuk $a$ dan $b$ berbeda.</li>
  <li><strong>Latihan 2:</strong> Tuliskan notasi ringkas untuk “$x$ dan $y$ adalah bilangan real positif.” <strong>Kunci:</strong> $x,y\in\mathbb{R}_{>0}$, dengan $\mathbb{R}_{>0}=\{t\in\mathbb{R}:t&gt;0\}$. Jika lambang $\mathbb{R}_{>0}$ belum didefinisikan dalam naskah, penulis perlu menyatakan artinya saat pertama kali digunakan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemilihan dan penghematan simbol dalam penulisan bukti. Subbab ini tidak membahas metode pembuktian langsung atau kontraposisi dalam Buku 15, kontradiksi dalam Buku 16, contoh penyangkal atau pembuktian kasus dan konstruktif dalam Buku 17, induksi dalam Buku 18–19, maupun teori logika dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Prinsip pemilihan simbol menjadi dasar untuk menyatakan semesta variabel pada Subbab B. Keteraturan nama yang dibahas di sini akan digunakan kembali saat memeriksa benturan nama pada Subbab C dan saat menyunting bukti dalam Buku 14. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 3; Houston, K. (2009), How to Think Like a Mathematician, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memakai satu simbol untuk dua objek berbeda tanpa penjelasan; perbaikannya adalah memberi nama berbeda, seperti $k$ dan $\ell$. Kesalahan kedua ialah memilih simbol singkat tetapi tidak menjelaskan artinya; perbaikannya adalah mendefinisikan simbol pada kemunculan pertama.</p>

<p><strong>Catatan:</strong> Pastikan setiap contoh menunjukkan alasan pemilihan simbol, bukan hanya menampilkan notasi akhir.</p>

</details>

<details>
<summary><h3>B. Kewajiban memperkenalkan setiap variabel beserta semestanya</h3></summary>

<p><strong>Brief:</strong> Setiap variabel harus diperkenalkan bersama jenis objek atau himpunan asalnya agar pembaca mengetahui nilai apa yang diizinkan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menulis pengenalan variabel yang menyebutkan semestanya secara eksplisit. Pembaca dapat mengidentifikasi klaim yang belum memiliki domain dan memperbaikinya tanpa mengubah maksud matematis.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Nyatakan domain dengan frasa “misalkan $x\in A$” atau dengan penanda lain yang setara dan tidak ambigu.</li>
  <li>Bedakan variabel bebas yang dipilih dalam argumen dari variabel terikat yang muncul dalam kuantifikasi.</li>
  <li>Pastikan operasi yang digunakan sesuai dengan semesta yang telah dinyatakan.</li>
  <li>Jika domain berubah, nyatakan perubahan itu secara eksplisit, bukan dengan mengandalkan dugaan pembaca.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Semesta atau domain variabel $x$ adalah himpunan tempat nilai $x$ dipilih. Pernyataan $x\in A$ berarti $x$ merupakan unsur himpunan $A$. Dalam $\forall x\in A,\ P(x)$, simbol $\forall$ menyatakan “untuk setiap”, sedangkan $P(x)$ adalah pernyataan yang dinilai untuk setiap $x$ dari $A$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperkenalkan variabel dalam sebuah argumen:</p>
<ol>
  <li>Tentukan objek yang diperlukan, seperti bilangan bulat atau unsur suatu himpunan.</li>
  <li>Tuliskan nama variabel dan semestanya, misalnya “Ambil $x\in\mathbb{Z}$.”</li>
  <li>Periksa apakah langkah berikutnya menggunakan operasi yang terdefinisi pada semesta tersebut.</li>
  <li>Jika diperlukan variabel baru, perkenalkan dengan nama dan semestanya sendiri.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Klaim bahwa kuadrat setiap bilangan bulat tidak negatif ditulis $\forall x\in\mathbb{Z},\ x^2\geq 0$. Untuk menjelaskan klaim tersebut, ambil $x\in\mathbb{Z}$. Bilangan bulat juga merupakan bilangan real, sehingga kuadratnya memenuhi $x^2\geq 0$. Karena $x$ dipilih sembarang dari $\mathbb{Z}$, domain klaim terbaca dengan jelas. Contoh ini menekankan pengenalan domain, bukan metode pembuktian tertentu.</li>
  <li><strong>Latihan 1:</strong> Lengkapi kalimat “Untuk setiap $x$, berlaku $x+1&gt;x$” agar domainnya dinyatakan dan klaimnya benar. <strong>Kunci:</strong> “Untuk setiap $x\in\mathbb{R}$, berlaku $x+1&gt;x$.” Klaim benar karena $x+1-x=1&gt;0$ untuk setiap bilangan real $x$.</li>
  <li><strong>Latihan 2:</strong> Perbaiki kalimat “Misalkan $A$ dan $x$. Jika $x\in A$, maka $x\in A$” dengan memperkenalkan objek secara lengkap. <strong>Kunci:</strong> “Misalkan $A$ suatu himpunan dan ambil $x\in A$. Maka $x\in A$.” Kalimat ini menyatakan jenis objek $A$ dan hubungan keanggotaan $x$ dengan $A$ secara eksplisit.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kejelasan domain variabel dalam kalimat dan bukti. Subbab ini tidak mengembangkan semantik kuantor atau logika predikat, yang menjadi cakupan Rumpun 01–02, dan tidak mengajarkan metode pembuktian dalam Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan prinsip pemilihan simbol dari Subbab A dengan menambahkan semesta setiap variabel. Pengenalan domain juga membantu mendeteksi benturan nama pada Subbab C dan membuat audit bukti pada Subbab E lebih terarah. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 3; Houston, K. (2009), How to Think Like a Mathematician, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memakai $x$ tanpa menyatakan apakah $x$ bilangan, himpunan, atau objek lain; perbaikannya adalah menyebutkan semestanya saat pertama kali digunakan. Kesalahan kedua ialah menganggap semua variabel bernilai real tanpa dasar; perbaikannya adalah menyatakan $\mathbb{R}$ secara eksplisit jika itulah domain yang dimaksud.</p>

<p><strong>Catatan:</strong> Dalam penyuntingan, tandai setiap variabel baru dan pastikan domainnya sudah dinyatakan sebelum variabel itu digunakan.</p>

</details>

<details>
<summary><h3>C. Menghindari tabrakan nama variabel dalam satu bukti</h3></summary>

<p><strong>Brief:</strong> Nama variabel yang berbeda membantu pembaca membedakan objek, sedangkan penggunaan ulang nama dapat mengubah arti atau mengaburkan alur bukti.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menemukan penggunaan ulang nama yang berpotensi ambigu dan menggantinya dengan nama yang tidak bertabrakan. Pembaca dapat membedakan variabel yang dipakai sebagai nama objek dari variabel yang terikat oleh kuantor.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jangan gunakan kembali nama variabel yang masih merujuk pada objek aktif dalam argumen.</li>
  <li>Berikan nama berbeda kepada unsur yang dipilih dari himpunan berbeda, kecuali kesamaan unsur memang dinyatakan.</li>
  <li>Perhatikan variabel terikat dalam notasi berkuantor dan variabel indeks dalam notasi berindeks.</li>
  <li>Jika nama variabel terikat diganti, pastikan seluruh kemunculan yang terkait ikut diganti secara konsisten.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Benturan nama</strong> terjadi ketika satu lambang dipakai untuk dua peran yang berbeda sehingga hubungan antarobjek menjadi kabur atau berubah. Sebagai contoh, $\forall x\in A\ \exists y\in B,\ x+y=0$ menyatakan bahwa untuk setiap $x$ di $A$ terdapat unsur $y$ di $B$ yang jumlahnya dengan $x$ adalah nol. Nama $x$ dan $y$ membedakan unsur dari kedua himpunan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa benturan nama:</p>
<ol>
  <li>Catat setiap objek yang telah diperkenalkan dan nama yang dipakainya.</li>
  <li>Tandai nama yang dipakai lagi setelah pengenalan objek lain.</li>
  <li>Pastikan penggantian nama tidak mengubah objek yang dimaksud atau ruang lingkup kuantor.</li>
  <li>Baca ulang pernyataan setelah perubahan untuk memastikan semua rujukan konsisten.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Misalkan $A$ dan $B$ himpunan. Kalimat “Ambil $x\in A$. Pilih $x\in B$” tidak jelas karena nama $x$ dipakai untuk dua pemilihan. Jika yang dimaksud adalah dua unsur, tulislah “Ambil $x\in A$ dan pilih $y\in B$.” Jika pernyataan yang dimaksud ialah bahwa kedua unsur saling berlawanan, tulislah $\forall x\in A\ \exists y\in B$ sehingga $x+y=0$. Dengan nama berbeda, jelas bahwa $y$ dipilih berdasarkan $x$ dan berasal dari $B$.</li>
  <li><strong>Latihan 1:</strong> Perbaiki kalimat “Ambil $a\in A$ dan ambil $a\in B$. Misalkan $a=b$” jika yang dimaksud adalah dua unsur berbeda nama. <strong>Kunci:</strong> Tulis “Ambil $a\in A$ dan $b\in B$. Misalkan $a=b$.” Nama $a$ dan $b$ membedakan asal unsur sebelum hubungan kesamaan dinyatakan.</li>
  <li><strong>Latihan 2:</strong> Ganti nama variabel terikat pada $\forall x\in A,\ x^2\geq 0$ dengan $t$. <strong>Kunci:</strong> $\forall t\in A,\ t^2\geq 0$. Penggantian nama berlaku pada seluruh kemunculan variabel terikat dalam pernyataan; arti pernyataan tidak berubah selama domain dan predikat ikut dipertahankan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penamaan objek agar tidak rancu dalam bukti dan notasi berkuantor sederhana. Subbab ini tidak membahas teori formal variabel terikat secara mendalam, yang termasuk Rumpun 01–02, dan tidak mengajarkan metode pembuktian dalam Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan prinsip pemilihan simbol pada Subbab A dan kejelasan domain pada Subbab B. Pemeriksaan nama variabel dilanjutkan bersama pemeriksaan indeks dan kurung pada Subbab D serta audit menyeluruh pada Subbab E. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 3; Houston, K. (2009), How to Think Like a Mathematician, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menamai dua unsur berbeda dengan huruf yang sama tanpa menjelaskan bahwa keduanya objek yang sama; perbaikannya adalah memakai nama berbeda, seperti $a$ dan $b$. Kesalahan kedua ialah mengganti nama variabel pada satu bagian tetapi tidak pada semua kemunculan yang merujuk kepadanya; perbaikannya adalah memeriksa seluruh pernyataan setelah penggantian.</p>

<p><strong>Catatan:</strong> Gunakan daftar nama variabel saat menyunting bukti dengan banyak himpunan atau beberapa kuantor.</p>

</details>

<details>
<summary><h3>D. Konsistensi indeks, tanda kurung, dan simbol himpunan</h3></summary>

<p><strong>Brief:</strong> Indeks, tanda kurung, dan lambang himpunan harus dipakai secara konsisten karena perubahan kecil dapat mengubah objek yang dinyatakan.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan indeks dari unsur, memilih tanda kurung yang sesuai dengan jenis objek, dan menafsirkan notasi himpunan berindeks secara tepat. Pembaca dapat memperbaiki notasi yang tidak konsisten dalam contoh sederhana.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gunakan subskrip secara konsisten untuk menandai anggota keluarga objek, misalnya $A_i$ atau $a_n$.</li>
  <li>Nyatakan himpunan indeks, misalnya $i\in I$, sebelum menggunakan keluarga $\{A_i\}_{i\in I}$.</li>
  <li>Bedakan kurung kurawal untuk himpunan dari kurung biasa untuk pasangan berurutan atau pengelompokan operasi.</li>
  <li>Jelaskan penggunaan tanda kurung siku atau kurung lain jika maknanya bergantung pada konvensi khusus, seperti notasi interval.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keluarga himpunan $\{A_i\}_{i\in I}$ adalah himpunan-himpunan $A_i$ yang diberi indeks dari himpunan indeks $I$. Gabungannya ditulis $\bigcup_{i\in I}A_i=\{x:\text{ terdapat }i\in I\text{ sehingga }x\in A_i\}$, sedangkan irisannya ditulis $\bigcap_{i\in I}A_i=\{x:\text{ untuk setiap }i\in I,\ x\in A_i\}$. Kurung kurawal $\{a,b\}$ menyatakan himpunan yang beranggotakan $a$ dan $b$, sedangkan $(a,b)$ biasanya menyatakan pasangan berurutan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menulis notasi berindeks secara konsisten:</p>
<ol>
  <li>Tentukan jenis objek yang diberi indeks, misalnya bilangan $a_n$ atau himpunan $A_i$.</li>
  <li>Nyatakan himpunan indeks, seperti $n\in\mathbb{N}$ atau $i\in\{1,2\}$.</li>
  <li>Gunakan subskrip yang sama untuk merujuk objek yang sama di seluruh perhitungan.</li>
  <li>Periksa pasangan kurung dan pastikan setiap tanda kurung menyatakan objek yang dimaksud.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Untuk $i\in\{1,2\}$, tetapkan $A_i=\{i,i+1\}$. Maka $A_1=\{1,2\}$ dan $A_2=\{2,3\}$, sehingga $\bigcup_{i\in\{1,2\}}A_i=\{1,2,3\}$. Angka $i$ adalah indeks yang mengambil nilai $1$ atau $2$, sedangkan $A_i$ adalah himpunan yang ditentukan oleh nilai indeks tersebut.</li>
  <li><strong>Latihan 1:</strong> Diberikan $B_1=\{0,1\}$ dan $B_2=\{1,2\}$. Tuliskan gabungan kedua himpunan menggunakan notasi berindeks dan hitung hasilnya. <strong>Kunci:</strong> $\bigcup_{i\in\{1,2\}}B_i=B_1\cup B_2=\{0,1,2\}$. Unsur $1$ hanya tercantum satu kali karena gabungan adalah himpunan.</li>
  <li><strong>Latihan 2:</strong> Jelaskan perbedaan $\{2,5\}$ dan $(2,5)$ dalam notasi lazim. <strong>Kunci:</strong> $\{2,5\}$ adalah himpunan dengan unsur $2$ dan $5$, tanpa membedakan urutan. $(2,5)$ adalah pasangan berurutan; urutan komponennya membedakan $(2,5)$ dari $(5,2)$. Dalam konteks interval, $(2,5)$ juga dapat berarti interval terbuka, sehingga konteks harus dinyatakan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas keterbacaan notasi indeks, kurung, dan himpunan yang digunakan dalam penulisan bukti. Subbab ini tidak membahas teori himpunan formal atau logika predikat secara mendalam, yang termasuk Rumpun 01–02, dan tidak mengajarkan metode pembuktian dalam Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Notasi yang konsisten pada Subbab D bergantung pada pilihan simbol dan pengenalan variabel dari Subbab A–C. Pemeriksaan indeks dan tanda kurung menjadi bagian penting dalam audit draf majemuk pada Subbab E. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 3; Houston, K. (2009), How to Think Like a Mathematician, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memakai $A_i$ lalu menulis $A_j$ tanpa menjelaskan hubungan antara $i$ dan $j$; perbaikannya adalah menetapkan himpunan indeks dan menjaga indeks yang sama untuk objek yang sama. Kesalahan kedua ialah memakai kurung kurawal untuk menyatakan pasangan berurutan; perbaikannya adalah menggunakan $(a,b)$ untuk pasangan dan $\{a,b\}$ untuk himpunan, sesuai makna yang dimaksud.</p>

<p><strong>Catatan:</strong> Periksa setiap subskrip dan pasangan tanda kurung pada contoh serta kunci jawaban sebelum naskah diterbitkan.</p>

</details>

<details>
<summary><h3>E. Audit notasi pada draf bukti majemuk</h3></summary>

<p><strong>Brief:</strong> Audit notasi menelusuri nama objek, domain, indeks, dan simbol dari awal hingga akhir untuk menemukan ketidakjelasan sebelum bukti dibaca sebagai argumen utuh.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengaudit draf bukti dengan daftar pemeriksaan yang mencakup pengenalan variabel, konsistensi nama, indeks, dan tanda kurung. Pembaca dapat menghasilkan versi perbaikan yang mempertahankan klaim matematis tanpa mengubah arti simbol.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Periksa apakah setiap objek dan domain diperkenalkan sebelum digunakan.</li>
  <li>Telusuri apakah nama yang sama terus merujuk pada objek yang sama dan apakah nama berbeda merujuk pada objek berbeda.</li>
  <li>Cocokkan semua indeks, subskrip, tanda kurung, dan simbol himpunan dengan definisi yang diberikan.</li>
  <li>Pastikan setiap pergantian notasi dijelaskan dan tidak membuat pembaca menebak hubungan antarobjek.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Audit notasi</strong> adalah pemeriksaan sistematis terhadap lambang dan rujukannya dalam suatu draf. Untuk bukti yang menggunakan himpunan $A,B,C\subseteq U$, pembaca perlu memeriksa bahwa $U$ adalah himpunan semesta, bahwa setiap $x$ yang dipilih memiliki domain, dan bahwa $A\cap C$ serta $B\cap C$ digunakan dengan arti yang sama sepanjang argumen. Simbol $\subseteq$ menyatakan “merupakan himpunan bagian dari”, sedangkan $\cap$ menyatakan irisan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan audit berikut:</p>
<ol>
  <li>Garisbawahi setiap variabel dan catat tempat variabel itu diperkenalkan.</li>
  <li>Catat semesta atau jenis objek untuk setiap variabel.</li>
  <li>Bandingkan penggunaan setiap simbol pada semua baris draf.</li>
  <li>Periksa indeks, tanda kurung, dan simbol himpunan secara terpisah.</li>
  <li>Tulis ulang bagian yang ambigu, lalu baca ulang draf untuk memastikan perbaikan tidak mengubah klaim.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Misalkan $A,B,C\subseteq U$ dan $A\subseteq B$. Draf awal berbunyi: “Ambil $x$. Karena $x\in A$, maka $x\in B$. Jika $x\in C$, maka $x\in B\cap C$.” Draf itu belum menyatakan domain $x$ dan tidak menyebutkan bahwa keanggotaan dalam $C$ diperlukan untuk kesimpulan irisan. Versi yang jelas adalah: “Ambil $x\in A\cap C$. Maka $x\in A$ dan $x\in C$. Karena $A\subseteq B$, diperoleh $x\in B$. Jadi $x\in B$ dan $x\in C$, sehingga $x\in B\cap C$. Karena setiap $x\in A\cap C$ memenuhi $x\in B\cap C$, diperoleh $A\cap C\subseteq B\cap C$.” Notasi domain, irisan, dan kesimpulan kini cocok di setiap langkah.</li>
  <li><strong>Latihan 1:</strong> Audit draf berikut untuk $D,E\subseteq U$: “Ambil $z\in D$. Karena $z\in E$, maka $z\in D\cap E$.” Nyatakan masalahnya dan perbaiki jika informasi yang tersedia hanya $D\subseteq E$. <strong>Kunci:</strong> Draf tidak menyatakan bahwa $z\in E$ diperoleh dari informasi yang tersedia, dan kesimpulannya belum didukung. Perbaikan yang mengikuti asumsi $D\subseteq E$ ialah: “Ambil $z\in D$. Karena $D\subseteq E$, maka $z\in E$. Jadi $z\in D$ dan $z\in E$, sehingga $z\in D\cap E$.”</li>
  <li><strong>Latihan 2:</strong> Perbaiki notasi dalam kalimat berikut: “Untuk $i=1,2$, tetapkan $S_i=\{i,i+1\}$. Maka $\bigcup_{j\in\{1,2\}}S_i=\{1,2,3\}$.” <strong>Kunci:</strong> Tulis $\bigcup_{i\in\{1,2\}}S_i=\{1,2,3\}$. Indeks pada gabungan harus cocok dengan indeks pada keluarga himpunan yang didefinisikan. Secara rinci, $S_1=\{1,2\}$ dan $S_2=\{2,3\}$, sehingga gabungannya adalah $\{1,2,3\}$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas audit notasi dan kejelasan rujukan dalam draf bukti majemuk, bukan penilaian seluruh strategi pembuktian. Metode pembuktian langsung atau kontraposisi tetap menjadi cakupan Buku 15, kontradiksi Buku 16, contoh penyangkal, kasus, dan konstruktif Buku 17, induksi Buku 18–19, serta logika proposisional dan predikat Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Audit pada Subbab E merangkum pemilihan simbol pada Subbab A, pengenalan semesta pada Subbab B, penghindaran benturan nama pada Subbab C, serta konsistensi indeks dan tanda kurung pada Subbab D. Keterampilan ini mendukung kegiatan telaah sejawat dan penyuntingan bukti dalam Buku 14. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 3; Houston, K. (2009), How to Think Like a Mathematician, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memeriksa notasi hanya pada kalimat pembuka; perbaikannya adalah menelusuri setiap simbol sampai kemunculan terakhir. Kesalahan kedua ialah menganggap perbaikan simbol dapat menggantikan alasan matematis yang hilang; perbaikannya adalah membetulkan notasi dan memeriksa dukungan logis bagi setiap langkah secara terpisah.</p>

<p><strong>Catatan:</strong> Sertakan draf yang memuat masalah notasi yang realistis dan kunci audit yang menunjukkan alasan setiap perubahan.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Mengurutkan Langkah Secara Deduktif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menyusun pernyataan dalam bukti agar setiap langkah dapat diperiksa dan memiliki alasan yang jelas. Urutan yang baik menampilkan hubungan antara informasi yang tersedia, hasil antara, dan kesimpulan tanpa membuat pembaca menebak hubungan yang hilang.</p>

<details>
<summary><h3>A. Satu langkah satu gagasan yang dapat diverifikasi</h3></summary>

<p><strong>Brief:</strong> Sebuah langkah bukti sebaiknya menyatakan satu perubahan atau satu hasil yang dapat diperiksa dari baris sebelumnya. Pemisahan ini membuat alasan setiap klaim tampak, sekaligus memudahkan penulis menemukan bagian yang belum terbukti.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menandai klaim utama pada setiap kalimat bukti dan menyebutkan alasan yang mendukungnya. Penulis dapat memecah kalimat yang memuat beberapa kesimpulan menjadi langkah-langkah kecil tanpa mengubah isi matematisnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bedakan satu klaim matematis dari penjelasan atau alasan yang mendukungnya.</li>
<li>Periksa apakah setiap langkah mengikuti definisi, hipotesis, atau hasil yang sudah dinyatakan.</li>
<li>Pecah kalimat yang sekaligus memperkenalkan objek, menyimpulkan sifat, dan mencapai sasaran.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sebuah langkah terverifikasi adalah pernyataan yang kebenarannya mengikuti informasi sebelumnya melalui alasan yang dapat disebutkan. Jika $P_0$ adalah informasi awal dan $P_1,\ldots,P_n$ adalah langkah-langkah berikutnya, setiap transisi $P_{i-1}\to P_i$ harus memiliki alasan lokal, misalnya definisi atau substitusi yang sah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menulis satu langkah: (1) tentukan satu klaim yang hendak dicapai; (2) sebutkan data sebelumnya yang dipakai; (3) nyatakan alasan transisinya; (4) periksa bahwa klaim itu tidak memuat kesimpulan tambahan. Contoh pola: “Karena $x$ genap, terdapat $k\in\mathbb Z$ sehingga $x=2k$.” Klaimnya ialah representasi $x$, dan alasannya ialah definisi bilangan genap.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Diketahui $n$ genap. Bukti bahwa $n+1$ ganjil: Karena $n$ genap, terdapat $k\in\mathbb Z$ dengan $n=2k$. Maka $n+1=2k+1$. Karena $k$ bilangan bulat, definisi bilangan ganjil menyatakan bahwa $n+1$ ganjil. Setiap kalimat menghasilkan satu klaim yang dapat diperiksa.</li>
<li><strong>Latihan 1:</strong> Pecah kalimat “Jika $a$ kelipatan 3, tulis $a=3k$, sehingga $a^2$ kelipatan 3” menjadi langkah. <strong>Kunci:</strong> Karena $a$ kelipatan 3, ada $k\in\mathbb Z$ sehingga $a=3k$. Maka $a^2=(3k)^2=3(3k^2)$. Karena $3k^2\in\mathbb Z$, $a^2$ kelipatan 3.</li>
<li><strong>Latihan 2:</strong> Nyatakan alasan dari $x=4m$ dan $y=4n$ menuju $x+y=4(m+n)$. <strong>Kunci:</strong> Substitusi memberi $x+y=4m+4n=4(m+n)$, dengan sifat distributif.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini menata ukuran dan keterperiksaan langkah, bukan mengajarkan metode langsung atau kontraposisi sebagai strategi pembuktian. Bahasan logika formal, kontradiksi, kasus, konstruksi, dan induksi berada pada Buku 15–19 serta Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Prinsip satu klaim per langkah menjadi dasar penomoran persamaan pada Subbab B dan rantai deduktif pada Subbab C. Gagasan ini sejalan dengan perhatian pada kejelasan argumen dalam Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3; Solow, D. (2014), <em>How to Read and Do Proofs</em>, Bab 3. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3; Solow, D. (2014), How to Read and Do Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis “jelas” untuk menutupi beberapa perubahan sekaligus; perbaikannya adalah menampilkan perubahan dan alasannya. Kesalahan kedua ialah menggabungkan definisi dan kesimpulan akhir dalam satu kalimat; pecah menjadi representasi, perhitungan, lalu pengenalan definisi.</p>

<p><strong>Catatan:</strong> Pemecahan langkah tidak berarti setiap operasi aritmetika harus menjadi paragraf tersendiri.</p>

</details>

<details>
<summary><h3>B. Menomori dan menyusun rantai persamaan ke bawah</h3></summary>

<p><strong>Brief:</strong> Rantai persamaan dapat menyajikan perhitungan secara ringkas, tetapi setiap tanda sama dengan harus menghubungkan ekspresi yang benar-benar bernilai sama. Penataan vertikal dan alasan singkat membantu pembaca menemukan sumber setiap perubahan tanpa mencampur beberapa perhitungan.</p>

<h4>Tujuan</h4>
<p>Penulis mampu menyusun rantai persamaan dengan ekspresi yang selaras dan alasan yang dapat ditelusuri. Pembaca mampu menunjuk perubahan pada setiap baris serta menyatakan sifat atau informasi yang membenarkannya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan tanda sama dengan hanya untuk kesetaraan nilai, bukan untuk menandai “maka”.</li>
<li>Susun transformasi berurutan dan beri alasan pada perubahan yang tidak langsung terlihat.</li>
<li>Pakai penomoran untuk merujuk hasil yang panjang atau dipakai kembali.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rantai persamaan adalah urutan ekspresi $E_0=E_1=\cdots=E_r$ dengan setiap kesetaraan berlaku. Jika alasan perubahan berbeda, tulis keterangan di samping baris atau sesudahnya, misalnya “distributif” atau “karena $x=2$”. Penomoran seperti (1) atau (2) memberi nama pada persamaan untuk rujukan berikutnya, bukan menambah asumsi baru.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) tulis ekspresi awal; (2) lakukan satu transformasi yang sah; (3) sejajarkan tanda sama dengan bila disajikan vertikal; (4) tambahkan alasan pada setiap transformasi yang mungkin diragukan; (5) nyatakan hasil akhir dalam kalimat. Contoh: $3(x+2)=3x+6$ (distributif), lalu jika $x=4$, $3x+6=18$ (substitusi dan hitung). Jangan menulis $3(x+2)=3x+6=18$ tanpa syarat $x=4$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk $x=2$, sederhanakan $2(x+3)-x$: \[
\begin{aligned}
2(x+3)-x &= 2x+6-x &&\text{(distributif)}\\
&=x+6 &&\text{(gabungkan suku sejenis)}\\
&=8 &&\text{(substitusi }x=2\text{).}
\end{aligned}
\]
Setiap baris mempertahankan nilai ekspresi.</li>
<li><strong>Latihan 1:</strong> Susun rantai untuk $5(a-1)+2$ ketika $a=3$. <strong>Kunci:</strong> $5(a-1)+2=5a-5+2=5a-3=12$. Alasannya berturut-turut distributif, penggabungan konstanta, dan substitusi $a=3$.</li>
<li><strong>Latihan 2:</strong> Perbaiki “$x+2=7$, jadi $x=5$” sebagai rantai kesetaraan. <strong>Kunci:</strong> Dari $x+2=7$, kurangi kedua ruas dengan 2: $x+2-2=7-2$, sehingga $x=5$. Tanda “jadi” bukan tanda sama dengan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Fokusnya adalah penulisan dan keterlacakan persamaan, bukan pembahasan umum teknik menyelesaikan persamaan atau metode pembuktian. Strategi pembuktian yang menjadi ranah Buku 15–19 dan logika Rumpun 01–02 tidak dikembangkan di sini.</p>

<h4>Keterkaitan</h4>
<p>Rantai yang rapi menerapkan prinsip satu langkah satu gagasan pada Subbab A dan membantu membentuk rangkaian singkat pada Subbab C. Rujukan penulisan bukti: Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3; Solow, D. (2014), <em>How to Read and Do Proofs</em>, Bab 3. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3; Solow, D. (2014), How to Read and Do Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai tanda sama dengan untuk menghubungkan suatu ekspresi dengan kesimpulan yang tidak setara, misalnya mengganti “maka” dengan “=”. Perbaikannya adalah menulis persamaan berurutan untuk kesetaraan dan memakai kata penghubung untuk inferensi. Kesalahan lain ialah menghilangkan syarat substitusi; tuliskan nilai variabel yang digunakan.</p>

<p><strong>Catatan:</strong> Penomoran berguna terutama ketika persamaan akan dirujuk kembali, bukan sebagai hiasan pada setiap baris.</p>

</details>

<details>
<summary><h3>C. Merangkai bukti tiga hingga lima langkah berurutan</h3></summary>

<p><strong>Brief:</strong> Bukti pendek tetap memerlukan urutan yang memperlihatkan bagaimana informasi awal mendukung hasil akhir. Rangkaian tiga hingga lima langkah memberi kerangka latihan untuk menjaga alur tetap lengkap tanpa memasukkan rincian yang tidak diperlukan.</p>

<h4>Tujuan</h4>
<p>Penulis dapat membuat bukti pendek dengan tiga hingga lima klaim berurutan, masing-masing memiliki alasan yang jelas. Pembaca dapat mengikuti alur dari hipotesis menuju kesimpulan tanpa harus menyisipkan langkah yang hilang.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan klaim sasaran dan informasi awal sebelum menyusun urutan kalimat.</li>
<li>Tempatkan definisi atau hasil antara sebelum menggunakannya.</li>
<li>Akhiri dengan kalimat yang menyatakan secara eksplisit bahwa sasaran telah diperoleh.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rangkaian deduktif pendek adalah susunan klaim $P_0,P_1,\ldots,P_r$ sehingga setiap $P_i$ didukung oleh informasi awal atau klaim sebelumnya, dan klaim terakhir menyatakan sasaran. “Langkah” di sini berarti satu klaim atau transformasi yang memiliki alasan, bukan selalu satu kalimat atau satu baris aljabar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun bukti dengan urutan: (1) catat hipotesis; (2) ubah hipotesis menjadi bentuk yang dapat dipakai; (3) lakukan perhitungan atau deduksi yang diperlukan; (4) hubungkan hasil antara dengan sasaran; (5) tutup dengan kesimpulan. Uji setiap sambungan dengan bertanya, “Dari informasi apa klaim ini mengikuti?” Jika jawabannya memerlukan klaim yang belum muncul, pindahkan atau tambahkan langkah tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Jika $a$ dan $b$ genap, buktikan $a+b$ genap. Karena $a$ genap, ada $m\in\mathbb Z$ sehingga $a=2m$. Karena $b$ genap, ada $n\in\mathbb Z$ sehingga $b=2n$. Maka $a+b=2m+2n=2(m+n)$. Karena $m+n\in\mathbb Z$, definisi genap memberi bahwa $a+b$ genap. Alurnya memakai dua representasi, satu pengelompokan, lalu pengenalan definisi.</li>
<li><strong>Latihan 1:</strong> Buktikan bahwa jumlah dua kelipatan 5 merupakan kelipatan 5. <strong>Kunci:</strong> Misalkan $u$ dan $v$ kelipatan 5. Ada $r,s\in\mathbb Z$ sehingga $u=5r$ dan $v=5s$. Maka $u+v=5r+5s=5(r+s)$. Karena $r+s\in\mathbb Z$, $u+v$ kelipatan 5.</li>
<li><strong>Latihan 2:</strong> Diketahui $x=2p$ dan $y=2q$ untuk bilangan bulat $p,q$. Tunjukkan $x-y$ genap. <strong>Kunci:</strong> $x-y=2p-2q=2(p-q)$. Karena $p-q\in\mathbb Z$, definisi bilangan genap menyatakan $x-y$ genap.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Contoh hanya melatih urutan klaim dan penggunaan definisi. Subbab ini tidak memperluas metode langsung sebagai pokok strategi; pembahasan metode tersebut berada pada Buku 15. Kontraposisi, kontradiksi, kasus, konstruksi, induksi, serta logika formal mengikuti batas Buku 16–19 dan Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab A menyediakan ukuran langkah, sedangkan Subbab B memberi cara menampilkan perhitungan di dalam rangkaian. Penyusunan alur bukti terkait dengan Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3; Solow, D. (2014), <em>How to Read and Do Proofs</em>, Bab 3. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3; Solow, D. (2014), How to Read and Do Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Penulis kadang melompat dari hipotesis langsung ke kesimpulan dengan mengandalkan definisi yang belum dituliskan. Tampilkan representasi definisional sebelum menggunakannya. Kesalahan lain ialah mengakhiri bukti pada perhitungan tanpa menyatakan sifat yang diminta; tambahkan kalimat penutup yang menghubungkan hasil dengan sasaran.</p>

<p><strong>Catatan:</strong> Jumlah langkah adalah alat pemeriksaan alur, bukan batas mutlak bagi panjang bukti.</p>

</details>

<details>
<summary><h3>D. Memisahkan subklaim agar alur tidak bercabang liar</h3></summary>

<p><strong>Brief:</strong> Beberapa klaim antara mungkin diperlukan sebelum kesimpulan utama dapat ditulis. Memisahkan subklaim membuat setiap bagian memiliki sasaran lokal yang jelas dan mencegah bukti berubah menjadi kumpulan perhitungan yang sulit diikuti.</p>

<h4>Tujuan</h4>
<p>Penulis dapat mengenali klaim antara yang digunakan lebih dari sekali atau memerlukan penjelasan tersendiri. Pembaca dapat membedakan sasaran utama dari subklaim dan memahami kapan hasil subklaim dipakai.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan subklaim ketika satu fakta antara memiliki peran penting dalam alur.</li>
<li>Berikan pernyataan sasaran lokal sebelum membuktikan subklaim.</li>
<li>Rujuk kembali hasil subklaim dengan jelas dan hanya setelah hasil itu diperoleh.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Subklaim adalah pernyataan perantara yang dibuktikan untuk membantu menetapkan sasaran utama. Jika sasaran utama ialah $T$ dan subklaim ialah $S$, struktur penulisannya dapat berupa: buktikan $S$; lalu gunakan $S$ bersama informasi lain untuk memperoleh $T$. Subklaim bukan alasan yang boleh dianggap benar sebelum dibuktikan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memisahkan alur: (1) tandai klaim yang dipakai kembali atau memiliki pembuktian beberapa tahap; (2) nyatakan sebagai “Klaim” atau “Subklaim”; (3) buktikan klaim itu sampai selesai; (4) kembali ke sasaran utama dan sebutkan penggunaan hasilnya; (5) hapus percabangan yang tidak mendukung sasaran. Jangan membuka subklaim hanya untuk satu operasi yang sudah jelas.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $a,b$ genap. Untuk membuktikan $a-b$ genap, tulis subklaim kecil: terdapat $m,n\in\mathbb Z$ dengan $a=2m$ dan $b=2n$, menurut definisi genap. Dengan subklaim ini, $a-b=2m-2n=2(m-n)$. Karena $m-n\in\mathbb Z$, hasil tersebut memenuhi definisi genap. Subklaim memberi representasi yang dipakai dalam perhitungan, bukan cabang bukti yang terpisah dari sasaran.</li>
<li><strong>Latihan 1:</strong> Untuk membuktikan $x+y$ kelipatan 4 saat $x=4r$ dan $y=4s$, tentukan subklaim yang berguna. <strong>Kunci:</strong> Subklaim: $r+s\in\mathbb Z$, sebab bilangan bulat tertutup terhadap penjumlahan. Lalu $x+y=4(r+s)$, sehingga menurut definisi, $x+y$ kelipatan 4.</li>
<li><strong>Latihan 2:</strong> Kapan pernyataan “$p-q$ bilangan bulat” layak ditulis sebagai subklaim jika $p,q\in\mathbb Z$? <strong>Kunci:</strong> Layak dipisahkan bila sifat tersebut akan dipakai kembali atau perlu ditegaskan untuk membenarkan bentuk definisional. Jika hanya menjadi satu alasan singkat, dapat ditulis langsung: “Karena $p-q\in\mathbb Z$...”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pengaturan klaim perantara dalam tulisan, bukan pembuktian dengan pemisahan kasus. Metode kasus berada pada Buku 17; kontradiksi, konstruksi, induksi, dan strategi lain mengikuti Buku 16–19. Notasi logika formal juga tidak menjadi pokok bahasan.</p>

<h4>Keterkaitan</h4>
<p>Pemisahan subklaim memperjelas urutan pada Subbab C dan membantu menghindari penggunaan prematur yang dibahas pada Subbab E. Praktik penyusunan bukti ini berkaitan dengan Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3; Solow, D. (2014), <em>How to Read and Do Proofs</em>, Bab 3. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3; Solow, D. (2014), How to Read and Do Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memperkenalkan banyak subklaim yang tidak dipakai; hapus klaim yang tidak membantu sasaran. Kesalahan kedua ialah merujuk “hasil di atas” ketika hasilnya belum dibuktikan atau rujukannya tidak jelas; nyatakan subklaim, selesaikan, lalu rujuk dengan nama atau kalimat yang tepat.</p>

<p><strong>Catatan:</strong> Pemisahan dimaksudkan untuk memperjelas hierarki argumen, bukan menambah judul pada setiap kalimat.</p>

</details>

<details>
<summary><h3>E. Mendeteksi langkah yang ditaruh sebelum syaratnya siap</h3></summary>

<p><strong>Brief:</strong> Sebuah langkah dapat benar dalam keadaan tertentu tetapi belum dapat dipakai pada saat ia muncul. Pemeriksaan urutan harus memastikan bahwa definisi, persamaan, objek, atau hasil antara yang menjadi syarat langkah tersebut sudah tersedia dan dinyatakan.</p>

<h4>Tujuan</h4>
<p>Penulis dapat menemukan klaim yang memakai fakta sebelum fakta itu diperoleh atau memenuhi syarat penggunaannya. Pembaca dapat menelusuri setiap rujukan ke informasi yang sudah tersedia pada titik tersebut dalam bukti.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Periksa prasyarat setiap operasi, substitusi, dan penggunaan definisi.</li>
<li>Pastikan objek atau variabel yang dirujuk sudah diperkenalkan dengan cakupan yang jelas.</li>
<li>Pindahkan langkah setelah syaratnya terpenuhi atau tambahkan pembenaran yang hilang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Langkah prematur adalah pernyataan yang bergantung pada syarat atau hasil yang belum tersedia pada urutan saat itu. Secara skematis, jika $Q$ hanya dapat disimpulkan dari $P$, urutan yang aman ialah memperoleh $P$ sebelum menggunakan $Q$; menulis $Q$ lebih dahulu tanpa alasan lain membuat transisi belum terjustifikasi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Audit urutan: (1) tandai kata seperti “maka”, “karena”, “dengan demikian”, serta setiap substitusi; (2) tulis fakta yang diperlukan untuk masing-masing langkah; (3) cari apakah fakta itu telah dibuktikan sebelumnya; (4) jika belum, pindahkan langkah atau buktikan syaratnya; (5) baca kembali bukti dari awal dengan hanya memakai informasi yang sudah tersedia. Periksa khususnya pembagian, pembatalan faktor, dan pengenalan variabel baru.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Diketahui $x=2k$ dengan $k\in\mathbb Z$. Urutan “Maka $x+1$ ganjil. Karena $x=2k$, $x+1=2k+1$” menaruh kesimpulan sebelum alasan yang ditampilkan. Perbaikan: Karena $x=2k$, diperoleh $x+1=2k+1$. Dengan $k\in\mathbb Z$, definisi bilangan ganjil menyatakan $x+1$ ganjil. Syarat definisional kini tersedia saat kesimpulan digunakan.</li>
<li><strong>Latihan 1:</strong> Temukan masalah pada: “Karena $u/v=3$ dan $v\ne0$, maka $u=3v$. Diketahui $v\ne0$.” <strong>Kunci:</strong> Informasi $v\ne0$ ditulis setelah pembagian digunakan. Urutan yang rapi: “Karena $v\ne0$, pembagian $u/v$ terdefinisi. Dari $u/v=3$, kalikan kedua ruas dengan $v$ sehingga $u=3v$.”</li>
<li><strong>Latihan 2:</strong> Susun ulang: “$n+1$ ganjil. Karena $n=2k$ untuk $k\in\mathbb Z$, maka $n+1=2k+1$.” <strong>Kunci:</strong> “Karena $n=2k$ untuk suatu $k\in\mathbb Z$, diperoleh $n+1=2k+1$. Jadi, menurut definisi bilangan ganjil, $n+1$ ganjil.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Yang diperiksa ialah kesiapan syarat dan posisi langkah, bukan kelengkapan pembahasan seluruh aturan aljabar atau logika. Strategi pembuktian langsung, kontraposisi, kontradiksi, kasus, konstruktif, dan induksi berada pada Buku 15–19; materi logika formal berada pada Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Audit prasyarat melengkapi Subbab A dengan memeriksa alasan lokal dan Subbab D dengan memastikan subklaim sudah tersedia sebelum dirujuk. Perhatian terhadap urutan bukti sejalan dengan Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3; Solow, D. (2014), <em>How to Read and Do Proofs</em>, Bab 3. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3; Solow, D. (2014), How to Read and Do Proofs, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Penulis sering menggunakan hasil yang baru dibuktikan pada baris sesudahnya; pindahkan hasil itu ke posisi lebih awal atau susun ulang alur. Kesalahan lain ialah memakai operasi tanpa memastikan prasyaratnya, seperti membagi dengan ekspresi yang mungkin nol; nyatakan syarat lebih dahulu atau pilih transformasi yang tidak memerlukannya.</p>

<p><strong>Catatan:</strong> Urutan yang benar membuat alasan tersedia saat dibutuhkan, bukan sekadar mencantumkannya di suatu tempat dalam bukti.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Menulis Justifikasi untuk Setiap Langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penulis bukti untuk menyatakan alasan yang mendukung setiap pernyataan, mulai dari definisi hingga sifat matematika yang telah digunakan. Pembaca juga membandingkan format penyajian dan melengkapi bukti rumpang tanpa mengubah metode pembuktiannya.</p>

<details>
<summary><h3>A. Merujuk definisi yang digunakan secara eksplisit</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat mengenali definisi yang menjadi dasar suatu langkah dan menuliskan rujukan definisi itu secara jelas. Peserta didik dapat menyelesaikan dua latihan dengan alasan yang menyebut unsur definisi secara tepat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menuliskan definisi sebelum menggunakannya, bukan hanya mengandalkan istilah yang muncul dalam soal.</li>
  <li>Mengubah pernyataan “bilangan genap” menjadi bentuk $n=2k$ untuk suatu $k\in\mathbb{Z}$.</li>
  <li>Membedakan definisi yang sedang dipakai dari kesimpulan yang hendak dibuktikan.</li>
  <li>Menghubungkan simbol dalam definisi dengan objek yang sedang dibahas, misalnya menyatakan nilai $k$ yang sesuai.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan bulat $n$ disebut genap jika terdapat bilangan bulat $k$ sehingga $n=2k$. Bilangan bulat $n$ disebut ganjil jika terdapat bilangan bulat $k$ sehingga $n=2k+1$. Simbol $\mathbb{Z}$ menyatakan himpunan bilangan bulat, sedangkan $k\in\mathbb{Z}$ berarti $k$ adalah bilangan bulat. Pernyataan “$n$ genap” karena itu dapat ditulis sebagai “ada $k\in\mathbb{Z}$ dengan $n=2k$.”</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memakai definisi secara eksplisit: (1) kenali istilah yang menjadi premis, (2) tulis bentuk simboliknya sesuai definisi, (3) sebutkan nilai atau objek yang memenuhi definisi, dan (4) gunakan bentuk itu pada langkah berikutnya dengan alasan yang dinyatakan.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jika $n$ genap, maka $n+4$ genap. Karena $n$ genap, menurut definisi terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Maka $n+4=2k+4=2(k+2)$. Karena $k+2\in\mathbb{Z}$, definisi bilangan genap menunjukkan bahwa $n+4$ genap.</li>
  <li><strong>Latihan 1:</strong> Tuliskan alasan berbasis definisi untuk menyatakan bahwa jika $m$ ganjil, maka terdapat $r\in\mathbb{Z}$ dengan $m-2=2r+1$. <strong>Kunci:</strong> Karena $m$ ganjil, menurut definisi terdapat $k\in\mathbb{Z}$ sehingga $m=2k+1$. Maka $m-2=2k-1=2(k-1)+1$. Karena $k-1\in\mathbb{Z}$, pilih $r=k-1$; jadi terdapat $r\in\mathbb{Z}$ dengan $m-2=2r+1$.</li>
  <li><strong>Latihan 2:</strong> Jelaskan berdasarkan definisi mengapa $18$ dapat dinyatakan sebagai bilangan genap. <strong>Kunci:</strong> Ambil $k=9$. Karena $9\in\mathbb{Z}$ dan $18=2\cdot9$, definisi bilangan genap menyatakan bahwa $18$ genap.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas cara merujuk dan menerapkan definisi, bukan metode pembuktian langsung atau kontraposisi yang menjadi materi Buku 15. Pembahasan logika formal tentang kuantor dan predikat termasuk Rumpun 01–02, sedangkan definisi divisibilitas hanya digunakan sebagai bahan penulisan alasan.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar bagi Subbab B, yang memperluas jenis alasan ke sifat aljabar, urutan, dan keterbagian. Cara menyebut definisi juga digunakan dalam seluruh pembahasan pembuktian pada Buku 15–19 di rumpun pembuktian matematis. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis “karena $n$ genap” tanpa menunjukkan bentuk $n=2k$; perbaikannya adalah menyebut $k\in\mathbb{Z}$ dan persamaan tersebut. Kesalahan kedua ialah menyimpulkan suatu bilangan genap hanya karena bentuknya tampak kelipatan dua; nyatakan faktor bilangan bulatnya secara eksplisit.</p>

<p><strong>Catatan:</strong> Pastikan contoh naskah menamai variabel bilangan bulat yang diperkenalkan oleh definisi.</p>

</details>

<details>
<summary><h3>B. Merujuk sifat aljabar, urutan, dan keterbagian</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat menyebut sifat yang membenarkan operasi pada kedua ruas persamaan atau pertidaksamaan. Peserta didik juga dapat mengidentifikasi alasan keterbagian yang diperlukan dalam langkah sederhana.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menyebut sifat penjumlahan, pengurangan, perkalian, atau substitusi ketika mengubah persamaan.</li>
  <li>Menggunakan sifat urutan dengan memperhatikan tanda pengali, terutama saat mengalikan pertidaksamaan dengan bilangan negatif.</li>
  <li>Menjelaskan bahwa hasil operasi pada bilangan bulat tetap bilangan bulat jika sifat penutupan digunakan.</li>
  <li>Mengaitkan bentuk kelipatan dengan definisi keterbagian dan menyatakan faktor bilangan bulatnya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk bilangan bulat $d$ dan $a$, dengan $d\ne0$, notasi $d\mid a$ berarti terdapat $k\in\mathbb{Z}$ sehingga $a=dk$. Simbol $d\mid a$ dibaca “$d$ membagi $a$.” Sifat kompatibilitas urutan menyatakan bahwa jika $x<y$ dan $c>0$, maka $cx<cy$; jika $c<0$, arah pertidaksamaan berbalik menjadi $cx>cy$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membenarkan langkah aljabar atau urutan: (1) tulis perubahan yang dilakukan, (2) nyatakan sifat yang mengizinkannya, dan (3) periksa syarat sifat tersebut. Contohnya, dari $a=b$ dapat diperoleh $a+c=b+c$ dengan sifat penjumlahan pada persamaan; dari $x<y$ dapat diperoleh $-2x>-2y$ karena kedua ruas dikalikan bilangan negatif.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jika $4\mid a$ dan $4\mid b$, maka $4\mid(a-b)$. Dari $4\mid a$, definisi keterbagian memberi $a=4m$ untuk suatu $m\in\mathbb{Z}$. Dari $4\mid b$, terdapat $n\in\mathbb{Z}$ sehingga $b=4n$. Maka $a-b=4m-4n=4(m-n)$. Karena $m-n\in\mathbb{Z}$, definisi keterbagian memberi $4\mid(a-b)$.</li>
  <li><strong>Latihan 1:</strong> Nyatakan alasan yang membenarkan perubahan dari $x<y$ menjadi $-3x>-3y$. <strong>Kunci:</strong> Karena $-3<0$, mengalikan kedua ruas pertidaksamaan $x<y$ dengan bilangan negatif membalik arah pertidaksamaan. Jadi, $-3x>-3y$.</li>
  <li><strong>Latihan 2:</strong> Lengkapi alasan: jika $5\mid u$, tulis $u=5q$ untuk suatu $q\in\mathbb{Z}$. Tunjukkan bahwa $5\mid 3u$ dan sebutkan alasan setiap langkah. <strong>Kunci:</strong> Dari $5\mid u$, definisi keterbagian memberi $u=5q$ untuk suatu $q\in\mathbb{Z}$. Maka $3u=3(5q)=5(3q)$ dengan sifat asosiatif dan komutatif perkalian. Karena $3q\in\mathbb{Z}$, definisi keterbagian memberi $5\mid3u$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengajarkan penamaan alasan bagi transformasi aljabar, urutan, dan keterbagian; subbab ini tidak mengembangkan metode pembuktian langsung atau kontraposisi yang dibahas dalam Buku 15. Sifat-sifat logika proposisional dan predikat berada di Rumpun 01–02, bukan di sini.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan kebiasaan merujuk definisi dari Subbab A. Keterampilan menyebut sifat yang digunakan menjadi bekal untuk menomori persamaan dan merujuk hasil sebelumnya pada Subbab C, serta mendukung penulisan bukti di Buku 15–19. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering muncul ialah mengalikan pertidaksamaan dengan bilangan negatif tanpa membalik tandanya; perbaikannya ialah menyebut tanda pengali sebelum menentukan arah baru. Kesalahan lain ialah menulis $d\mid a$ tanpa menunjukkan faktor bilangan bulat; tuliskan $a=dk$ dan nyatakan $k\in\mathbb{Z}$.</p>

<p><strong>Catatan:</strong> Periksa setiap operasi pada pertidaksamaan dengan mencantumkan tanda bilangan yang dipakai.</p>

</details>

<details>
<summary><h3>C. Menyebut nomor persamaan atau lemma sebelumnya</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat memberi nomor pada persamaan secara konsisten dan merujuknya untuk membenarkan langkah berikutnya. Peserta didik dapat membedakan rujukan kepada persamaan sebelumnya dari rujukan kepada definisi atau sifat umum.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memberi nomor hanya pada persamaan yang akan dirujuk kembali.</li>
  <li>Menyebut nomor persamaan beserta operasi yang diterapkan, bukan sekadar menulis “dari persamaan di atas.”</li>
  <li>Merujuk lemma dengan nama atau nomor yang stabil dan memastikan lemma telah dinyatakan sebelumnya.</li>
  <li>Memeriksa bahwa rujukan menunjuk tepat pada hasil yang mendukung langkah tersebut.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan bernomor adalah persamaan yang diberi label, misalnya (1), agar dapat dirujuk secara tepat dalam teks. Lemma adalah pernyataan bantu yang telah dibuktikan dan dapat dipakai dalam pembuktian berikutnya. Notasi “dari (1) dan (2)” berarti langkah yang sedang ditulis menggunakan isi kedua persamaan bernomor tersebut; alasan tambahan tetap perlu disebutkan jika langkah itu melakukan operasi tertentu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pola berikut: (1) tuliskan persamaan atau lemma yang diperlukan, (2) beri label konsisten, (3) pada langkah berikutnya sebut label dan operasi atau sifat yang digunakan, lalu (4) pastikan hasilnya benar-benar mengikuti rujukan itu. Contoh kalimat: “Dengan menjumlahkan kedua ruas persamaan (1) dengan $2$, diperoleh ...”</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Misalkan $n$ bilangan bulat ganjil. Menurut definisi, ada $k\in\mathbb{Z}$ sehingga <strong>(1)</strong> $n=2k+1$. Kuadratkan kedua ruas persamaan (1): <strong>(2)</strong> $n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$. Karena $2k^2+2k\in\mathbb{Z}$, definisi bilangan ganjil menunjukkan bahwa $n^2$ ganjil. Persamaan (1) menjadi rujukan yang jelas untuk penggantian $n$ pada persamaan (2), sedangkan penutupan bilangan bulat dan definisi ganjil membenarkan kesimpulannya.</li>
  <li><strong>Latihan 1:</strong> Jika persamaan (1) menyatakan $x=y+3$, tuliskan kalimat alasan untuk memperoleh $x+2=y+5$. <strong>Kunci:</strong> Dengan menambahkan $2$ pada kedua ruas persamaan (1), diperoleh $x+2=(y+3)+2=y+5$, menggunakan sifat penjumlahan pada persamaan dan pengelompokan penjumlahan.</li>
  <li><strong>Latihan 2:</strong> Perbaiki kalimat “Maka $p+q=10$” jika sebelumnya telah diperoleh (1) $p=4$ dan (2) $q=6$. <strong>Kunci:</strong> Dengan menjumlahkan persamaan (1) dan (2), diperoleh $p+q=4+6=10$. Kalimat ini menyebut kedua rujukan dan operasi yang digunakan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas tata cara rujukan internal pada naskah bukti, bukan cara membuktikan lemma atau memilih metode pembuktian. Metode langsung dan kontraposisi termasuk Buku 15, kontradiksi Buku 16, contoh penyangkal, kasus, dan konstruktif Buku 17, serta induksi Buku 18–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan penggunaan alasan yang tepat dari Subbab B. Rujukan yang akurat membantu pembaca menelusuri bukti dalam format dua kolom atau narasi beranotasi pada Subbab D dan digunakan di seluruh Buku 15–19. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis “dari (1)” padahal langkahnya juga memerlukan operasi penjumlahan; perbaikannya adalah menyebut “menambahkan ... pada kedua ruas (1).” Kesalahan kedua ialah nomor yang berubah atau merujuk persamaan yang tidak mendukung klaim; periksa urutan label setelah penyuntingan.</p>

<p><strong>Catatan:</strong> Gunakan penomoran otomatis atau pemeriksaan silang agar rujukan tetap tepat setelah naskah disunting.</p>

</details>

<details>
<summary><h3>D. Format bukti dua kolom lawan narasi beranotasi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat menyajikan bukti singkat dalam format dua kolom dan narasi beranotasi tanpa menghilangkan alasan. Peserta didik dapat mengubah bukti dari satu format ke format lain dengan mempertahankan urutan dan isi matematisnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menempatkan pernyataan pada kolom kiri dan alasan yang cocok pada kolom kanan.</li>
  <li>Menyusun narasi dengan penanda seperti “menurut definisi” atau “karena sifat ...”.</li>
  <li>Memastikan setiap baris atau kalimat memiliki dukungan yang dapat ditelusuri.</li>
  <li>Memilih format sesuai kebutuhan pembaca tanpa menganggap salah satu format selalu lebih benar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bukti dua kolom menyajikan pasangan pernyataan dan alasan dalam baris yang bersesuaian. Narasi beranotasi menyajikan pernyataan dalam urutan kalimat dan menyertakan alasan tepat setelah pernyataan yang didukungnya. Dalam kedua format, simbol $\Rightarrow$ menyatakan implikasi, tetapi penggunaannya tidak menggantikan penjelasan alasan jika hubungan tersebut belum jelas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyusun bukti dua kolom: (1) tulis pernyataan awal, (2) tambahkan satu pernyataan pada setiap baris, dan (3) pasangkan alasan pada setiap baris. Untuk narasi beranotasi: (1) nyatakan informasi awal, (2) jelaskan satu perubahan per kalimat, dan (3) sebutkan definisi atau sifat yang membenarkannya. Kedua format harus menghasilkan urutan inferensi yang sama.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jika $a=b$, maka $a+5=b+5$. <br />Format dua kolom: <table><thead><tr><th>Pernyataan</th><th>Alasan</th></tr></thead><tbody><tr><td>$a=b$</td><td>Hipotesis</td></tr><tr><td>$a+5=b+5$</td><td>Menambahkan bilangan yang sama pada kedua ruas persamaan</td></tr></tbody></table> Format narasi beranotasi: “Diketahui $a=b$. Dengan menambahkan $5$ pada kedua ruas persamaan, diperoleh $a+5=b+5$.” Keduanya memuat pernyataan awal dan alasan bagi langkah berikutnya.</li>
  <li><strong>Latihan 1:</strong> Sajikan dalam narasi beranotasi: diketahui $r=s$; tunjukkan bahwa $3r=3s$. <strong>Kunci:</strong> “Diketahui $r=s$. Dengan mengalikan kedua ruas persamaan dengan $3$, diperoleh $3r=3s$.”</li>
  <li><strong>Latihan 2:</strong> Sajikan dalam dua kolom: diketahui $u=v$; tunjukkan bahwa $u-8=v-8$. <strong>Kunci:</strong> <table><thead><tr><th>Pernyataan</th><th>Alasan</th></tr></thead><tbody><tr><td>$u=v$</td><td>Hipotesis</td></tr><tr><td>$u-8=v-8$</td><td>Mengurangkan $8$ dari kedua ruas persamaan</td></tr></tbody></table></li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas organisasi dan keterbacaan penyajian bukti, bukan metode pembuktian tertentu. Pembuktian langsung atau kontraposisi dibahas dalam Buku 15, kontradiksi dalam Buku 16, contoh penyangkal, kasus, dan konstruktif dalam Buku 17, serta induksi dalam Buku 18–19; logika formal berada di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memakai rujukan definisi dan sifat dari Subbab A–C. Pilihan format dan ketepatan alasan menjadi dasar untuk menyesuaikan kedalaman penjelasan pada Subbab E serta untuk telaah bukti di bagian lain rumpun pembuktian matematis. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah mengisi kolom alasan dengan pernyataan ulang, misalnya memasangkan $a+5=b+5$ dengan alasan “hasilnya sama”; sebut operasi pada kedua ruas. Kesalahan kedua ialah menulis narasi yang memuat beberapa perubahan tanpa penjelasan; pisahkan langkah atau jelaskan setiap sifat yang dipakai.</p>

<p><strong>Catatan:</strong> Tampilkan kedua format dengan isi matematis yang sama agar perbandingannya terukur.</p>

</details>

<details>
<summary><h3>E. Mengukur kedalaman alasan sesuai tingkat pembaca</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat menentukan kapan alasan perlu diuraikan menjadi langkah lebih kecil berdasarkan pengetahuan pembaca yang dituju. Peserta didik dapat memperbaiki satu bukti yang terlalu ringkas dengan menambahkan alasan yang relevan tanpa mengulang materi yang telah dikuasai pembaca.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menyebut asumsi pengetahuan awal pembaca, seperti familiaritas dengan definisi bilangan genap.</li>
  <li>Menguraikan operasi yang berpotensi menyamarkan lebih dari satu perubahan aljabar.</li>
  <li>Menyesuaikan istilah dan notasi dengan jenjang pembaca, sambil tetap menjaga ketepatan.</li>
  <li>Membedakan alasan yang cukup bagi pembaca ahli dari alasan yang dibutuhkan pembaca pemula.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kedalaman alasan adalah tingkat perincian yang dipakai untuk menjelaskan mengapa suatu pernyataan mengikuti langkah sebelumnya. Satu langkah dianggap cukup beralasan jika pembaca yang dituju dapat mengidentifikasi premis, aturan atau sifat yang digunakan, dan hasilnya tanpa harus menebak operasi tersembunyi. Misalnya, $n=2k$ dengan $k\in\mathbb{Z}$ menyatakan bentuk definisi bilangan genap, sedangkan $n^2=4k^2$ juga memerlukan keterangan bahwa kedua ruas telah dikuadratkan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengukur kedalaman alasan: (1) tetapkan pengetahuan awal pembaca, (2) tandai setiap perubahan dari satu baris ke baris berikutnya, (3) tambahkan penjelasan untuk perubahan yang memerlukan definisi atau sifat yang belum jelas, dan (4) hilangkan pengulangan yang tidak menambah dukungan. Contoh perincian memadai: “Karena $n=2k$, maka $n^2=(2k)^2=4k^2$; langkah pertama menguadratkan kedua ruas, dan langkah berikutnya menggunakan sifat pangkat.”</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Misalkan $n$ genap. Buktikan bahwa $n^2$ genap dengan alasan yang cukup bagi pembaca yang baru belajar definisi. Karena $n$ genap, definisi memberi $k\in\mathbb{Z}$ sehingga $n=2k$. Dengan menguadratkan kedua ruas, diperoleh $n^2=(2k)^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb{Z}$, definisi bilangan genap menyatakan bahwa $n^2$ genap. Setiap perubahan penting disertai alasan, termasuk bahwa hasil kali dan kuadrat bilangan bulat tetap bilangan bulat.</li>
  <li><strong>Latihan 1:</strong> Lengkapi alasan untuk pembaca pemula: “Jika $x=7$, maka $x+3=10$.” <strong>Kunci:</strong> Karena $x=7$, gantikan $x$ dengan $7$ pada $x+3$ sehingga $x+3=7+3=10$. Penggantian menggunakan persamaan $x=7$, lalu penjumlahan bilangan bulat memberi $7+3=10$.</li>
  <li><strong>Latihan 2:</strong> Perjelas kalimat “Dari $a=b$, jelas bahwa $2a=2b$” untuk pembaca yang sedang belajar sifat persamaan. <strong>Kunci:</strong> “Diketahui $a=b$. Kalikan kedua ruas persamaan dengan $2$. Sifat perkalian pada persamaan menghasilkan $2a=2b$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini menentukan tingkat perincian penjelasan, bukan mengajarkan cara memilih metode pembuktian. Metode-metode khusus menjadi materi Buku 15–19, sedangkan dasar logika proposisional dan predikat menjadi materi Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan bentuk penyajian pada Subbab D dan membantu penulis memilih banyaknya anotasi yang diperlukan. Pertimbangan kedalaman alasan juga menjadi kriteria telaah sejawat pada pembahasan lanjutan dalam rumpun 03. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memakai kata “jelas” untuk menyembunyikan operasi yang belum dikenal pembaca; gantilah dengan nama sifat dan perubahan yang dilakukan. Kesalahan kedua ialah menjelaskan ulang setiap fakta elementer untuk pembaca yang sudah menguasainya; tetapkan sasaran pembaca dan berikan perincian hanya pada langkah yang dapat menimbulkan keraguan.</p>

<p><strong>Catatan:</strong> Tetapkan profil pembaca pada awal unit agar tingkat perincian alasan tetap konsisten.</p>

</details>

<details>
<summary><h3>F. Latihan melengkapi alasan yang hilang pada bukti rumpang</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat mengisi alasan yang hilang dengan definisi, sifat, atau rujukan yang tepat. Peserta didik dapat memeriksa apakah alasan tersebut benar-benar mendukung pernyataan yang mengikutinya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mencocokkan setiap baris dengan informasi yang tersedia sebelumnya.</li>
  <li>Membedakan alasan definisi dari alasan sifat aljabar atau substitusi.</li>
  <li>Memeriksa syarat yang diperlukan, seperti keanggotaan suatu variabel dalam $\mathbb{Z}$.</li>
  <li>Menolak alasan yang hanya mengulang kesimpulan atau tidak menjelaskan hubungan antarlangkah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bukti rumpang adalah bukti yang satu atau lebih alasannya sengaja dihilangkan agar pembaca melengkapinya. Untuk setiap perpindahan dari pernyataan $P$ ke pernyataan $Q$, alasan yang diisi harus menyatakan definisi, sifat, atau hasil sebelumnya yang menjamin bahwa $Q$ mengikuti $P$. Simbol $\in$ menyatakan keanggotaan himpunan; misalnya $k\in\mathbb{Z}$ berarti $k$ bilangan bulat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan prosedur berikut: (1) baca pernyataan sebelum dan sesudah ruang kosong, (2) tentukan perubahan atau fakta yang digunakan, (3) pilih alasan yang sesuai, misalnya definisi, sifat penjumlahan persamaan, atau substitusi, dan (4) uji alasan itu dengan memastikan semua syaratnya terpenuhi. Jangan mengisi alasan hanya berdasarkan urutan kalimat.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Lengkapi alasan pada bukti berikut. Misalkan $n=2k$ dengan $k\in\mathbb{Z}$. (1) $n+6=2k+6$. Alasan: substitusi $n=2k$. (2) $n+6=2(k+3)$. Alasan: pemfaktoran $2k+6=2k+2\cdot3$ dengan sifat distributif. (3) $n+6$ genap. Alasan: $k+3\in\mathbb{Z}$, sehingga persamaan pada (2) memiliki bentuk $2r$ untuk $r=k+3$; menurut definisi, $n+6$ genap.</li>
  <li><strong>Latihan 1:</strong> Lengkapi alasan yang hilang: Diketahui $p=q$. (1) $p-4=q-4$. Alasan: ____. <strong>Kunci:</strong> Mengurangkan $4$ dari kedua ruas persamaan $p=q$, menggunakan sifat pengurangan pada persamaan.</li>
  <li><strong>Latihan 2:</strong> Lengkapi alasan yang hilang: Diketahui $6\mid t$. (1) $t=6r$ untuk suatu $r\in\mathbb{Z}$. Alasan: ____. (2) $t+12=6(r+2)$. Alasan: ____. (3) $6\mid(t+12)$. Alasan: ____. <strong>Kunci:</strong> (1) Definisi keterbagian, karena $6\mid t$. (2) Substitusi $t=6r$ dan pemfaktoran: $t+12=6r+12=6r+6\cdot2=6(r+2)$. (3) Karena $r\in\mathbb{Z}$, maka $r+2\in\mathbb{Z}$; definisi keterbagian memberi $6\mid(t+12)$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Latihan ini menilai ketepatan justifikasi pada langkah yang sudah disediakan, bukan meminta peserta didik merancang metode pembuktian. Pembuktian langsung dan kontraposisi termasuk Buku 15, kontradiksi Buku 16, contoh penyangkal, kasus, dan konstruktif Buku 17, serta induksi Buku 18–19; latihan logika formal termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan keterampilan merujuk definisi, sifat, dan persamaan dari Subbab A–C, serta kebiasaan menyajikan alasan dengan kedalaman yang sesuai dari Subbab D–E. Pemeriksaan alasan pada bukti rumpang menjadi latihan awal untuk menelaah bukti teman dalam kegiatan telaah sejawat rumpun 03. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah mengisi ruang kosong dengan “karena sudah terbukti” tanpa menyebut hasil yang dirujuk; tuliskan nama, nomor, atau isi hasil tersebut. Kesalahan kedua ialah menyimpulkan keterbagian hanya dari bentuk hasil kali tanpa memastikan faktornya bilangan bulat; nyatakan syarat keanggotaan itu secara eksplisit.</p>

<p><strong>Catatan:</strong> Sediakan kunci yang menyebut alasan dan syaratnya, bukan hanya satu kata seperti “definisi.”</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Menghindari Lompatan Logis</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penulis bukti untuk menampilkan alasan bagi setiap perubahan, terutama pada manipulasi aljabar dan ketaksamaan. Perhatian khusus diberikan pada syarat operasi agar pembaca dapat memeriksa bahwa setiap langkah benar-benar mengikuti langkah sebelumnya.</p>

<details>
<summary><h3>A. Mengenali langkah antara yang tersembunyi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menemukan langkah yang hilang dalam argumen singkat dan menambahkan alasan matematis yang menghubungkan pernyataan awal dengan pernyataan berikutnya. Pembaca juga dapat membedakan langkah yang sah dari klaim yang belum didukung.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mencocokkan setiap baris bukti dengan definisi, hipotesis, atau fakta yang digunakan.</li>
  <li>Menyisipkan baris antara ketika suatu simpulan tidak langsung mengikuti baris sebelumnya.</li>
  <li>Menuliskan kuantor atau syarat yang diperlukan, seperti “untuk setiap bilangan bulat” atau “karena $n=2k$”.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Langkah antara adalah pernyataan yang dicantumkan untuk menjelaskan hubungan inferensial dari satu pernyataan ke pernyataan berikutnya. Jika $P$ dan $Q$ adalah pernyataan, penulisan $P\Rightarrow Q$ menyatakan bahwa $Q$ mengikuti dari $P$ dengan alasan yang diberikan; tanda tersebut tidak menggantikan penjelasan alasan dalam bukti tertulis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa dua baris berurutan, gunakan urutan berikut: (1) tulis kembali informasi yang tersedia pada baris sebelumnya; (2) sebutkan definisi atau aturan yang diterapkan; (3) tuliskan hasil penerapannya; (4) pastikan hasil itu memang pernyataan pada baris berikutnya. Jika ada syarat, cantumkan sebelum aturan diterapkan.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jika $n$ bilangan bulat genap, maka $n^2$ genap. Karena $n$ genap, menurut definisi bilangan genap terdapat $k\in\mathbb Z$ sehingga $n=2k$. Maka $n^2=(2k)^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb Z$, definisi bilangan genap menyatakan bahwa $n^2$ genap. Baris yang memperkenalkan $k$ dan menunjukkan $2k^2\in\mathbb Z$ membuat penggunaan definisi dapat diperiksa.</li>
  <li><strong>Latihan 1:</strong> Lengkapi bukti: jika $a$ dan $b$ bilangan bulat genap, maka $a+b$ genap. <strong>Kunci:</strong> Karena $a$ dan $b$ genap, terdapat $r,s\in\mathbb Z$ sehingga $a=2r$ dan $b=2s$. Maka $a+b=2r+2s=2(r+s)$. Karena $r+s\in\mathbb Z$, definisi bilangan genap memberikan bahwa $a+b$ genap.</li>
  <li><strong>Latihan 2:</strong> Tambahkan alasan pada lompatan “$x-3=4$, jadi $x=7$.” <strong>Kunci:</strong> Dari $x-3=4$, tambahkan $3$ pada kedua ruas untuk memperoleh $x-3+3=4+3$. Penyederhanaan memberi $x=7$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kelengkapan alasan dan langkah antara, bukan mengajarkan metode pembuktian langsung atau kontraposisi yang menjadi materi Buku 15. Simbol logika yang digunakan hanya membantu membaca hubungan antarpernyataan; pembahasan logika proposisional dan predikat termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar bagi Subbab B–D, yang menelaah langkah antara dalam operasi aljabar tertentu. Keterampilan memeriksa alur argumen juga mendukung latihan dan telaah bukti pada Buku 15–19 tanpa mengambil alih metode pembuktian yang dibahas di sana. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 4–5; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

<h4>Kesalahan umum</h4>
<p>Penulis kadang mengganti definisi dengan label, misalnya menulis “jelas genap” tanpa menunjukkan bentuk $2k$. Perbaikannya adalah menyatakan bilangan bulat pengalinya dan memeriksa bahwa pengali baru tetap bilangan bulat.</p>

<p><strong>Catatan:</strong> Pastikan contoh naskah selalu menampilkan variabel bilangan bulat yang dipakai dalam penerapan definisi.</p>

</details>

<details>
<summary><h3>B. Menjabarkan manipulasi aljabar dan ketaksamaan secara aman</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menulis manipulasi aljabar dan ketaksamaan dengan menyebut operasi yang dilakukan serta syarat keberlakuannya. Pembaca dapat menghindari perubahan arah ketaksamaan yang tidak dijelaskan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menunjukkan penambahan atau pengurangan besaran yang sama pada kedua ruas.</li>
  <li>Membedakan perkalian atau pembagian dengan bilangan positif dan bilangan negatif saat mengolah ketaksamaan.</li>
  <li>Mencantumkan alasan seperti sifat urutan bilangan real atau penyederhanaan suku sejenis.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk $a,b,c\in\mathbb R$, jika $a&lt;b$, maka $a+c&lt;b+c$. Jika $c&gt;0$, maka $ac&lt;bc$; jika $c&lt;0$, maka $ac&gt;bc$. Pembagian dengan $c$ mengikuti aturan yang sama karena setara dengan perkalian oleh $1/c$, yang tandanya sama dengan tanda $c$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dalam mengolah ketaksamaan, (1) catat tanda bilangan yang digunakan sebagai pengali atau pembagi; (2) lakukan operasi yang sama pada kedua ruas; (3) pertahankan arah ketaksamaan jika pengali positif dan balik arah jika pengali negatif; (4) tuliskan penyederhanaan dan simpulan secara terpisah.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Selesaikan $-2x+3&lt;7$. Kurangi $3$ dari kedua ruas: $-2x&lt;4$. Bagi kedua ruas dengan $-2$, bilangan negatif, sehingga arah ketaksamaan berbalik: $x&gt;-2$. Pemeriksaan batas menunjukkan $x=-2$ menghasilkan kesamaan, bukan ketaksamaan ketat, sehingga tidak termasuk solusi.</li>
  <li><strong>Latihan 1:</strong> Selesaikan $3x-5\geq 4$. <strong>Kunci:</strong> Tambahkan $5$ pada kedua ruas: $3x\geq 9$. Bagi dengan $3&gt;0$, sehingga arah ketaksamaan tetap: $x\geq 3$.</li>
  <li><strong>Latihan 2:</strong> Selesaikan $-4y+1\leq 9$. <strong>Kunci:</strong> Kurangi $1$ pada kedua ruas: $-4y\leq 8$. Bagi dengan $-4&lt;0$, sehingga arah ketaksamaan berbalik: $y\geq -2$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada penulisan alasan untuk operasi aljabar dasar dan ketaksamaan. Pemilihan metode pembuktian langsung atau kontraposisi termasuk Buku 15; pembahasan kasus dan contoh penyangkal termasuk Buku 17; logika formal termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan perlunya baris antara, sedangkan subbab ini menerapkannya pada manipulasi aljabar dan ketaksamaan. Subbab C melanjutkan pembahasan dengan memeriksa kapan rantai kesetaraan dapat dibaca dalam kedua arah. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 4–5; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khas ialah membagi ketaksamaan dengan bilangan negatif tanpa membalik tandanya. Perbaikannya adalah menyebut tanda pembagi dan membalik arah ketaksamaan secara eksplisit, seperti pada $-2x&lt;4$ yang menghasilkan $x&gt;-2$.</p>

<p><strong>Catatan:</strong> Gunakan contoh dengan bilangan positif dan negatif agar perubahan arah ketaksamaan tampak jelas.</p>

</details>

<details>
<summary><h3>C. Menjaga keutuhan ekuivalensi saat menyederhanakan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan transformasi yang mempertahankan ekuivalensi dari transformasi yang hanya memberikan implikasi satu arah. Pembaca dapat menuliskan tanda hubungan yang sesuai pada setiap tahap penyederhanaan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menggunakan $\Leftrightarrow$ hanya ketika kedua pernyataan saling mengakibatkan.</li>
  <li>Mengenali bahwa operasi yang membatasi domain atau menghilangkan syarat dapat merusak ekuivalensi.</li>
  <li>Memeriksa solusi akhir pada pernyataan awal jika langkah sebelumnya hanya berupa implikasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pernyataan $P$ dan $Q$ ekuivalen, ditulis $P\Leftrightarrow Q$, jika $P\Rightarrow Q$ dan $Q\Rightarrow P$. Jika hanya satu arah yang telah dibuktikan, gunakan $\Rightarrow$, bukan $\Leftrightarrow$. Untuk persamaan, kesetaraan dua himpunan solusi berarti setiap solusi persamaan pertama dan kedua berkorespondensi tepat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap transformasi persamaan atau ketaksamaan, (1) tentukan domain pernyataan; (2) tuliskan operasi yang dilakukan; (3) periksa apakah operasi dapat dibalik tanpa kehilangan atau menambah solusi; (4) gunakan $\Leftrightarrow$ hanya jika kedua arah sah; (5) jika hanya satu arah sah, periksa calon solusi terhadap pernyataan awal.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Selesaikan $2(x-1)=6$. Karena membagi kedua ruas dengan $2\neq 0$ merupakan operasi yang dapat dibalik, $2(x-1)=6\Leftrightarrow x-1=3$. Menambahkan $1$ pada kedua ruas juga dapat dibalik, sehingga $x-1=3\Leftrightarrow x=4$. Jadi, persamaan semula memiliki solusi $x=4$.</li>
  <li><strong>Latihan 1:</strong> Selesaikan $5x+10=0$ dengan rantai ekuivalensi. <strong>Kunci:</strong> $5x+10=0\Leftrightarrow 5x=-10$, dengan mengurangi $10$ dari kedua ruas. Selanjutnya, $5x=-10\Leftrightarrow x=-2$, dengan membagi kedua ruas oleh $5\neq 0$. Jadi, solusinya $x=-2$.</li>
  <li><strong>Latihan 2:</strong> Apakah rantai $x=2\Rightarrow x^2=4$ dapat ditulis dengan tanda $\Leftrightarrow$ untuk bilangan real? <strong>Kunci:</strong> Tidak. Arah $x=2\Rightarrow x^2=4$ benar, tetapi arah sebaliknya salah karena $x=-2$ juga memenuhi $x^2=4$. Hubungan yang benar adalah $x=2\Rightarrow x^2=4$, sedangkan $x^2=4\Leftrightarrow (x=2\ \text{atau}\ x=-2)$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas ketepatan tanda ekuivalensi pada penyederhanaan, bukan metode pembuktian kontradiksi yang menjadi Buku 16. Syarat khusus pembagian dan penarikan akar dijabarkan lebih lanjut pada Subbab D; kuantor dan ekuivalensi logika formal termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab B memberi contoh operasi yang dapat dijabarkan pada ketaksamaan; subbab ini memperluas pemeriksaan dari kebenaran satu langkah ke kesetaraan keseluruhan solusi. Subbab D membahas operasi yang memerlukan perhatian khusus terhadap domain dan tanda. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 4–5; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

<h4>Kesalahan umum</h4>
<p>Penulis sering mengganti setiap tanda sama dengan dalam rangkaian manipulasi menjadi ekuivalensi tanpa memeriksa langkahnya. Perbaikannya adalah menilai apakah operasi dapat dibalik dan, jika tidak, memakai implikasi satu arah disertai pemeriksaan calon solusi.</p>

<p><strong>Catatan:</strong> Sajikan satu contoh dengan rantai $\Leftrightarrow$ yang sah dan satu contoh yang menunjukkan mengapa $\Rightarrow$ lebih tepat.</p>

</details>

<details>
<summary><h3>D. Memeriksa syarat pembagian dan penarikan akar</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi kapan pembagian atau penarikan akar memerlukan syarat tambahan. Pembaca dapat menuliskan semua solusi real yang sesuai dengan domain dan memeriksanya pada persamaan awal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memastikan penyebut tidak nol sebelum membagi kedua ruas atau mengalikan dengan bentuk pecahan.</li>
  <li>Membedakan akar kuadrat utama $\sqrt{a}$ dari dua solusi persamaan $x^2=a$.</li>
  <li>Mencatat syarat tanda dan domain sebelum menerapkan operasi akar pada persamaan atau ketaksamaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk $a\geq 0$, $\sqrt a$ adalah akar kuadrat utama, yaitu bilangan real taknegatif yang kuadratnya $a$. Karena itu, untuk $a\geq 0$, persamaan $x^2=a$ ekuivalen dengan $x=\sqrt a$ atau $x=-\sqrt a$, sedangkan $\sqrt{x^2}=|x|$ untuk setiap $x\in\mathbb R$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sebelum membagi dengan suatu ekspresi $g(x)$, nyatakan syarat $g(x)\neq 0$ atau tangani kasus $g(x)=0$ secara terpisah. Untuk menyelesaikan $x^2=a$, periksa apakah $a\geq 0$, lalu tulis kedua kemungkinan $x=\sqrt a$ dan $x=-\sqrt a$; akhirnya, substitusikan calon solusi ke persamaan awal.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Selesaikan $x^2=9$ dalam bilangan real. Karena $9\geq 0$, persamaan tersebut ekuivalen dengan $x=\sqrt 9$ atau $x=-\sqrt 9$. Karena $\sqrt 9=3$, diperoleh $x=3$ atau $x=-3$. Pemeriksaan memberi $3^2=9$ dan $(-3)^2=9$, sehingga kedua nilai memenuhi persamaan.</li>
  <li><strong>Latihan 1:</strong> Selesaikan $x^2=0$ dalam bilangan real dan jelaskan mengapa pembagian dengan $x$ tidak boleh dilakukan tanpa pemeriksaan. <strong>Kunci:</strong> Dari $x^2=0$, diperoleh $x=0$ karena satu-satunya bilangan real yang kuadratnya nol adalah nol. Membagi dengan $x$ tidak sah sebelum mengetahui $x\neq 0$; justru solusi persamaan adalah $x=0$.</li>
  <li><strong>Latihan 2:</strong> Selesaikan $\sqrt{x}=3$ dalam bilangan real. <strong>Kunci:</strong> Domain awal mensyaratkan $x\geq 0$. Kedua ruas tidak negatif, sehingga menguadratkan kedua ruas memberi persamaan yang ekuivalen: $\sqrt{x}=3\Leftrightarrow x=9$. Nilai $9$ memenuhi domain dan persamaan awal karena $\sqrt 9=3$. Jadi, solusinya $x=9$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas syarat operasi pembagian dan akar dalam penulisan langkah aljabar. Pembuktian dengan kontradiksi termasuk Buku 16, metode konstruktif dan kasus termasuk Buku 17, sedangkan pembuktian induksi termasuk Buku 18–19. Pembahasan formal tentang predikat dan kuantor termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab C membahas kelestarian ekuivalensi, sementara subbab ini menerapkannya pada operasi yang dapat kehilangan atau menambah calon solusi jika syaratnya diabaikan. Pemeriksaan syarat ini juga mendukung latihan bukti pendek dan penyuntingan bukti pada Subbab E. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 4–5; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah membagi dengan variabel tanpa memastikan variabel itu tidak nol; perbaikannya adalah memeriksa kasus nol secara terpisah. Kesalahan kedua ialah menulis $\sqrt{x^2}=x$ untuk semua bilangan real; bentuk yang benar ialah $\sqrt{x^2}=|x|$.</p>

<p><strong>Catatan:</strong> Tandai domain dan syarat taknol sebelum menampilkan operasi pembagian atau akar pada contoh naskah.</p>

</details>

<details>
<summary><h3>E. Latihan menambal lompatan pada draf bukti teman</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menandai lompatan dalam draf bukti, meminta alasan yang tepat, lalu menyuntingnya tanpa mengubah maksud argumen. Pembaca dapat memberikan telaah sejawat yang spesifik, sopan, dan dapat ditindaklanjuti.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menandai transisi yang menghilangkan definisi, syarat, atau alasan operasi.</li>
  <li>Mengusulkan kalimat atau baris penghubung yang cukup untuk menutup celah.</li>
  <li>Memeriksa kembali draf hasil perbaikan dengan mencocokkan setiap klaim dan alasannya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Telaah sejawat adalah pemeriksaan naskah oleh pembaca lain untuk menilai kejelasan, kelengkapan alasan, dan ketepatan langkah. Catatan telaah yang efektif menunjuk lokasi tertentu, menyebut informasi yang kurang, dan mengusulkan perbaikan yang dapat diperiksa; misalnya, “Pada baris kedua, nyatakan bahwa $x\neq 0$ sebelum membagi dengan $x$.”</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan prosedur telaah berikut: (1) garis bawahi setiap klaim; (2) tuliskan alasan atau definisi yang mendukungnya; (3) beri tanda pada operasi yang memerlukan syarat; (4) tambahkan langkah antara yang hilang; (5) baca ulang hasil revisi untuk memastikan tidak ada syarat yang terlewat atau simpulan yang lebih kuat daripada alasan yang tersedia.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Draf: “Jika $x=2$, maka $x^2=4$. Karena itu, $x=2$.” Lompatan terjadi pada simpulan terakhir: dari $x^2=4$ saja tidak dapat disimpulkan $x=2$, sebab $x=-2$ juga memiliki kuadrat $4$. Perbaikan: “Karena $x=2$, menguadratkan kedua ruas memberi $x^2=4$. Nilai $x=2$ adalah hipotesis awal; persamaan $x^2=4$ saja memiliki solusi $x=2$ dan $x=-2$.” Revisi ini membedakan penggunaan hipotesis dari simpulan yang tidak mengikuti persamaan kuadrat saja.</li>
  <li><strong>Latihan 1:</strong> Tambal draf berikut: “Jika $a$ genap, tulis $a=2k$. Maka $a+1$ ganjil.” <strong>Kunci:</strong> Karena $a$ genap, terdapat $k\in\mathbb Z$ sehingga $a=2k$. Maka $a+1=2k+1$. Menurut definisi bilangan ganjil, bentuk $2k+1$ dengan $k\in\mathbb Z$ menunjukkan bahwa $a+1$ ganjil.</li>
  <li><strong>Latihan 2:</strong> Beri telaah dan perbaikan pada draf: “Dari $-3x&lt;6$, bagi dengan $-3$ sehingga $x&lt;-2$.” <strong>Kunci:</strong> Catatan telaah: “Arah ketaksamaan tidak berubah setelah pembagian dengan bilangan negatif; arah harus dibalik.” Perbaikan: “Dari $-3x&lt;6$, bagi kedua ruas dengan $-3&lt;0$ sehingga arah ketaksamaan berbalik dan diperoleh $x&gt;-2$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada penyuntingan dan telaah mutu penulisan, bukan pada pengajaran metode pembuktian langsung atau kontraposisi dari Buku 15, kontradiksi dari Buku 16, strategi contoh penyangkal atau konstruktif dari Buku 17, maupun induksi dari Buku 18–19. Logika formal tetap mengikuti cakupan Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini merangkum keterampilan dari Subbab A–D: mengenali langkah tersembunyi, menuliskan manipulasi dengan alasan, menjaga ekuivalensi, serta mencantumkan syarat operasi. Kegiatan telaah sejawat dapat digunakan untuk meninjau draf bukti pendek di Buku 15–19 tanpa menggantikan materi metode pada buku-buku tersebut. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 4–5; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

<h4>Kesalahan umum</h4>
<p>Penelaah kadang hanya menulis “bukti kurang jelas” tanpa menunjukkan bagian yang bermasalah. Perbaikannya adalah menunjuk baris tertentu dan menyebut alasan yang hilang; misalnya, meminta penulis menyatakan bahwa pembagi tidak nol.</p>

<p><strong>Catatan:</strong> Sediakan ruang pada halaman latihan agar siswa dapat menulis lokasi masalah, alasan yang kurang, dan usulan revisi secara terpisah.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Struktur dan Kerapian Paragraf Bukti</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menyusun paragraf bukti agar tujuan, asumsi, langkah, dan simpulannya mudah diikuti. Fokusnya adalah penyajian tertulis, bukan pengembangan metode pembuktian baru.</p>

<details>
<summary><h3>A. Pembukaan bukti: menyatakan strategi dan asumsi awal</h3></summary>

<p><strong>Brief:</strong> Pembukaan bukti memberi pembaca orientasi sebelum rincian matematis disajikan. Kalimat awal yang baik menyebutkan pernyataan yang hendak dibuktikan, asumsi yang dipakai, dan arah penjelasan secara ringkas.</p>

<h4>Tujuan</h4>
<p>Setelah membaca pembukaan, pembaca dapat mengenali klaim yang sedang dibuktikan dan mengetahui objek yang digunakan. Pembukaan juga membedakan asumsi soal dari fakta yang baru akan diperoleh dalam bukti.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Mulai dengan menyebut sasaran bukti, bukan mengulang seluruh soal tanpa fungsi.</li>
<li>Nyatakan objek dan syaratnya, misalnya $r=p/q$ dengan $p,q\in\mathbb{Z}$ dan $q\ne0$.</li>
<li>Berikan petunjuk alur secukupnya tanpa menggantikan penjelasan pada badan bukti.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Pembukaan bukti</strong> ialah kalimat atau kelompok kalimat pertama yang menetapkan sasaran, asumsi, serta konteks penalaran. Kata “misalkan” memperkenalkan objek yang memenuhi syarat; kata “akan ditunjukkan” menandai sasaran, bukan hasil yang sudah terbukti. Notasi $r=p/q$ menyatakan representasi rasional dengan penyebut tak nol.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun pembukaan dengan urutan: (1) sebut klaim; (2) tulis asumsi awal yang relevan; (3) jelaskan rencana penyajian dalam satu kalimat bila membantu. Jangan memasukkan fakta yang tidak dipakai. Sebagai pola: “Misalkan ... . Akan ditunjukkan bahwa ... . Untuk itu, ... .” Rencana harus sesuai dengan isi bukti yang benar-benar mengikuti.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim: jika $r=p/q$ rasional dan $r>0$, maka $r+1>0$. Pembukaan dan bukti: “Misalkan $r=p/q$ dengan $p,q\in\mathbb{Z}$, $q\ne0$, dan $r>0$. Akan ditunjukkan bahwa $r+1>0$. Karena $r>0$ dan $1>0$, penjumlahan kedua ketaksamaan memberi $r+1>0+0=0$. Jadi, $r+1>0$.” Pembukaan menyebut objek, syarat, dan sasaran secara langsung.</li>
<li><strong>Latihan 1:</strong> Tulis pembukaan untuk membuktikan bahwa jika $x>2$, maka $3x+1>7$. <strong>Kunci:</strong> “Misalkan $x>2$. Akan ditunjukkan bahwa $3x+1>7$.”</li>
<li><strong>Latihan 2:</strong> Tulis pembukaan untuk klaim $r+2$ rasional ketika $r=p/q$ rasional. <strong>Kunci:</strong> “Misalkan $r=p/q$ dengan $p,q\in\mathbb{Z}$ dan $q\ne0$. Akan ditunjukkan bahwa $r+2$ rasional.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengatur kalimat pembuka, bukan mengajarkan metode langsung atau kontraposisi yang menjadi cakupan Buku 15, kontradiksi Buku 16, maupun penyangkal, kasus, dan konstruktif Buku 17. Pembahasan induksi Buku 18–19 serta logika Rumpun 01–02 juga tidak dikembangkan di sini.</p>

<h4>Keterkaitan</h4>
<p>Pembukaan yang jelas mempersiapkan pembaca untuk mengikuti badan bukti pada subbab B dan memudahkan pemeriksaan pada subbab E. Prinsip kejelasan matematis sejalan dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2, dan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 17. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Houston, K. (2009), How to Think Like a Mathematician, Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis “jelas” tanpa menyebut asumsi yang relevan; gantilah dengan kalimat yang menyatakan objek dan syaratnya. Kesalahan kedua ialah menjanjikan alur yang tidak dilakukan; sesuaikan petunjuk pembukaan dengan isi bukti.</p>

<p><strong>Catatan:</strong> Pembukaan cukup ringkas selama semua asumsi yang diperlukan dinyatakan dengan tepat.</p>

</details>

<details>
<summary><h3>B. Badan bukti: memadukan kalimat dan persamaan tampilan</h3></summary>

<p><strong>Brief:</strong> Badan bukti bukan kumpulan simbol yang terpisah dari bahasa. Kalimat menjelaskan alasan dan hubungan antarlangkah, sedangkan persamaan tampilan membantu menonjolkan perhitungan yang panjang atau penting.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menelusuri alasan bagi setiap transformasi matematis yang digunakan. Persamaan tampilan ditempatkan pada bagian yang membantu keterbacaan, bukan sekadar untuk memperbesar tulisan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Perkenalkan persamaan dengan kalimat yang menyatakan apa yang sedang dihitung atau dibandingkan.</li>
<li>Jelaskan kesetaraan atau ketaksamaan yang tidak langsung terlihat dari baris simbol.</li>
<li>Gunakan persamaan tampilan untuk rangkaian langkah yang panjang, dengan susunan sejajar bila sesuai.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Badan bukti</strong> ialah bagian antara pembukaan dan penutup yang menyajikan alasan, perhitungan, serta hubungan menuju simpulan. Persamaan tampilan ditulis terpisah dari paragraf, sedangkan persamaan sebaris berada di dalam kalimat. Notasi $a>0$ penting saat mengalikan ketaksamaan karena perkalian dengan bilangan positif mempertahankan arah ketaksamaan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan: (1) nyatakan langkah dengan kalimat pengantar; (2) tampilkan transformasi matematis; (3) sebutkan alasan jika perubahan tidak otomatis jelas; (4) simpulkan kaitannya dengan sasaran. Contoh susunan: “Karena $a>0$, mengalikan kedua ruas dengan $a$ mempertahankan arah ketaksamaan:” lalu tampilkan rangkaian persamaan. Hindari baris simbol yang tidak mempunyai hubungan gramatikal dengan kalimat di sekitarnya.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $x>2$. Untuk menjelaskan hasil perkalian dengan bilangan positif, tulis: “Karena $3>0$, perkalian kedua ruas dengan $3$ mempertahankan arah ketaksamaan. Selanjutnya,” lalu tampilkan $3x>6$. “Menambahkan $1$ pada kedua ruas menghasilkan $3x+1>7$. Dengan demikian, klaim terbukti.” Kalimat menyatakan alasan, sedangkan persamaan menampilkan langkah inti.</li>
<li><strong>Latihan 1:</strong> Rapikan langkah $x>1$, $2x>2$, $2x+4>6$ menjadi uraian. <strong>Kunci:</strong> “Misalkan $x>1$. Karena $2>0$, perkalian kedua ruas dengan $2$ memberi $2x>2$. Menambahkan $4$ pada kedua ruas menghasilkan $2x+4>6$.”</li>
<li><strong>Latihan 2:</strong> Nyatakan bahwa $r+1=(p+q)/q$ jika $r=p/q$ dan $q\ne0$. <strong>Kunci:</strong> “Karena $q\ne0$, penjumlahan dapat ditulis dengan penyebut yang sama: $r+1=\frac pq+1=\frac pq+\frac qq=\frac{p+q}{q}$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas keterpaduan prosa dan notasi, bukan dasar logika proposisional atau predikat dalam Rumpun 01–02. Pemilihan metode langsung atau kontraposisi tetap berada pada Buku 15; metode lain dan induksi mengikuti batas Buku 16–19.</p>

<h4>Keterkaitan</h4>
<p>Kalimat pengantar pada badan bukti melanjutkan orientasi dari subbab A, sementara penempatan persamaan diperiksa melalui daftar periksa subbab E. Anjuran menulis matematika secara terbaca berkaitan dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2, dan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 17. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Houston, K. (2009), How to Think Like a Mathematician, Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Rangkaian simbol tanpa alasan membuat pembaca harus menebak hubungan antarlangkah; tambahkan kalimat penjelas. Sebaliknya, mengulang isi setiap simbol dengan prosa berlebihan membuat bukti lambat; pilih penjelasan pada titik yang membutuhkan alasan.</p>

<p><strong>Catatan:</strong> Persamaan tampilan harus menjadi bagian dari tata bahasa paragraf, bukan sisipan tanpa pengantar.</p>

</details>

<details>
<summary><h3>C. Tanda baca yang benar di akhir persamaan matematika</h3></summary>

<p><strong>Brief:</strong> Persamaan yang ditampilkan tetap menjadi bagian dari kalimat, sehingga tanda baca di akhirnya mengikuti struktur kalimat tersebut. Konsistensi tanda baca membantu pembaca mengetahui apakah uraian berlanjut, berakhir, atau mengantar simpulan.</p>

<h4>Tujuan</h4>
<p>Penulis dapat memilih tanda baca yang sesuai pada akhir persamaan tampilan. Pembaca dapat mengenali hubungan antara persamaan dan kalimat yang mendahului atau mengikutinya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan koma jika persamaan menjadi bagian dari kalimat yang masih berlanjut.</li>
<li>Gunakan titik jika persamaan mengakhiri kalimat lengkap.</li>
<li>Jangan menghilangkan tanda baca hanya karena baris tersebut memuat notasi matematika.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Tanda baca persamaan</strong> ialah tanda baca bahasa yang ditempatkan sesudah ekspresi matematika untuk menandai hubungan sintaksisnya dengan kalimat. Contoh, “Dari $x>2$, diperoleh” mengantar persamaan; apabila persamaan menuntaskan kalimat, tanda titik diletakkan setelah ekspresi: $3x+1>7.$ Tanda baca bukan bagian dari nilai matematis ekspresi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa dengan urutan berikut: (1) baca kalimat sebelum persamaan bersama persamaan itu; (2) tentukan apakah kalimat berlanjut sesudahnya; (3) pilih koma, titik, atau tanda baca lain sesuai fungsi; (4) periksa konsistensi pada seluruh naskah. Jangan meletakkan titik secara otomatis setelah setiap persamaan, dan jangan membiarkan persamaan akhir kalimat tanpa tanda baca dalam prosa formal.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $x>2$. Karena $3>0$, perkalian kedua ruas dengan $3$ menghasilkan $3x>6$. Setelah menambahkan $1$ pada kedua ruas, diperoleh $3x+1>7$. Karena itu, $3x+1>7$. Titik pada dua persamaan terakhir menandai berakhirnya kalimat masing-masing; persamaan pertama juga diikuti titik karena kalimatnya lengkap.</li>
<li><strong>Latihan 1:</strong> Tambahkan tanda baca yang tepat: “Karena $r=p/q$ dan $q\ne0$, maka $r+1=(p+q)/q$”. <strong>Kunci:</strong> “Karena $r=p/q$ dan $q\ne0$, maka $r+1=(p+q)/q$.” Titik mengakhiri kalimat lengkap.</li>
<li><strong>Latihan 2:</strong> Lengkapi: “Dari $x>1$, karena $2>0$ diperoleh” lalu tampilkan $2x>2$ sebagai akhir kalimat. <strong>Kunci:</strong> “Dari $x>1$, karena $2>0$ diperoleh $2x>2$.” Titik ditempatkan setelah ekspresi.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengatur tanda baca dalam penyajian bukti, bukan simbol logika formal pada Rumpun 01–02. Ia tidak menetapkan metode pembuktian Buku 15–19; tanda baca yang benar tidak menggantikan alasan matematis yang sah.</p>

<h4>Keterkaitan</h4>
<p>Penerapan tanda baca melengkapi pembahasan persamaan pada subbab B dan mendukung pemeriksaan tata letak pada subbab E. Kerapian penulisan matematika berkaitan dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2, dan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 17. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Houston, K. (2009), How to Think Like a Mathematician, Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap persamaan tampilan berdiri di luar tata bahasa sehingga titik selalu dihilangkan; perlakukan persamaan sebagai bagian kalimat. Kekeliruan lain ialah menaruh koma setelah persamaan yang menutup kalimat; cocokkan tanda dengan struktur kalimat.</p>

<p><strong>Catatan:</strong> Pilihan tanda baca sebaiknya konsisten, tetapi ketepatan sintaksis tetap menjadi pertimbangan utama.</p>

</details>

<details>
<summary><h3>D. Penutup bukti dan penggunaan penanda akhir bukti</h3></summary>

<p><strong>Brief:</strong> Penutup bukti menyatakan bahwa sasaran yang diumumkan pada pembukaan telah dicapai. Penanda akhir bukti membantu membedakan akhir bukti dari akhir bagian lain, tetapi tidak dapat menggantikan simpulan yang jelas.</p>

<h4>Tujuan</h4>
<p>Penulis dapat menutup bukti dengan kalimat yang secara eksplisit menghubungkan hasil akhir dan klaim. Penanda akhir digunakan secara konsisten dan ditempatkan setelah isi bukti, bukan setelah langkah yang belum lengkap.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kembalikan hasil akhir kepada klaim yang hendak dibuktikan.</li>
<li>Hindari mengakhiri bukti hanya dengan perhitungan yang tidak diberi simpulan.</li>
<li>Gunakan penanda seperti $\square$ sesuai konvensi dokumen dan secara konsisten.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Penutup bukti</strong> ialah kalimat atau frasa akhir yang menegaskan tercapainya sasaran. <strong>Penanda akhir bukti</strong> ialah simbol tipografis, misalnya $\square$, yang menandai batas akhir bukti. Simbol tersebut tidak menyatakan teorema baru dan tidak membuktikan langkah sebelumnya; fungsinya murni sebagai penanda batas teks.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan langkah berikut: (1) periksa apakah hasil terakhir benar-benar menjawab klaim; (2) tulis simpulan singkat, seperti “Dengan demikian, ...”; (3) tempatkan penanda akhir setelah simpulan jika gaya naskah menggunakannya; (4) pastikan hanya ada satu penanda untuk satu bukti. Jika simpulan berada di akhir kalimat, tanda baca dan posisi penanda mengikuti pedoman yang dipilih untuk keseluruhan dokumen.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim: jika $x>2$, maka $3x+1>7$. Bukti: “Misalkan $x>2$. Karena $3>0$, diperoleh $3x>6$. Menambahkan $1$ pada kedua ruas memberi $3x+1>7$. Jadi, klaim tersebut terbukti. $\square$” Simpulan merujuk pada klaim, kemudian penanda mengakhiri bukti.</li>
<li><strong>Latihan 1:</strong> Tambahkan penutup pada bukti bahwa $x>1$ mengakibatkan $2x+4>6$. <strong>Kunci:</strong> “Dari $x>1$, karena $2>0$ diperoleh $2x>2$. Setelah menambahkan $4$, didapat $2x+4>6$. Jadi, klaim terbukti. $\square$”</li>
<li><strong>Latihan 2:</strong> Perbaiki akhir bukti berikut: “Karena $r=p/q$, maka $r+1=(p+q)/q$.” <strong>Kunci:</strong> Tambahkan syarat $q\ne0$ dan simpulan: “Misalkan $r=p/q$ dengan $q\ne0$. Maka $r+1=(p+q)/q$, yang merupakan bilangan rasional. Jadi, $r+1$ rasional. $\square$”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penutupan editorial, bukan metode kontradiksi Buku 16 atau metode lain dalam Buku 15 dan Buku 17–19. Penanda akhir bukti juga bukan operator atau aturan inferensi dalam logika Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Penutup mengikat badan bukti pada pembukaan subbab A dan menjadi unsur penting dalam daftar periksa subbab E. Penggunaan penanda dan kejelasan prosa berkaitan dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2, dan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 17. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Houston, K. (2009), How to Think Like a Mathematician, Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Penanda yang diletakkan sebelum simpulan membuat bukti tampak selesai terlalu dini; letakkan sesudah isi lengkap. Simpulan “terbukti” tanpa menyebut hasil yang dicapai kurang informatif; kaitkan kembali dengan klaim.</p>

<p><strong>Catatan:</strong> Bila format penerbit tidak memakai penanda simbolis, kalimat penutup yang tegas tetap memadai.</p>

</details>

<details>
<summary><h3>E. Daftar periksa keterbacaan dan kerapian tata letak</h3></summary>

<p><strong>Brief:</strong> Pemeriksaan akhir menilai bukti sebagai teks matematis yang utuh: bukan hanya kebenaran langkah, melainkan juga kejelasan rujukan dan keteraturan tampilannya. Daftar periksa membantu menemukan gangguan kecil sebelum naskah diserahkan.</p>

<h4>Tujuan</h4>
<p>Penulis dapat memeriksa sekurang-kurangnya lima unsur: tujuan, asumsi, alasan, tanda baca, dan penutup. Hasil pemeriksaan ialah bukti yang konsisten secara notasi dan mudah ditelusuri tanpa mengubah makna matematis.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Periksa apakah simbol didefinisikan sebelum dipakai dan asumsi relevan dicantumkan.</li>
<li>Pastikan setiap rangkaian persamaan memiliki hubungan yang dapat dibaca dalam kalimat.</li>
<li>Seragamkan paragraf, tampilan persamaan, tanda baca, dan penanda akhir bukti.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><strong>Keterbacaan</strong> ialah kemudahan pembaca dalam mengenali sasaran, mengikuti hubungan antarlangkah, serta membedakan asumsi dari simpulan. <strong>Kerapian tata letak</strong> ialah konsistensi penyajian paragraf, spasi, simbol, dan persamaan. Daftar periksa bukan jaminan kebenaran matematis; ia alat penyuntingan yang melengkapi pemeriksaan isi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa naskah dalam dua lintasan. Lintasan isi: (1) cocokkan pembukaan dengan klaim; (2) telusuri setiap alasan dan syarat; (3) pastikan simpulan mengikuti langkah. Lintasan bentuk: (4) baca tanda baca bersama persamaan; (5) seragamkan notasi, baris, dan spasi; (6) cek penutup serta penanda. Bacalah bukti sekali lagi tanpa berhenti pada simbol, seolah-olah menjelaskannya kepada pembaca.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Draf: “Misalkan $x>2$. $3x>6$ $3x+1>7$.” Pemeriksaan menemukan bahwa langkah tidak dijelaskan dan persamaan tidak dipisahkan secara rapi. Revisi: “Misalkan $x>2$. Karena $3>0$, perkalian kedua ruas dengan $3$ memberi $3x>6$. Menambahkan $1$ pada kedua ruas menghasilkan $3x+1>7$. Jadi, klaim terbukti. $\square$” Revisi menambahkan alasan, hubungan kalimat, dan penutup.</li>
<li><strong>Latihan 1:</strong> Sebutkan tiga hal yang perlu diperiksa pada bukti $x>1$ menuju $2x+4>6$. <strong>Kunci:</strong> Periksa bahwa $x>1$ dinyatakan sebagai asumsi; alasan mengalikan dengan $2$ menyebut $2>0$; penambahan $4$ dan simpulan $2x+4>6$ ditulis jelas dengan tanda baca tepat.</li>
<li><strong>Latihan 2:</strong> Tinjau notasi $r=p/q$ dalam bukti bahwa $r+1$ rasional. <strong>Kunci:</strong> Pastikan $p,q\in\mathbb{Z}$ dan $q\ne0$ dinyatakan; tunjukkan $r+1=(p+q)/q$; tegaskan bahwa pembilang dan penyebut bilangan bulat serta penyebut tak nol, lalu simpulkan bahwa hasilnya rasional.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Daftar periksa ini menilai penyajian dan kelengkapan tulisan, bukan mengajarkan teknik pembuktian pada Buku 15–19. Ia juga tidak menggantikan studi formal logika proposisional atau predikat dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Daftar periksa merangkum pembukaan, badan, tanda baca, dan penutup dalam subbab A–D. Perhatian terhadap keterbacaan selaras dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2, dan Houston, K. (2009), <em>How to Think Like a Mathematician</em>, Bab 17. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Houston, K. (2009), How to Think Like a Mathematician, Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Pemeriksaan yang hanya merapikan tampilan tetapi mengabaikan asumsi dapat membiarkan celah matematis; periksa isi dan bentuk secara terpisah. Mengubah notasi saat penyuntingan tanpa mencocokkan seluruh bagian juga menimbulkan ketidakkonsistenan; lakukan pencarian menyeluruh setelah perubahan.</p>

<p><strong>Catatan:</strong> Daftar periksa paling efektif digunakan setelah bukti selesai, bukan sebagai pengganti perencanaan awal.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Membaca Bukti Karya Orang Lain Secara Kritis</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca menemukan tujuan, urutan klaim, dan alasan yang mendukung setiap langkah dalam bukti matematis. Pembaca juga berlatih menguji batas penerapan klaim, mengenali celah, serta merangkum bukti tanpa mengubah maknanya.</p>

  <details>
  <summary><h3>A. Pemindaian awal: menangkap tujuan dan ide utama bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah membaca bukti, siswa dapat menyatakan kembali klaim yang dibuktikan dan mengidentifikasi ide utama beserta bentuk umum argumennya dalam dua atau tiga kalimat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan pernyataan yang menjadi sasaran bukti dari definisi, asumsi, dan informasi pendukung.</li>
    <li>Kenali frasa yang menandai struktur, seperti “misalkan”, “karena”, “maka”, dan “oleh definisi”.</li>
    <li>Rumuskan ide utama sebagai hubungan antara asumsi awal dan kesimpulan, tanpa menyalin seluruh rincian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bukti suatu implikasi $P\Rightarrow Q$, tujuan bukti adalah menunjukkan bahwa setiap objek yang memenuhi $P$ juga memenuhi $Q$. Dalam pembacaan awal, $P$ disebut hipotesis dan $Q$ disebut kesimpulan; simbol ini hanya mencatat sasaran argumen, bukan menggantikan pemeriksaan tiap langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Baca pernyataan yang dibuktikan dan tandai hipotesis serta kesimpulannya.</li>
    <li>Temukan definisi atau hasil yang disebut secara eksplisit dalam bukti.</li>
    <li>Tulis satu kalimat tentang jalur utama, misalnya “hipotesis diubah menurut definisi menjadi bentuk yang langsung memenuhi kesimpulan”.</li>
    <li>Tunda penilaian atas keabsahan setiap rincian sampai pemeriksaan langkah dilakukan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Pernyataan: Jika bilangan bulat $n$ habis dibagi $4$, maka $n$ genap. Bukti: Karena $4\mid n$, terdapat $k\in\mathbb Z$ sehingga $n=4k$. Maka $n=2(2k)$, dan karena $2k\in\mathbb Z$, definisi bilangan genap memberi bahwa $n$ genap. Langkah pertama pemindaian ialah menandai hipotesis $4\mid n$ dan kesimpulan “$n$ genap”. Ide utamanya adalah menulis $n$ dalam bentuk kelipatan $2$.</li>
    <li><strong>Latihan 1:</strong> Pada pernyataan “Jika $m$ kelipatan $6$, maka $m$ kelipatan $3$”, tentukan hipotesis, kesimpulan, dan ide utama bukti yang mungkin. <strong>Kunci:</strong> Hipotesisnya $6\mid m$ dan kesimpulannya $3\mid m$. Ide utama: tulis $m=6k$ untuk suatu $k\in\mathbb Z$, lalu tulis $m=3(2k)$ dengan $2k\in\mathbb Z$.</li>
    <li><strong>Latihan 2:</strong> Baca bukti: “Jika $x>5$, maka $x>2$. Sebab $x>5$ dan $5>2$; berdasarkan transitivitas urutan, $x>2$.” Nyatakan sasaran dan ide utamanya. <strong>Kunci:</strong> Sasaran adalah membuktikan $x>2$ dengan asumsi $x>5$. Ide utamanya memakai transitivitas relasi $>$ bersama fakta $5>2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemindaian tujuan dan struktur umum bukti, bukan mengajarkan metode pembuktian langsung atau kontraposisi yang menjadi cakupan Buku 15, kontradiksi pada Buku 16, atau contoh penyangkal, kasus, dan konstruktif pada Buku 17. Simbol logika proposisional dan predikat dibatasi pada penggunaan untuk mengenali hipotesis dan kesimpulan, sedangkan pembahasannya menjadi cakupan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Pemindaian awal menyediakan kerangka untuk menandai klaim dan alasan pada subbab B. Keterampilan ini mendukung pembacaan serta penulisan bukti di rumpun 03, termasuk pembahasan metode pada Buku 15–19 tanpa menggantikan materi metode tersebut. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Solow, D. (2014), How to Read and Do Proofs, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menganggap kalimat terakhir sebagai satu-satunya tujuan, padahal sasaran sebenarnya dinyatakan sebelum bukti; perbaikannya adalah membaca kembali pernyataan teorema. Kesalahan lain ialah menyamakan ide utama dengan bukti lengkap; perbaikannya adalah menyebut jalur argumen secara ringkas sambil tetap memeriksa rincian pada tahap berikutnya.</p>

  <p><strong>Catatan:</strong> Sajikan bukti singkat dengan hipotesis dan kesimpulan yang mudah dibedakan melalui penandaan visual yang konsisten.</p>

  </details>

  <details>
  <summary><h3>B. Menandai setiap klaim antara dan pembenaran resminya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Siswa dapat memecah bukti menjadi klaim-klaim antara dan memasangkan setiap klaim dengan definisi, aksioma, atau hasil terdahulu yang secara sah membenarkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan klaim baru dari alasan yang mendukung klaim tersebut.</li>
    <li>Periksa apakah alasan yang disebut benar-benar berlaku pada objek dan syarat yang sedang dibahas.</li>
    <li>Tandai langkah yang tidak memiliki pembenaran tertulis atau hanya didukung oleh ungkapan umum seperti “jelas”.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan bukti tersusun atas klaim berurutan $C_0,C_1,\ldots,C_k$. Pembenaran untuk langkah ke-$i$ adalah definisi, asumsi, aksioma, atau hasil yang telah dibuktikan dan, bersama klaim sebelumnya, menjamin $C_i$. Skema pencatatan dapat ditulis sebagai $C_{i-1}\xrightarrow{\text{alasan}}C_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Garisbawahi setiap pernyataan yang menambahkan informasi atau menyatakan hasil antara.</li>
    <li>Nomori klaim sesuai urutan kemunculannya.</li>
    <li>Di samping tiap klaim, tulis alasan spesifik, seperti “definisi genap”, “asumsi”, atau “sifat distributif”.</li>
    <li>Jika alasan belum cukup, tulis apa yang perlu ditambahkan atau apa syarat yang belum diperiksa.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jumlah dua bilangan genap adalah genap. Misalkan $a$ dan $b$ genap. (1) Menurut definisi, terdapat $r,s\in\mathbb Z$ sehingga $a=2r$ dan $b=2s$. (2) Maka $a+b=2r+2s$. (3) Dengan sifat distributif, $a+b=2(r+s)$. (4) Karena $r+s\in\mathbb Z$, definisi bilangan genap menunjukkan bahwa $a+b$ genap. Klaim (1) dibenarkan oleh definisi, klaim (2) oleh substitusi, klaim (3) oleh distributivitas, dan klaim (4) oleh ketertutupan penjumlahan bilangan bulat serta definisi genap.</li>
    <li><strong>Latihan 1:</strong> Lengkapi alasan pada bukti berikut: $a=3r$ dan $b=3s$ untuk $r,s\in\mathbb Z$; maka $a+b=3r+3s=3(r+s)$; karena $r+s\in\mathbb Z$, diperoleh $3\mid(a+b)$. <strong>Kunci:</strong> Persamaan $a+b=3r+3s$ diperoleh dengan substitusi nilai $a$ dan $b$. Persamaan $3r+3s=3(r+s)$ memakai sifat distributif. Pernyataan $r+s\in\mathbb Z$ memakai ketertutupan penjumlahan bilangan bulat. Kesimpulan memakai definisi keterbagian: $3\mid(a+b)$ jika ada bilangan bulat $t$ sehingga $a+b=3t$, dengan $t=r+s$.</li>
    <li><strong>Latihan 2:</strong> Pada klaim “Jika $x>2$, maka $x+3>5$ karena kedua ruas ditambah $3$”, tentukan alasan resminya. <strong>Kunci:</strong> Dari $x>2$, penambahan bilangan yang sama, yaitu $3$, pada kedua ruas mempertahankan urutan, sehingga $x+3>2+3=5$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memusatkan perhatian pada kecocokan klaim dan pembenarannya, bukan pada pemilihan atau pengembangan metode pembuktian tertentu. Pembahasan metode langsung dan kontraposisi terdapat di Buku 15, kontradiksi di Buku 16, contoh penyangkal, kasus, dan konstruktif di Buku 17, serta induksi di Buku 18–19; logika formal menjadi cakupan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Penandaan alasan melanjutkan pemindaian pada subbab A dan menghasilkan bahan untuk menguji klaim pada subbab C serta mencari celah pada subbab D. Pemeriksaan alasan juga membantu penyuntingan bukti dalam Buku 14 dan menjadi keterampilan prasyarat untuk membaca materi pembuktian di Buku 15–19. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Solow, D. (2014), How to Read and Do Proofs, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menerima kata “jelas” sebagai alasan; perbaikannya adalah meminta nama definisi, sifat, atau hasil yang digunakan. Pembaca juga dapat melewatkan syarat bahwa $r+s$ bilangan bulat; perbaikannya adalah mencatat ketertutupan himpunan yang relevan.</p>

  <p><strong>Catatan:</strong> Gunakan contoh dengan pembenaran yang dapat disebut secara spesifik, bukan label kabur seperti “aturan matematika”.</p>

  </details>

  <details>
  <summary><h3>C. Menguji kasus batas dan nilai ekstrem pada setiap langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Siswa dapat menentukan nilai batas atau nilai ekstrem yang relevan terhadap suatu klaim dan menggunakan substitusi terkontrol untuk menemukan klaim yang perlu diperiksa lebih lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa titik ujung interval, nilai nol, tanda bilangan, dan nilai terkecil yang memenuhi syarat.</li>
    <li>Bedakan fungsi pengujian kasus dari pembuktian seluruh pernyataan.</li>
    <li>Gunakan nilai yang memenuhi hipotesis untuk menguji apakah kesimpulan antara benar-benar berlaku tanpa syarat tambahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus batas adalah nilai yang berada di tepi daerah yang diizinkan oleh hipotesis, sedangkan nilai ekstrem adalah nilai minimum atau maksimum yang relevan dalam domain tersebut. Untuk klaim berbentuk $\forall x\in D,\ P(x)$, satu nilai $x_0\in D$ dengan $P(x_0)$ salah cukup menunjukkan bahwa klaim itu tidak berlaku; pengujian beberapa nilai yang benar saja belum membuktikan klaim universal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan domain dan semua syarat pada variabel.</li>
    <li>Identifikasi nilai batas, seperti ujung interval atau nilai nol, serta tanda yang mungkin berubah.</li>
    <li>Substitusikan nilai tersebut ke klaim antara yang sedang diperiksa.</li>
    <li>Jika ditemukan kegagalan, cari syarat yang hilang; jika tidak, lanjutkan pemeriksaan umum karena contoh terbatas bukan bukti universal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Periksa klaim antara “$\sqrt{x^2}=x$ untuk setiap bilangan real $x$” dalam suatu bukti. Ambil nilai batas tanda $x=0$: kedua ruas sama dengan $0$. Namun, uji nilai negatif $x=-2$: $\sqrt{(-2)^2}=2$, sedangkan $x=-2$, sehingga klaim gagal. Identitas yang benar untuk semua $x\in\mathbb R$ adalah $\sqrt{x^2}=|x|$. Jika konteks bukti telah menetapkan $x\geq0$, barulah $|x|=x$ membenarkan klaim semula.</li>
    <li><strong>Latihan 1:</strong> Uji klaim “$x^2\geq x$ untuk semua $x\geq0$” pada batas domain dan pada nilai di antara $0$ dan $1$. <strong>Kunci:</strong> Pada batas $x=0$, klaim benar karena $0^2=0$. Namun, untuk $x=\tfrac12$, diperoleh $x^2=\tfrac14<\tfrac12=x$, sehingga klaim tersebut salah. Faktorisasinya $x^2-x=x(x-1)$ menunjukkan bahwa pada $0<x<1$ hasilnya negatif.</li>
    <li><strong>Latihan 2:</strong> Periksa klaim “jika $x\geq1$, maka $x^2\geq x$” pada nilai batas dan jelaskan apakah pemeriksaan itu sendiri membuktikan klaim. <strong>Kunci:</strong> Pada batas $x=1$, diperoleh $x^2=x=1$. Pemeriksaan ini saja belum membuktikan klaim untuk semua $x\geq1$. Untuk memeriksanya secara umum, tulis $x^2-x=x(x-1)$. Karena $x\geq1$, maka $x\geq0$ dan $x-1\geq0$, sehingga $x(x-1)\geq0$ dan $x^2\geq x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan nilai batas sebagai alat audit atas langkah bukti, bukan sebagai pengganti pembuktian atau sebagai metode mencari contoh penyangkal secara sistematis. Contoh penyangkal, kasus, dan konstruktif menjadi cakupan Buku 17; induksi dibahas di Buku 18–19; logika kuantor menjadi cakupan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian nilai memperkuat pemeriksaan alasan pada subbab B dan membantu menemukan asumsi yang hilang pada subbab D. Keterampilan ini melengkapi pembacaan bukti di Buku 14 dan dapat diterapkan saat menelaah bukti pada Buku 15–19 tanpa mengubah fokus masing-masing buku. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Solow, D. (2014), How to Read and Do Proofs, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menganggap beberapa nilai yang berhasil sebagai bukti untuk semua nilai; perbaikannya adalah memisahkan uji kasus dari argumen umum. Pembaca juga dapat menguji nilai yang tidak memenuhi hipotesis; perbaikannya adalah memeriksa kembali domain sebelum menarik penilaian.</p>

  <p><strong>Catatan:</strong> Cantumkan domain setiap variabel agar nilai uji yang dipilih dapat dinilai relevan.</p>

  </details>

  <details>
  <summary><h3>D. Mengidentifikasi celah halus maupun asumsi terselubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Siswa dapat menunjukkan langkah yang membutuhkan syarat tambahan dan menuliskan syarat tersebut secara eksplisit sebelum menilai apakah kesimpulan langkah itu sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa operasi yang membatalkan faktor, membagi dengan ekspresi, atau mengambil akar.</li>
    <li>Telusuri apakah syarat domain dan tanda yang diperlukan telah dinyatakan sebelum digunakan.</li>
    <li>Bedakan celah yang dapat diperbaiki dengan penambahan syarat dari kesimpulan yang memang tidak mengikuti premis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah bukti adalah langkah yang kesimpulannya belum dijamin oleh alasan dan asumsi yang tersedia. Jika suatu langkah memakai implikasi $P\Rightarrow Q$ yang hanya berlaku ketika syarat $R$ terpenuhi, pembaca harus memastikan bahwa $R$ telah dibuktikan atau diberikan sebelum menggunakan langkah itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tandai operasi atau identitas yang digunakan pada setiap perubahan bentuk.</li>
    <li>Tuliskan syarat berlakunya operasi, misalnya penyebut tidak nol atau variabel berada pada domain tertentu.</li>
    <li>Cari bagian bukti yang menetapkan syarat tersebut.</li>
    <li>Jika syarat tidak tersedia, uji apakah klaim tetap benar; lalu usulkan perbaikan yang sesuai atau nyatakan bahwa langkah belum sah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Sebuah bukti menyatakan $\sqrt{x^2}=x$ tanpa syarat pada $x$. Langkah ini memiliki asumsi terselubung, yaitu $x\geq0$, sebab secara umum $\sqrt{x^2}=|x|$. Untuk $x=-3$, ruas kiri bernilai $3$ dan ruas kanan bernilai $-3$, sehingga persamaan yang dipakai salah. Perbaikan yang sah adalah memakai $\sqrt{x^2}=|x|$ untuk $x\in\mathbb R$, atau menyatakan dan membuktikan $x\geq0$ sebelum mengganti $|x|$ dengan $x$.</li>
    <li><strong>Latihan 1:</strong> Tinjau langkah “Dari $xy=xz$, bagi kedua ruas dengan $x$ sehingga $y=z$.” Sebutkan syarat yang diperlukan dan berikan perbaikan jika syarat belum diketahui. <strong>Kunci:</strong> Pembagian dengan $x$ hanya sah jika $x\neq0$. Jika syarat itu diberikan atau telah dibuktikan, langkah menghasilkan $y=z$. Tanpa syarat tersebut, kesimpulan tidak mengikuti: untuk $x=0$, $y=1$, dan $z=2$, berlaku $xy=xz=0$ tetapi $y\neq z$.</li>
    <li><strong>Latihan 2:</strong> Tinjau langkah “Dari $u^2=v^2$, maka $u=v$.” Apakah langkah itu sah untuk bilangan real? <strong>Kunci:</strong> Tidak. Kesamaan kuadrat hanya memberi $(u-v)(u+v)=0$, sehingga $u=v$ atau $u=-v$. Contohnya $u=2$ dan $v=-2$ memenuhi $u^2=v^2$ tetapi $u\neq v$. Kesimpulan $u=v$ dapat dibenarkan jika ada syarat tambahan yang menghilangkan kemungkinan $u=-v$ selain kasus yang juga memenuhi $u=v$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengaudit keabsahan langkah dan syarat penggunaannya, bukan mengembangkan metode pembuktian kontradiksi yang menjadi cakupan Buku 16 atau metode lain dalam Buku 15 dan Buku 17–19. Analisis logika formal atas kuantor dan implikasi menjadi cakupan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Identifikasi celah menggunakan hasil pemetaan klaim dan alasan pada subbab B serta petunjuk uji batas dari subbab C. Temuan celah dapat dicatat dalam skema ketergantungan pada subbab E dan menjadi dasar telaah sejawat dalam Buku 14. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Solow, D. (2014), How to Read and Do Proofs, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menerima pembagian dengan ekspresi tanpa memeriksa apakah nilainya nol; perbaikannya adalah menulis syarat tidak nol pada baris yang relevan. Pembaca juga dapat memperbaiki langkah dengan asumsi baru yang tidak ada pada teorema; perbaikannya adalah membedakan syarat yang tersedia dari syarat tambahan yang perlu diminta.</p>

  <p><strong>Catatan:</strong> Sajikan langkah bermasalah bersama syarat penggunaannya agar kritik pembaca tetap terarah dan dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Memetakan ketergantungan antarlangkah dengan skema alur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Siswa dapat membuat skema yang menunjukkan klaim mana bergantung pada asumsi awal, definisi, atau klaim antara, serta menemukan simpul yang tidak memiliki dukungan memadai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambarkan arah dukungan dari alasan menuju klaim yang dibenarkan.</li>
    <li>Bedakan ketergantungan langsung dari hubungan yang hanya terjadi melalui klaim antara.</li>
    <li>Gunakan skema untuk menemukan langkah yang tidak terhubung dengan asumsi atau hasil terdahulu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema ketergantungan bukti adalah graf berarah dengan simpul berupa asumsi, definisi, klaim, atau kesimpulan. Jika klaim $C_j$ digunakan untuk membenarkan $C_i$, gambarkan panah $C_j\to C_i$; beberapa simpul dapat menjadi prasyarat bersama bagi satu klaim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar asumsi, definisi, klaim antara, dan kesimpulan dengan label berbeda.</li>
    <li>Untuk setiap klaim, catat semua simpul yang diperlukan sebagai pembenaran.</li>
    <li>Gambar panah dari setiap pembenaran langsung menuju klaim yang didukung.</li>
    <li>Periksa apakah setiap klaim antara terhubung ke asumsi atau hasil terdahulu dan apakah kesimpulan akhir terhubung melalui rangkaian yang sah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $a$ dan $b$ genap, maka $a+b$ genap. Misalkan $E_a$ menyatakan “$a$ genap” dan $E_b$ menyatakan “$b$ genap”. Definisi memberi $a=2r$ untuk $r\in\mathbb Z$ dan $b=2s$ untuk $s\in\mathbb Z$. Substitusi dan distributivitas memberi $a+b=2(r+s)$. Ketertutupan penjumlahan memberi $r+s\in\mathbb Z$, lalu definisi genap memberi bahwa $a+b$ genap. Skemanya: $E_a\to(a=2r)$; $E_b\to(b=2s)$; $(a=2r),(b=2s)\to a+b=2(r+s)$; $r,s\in\mathbb Z\to r+s\in\mathbb Z$; $a+b=2(r+s),\ r+s\in\mathbb Z\to a+b$ genap.</li>
    <li><strong>Latihan 1:</strong> Buat skema untuk bukti: jika $n$ kelipatan $5$, maka $n$ kelipatan $10$ tidak dapat disimpulkan dari informasi itu saja. Tunjukkan letak masalah dengan satu nilai. <strong>Kunci:</strong> Hipotesis memberi simpul $5\mid n$, yang menurut definisi berarti $n=5k$ untuk suatu $k\in\mathbb Z$. Tidak ada langkah yang menjamin $n=10t$ untuk suatu $t\in\mathbb Z$. Nilai $n=5$ memenuhi hipotesis tetapi bukan kelipatan $10$, sehingga kesimpulan tidak mengikuti. Dalam skema, simpul $5\mid n$ tidak memiliki jalur sah menuju $10\mid n$.</li>
    <li><strong>Latihan 2:</strong> Petakan ketergantungan dalam argumen: “Jika $x>4$, maka $x>1$, sebab $x>4$, $4>1$, dan transitivitas menghasilkan $x>1$.” <strong>Kunci:</strong> Simpul asumsi $x>4$ dan fakta $4>1$ keduanya mengarah ke simpul klaim $x>1$ melalui transitivitas relasi $>$. Skemanya adalah $(x>4),(4>1)\to x>1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Skema alur di sini memvisualisasikan ketergantungan alasan dan klaim, bukan diagram pembuktian formal untuk seluruh sistem logika. Penyajian logika proposisional dan predikat menjadi cakupan Rumpun 01–02, sedangkan metode pembuktian tertentu dibahas dalam Buku 15–19.</p>

  <h4>Keterkaitan</h4>
  <p>Skema menggabungkan hasil penandaan klaim pada subbab B dan temuan celah pada subbab D. Peta ketergantungan juga mempersiapkan latihan peringkasan pada subbab F dan dapat digunakan dalam telaah sejawat pada Buku 14. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Solow, D. (2014), How to Read and Do Proofs, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menggambar panah tanpa menunjukkan alasan yang menghubungkan dua klaim; perbaikannya adalah memberi label alasan pada setiap panah. Pembaca juga dapat menghilangkan prasyarat bersama; perbaikannya adalah menghubungkan semua asumsi yang benar-benar dipakai oleh klaim tersebut.</p>

  <p><strong>Catatan:</strong> Sertakan legenda simbol dan label alasan agar diagram dapat dibaca tanpa bergantung pada penjelasan lisan.</p>

  </details>

  <details>
  <summary><h3>F. Latihan merangkum ulang bukti tanpa mengubah ketepatannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Siswa dapat menulis ringkasan bukti dalam paragraf singkat dengan mempertahankan hipotesis, klaim penting, alasan yang menentukan, dan kesimpulan yang sama dengan bukti asal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertahankan setiap syarat yang diperlukan dan jangan memperluas jangkauan kesimpulan.</li>
    <li>Gabungkan langkah yang berulang hanya jika alasan matematisnya tetap terbaca.</li>
    <li>Gunakan bahasa sendiri sambil menjaga urutan ketergantungan klaim.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan bukti adalah penyajian lebih singkat yang mempertahankan hubungan logis antara asumsi, alasan, dan kesimpulan. Jika bukti asal menetapkan $P\Rightarrow Q$ dengan memakai klaim antara $C_1,\ldots,C_k$, ringkasan yang sah harus tetap memberi dasar yang cukup untuk menyimpulkan $Q$ dari $P$, meskipun rincian yang tidak esensial dihilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat hipotesis, kesimpulan, dan setiap klaim antara yang diperlukan bagi kesimpulan.</li>
    <li>Pertahankan alasan yang menghubungkan hipotesis dengan klaim antara dan klaim antara dengan kesimpulan.</li>
    <li>Gabungkan pengulangan bahasa, bukan syarat atau alasan matematis.</li>
    <li>Bandingkan ringkasan dengan bukti asal: periksa domain, arah implikasi, dan cakupan kesimpulan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Bukti asal: “Misalkan $a$ dan $b$ genap. Maka ada $r,s\in\mathbb Z$ sehingga $a=2r$ dan $b=2s$. Oleh karena itu, $a+b=2r+2s=2(r+s)$. Karena $r+s\in\mathbb Z$, definisi genap menunjukkan bahwa $a+b$ genap.” Ringkasan yang sah: “Tuliskan $a=2r$ dan $b=2s$ untuk $r,s\in\mathbb Z$ menurut definisi genap. Maka $a+b=2(r+s)$; karena $r+s\in\mathbb Z$, jumlah itu genap menurut definisi.” Ringkasan tetap menyebut bentuk representasi, ketertutupan bilangan bulat, dan alasan kesimpulan.</li>
    <li><strong>Latihan 1:</strong> Ringkas bukti berikut tanpa menghilangkan alasan: “Jika $n$ kelipatan $3$, maka $n=3k$ untuk suatu $k\in\mathbb Z$. Karena $n+3=3k+3=3(k+1)$ dan $k+1\in\mathbb Z$, maka $n+3$ kelipatan $3$.” <strong>Kunci:</strong> “Dari $3\mid n$, tulis $n=3k$ dengan $k\in\mathbb Z$. Maka $n+3=3(k+1)$ dan $k+1\in\mathbb Z$, sehingga menurut definisi keterbagian, $3\mid(n+3)$.”</li>
    <li><strong>Latihan 2:</strong> Periksa ringkasan ini untuk bukti “Jika $x>4$, maka $x>1$”: “Karena $4>1$, diperoleh $x>1$.” Jelaskan kekurangannya dan tulis ringkasan yang sah. <strong>Kunci:</strong> Ringkasan itu menghilangkan hipotesis $x>4$ dan tidak menyebut hubungan yang menggabungkan $x>4$ dengan $4>1$. Ringkasan yang sah: “Dengan asumsi $x>4$ dan fakta $4>1$, transitivitas relasi $>$ memberi $x>1$.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini melatih kesetiaan dalam merangkum argumen yang sudah tersedia, bukan menyusun bukti dengan metode baru. Metode langsung dan kontraposisi, kontradiksi, contoh penyangkal, kasus, konstruktif, dan induksi tetap menjadi cakupan Buku 15–19; notasi logika formal tetap berada pada Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Peringkasan menggunakan hasil pemindaian pada subbab A, penandaan alasan pada subbab B, pemeriksaan celah pada subbab D, dan peta alur pada subbab E. Kegiatan ini dapat menjadi tahap akhir telaah sejawat dan penyuntingan bukti dalam Buku 14. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Solow, D. (2014), How to Read and Do Proofs, Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menghapus syarat seperti “penyebut tidak nol” demi membuat ringkasan lebih singkat; perbaikannya adalah mempertahankan syarat yang menopang operasi. Pembaca juga dapat mengganti “untuk setiap” menjadi “untuk suatu”; perbaikannya adalah memeriksa agar kuantitas dan cakupan pernyataan tetap sama.</p>

  <p><strong>Catatan:</strong> Minta penelaah mencocokkan ringkasan dengan bukti asal berdasarkan asumsi, alasan, dan kesimpulan, bukan kemiripan kata semata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Penulisan Bukti yang Paling Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca mengenali cacat penalaran dan ketidakjelasan bahasa sebelum menerima sebuah bukti. Perhatian diarahkan pada hubungan antara asumsi, langkah pembuktian, dan kesimpulan, bukan pada pengembangan metode pembuktian khusus.</p>

<details>
<summary><h3>A. Penalaran melingkar dan mengandaikan yang dibuktikan</h3></summary>

<p><strong>Brief:</strong> Penalaran melingkar terjadi ketika klaim yang seharusnya dibuktikan diam-diam dipakai sebagai alasan untuk mencapai klaim itu sendiri.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat menandai bagian yang mengandaikan kesimpulan dan menggantinya dengan alasan yang berdiri sendiri. Keberhasilan diukur dengan menunjukkan premis mana yang tersedia dan klaim mana yang belum boleh digunakan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bedakan asumsi yang memang diberikan dari kesimpulan yang sedang dibuktikan.</li>
<li>Periksa apakah sebuah baris hanya mengulang klaim dengan kata atau simbol berbeda.</li>
<li>Tuntut alasan untuk setiap implikasi, termasuk ketika alasan itu tampak jelas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bukti melingkar adalah argumen yang memakai kesimpulan $Q$ sebagai premis, secara langsung atau melalui langkah perantara, ketika tujuan bukti adalah menetapkan $Q$. Misalnya, untuk klaim “jika $7\mid n$, maka $7\mid 3n$”, definisi keterbagian menyatakan bahwa $7\mid n$ berarti $n=7k$ untuk suatu bilangan bulat $k$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Audit argumen dengan urutan berikut: (1) tulis asumsi yang diberikan; (2) tulis kesimpulan sasaran; (3) tandai setiap baris yang memakai sasaran atau pernyataan yang setara dengannya; (4) hapus baris tersebut dan cari derivasi yang hanya memakai asumsi serta definisi. Untuk contoh di atas, dari $n=7k$ diperoleh $3n=21k=7(3k)$; karena $3k$ bilangan bulat, definisi memberi $7\mid 3n$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim: jika $7\mid n$, maka $7\mid 3n$. Bukti yang sah: tulis $n=7k$ dengan $k$ bilangan bulat. Maka $3n=7(3k)$ dan $3k$ bilangan bulat, sehingga $7\mid 3n$. Bukti ini tidak memakai kesimpulan sebagai premis, melainkan mengembangkan asumsi melalui definisi.</li>
<li><strong>Latihan 1:</strong> Periksa argumen “$A\cap B\subseteq A$ sebab setiap anggota irisan tentu anggota $A$.” <strong>Kunci:</strong> Ini bukan penalaran melingkar jika klaim tersebut dibuktikan dari definisi irisan: ambil $x\in A\cap B$. Definisi memberi $x\in A$ dan $x\in B$, sehingga $x\in A$. Jika kesimpulan $x\in A$ hanya dinyatakan ulang tanpa definisi atau alasan, penjelasannya belum lengkap.</li>
<li><strong>Latihan 2:</strong> Perbaiki “Jika $|x|<3$, maka $|x|<4$, sebab $|x|<4$.” <strong>Kunci:</strong> Dari asumsi $|x|<3$ dan ketaksamaan $3<4$, sifat transitif memberi $|x|<4$. Alasan terakhir memakai asumsi, bukan mengandaikan kesimpulan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mendiagnosis penggunaan kesimpulan sebagai premis; ia tidak mengajarkan metode pembuktian langsung atau kontraposisi secara sistematis (Buku 15), kontradiksi (Buku 16), maupun perangkat logika formal (Rumpun 01–02).</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan premis dan kesimpulan menjadi dasar penyuntingan bukti pada subbab E. Pembahasan ini sejalan dengan latihan mengevaluasi argumen dalam Chartrand et al. (2018), <em>Mathematical Proofs</em>, Bab 3.4, dan Hammack (2018), <em>Book of Proof</em>, Bab 4. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khasnya ialah menyamarkan kesimpulan sebagai “jelas” atau mengulangnya dengan notasi lain. Perbaikannya adalah menuliskan asumsi secara eksplisit, lalu menyebut definisi atau hasil yang membenarkan setiap langkah.</p>

<p><strong>Catatan:</strong> Kesimpulan yang benar tetap memerlukan alasan yang tidak bergantung pada kesimpulan itu sendiri.</p>

</details>

<details>
<summary><h3>B. Menulis bukti dari belakang tanpa membalik arah implikasi</h3></summary>

<p><strong>Brief:</strong> Menelusuri syarat yang dapat menghasilkan kesimpulan berguna untuk merancang bukti, tetapi urutan penemuan itu tidak otomatis menjadi bukti yang sah.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat membedakan langkah ekuivalen dari implikasi satu arah saat menulis ulang argumen. Ukurannya ialah kemampuan menunjukkan arah yang benar dan menyusun kembali alasan dari asumsi menuju kesimpulan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Simbol $\Rightarrow$ menyatakan satu arah, sedangkan $\Leftrightarrow$ menyatakan dua arah.</li>
<li>Langkah yang dikerjakan dari kesimpulan ke asumsi hanya membantu menemukan rencana.</li>
<li>Setiap transformasi aljabar atau himpunan harus mempertahankan arah yang diperlukan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pernyataan $P\Rightarrow Q$ menyatakan bahwa dari $P$ dapat disimpulkan $Q$; pernyataan itu tidak dengan sendirinya menyatakan $Q\Rightarrow P$. Sebagai contoh, $|x|<2$ mengakibatkan $|x|<5$, tetapi $|x|<5$ tidak mengakibatkan $|x|<2$. Karena itu, penulisan dari belakang harus dibalik menjadi rangkaian alasan yang berawal dari asumsi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji rancangan: (1) tandai arah yang dibutuhkan, misalnya $P\Rightarrow Q$; (2) beri label pada setiap transformasi sebagai ekuivalensi atau implikasi satu arah; (3) jika penelusuran berjalan $Q\Rightarrow R\Rightarrow P$, jangan menyebutnya bukti $P\Rightarrow Q$; (4) mulai lagi dari $P$ dan tunjukkan bahwa langkah-langkah yang sah berujung pada $Q$. Ekuivalensi dapat dibalik, implikasi satu arah tidak.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Buktikan jika $|x|<2$, maka $|x|<5$. Dari asumsi $|x|<2$ dan $2<5$, sifat transitif ketaksamaan menghasilkan $|x|<5$. Penelusuran dari sasaran mungkin mengamati bahwa $|x|<5$ berlaku pada rentang yang lebih luas, tetapi rentang itu tidak membuktikan asumsi yang lebih kuat. Bukti sah harus bergerak dari batas $2$ ke batas $5$.</li>
<li><strong>Latihan 1:</strong> Nilai langkah “$|x|<5$, maka $|x|<2$.” <strong>Kunci:</strong> Langkah itu tidak sah. Ambil $x=3$: $|3|<5$ benar, sedangkan $|3|<2$ salah. Contoh ini menggugurkan implikasi terbalik.</li>
<li><strong>Latihan 2:</strong> Lengkapi bukti bahwa $A\cap B\subseteq B$. <strong>Kunci:</strong> Ambil sembarang $x\in A\cap B$. Dari definisi irisan, $x\in A$ dan $x\in B$. Maka $x\in B$, sehingga setiap anggota $A\cap B$ merupakan anggota $B$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Fokusnya adalah menjaga arah langkah saat menyunting bukti, bukan mengembangkan metode langsung atau kontraposisi (Buku 15). Subbab ini juga tidak mengajarkan pembuktian dengan kontradiksi (Buku 16) atau teori logika formal (Rumpun 01–02).</p>

<h4>Keterkaitan</h4>
<p>Kebiasaan menandai arah implikasi mendukung pemeriksaan penalaran melingkar pada A dan prosedur audit pada E. Rujukan terkait ialah Chartrand et al. (2018), <em>Mathematical Proofs</em>, Bab 3.4, serta Hammack (2018), <em>Book of Proof</em>, Bab 4. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mengubah “jika $P$, maka $Q$” menjadi “jika $Q$, maka $P$” tanpa bukti. Perbaikannya: uji arah balik dengan mencari keadaan ketika $Q$ benar tetapi $P$ salah, lalu tulis bukti dalam arah yang diminta.</p>

<p><strong>Catatan:</strong> Penalaran mundur dapat menjadi alat perencanaan, tetapi naskah akhir harus membenarkan arah klaim yang dinyatakan.</p>

</details>

<details>
<summary><h3>C. Memakai variabel bebas yang tidak pernah diperkenalkan</h3></summary>

<p><strong>Brief:</strong> Simbol yang muncul tanpa asal-usul membuat pembaca tidak mengetahui objek apa yang sedang dibicarakan atau syarat apa yang harus dipenuhi.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat mengidentifikasi variabel yang belum diperkenalkan, kuantor yang tidak jelas, serta syarat keanggotaan yang hilang. Ukurannya ialah kemampuan menulis ulang bukti dengan objek dan ruang lingkupnya dinyatakan terang.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Perkenalkan objek sebelum menggunakannya, misalnya “ambil $x\in A\cap B$”.</li>
<li>Jelaskan variabel saksi dan syarat yang dipenuhinya.</li>
<li>Bedakan variabel yang dipilih sembarang dari variabel yang didefinisikan khusus.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Variabel bebas dalam tulisan bukti adalah simbol yang penggunaannya tidak terikat oleh pernyataan atau pilihan objek yang telah dinyatakan. Untuk keterbagian, $7\mid n$ berarti terdapat bilangan bulat $k$ sehingga $n=7k$; simbol $k$ perlu diperkenalkan sebagai bilangan bulat saksi. Untuk himpunan, $x\in A\cap B$ berarti $x\in A$ dan $x\in B$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa setiap simbol dengan langkah berikut: (1) lingkari kemunculan pertamanya; (2) pastikan kalimat sebelumnya telah menetapkan objek atau domainnya; (3) untuk saksi, nyatakan keberadaan dan syaratnya; (4) untuk klaim tentang semua anggota, nyatakan bahwa objek dipilih sembarang; (5) cek bahwa kesimpulan memakai objek yang sama. Contoh pola: “Ambil sembarang $x\in A\cap B$. Maka …” bukan sekadar “Maka $x\in B$.”</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim $A\cap B\subseteq B$. Bukti lengkap: Ambil sembarang $x\in A\cap B$. Berdasarkan definisi irisan, $x\in A$ dan $x\in B$. Dengan demikian, $x\in B$. Karena $x$ dipilih sembarang dari $A\cap B$, setiap anggota irisan merupakan anggota $B$, sehingga $A\cap B\subseteq B$. Pemilihan $x$ dan alasan keanggotaan dinyatakan eksplisit.</li>
<li><strong>Latihan 1:</strong> Perbaiki “Karena $7\mid n$, tulis $n=7k$; maka $7\mid 3n$.” <strong>Kunci:</strong> Tulis: “Karena $7\mid n$, menurut definisi terdapat bilangan bulat $k$ sehingga $n=7k$. Maka $3n=21k=7(3k)$. Karena $3k$ bilangan bulat, definisi keterbagian memberi $7\mid 3n$.” Asal-usul dan sifat $k$ kini jelas.</li>
<li><strong>Latihan 2:</strong> Perbaiki “Maka $|x|<4$” dalam bukti tanpa konteks. <strong>Kunci:</strong> Jika klaim yang hendak dibuktikan ialah “untuk setiap $x$ dengan $|x|<3$, berlaku $|x|<4$”, tulis: “Ambil sembarang $x$ yang memenuhi $|x|<3$. Karena $3<4$, diperoleh $|x|<4$.” Objek dan asumsi dinyatakan sebelum dipakai.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas keterlacakan simbol dalam prosa dan notasi, bukan teori kuantor atau logika predikat (Rumpun 02). Ia juga tidak membahas pembuktian universal dengan metode khusus, yang berada dalam cakupan Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Penetapan objek yang rapi membantu menguji klaim universal pada D dan menerapkan daftar periksa pada E. Perhatian terhadap kejelasan langkah sejalan dengan Chartrand et al. (2018), <em>Mathematical Proofs</em>, Bab 3.4, dan Hammack (2018), <em>Book of Proof</em>, Bab 4. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khasnya ialah memakai huruf tanpa menyatakan asalnya atau menganggap pembaca dapat menebak domainnya. Perbaikannya adalah memperkenalkan objek, menyebut syaratnya, dan menggunakan simbol yang sama secara konsisten.</p>

<p><strong>Catatan:</strong> Setiap simbol yang penting bagi kesimpulan perlu memiliki asal-usul yang dapat ditelusuri.</p>

</details>

<details>
<summary><h3>D. Membuktikan klaim universal hanya dengan satu contoh</h3></summary>

<p><strong>Brief:</strong> Satu contoh dapat mengilustrasikan pola atau menggugurkan klaim universal, tetapi umumnya tidak cukup untuk membuktikan bahwa sifat berlaku bagi semua objek.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat membedakan contoh ilustratif, contoh penyangkal, dan bukti untuk klaim universal. Ukurannya ialah kemampuan menjelaskan mengapa pilihan sembarang diperlukan untuk membuktikan pernyataan “untuk setiap”.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Satu kasus yang berhasil hanya memastikan klaim pada objek yang dipilih.</li>
<li>Satu kasus yang gagal cukup menunjukkan bahwa klaim universal salah.</li>
<li>Bukti universal harus mencakup objek sembarang yang memenuhi asumsi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Klaim universal berbentuk “untuk setiap $x$ dalam domain $D$, sifat $P(x)$ berlaku”. Membuktikannya memerlukan alasan yang berlaku bagi objek sembarang dari $D$ yang memenuhi syarat terkait. Misalnya, klaim “untuk setiap $x$, jika $|x|<2$, maka $|x|<5$” tidak dibuktikan hanya dengan memeriksa satu nilai tertentu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menilai bukti universal: (1) temukan frasa “untuk setiap” atau cakupan setara; (2) periksa apakah penulis memilih objek sembarang atau hanya menetapkan satu nilai khusus; (3) pastikan argumen tidak bergantung pada ciri khusus nilai tersebut; (4) tuntut alasan yang dapat digunakan untuk setiap objek yang memenuhi asumsi. Sebaliknya, untuk menolak klaim universal, satu objek yang memenuhi asumsi tetapi gagal memenuhi kesimpulan sudah cukup.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim: untuk setiap $x$, jika $|x|<2$, maka $|x|<5$. Bukti: Ambil sembarang $x$ yang memenuhi $|x|<2$. Karena $2<5$, sifat transitif pada ketaksamaan memberi $|x|<5$. Tidak ada nilai khusus yang dipilih, sehingga alasan berlaku untuk setiap $x$ yang memenuhi asumsi. Menguji satu nilai saja tidak akan menunjukkan cakupan umum tersebut.</li>
<li><strong>Latihan 1:</strong> Apakah pemeriksaan $x=0$ membuktikan klaim bahwa untuk setiap $x$, jika $|x|<2$ maka $|x|<5$? <strong>Kunci:</strong> Tidak. Pemeriksaan itu hanya membuktikan implikasi untuk $x=0$. Bukti umum: ambil sembarang $x$ dengan $|x|<2$; dari $2<5$ dan transitivitas diperoleh $|x|<5$.</li>
<li><strong>Latihan 2:</strong> Apakah satu contoh cukup untuk membantah klaim “untuk setiap $x$, jika $|x|<5$ maka $|x|<2$”? <strong>Kunci:</strong> Cukup. Pilih $x=3$. Maka $|3|=3<5$, tetapi $3<2$ salah. Jadi klaim universal tersebut salah.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kecukupan bukti dan contoh dalam tulisan, bukan metode penyangkal secara mendalam (Buku 17), pembuktian konstruktif, induksi (Buku 18–19), atau kuantor formal (Rumpun 02).</p>

<h4>Keterkaitan</h4>
<p>Pembedaan antara objek sembarang dan contoh khusus melengkapi penjelasan variabel pada C serta pemeriksaan sistematis pada E. Topik evaluasi argumen terkait dengan Chartrand et al. (2018), <em>Mathematical Proofs</em>, Bab 3.4, dan Hammack (2018), <em>Book of Proof</em>, Bab 4. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Penulis sering menyebut beberapa contoh sebagai bukti untuk semua kasus. Perbaikannya adalah mengganti nilai khusus dengan objek sembarang dan memberikan alasan yang tetap berlaku tanpa bergantung pada pilihan tertentu.</p>

<p><strong>Catatan:</strong> Contoh dapat membantu pembaca memahami klaim, tetapi tidak menggantikan argumen yang mencakup seluruh domain.</p>

</details>

<details>
<summary><h3>E. Langkah perbaikan sistematis untuk setiap jenis cacat</h3></summary>

<p><strong>Brief:</strong> Penyuntingan bukti yang efektif memeriksa bukan hanya kebenaran hasil, tetapi juga kecukupan alasan, arah penalaran, dan kejelasan objek.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat menerapkan daftar periksa untuk mengidentifikasi dan memperbaiki empat cacat yang dibahas sebelumnya. Hasil yang diharapkan ialah versi bukti dengan asumsi, variabel, langkah, dan kesimpulan yang dapat ditelusuri.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Audit hubungan antara asumsi dan kesimpulan agar tidak melingkar.</li>
<li>Periksa arah implikasi pada setiap transformasi yang digunakan.</li>
<li>Pastikan objek, syarat, dan cakupan klaim dinyatakan sebelum dipakai.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Daftar periksa bukti adalah urutan pemeriksaan editorial untuk memastikan setiap langkah memiliki alasan yang sah. Dalam klaim $P\Rightarrow Q$, $P$ adalah asumsi dan $Q$ adalah sasaran; variabel yang muncul di dalam keduanya harus memiliki domain atau syarat yang jelas. Untuk klaim himpunan seperti $A\cap B\subseteq B$, pembaca perlu mengetahui arti keanggotaan irisan yang digunakan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan prosedur lima tahap: (1) tulis ulang sasaran sebagai kalimat yang tepat; (2) catat asumsi dan perkenalkan semua objek; (3) beri alasan pada setiap langkah, seperti definisi atau sifat yang relevan; (4) tandai arah setiap implikasi dan pastikan sasaran tidak dipakai sebagai premis; (5) uji cakupan: bila klaim berlaku untuk semua objek, pastikan bukti memakai objek sembarang, bukan satu pilihan khusus. Jika satu tahap gagal, revisi baris terkait dan periksa kembali seluruh alur.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Sunting klaim $A\cap B\subseteq B$ dengan daftar periksa. Sasaran: setiap anggota $A\cap B$ termasuk dalam $B$. Ambil sembarang $x\in A\cap B$; objek telah diperkenalkan dan dipilih sembarang. Definisi irisan memberi $x\in A$ dan $x\in B$. Jadi $x\in B$. Karena alasan hanya memakai definisi irisan dan tidak mengandaikan kesimpulan, argumen memenuhi arah dan cakupan yang diminta.</li>
<li><strong>Latihan 1:</strong> Audit: “$7\mid n$, jadi $n=7k$ dan $7\mid 3n$.” <strong>Kunci:</strong> Tambahkan bahwa terdapat bilangan bulat $k$ dengan $n=7k$. Lalu tulis $3n=21k=7(3k)$; karena $3k$ bilangan bulat, definisi memberi $7\mid 3n$. Perbaikan ini memperkenalkan saksi dan menjelaskan kesimpulan.</li>
<li><strong>Latihan 2:</strong> Audit: “Untuk setiap $x$, $|x|<2$ berarti $|x|<5$; ini benar karena $|0|<5$.” <strong>Kunci:</strong> Alasan satu nilai tidak membuktikan klaim universal. Ganti dengan: “Ambil sembarang $x$ dengan $|x|<2$. Karena $2<5$, transitivitas memberi $|x|<5$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Daftar periksa ini merupakan alat penyuntingan, bukan pengganti metode pembuktian. Pembahasan metode langsung atau kontraposisi dirujuk ke Buku 15, kontradiksi ke Buku 16, penyangkal dan kasus ke Buku 17, induksi ke Buku 18–19, serta logika formal ke Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Prosedur ini menyatukan diagnosis pada A–D menjadi kebiasaan membaca dan merevisi bukti. Sumber: Chartrand et al. (2018), <em>Mathematical Proofs</em>, Bab 3.4; Hammack, R. (2018), <em>Book of Proof</em>, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Daftar periksa kadang dipakai hanya untuk memperbaiki tata bahasa, sementara alasan matematis yang hilang dibiarkan. Perbaikannya ialah memisahkan penyuntingan kalimat dari audit penalaran, lalu memastikan keduanya selesai sebelum bukti dinyatakan final.</p>

<p><strong>Catatan:</strong> Bukti yang baik membuat pembaca dapat memeriksa setiap hubungan dari asumsi menuju kesimpulan.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Gaya Formal Simbolik dan Gaya Naratif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menyajikan isi matematis yang sama melalui notasi simbolik padat dan uraian naratif berbahasa Indonesia baku. Perhatian diarahkan pada keterbacaan, ketepatan rujukan, dan kesesuaian gaya dengan tujuan tulisan.</p>

<details>
<summary><h3>A. Karakteristik penulisan simbolik padat dengan kuantor</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali fungsi kuantor dan variabel dalam pernyataan simbolik. Pembaca juga dapat mengubah satu pernyataan sederhana menjadi notasi yang ringkas tanpa menghilangkan syaratnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Penulisan domain sebelum atau bersama kuantor agar cakupan variabel jelas.</li>
<li>Penggunaan simbol untuk merangkum hubungan yang telah dijelaskan dalam teks.</li>
<li>Pemeriksaan urutan kuantor, syarat, dan kesimpulan sebelum notasi dipakai.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Penulisan simbolik padat menyatakan hubungan matematika dengan notasi, misalnya kuantor, relasi, dan operasi himpunan. Simbol $\forall x\in\mathbb R$ menyatakan bahwa pernyataan berlaku untuk setiap bilangan real $x$, sedangkan $\exists y\in\mathbb R$ menyatakan adanya paling sedikit satu bilangan real $y$. Variabel harus memiliki domain yang dapat dikenali pembaca.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyimbolkan pernyataan: (1) tetapkan domain setiap variabel; (2) tulis syarat yang membatasi variabel; (3) nyatakan hubungan yang hendak disampaikan; (4) baca kembali simbol dari kiri ke kanan dalam kalimat Indonesia untuk menguji maknanya. Contoh bentuk: $\forall x\in D,\ P(x)\Rightarrow Q(x)$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Untuk $f:\mathbb R\to\mathbb R$ dengan $f(x)=ax+b$ dan $a\ne0$, sifat satu-satu dapat ditulis $\forall x_1,x_2\in\mathbb R,\ f(x_1)=f(x_2)\Rightarrow x_1=x_2$. Notasi ini menyatakan bahwa setiap dua masukan yang menghasilkan keluaran sama harus merupakan masukan yang sama. Syarat $a\ne0$ tetap dicantumkan sebagai hipotesis tentang fungsi, bukan disembunyikan dalam kesimpulan. Memisahkan hipotesis dari implikasi membuat cakupan pernyataan lebih mudah diperiksa.</li>
<li><strong>Latihan 1:</strong> Simbolkan pernyataan bahwa setiap kelipatan 12 merupakan kelipatan 4. <strong>Kunci:</strong> $\forall n\in\mathbb Z,\ 12\mid n\Rightarrow4\mid n$. Jika $12\mid n$, ada $k\in\mathbb Z$ sehingga $n=12k=4(3k)$; karena $3k\in\mathbb Z$, maka $4\mid n$.</li>
<li><strong>Latihan 2:</strong> Nyatakan dengan simbol bahwa setiap anggota $A\setminus B$ adalah anggota $A$. <strong>Kunci:</strong> $\forall x,\ x\in A\setminus B\Rightarrow x\in A$. Definisi selisih memberi $x\in A\setminus B$ tepat ketika $x\in A$ dan $x\notin B$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas notasi sebagai pilihan penulisan, bukan teori logika kuantor secara menyeluruh. Pembuktian langsung dan kontraposisi, kontradiksi, metode kasus atau konstruktif, serta induksi dibahas dalam Buku 15–19; dasar logika proposisional dan predikat berada pada Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan untuk membandingkan bentuk simbolik dan naratif pada subbab C. Pembahasan ketelitian notasi dan penyajian sejalan dengan perhatian pada penulisan matematis dalam Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2–3, serta Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2–3; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang lazim ialah tidak menyebut domain variabel atau menaruh syarat pada bagian yang membuat cakupannya kabur. Perbaikannya adalah menetapkan domain secara eksplisit dan membaca ulang setiap kuantor bersama syarat yang mengikutinya.</p>

<p><strong>Catatan:</strong> Gunakan simbol padat hanya jika pembaca dapat memulihkan maknanya tanpa menebak.</p>

</details>

<details>
<summary><h3>B. Karakteristik penulisan naratif dalam kalimat Indonesia baku</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun uraian matematis dalam kalimat lengkap dengan hubungan antargagasan yang jelas. Pembaca dapat mengubah notasi sederhana menjadi narasi yang tetap tepat secara matematis.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kalimat menyebut objek dan kondisi yang sedang dibicarakan.</li>
<li>Kata penghubung menunjukkan alasan, akibat, atau kesimpulan dengan tepat.</li>
<li>Istilah dan rujukan seperti “fungsi tersebut” digunakan secara konsisten.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Penulisan naratif menyampaikan pernyataan matematika melalui kalimat lengkap, sementara simbol dipertahankan bila membantu ketepatan. Kalimat “Jika $x\in A\setminus B$, maka $x\in A$” menggabungkan bahasa dan notasi, tetapi tetap memiliki subjek, syarat, dan kesimpulan yang dapat dikenali.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun narasi dengan langkah berikut: (1) sebutkan objek dan domainnya; (2) nyatakan asumsi; (3) jelaskan hubungan yang relevan; (4) tarik kesimpulan dengan penghubung yang sesuai; (5) periksa apakah kata “karena”, “maka”, dan “oleh sebab itu” benar-benar mencerminkan urutan alasan.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $f:\mathbb R\to\mathbb R$ didefinisikan oleh $f(x)=ax+b$, dengan $a\ne0$. Akan ditunjukkan bahwa fungsi ini satu-satu. Ambil sembarang $x_1,x_2\in\mathbb R$ dan andaikan $f(x_1)=f(x_2)$. Dari definisi fungsi diperoleh $ax_1+b=ax_2+b$. Setelah $b$ dikurangkan dari kedua ruas dan kedua ruas dibagi dengan $a$, yang diperbolehkan karena $a\ne0$, diperoleh $x_1=x_2$. Jadi, dua masukan yang memiliki keluaran sama harus sama, sehingga $f$ satu-satu. Narasi menandai setiap perpindahan dengan alasan dan kesimpulan.</li>
<li><strong>Latihan 1:</strong> Tuliskan dalam kalimat baku bahwa setiap kelipatan 12 adalah kelipatan 6. <strong>Kunci:</strong> Misalkan $n$ kelipatan 12. Maka ada $k\in\mathbb Z$ sehingga $n=12k=6(2k)$. Karena $2k\in\mathbb Z$, $n$ merupakan kelipatan 6.</li>
<li><strong>Latihan 2:</strong> Jelaskan secara naratif mengapa $A\setminus B\subseteq A$. <strong>Kunci:</strong> Ambil sembarang $x\in A\setminus B$. Berdasarkan definisi selisih himpunan, $x\in A$ dan $x\notin B$. Khususnya, $x\in A$. Karena setiap anggota $A\setminus B$ berada di $A$, maka $A\setminus B\subseteq A$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini menekankan tata kalimat dan keterbacaan, bukan kaidah pembuktian menurut jenis metodenya. Langkah khusus untuk pembuktian langsung atau kontraposisi, kontradiksi, kasus, konstruksi, dan induksi tetap menjadi cakupan Buku 15–19; teori logika formal berada pada Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Kalimat naratif dapat menjelaskan simbol yang diperkenalkan pada subbab A dan menyiapkan perbandingan dua gaya pada subbab C. Kejelasan prosa matematika terkait dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2–3, dan penyajian argumen dalam Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2–3; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kalimat panjang yang menumpuk beberapa alasan dapat mengaburkan langkah. Pecah uraian menjadi kalimat berurutan dan pastikan setiap kata ganti merujuk pada objek yang jelas.</p>

<p><strong>Catatan:</strong> Narasi yang baik bukan sekadar menambahkan kata pada simbol, melainkan memperjelas hubungan matematis.</p>

</details>

<details>
<summary><h3>C. Membandingkan satu bukti yang sama dalam dua gaya</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali bahwa dua penyajian berbeda dapat memuat argumen yang sama. Pembaca dapat membandingkan kelengkapan, keterbacaan, dan ketepatan kedua versi tanpa mengubah klaim yang dibuktikan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kesamaan asumsi, langkah inti, dan kesimpulan pada kedua versi.</li>
<li>Keringkasan simbolik dibandingkan dengan keterjelasan urutan dalam narasi.</li>
<li>Pemeriksaan bahwa versi ringkas tidak menghilangkan alasan penting.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dua versi bukti memiliki isi matematis yang sama apabila menggunakan asumsi dan definisi yang sama serta mengarah pada kesimpulan yang sama melalui alasan yang sah. Perbedaan gaya tidak memberi izin untuk mengubah domain, hipotesis, atau makna simbol.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan versi: (1) tandai asumsi pada keduanya; (2) pasangkan tiap langkah simbolik dengan kalimat yang menjelaskannya; (3) periksa alasan untuk setiap transformasi; (4) cocokkan kesimpulan akhir. Misalnya, dari $ax_1+b=ax_2+b$ menjadi $x_1=x_2$ harus tercatat penggunaan $a\ne0$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Klaim: fungsi $f:\mathbb R\to\mathbb R$, $f(x)=ax+b$ dengan $a\ne0$, satu-satu. Versi simbolik: $\forall x_1,x_2\in\mathbb R,\ f(x_1)=f(x_2)\Rightarrow ax_1+b=ax_2+b\Rightarrow a(x_1-x_2)=0\Rightarrow x_1=x_2$. Versi naratif: Ambil $x_1,x_2\in\mathbb R$ dan anggap $f(x_1)=f(x_2)$. Dengan rumus fungsi, $ax_1+b=ax_2+b$, sehingga $a(x_1-x_2)=0$. Karena $a\ne0$, diperoleh $x_1-x_2=0$, jadi $x_1=x_2$. Maka $f$ satu-satu. Kedua versi memakai asumsi yang sama; versi naratif menyebut alasan pembagian implisit oleh koefisien tak nol, sedangkan versi simbolik lebih ringkas.</li>
<li><strong>Latihan 1:</strong> Sajikan klaim bahwa setiap kelipatan 12 adalah kelipatan 4 dalam dua gaya. <strong>Kunci:</strong> Simbolik: $12\mid n\Rightarrow4\mid n$, sebab $n=12k=4(3k)$ untuk suatu $k\in\mathbb Z$. Naratif: Jika $n$ kelipatan 12, maka $n=12k$ untuk suatu bilangan bulat $k$. Karena $n=4(3k)$ dan $3k$ bilangan bulat, $n$ kelipatan 4.</li>
<li><strong>Latihan 2:</strong> Bandingkan bentuk simbolik dan naratif untuk $A\setminus B\subseteq A$. <strong>Kunci:</strong> Simbolik: $\forall x,\ x\in A\setminus B\Rightarrow x\in A$. Naratif: Setiap anggota $A\setminus B$ adalah anggota $A$, berdasarkan definisi selisih himpunan. Kedua bentuk menyatakan inklusi yang sama.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Perbandingan berfokus pada representasi sebuah argumen, bukan pengajaran metode pembuktian baru. Pemilihan metode langsung, kontraposisi, kontradiksi, kasus, konstruktif, atau induksi mengikuti cakupan Buku 15–19; simbolisasi logis formal termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan karakteristik simbolik dan naratif dari subbab A–B, lalu menyiapkan kaidah pencampuran pada subbab D. Perhatian pada kesepadanan dan penyuntingan sejalan dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2–3, dan Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2–3; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membandingkan dua versi yang ternyata memakai asumsi berbeda. Cantumkan hipotesis lengkap pada keduanya dan cocokkan setiap langkah, bukan hanya kalimat kesimpulan.</p>

<p><strong>Catatan:</strong> Perbandingan gaya berguna sebagai pemeriksaan isi sekaligus penyuntingan.</p>

</details>

<details>
<summary><h3>D. Kaidah mencampur simbol dan kata tanpa melanggar tata bahasa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat merangkai notasi di dalam kalimat Indonesia yang gramatikal dan tepat. Pembaca dapat menghindari kalimat yang menjadikan simbol sebagai pengganti hubungan antargagasan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Simbol ditempatkan setelah objek atau hubungan diperkenalkan.</li>
<li>Kata penghubung dan tanda baca menjaga alur kalimat tetap terbaca.</li>
<li>Notasi didefinisikan sebelum digunakan dan konsisten sepanjang uraian.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Campuran simbol dan kata adalah kalimat matematis yang memakai istilah bahasa Indonesia bersama notasi untuk mempertahankan ketepatan. Misalnya, “Karena $x\in A\setminus B$, definisi selisih memberi $x\in A$.” Simbol $x\in A\setminus B$ berfungsi sebagai bagian kalimat, bukan rangkaian yang dibiarkan tanpa hubungan gramatikal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan berikut: (1) tulis pokok kalimat dengan kata; (2) sisipkan notasi tepat pada bagian yang diringkasnya; (3) tambahkan penghubung yang menyatakan alasan atau akibat; (4) baca kalimat dengan lantang; (5) ubah notasi menjadi kata untuk memastikan maksudnya tidak hilang. Hindari menempatkan beberapa persamaan berurutan tanpa penjelasan hubungan.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Misalkan $A$ dan $B$ adalah himpunan, serta ambil $x\in A\setminus B$. Menurut definisi selisih, $x\in A$ dan $x\notin B$. Oleh karena itu, $x\in A$, sehingga setiap anggota $A\setminus B$ merupakan anggota $A$. Kalimat ini menggunakan notasi untuk menyebut kondisi secara ringkas, lalu memakai kata “menurut definisi” dan “oleh karena itu” untuk menghubungkan kondisi dengan kesimpulan. Bentuknya tidak menggantung karena subjek, predikat, dan hubungan antarbagian dinyatakan.</li>
<li><strong>Latihan 1:</strong> Perbaiki kalimat “$n=12k$ jadi 4 membagi n” menjadi kalimat baku. <strong>Kunci:</strong> Jika $n=12k$ untuk suatu $k\in\mathbb Z$, maka $n=4(3k)$. Karena $3k\in\mathbb Z$, diperoleh bahwa $4\mid n$; jadi $n$ merupakan kelipatan 4.</li>
<li><strong>Latihan 2:</strong> Susun kalimat yang memuat $f(x)=ax+b$ dan syarat satu-satu. <strong>Kunci:</strong> Untuk fungsi $f:\mathbb R\to\mathbb R$ yang didefinisikan oleh $f(x)=ax+b$ dengan $a\ne0$, kesamaan $f(x_1)=f(x_2)$ mengakibatkan $x_1=x_2$; jadi $f$ satu-satu.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengatur tata bahasa dan integrasi notasi, bukan menguraikan teori ejaan matematika secara luas. Bentuk argumentasi tertentu tetap dibahas dalam Buku 15–19, sedangkan analisis sintaksis logika berada di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Kaidah ini menggabungkan kelebihan dua gaya yang dibandingkan pada subbab C dan mendukung penyesuaian gaya pada subbab E. Penyusunan prosa yang memuat notasi terkait dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2–3, serta penyajian matematika pada Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2–3; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Notasi yang ditempatkan setelah “maka” tanpa subjek atau hubungan yang jelas dapat menghasilkan kalimat patah. Tambahkan klausa, misalnya “maka diperoleh bahwa $x\in A$”, dan gunakan tanda baca secara konsisten.</p>

<p><strong>Catatan:</strong> Simbol membantu ketepatan, tetapi tata bahasa tetap mengatur kalimat yang memuatnya.</p>

</details>

<details>
<summary><h3>E. Menyelaraskan gaya penulisan dengan pembaca dan tujuan buku</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memilih gaya utama berdasarkan kebutuhan pembaca dan tujuan bagian tulisan. Pembaca dapat menjelaskan kapan notasi perlu diurai menjadi narasi atau dipadatkan menjadi simbol.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pengetahuan awal pembaca menentukan seberapa banyak simbol perlu diperkenalkan.</li>
<li>Tujuan buku membedakan uraian pengajaran dari ringkasan hasil.</li>
<li>Konsistensi istilah, notasi, dan kepadatan menjaga kenyamanan membaca.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Penyesuaian gaya adalah pemilihan kadar simbol dan uraian berdasarkan pembaca sasaran, fungsi teks, serta tingkat kerumitan langkah. Buku pengantar biasanya memberi penjelasan lebih banyak, sedangkan ringkasan teknis dapat lebih padat, asalkan notasi telah didefinisikan dan setiap kesimpulan tetap dapat ditelusuri.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih gaya melalui langkah berikut: (1) tentukan apa yang telah diketahui pembaca; (2) identifikasi tujuan paragraf, misalnya memperkenalkan definisi atau merangkum hasil; (3) uraikan langkah yang mungkin tidak langsung terlihat; (4) gunakan simbol untuk pengulangan atau hubungan ringkas; (5) periksa konsistensi gaya pada bagian sekitar. Untuk pembaca pemula, jelaskan arti notasi saat pertama muncul.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh:</strong> Dalam buku pengantar, klaim tentang $f:\mathbb R\to\mathbb R$, $f(x)=ax+b$, $a\ne0$, sebaiknya dijelaskan melalui kalimat dan perhitungan: andaikan $f(x_1)=f(x_2)$; maka $ax_1+b=ax_2+b$, sehingga $a(x_1-x_2)=0$. Karena $a\ne0$, diperoleh $x_1=x_2$, jadi $f$ satu-satu. Dalam ringkasan hasil untuk pembaca yang sudah mengenal notasi, bentuk $\forall x_1,x_2\in\mathbb R,\ f(x_1)=f(x_2)\Rightarrow x_1=x_2$ lebih ringkas, dengan syarat $a\ne0$ dan definisi fungsi tetap disebutkan. Pilihan gaya mengubah kadar penjelasan, bukan isi klaim.</li>
<li><strong>Latihan 1:</strong> Pilih gaya untuk pertama kali menjelaskan bahwa kelipatan 12 adalah kelipatan 6. <strong>Kunci:</strong> Gunakan narasi dengan perhitungan $n=12k=6(2k)$ dan jelaskan bahwa $2k$ bilangan bulat. Pembaca pemula mendapat alasan untuk kesimpulan, bukan hanya simbol $12\mid n\Rightarrow6\mid n$.</li>
<li><strong>Latihan 2:</strong> Pilih notasi ringkas untuk mencatat hasil yang telah dijelaskan, yaitu $A\setminus B\subseteq A$. <strong>Kunci:</strong> Setelah definisi selisih diperkenalkan, tulis $A\setminus B\subseteq A$, atau $\forall x,\ x\in A\setminus B\Rightarrow x\in A$ bila cakupan anggota perlu ditegaskan.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini memberi pertimbangan editorial untuk memilih gaya, bukan aturan universal bahwa satu gaya selalu lebih baik. Pemilihan metode bukti tetap berada di Buku 15–19 dan penjabaran teori logika di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab E menyatukan keterampilan simbolisasi, narasi, perbandingan, dan pencampuran notasi pada subbab A–D. Pertimbangan pembaca dan tujuan penulisan selaras dengan Krantz, S. G. (2015), <em>A Primer of Mathematical Writing</em>, Bab 2–3, serta penyajian argumen untuk pembaca dalam Velleman, D. J. (2019), <em>How to Prove It</em>, Bab 3. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2–3; Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Simbol padat tidak otomatis lebih cermat, dan uraian panjang tidak otomatis lebih jelas. Sesuaikan kepadatan dengan pembaca, definisikan notasi, lalu hapus pengulangan yang tidak menambah alasan.</p>

<p><strong>Catatan:</strong> Gaya terbaik ialah gaya yang membuat pembaca sasaran memahami isi tanpa kehilangan ketepatan.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Menulis Bukti Pendek</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penulisan bukti pendek yang runtut melalui definisi, notasi, alasan untuk setiap langkah, dan kalimat penutup yang tepat. Latihan mencakup paritas, keterbagian, himpunan, serta ketaksamaan, tanpa mengembangkan metode pembuktian khusus yang dibahas pada buku lain.</p>

<details>
<summary><h3>A. Bukti pendek penjumlahan dan paritas bilangan bulat</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menulis bukti singkat tentang paritas jumlah bilangan bulat dengan menyatakan representasi bilangan genap atau ganjil dan menjelaskan setiap substitusi. Pembaca juga dapat memeriksa bahwa variabel yang diperkenalkan merupakan bilangan bulat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bilangan genap dinyatakan sebagai $2k$ untuk suatu $k\in\mathbb{Z}$, sedangkan bilangan ganjil dinyatakan sebagai $2k+1$ untuk suatu $k\in\mathbb{Z}$.</li>
  <li>Jumlah dua bilangan ditulis dengan memasukkan representasi paritas masing-masing, lalu dikelompokkan menjadi bentuk genap atau ganjil.</li>
  <li>Kesimpulan bukti harus menyebutkan paritas hasil dan mengaitkannya dengan definisi yang digunakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan bulat $n$ disebut genap jika terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Bilangan bulat $n$ disebut ganjil jika terdapat $k\in\mathbb{Z}$ sehingga $n=2k+1$. Dalam penulisan bukti, variabel seperti $a$ dan $b$ harus dinyatakan berada di $\mathbb{Z}$ sebelum sifat paritasnya digunakan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan paritas suatu jumlah: (1) nyatakan setiap bilangan berdasarkan definisi genap atau ganjil; (2) substitusikan representasi itu ke dalam jumlah; (3) susun ulang hingga diperoleh bentuk $2k$ atau $2k+1$ dengan $k\in\mathbb{Z}$; (4) simpulkan paritas berdasarkan definisi.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jumlah bilangan genap $a$ dan bilangan ganjil $b$ adalah ganjil. Karena $a$ genap, terdapat $m\in\mathbb{Z}$ sehingga $a=2m$. Karena $b$ ganjil, terdapat $n\in\mathbb{Z}$ sehingga $b=2n+1$. Maka $a+b=2m+(2n+1)=2(m+n)+1$. Karena $m+n\in\mathbb{Z}$, jumlah tersebut berbentuk $2k+1$ untuk suatu bilangan bulat $k$, sehingga $a+b$ ganjil.</li>
  <li><strong>Latihan 1:</strong> Buktikan bahwa jumlah dua bilangan genap adalah genap. <strong>Kunci:</strong> Misalkan $a=2m$ dan $b=2n$ untuk $m,n\in\mathbb{Z}$. Maka $a+b=2m+2n=2(m+n)$. Karena $m+n\in\mathbb{Z}$, definisi bilangan genap memberi bahwa $a+b$ genap.</li>
  <li><strong>Latihan 2:</strong> Buktikan bahwa jumlah dua bilangan ganjil adalah genap. <strong>Kunci:</strong> Misalkan $a=2m+1$ dan $b=2n+1$ untuk $m,n\in\mathbb{Z}$. Maka $a+b=(2m+1)+(2n+1)=2(m+n+1)$. Karena $m+n+1\in\mathbb{Z}$, jumlah tersebut genap.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penggunaan definisi paritas untuk menulis bukti penjumlahan secara ringkas. Kajian metode pembuktian langsung dan kontraposisi sebagai materi tersendiri berada di Buku 15, sedangkan induksi matematis berada di Buku 18–19; logika proposisional dan predikat berada di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan keterampilan menyatakan hipotesis, menuliskan alasan, dan menutup bukti yang menjadi dasar seluruh bab. Bentuk penggunaan definisi ini berlanjut pada keterbagian di subbab B dan anotasi model jawaban di subbab E. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–8; Chartrand et al. (2018), Mathematical Proofs, Bab 3–4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menulis $a=2m$ tanpa menyebutkan bahwa $m$ bilangan bulat; perbaikannya adalah menulis “terdapat $m\in\mathbb{Z}$”. Kesalahan kedua ialah menyebut hasil berbentuk $2(m+n)+1$ sebagai ganjil tanpa memastikan $m+n\in\mathbb{Z}$; nyatakan bahwa jumlah bilangan bulat tetap bilangan bulat.</p>

<p><strong>Catatan:</strong> Pastikan setiap model jawaban memperlihatkan asal variabel bilangan bulat yang digunakan dalam representasi paritas.</p>

</details>

<details>
<summary><h3>B. Bukti pendek keterbagian dan kelipatan bilangan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menerjemahkan pernyataan keterbagian ke dalam bentuk perkalian dengan bilangan bulat dan menggunakan bentuk itu untuk membuktikan keterbagian sederhana. Pembaca dapat membedakan bilangan yang membagi dari hasil bagi yang digunakan dalam definisi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pernyataan $d\mid a$ berarti $a=dk$ untuk suatu $k\in\mathbb{Z}$.</li>
  <li>Jumlah kelipatan dari bilangan yang sama dapat ditulis sebagai satu kelipatan dengan mengeluarkan faktor bersama.</li>
  <li>Setiap kesimpulan keterbagian perlu menunjukkan faktor pengali yang merupakan bilangan bulat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk $d,a\in\mathbb{Z}$, dengan $d\ne 0$, notasi $d\mid a$ berarti terdapat $k\in\mathbb{Z}$ sehingga $a=dk$. Jika $a=dk$, maka $a$ disebut kelipatan dari $d$, dan $d$ disebut pembagi dari $a$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan $d\mid a$: (1) gunakan hipotesis keterbagian untuk menulis $a=dk$; (2) substitusikan bentuk tersebut ke dalam ekspresi yang hendak diperiksa; (3) faktorkan sehingga ekspresi berbentuk $d\ell$; (4) tunjukkan bahwa $\ell\in\mathbb{Z}$, lalu simpulkan keterbagian.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jika $5\mid a$ dan $5\mid b$, maka $5\mid(a+b)$. Dari $5\mid a$, terdapat $m\in\mathbb{Z}$ sehingga $a=5m$. Dari $5\mid b$, terdapat $n\in\mathbb{Z}$ sehingga $b=5n$. Karena itu, $a+b=5m+5n=5(m+n)$. Bilangan $m+n$ adalah bilangan bulat, sehingga $5\mid(a+b)$.</li>
  <li><strong>Latihan 1:</strong> Buktikan bahwa jika $7\mid a$, maka $7\mid 3a$. <strong>Kunci:</strong> Karena $7\mid a$, terdapat $k\in\mathbb{Z}$ sehingga $a=7k$. Maka $3a=3(7k)=7(3k)$. Karena $3k\in\mathbb{Z}$, diperoleh $7\mid 3a$.</li>
  <li><strong>Latihan 2:</strong> Buktikan bahwa jika $4\mid a$ dan $4\mid b$, maka $4\mid(a-b)$. <strong>Kunci:</strong> Terdapat $m,n\in\mathbb{Z}$ sehingga $a=4m$ dan $b=4n$. Maka $a-b=4m-4n=4(m-n)$. Karena $m-n\in\mathbb{Z}$, diperoleh $4\mid(a-b)$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada penulisan bukti keterbagian melalui definisi pembagi dan kelipatan. Sifat keterbagian yang memerlukan pembahasan teori bilangan lebih lanjut tidak dikembangkan; metode pembuktian khusus dibahas di Buku 15–19 sesuai topiknya.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memakai pola substitusi definisi yang telah dilatih pada paritas di subbab A. Notasi dan penjelasan langkahnya menjadi bahan telaah pada subbab E dan daftar pemeriksaan mandiri di subbab F. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–8; Chartrand et al. (2018), Mathematical Proofs, Bab 3–4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menganggap $d\mid a$ berarti $d=a k$ tanpa menjelaskan variabel pengalinya; perbaikannya adalah menyatakan bahwa ada $k\in\mathbb{Z}$ dengan $a=dk$. Kesalahan kedua ialah berhenti setelah menulis $a+b=d(m+n)$; tuliskan bahwa $m+n$ bilangan bulat agar definisi keterbagian terpenuhi.</p>

<p><strong>Catatan:</strong> Gunakan notasi $d\mid a$ secara konsisten dan jangan mencampurkannya dengan tanda pembagian biasa.</p>

</details>

<details>
<summary><h3>C. Bukti pendek kesamaan dan himpunan bagian sederhana</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menulis pembuktian kesamaan dua ekspresi dengan urutan transformasi yang beralasan, serta membuktikan hubungan himpunan bagian melalui unsur sembarang. Pembaca dapat menyebutkan definisi yang mendasari setiap kesimpulan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kesamaan dapat diperiksa dengan menyederhanakan salah satu ruas atau mengubah kedua ruas ke bentuk yang sama.</li>
  <li>Pernyataan $A\subseteq B$ dibuktikan dengan mengambil $x\in A$ sembarang dan menunjukkan $x\in B$.</li>
  <li>Alasan seperti sifat distributif, definisi keanggotaan, dan hipotesis harus disebutkan pada langkah yang sesuai.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kesamaan $u=v$ menyatakan bahwa kedua objek memiliki nilai yang sama. Untuk himpunan $A$ dan $B$, notasi $A\subseteq B$ berarti setiap unsur $x$ yang memenuhi $x\in A$ juga memenuhi $x\in B$. Untuk membuktikan kesamaan dua himpunan, cukup membuktikan kedua inklusi $A\subseteq B$ dan $B\subseteq A$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk kesamaan ekspresi, tuliskan transformasi berurutan dengan alasan, misalnya $a(b+c)=ab+ac$ karena sifat distributif. Untuk membuktikan $A\subseteq B$: (1) ambil $x\in A$ sembarang; (2) gunakan definisi atau hipotesis untuk memperoleh sifat yang diperlukan; (3) tunjukkan $x\in B$; (4) simpulkan $A\subseteq B$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa $\{x\in\mathbb{Z}: x \text{ genap}\}\subseteq\{x\in\mathbb{Z}: 2\mid x\}$. Ambil $x$ sembarang dari himpunan di sebelah kiri. Karena $x$ genap, menurut definisi terdapat $k\in\mathbb{Z}$ sehingga $x=2k$. Definisi keterbagian memberi $2\mid x$. Jadi, setiap unsur himpunan pertama merupakan unsur himpunan kedua, sehingga inklusi tersebut berlaku.</li>
  <li><strong>Latihan 1:</strong> Buktikan bahwa $\{x\in\mathbb{Z}: 4\mid x\}\subseteq\{x\in\mathbb{Z}: 2\mid x\}$. <strong>Kunci:</strong> Ambil $x$ sembarang dengan $4\mid x$. Menurut definisi, terdapat $k\in\mathbb{Z}$ sehingga $x=4k=2(2k)$. Karena $2k\in\mathbb{Z}$, definisi keterbagian menunjukkan bahwa $2\mid x$. Maka inklusi yang diminta berlaku.</li>
  <li><strong>Latihan 2:</strong> Tunjukkan bahwa $3(x+2)=3x+6$ untuk setiap bilangan real $x$. <strong>Kunci:</strong> Dengan sifat distributif, $3(x+2)=3\cdot x+3\cdot 2=3x+6$. Jadi kedua ekspresi sama untuk setiap $x\in\mathbb{R}$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kesamaan ekspresi dasar dan pembuktian inklusi menggunakan definisi keanggotaan. Identitas himpunan yang memerlukan teknik lanjutan tidak menjadi fokus; logika formal yang lebih luas berada di Rumpun 01–02, sedangkan metode khusus pembuktian dibahas di Buku 15–19.</p>

<h4>Keterkaitan</h4>
<p>Penggunaan definisi secara eksplisit menghubungkan subbab ini dengan paritas dan keterbagian pada subbab A–B. Teknik memilih unsur sembarang juga membantu pembaca menilai kelengkapan alasan dalam model jawaban subbab E. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–8; Chartrand et al. (2018), Mathematical Proofs, Bab 3–4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menyatakan $A\subseteq B$ hanya dengan satu contoh unsur; perbaikannya adalah mengambil unsur sembarang dari $A$. Kesalahan kedua ialah mengubah ekspresi tanpa alasan yang dapat diperiksa; sebutkan sifat yang digunakan, seperti sifat distributif.</p>

<p><strong>Catatan:</strong> Tandai unsur sembarang dengan jelas agar pembaca melihat bahwa argumen berlaku untuk seluruh anggota himpunan.</p>

</details>

<details>
<summary><h3>D. Bukti pendek ketaksamaan bilangan real dasar</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun bukti ketaksamaan sederhana dengan menggunakan sifat urutan bilangan real secara tepat. Pembaca dapat membedakan operasi yang mempertahankan arah ketaksamaan dari operasi yang memerlukan syarat tambahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menambahkan bilangan yang sama pada kedua ruas mempertahankan arah ketaksamaan.</li>
  <li>Mengalikan kedua ruas dengan bilangan positif mempertahankan arah ketaksamaan.</li>
  <li>Setiap penggunaan sifat urutan harus menyebutkan syarat, khususnya tanda bilangan pengali.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Notasi $x<y$ menyatakan bahwa $x$ lebih kecil daripada $y$ dalam urutan biasa pada $\mathbb{R}$. Jika $x<y$ dan $c\in\mathbb{R}$, maka $x+c<y+c$. Jika $x<y$ dan $c>0$, maka $cx<cy$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menurunkan ketaksamaan: (1) tulis hipotesis urutan; (2) nyatakan operasi yang dilakukan pada kedua ruas; (3) pastikan syarat operasi, seperti $c>0$, terpenuhi; (4) tulis hasil dan simpulkan. Contohnya, dari $x<y$ dan $c>0$ diperoleh $cx<cy$, kemudian $cx+d<cy+d$ untuk setiap $d\in\mathbb{R}$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jika $x<y$, maka $2x+1<2y+1$. Karena $2>0$, sifat perkalian ketaksamaan memberi $2x<2y$. Dengan menambahkan $1$ pada kedua ruas, arah ketaksamaan tetap, sehingga $2x+1<2y+1$.</li>
  <li><strong>Latihan 1:</strong> Buktikan bahwa jika $x<y$, maka $x-4<y-4$. <strong>Kunci:</strong> Tambahkan $-4$ pada kedua ruas ketaksamaan $x<y$. Sifat penjumlahan ketaksamaan memberi $x+(-4)<y+(-4)$, yaitu $x-4<y-4$.</li>
  <li><strong>Latihan 2:</strong> Buktikan bahwa jika $x<y$ dan $c>0$, maka $cx+3<cy+3$. <strong>Kunci:</strong> Karena $x<y$ dan $c>0$, perkalian kedua ruas dengan $c$ mempertahankan arah, sehingga $cx<cy$. Menambahkan $3$ pada kedua ruas mempertahankan arah ketaksamaan, maka $cx+3<cy+3$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penggunaan sifat urutan dasar pada bilangan real, bukan teori lengkap tentang ketaksamaan. Strategi pembuktian khusus tidak diajarkan di sini; metode pembuktian kontradiksi berada di Buku 16, sedangkan contoh penyangkal, kasus, dan konstruktif berada di Buku 17.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperluas latihan dari bentuk aljabar dan definisi pada subbab A–C ke penggunaan sifat urutan. Pemeriksaan terhadap syarat dan alasan tiap langkah diterapkan kembali dalam anotasi subbab E dan rubrik subbab F. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–8; Chartrand et al. (2018), Mathematical Proofs, Bab 3–4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah mengalikan ketaksamaan dengan bilangan tanpa memeriksa tandanya; nyatakan bahwa pengali positif mempertahankan arah, sedangkan pengali negatif membalik arah. Kesalahan kedua ialah mengubah hanya satu ruas saat menambahkan konstanta; lakukan operasi yang sama pada kedua ruas.</p>

<p><strong>Catatan:</strong> Beri penekanan tipografis pada syarat $c>0$ setiap kali sifat perkalian ketaksamaan digunakan.</p>

</details>

<details>
<summary><h3>E. Pembahasan bernotasi untuk setiap model jawaban</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi fungsi hipotesis, definisi, transformasi, dan kesimpulan dalam sebuah bukti pendek. Pembaca dapat memberi anotasi alasan yang cukup untuk setiap langkah tanpa mengganti anotasi dengan pengulangan simbol semata.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap baris perlu memiliki fungsi yang jelas, seperti menyatakan definisi, melakukan substitusi, atau menarik kesimpulan.</li>
  <li>Kata penghubung seperti “karena”, “maka”, dan “oleh sebab itu” harus menyatakan hubungan logis yang benar antara langkah berurutan.</li>
  <li>Kalimat penutup harus kembali pada klaim yang dibuktikan, bukan berhenti pada bentuk antara.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Anotasi bukti adalah keterangan singkat yang menjelaskan alasan suatu baris, misalnya “definisi bilangan genap”, “sifat distributif”, atau “hipotesis $x<y$ dan $c>0$”. Anotasi bukan bagian dari persamaan itu sendiri, tetapi membuat asal setiap langkah dapat diperiksa.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menelaah bukti: (1) tandai klaim yang dibuktikan; (2) beri label pada setiap hipotesis dan definisi yang dipakai; (3) periksa tiap perubahan simbol atau kalimat; (4) pastikan alasan mendukung perubahan tersebut; (5) cocokkan kalimat terakhir dengan klaim awal.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jika $a$ genap, maka $3a$ genap. Jawaban bernotasi: “Karena $a$ genap, terdapat $k\in\mathbb{Z}$ sehingga $a=2k$” (definisi genap). “Maka $3a=3(2k)=2(3k)$” (substitusi dan pengelompokan faktor). “Karena $3k\in\mathbb{Z}$, terdapat bilangan bulat $3k$ yang menjadi faktor pada bentuk $2(3k)$” (penutupan definisi). “Jadi, $3a$ genap” (kesimpulan yang sesuai klaim).</li>
  <li><strong>Latihan 1:</strong> Beri anotasi pada bukti berikut: jika $6\mid a$, maka $3\mid a$. <strong>Kunci:</strong> “Karena $6\mid a$, terdapat $k\in\mathbb{Z}$ sehingga $a=6k$” (definisi keterbagian). “Maka $a=3(2k)$” (penulisan ulang $6k$). “Karena $2k\in\mathbb{Z}$, definisi keterbagian memberi $3\mid a$” (faktor pengali bilangan bulat dan kesimpulan).</li>
  <li><strong>Latihan 2:</strong> Lengkapi alasan pada bukti: jika $x<y$, maka $x+2<y+2$. <strong>Kunci:</strong> Dari $x<y$, tambahkan $2$ pada kedua ruas. Sifat penjumlahan ketaksamaan menyatakan bahwa penambahan bilangan yang sama mempertahankan arah, sehingga $x+2<y+2$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pembacaan dan anotasi alasan dalam bukti yang sudah menggunakan definisi serta sifat dasar. Pembahasan tidak mengajarkan kembali metode pembuktian langsung atau kontraposisi sebagai teori; materi tersebut menjadi cakupan Buku 15, sedangkan kontradiksi, contoh penyangkal, dan induksi berada di Buku 16–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menelaah model jawaban dari subbab A–D dengan perhatian pada alasan tiap langkah dan urutan paragraf. Hasil telaah dapat digunakan sebagai dasar pemberian umpan balik sejawat serta pemeriksaan mandiri pada subbab F. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–8; Chartrand et al. (2018), Mathematical Proofs, Bab 3–4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah memberi satu alasan umum untuk beberapa transformasi yang berbeda; pisahkan alasan jika tiap baris memakai sifat berlainan. Kesalahan kedua ialah menggunakan kata “maka” tanpa langkah yang menjembatani klaim; tambahkan persamaan atau kalimat yang menunjukkan hubungan tersebut.</p>

<p><strong>Catatan:</strong> Sajikan anotasi dalam kurung atau pada kolom terpisah agar alasan mudah dibedakan dari isi bukti.</p>

</details>

<details>
<summary><h3>F. Rubrik pemeriksaan mandiri sebelum mengumpulkan bukti</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa bukti pendek menggunakan kriteria isi, notasi, urutan, dan kerapian sebelum menyerahkannya. Pembaca dapat memperbaiki kekurangan dengan menunjukkan baris atau bagian tertentu yang memerlukan revisi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Periksa apakah hipotesis, objek yang dibahas, dan klaim akhir ditulis secara eksplisit.</li>
  <li>Periksa apakah setiap langkah memiliki alasan yang benar dan variabel memenuhi syarat yang dinyatakan.</li>
  <li>Periksa apakah notasi konsisten, kalimat teratur, dan kesimpulan menutup klaim yang diajukan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rubrik pemeriksaan mandiri adalah daftar kriteria untuk menilai kelengkapan dan keterbacaan bukti. Skala sederhana yang dapat digunakan ialah “terpenuhi”, “perlu revisi”, atau “tidak relevan”, disertai catatan perbaikan yang merujuk pada bagian tertentu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa bukti dengan urutan berikut: (1) cocokkan pembuka bukti dengan hipotesis soal; (2) tandai definisi dan notasi yang digunakan; (3) periksa alasan pada setiap perubahan; (4) cari lompatan, simbol tak terdefinisi, atau operasi yang syaratnya belum dipenuhi; (5) baca ulang sebagai paragraf; (6) pastikan kalimat penutup menyatakan klaim yang diminta.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Telaah jawaban “Misalkan $a=2k$ dan $b=2n$. Maka $a+b=2(k+n)$, jadi genap.” Rubrik menunjukkan isi matematisnya benar jika $a$ dan $b$ telah dinyatakan genap, tetapi syarat itu belum tampak pada jawaban yang berdiri sendiri. Revisi: “Misalkan $a$ dan $b$ genap. Maka terdapat $k,n\in\mathbb{Z}$ sehingga $a=2k$ dan $b=2n$. Jadi $a+b=2(k+n)$; karena $k+n\in\mathbb{Z}$, jumlah tersebut genap.”</li>
  <li><strong>Latihan 1:</strong> Temukan kekurangan pada jawaban “Jika $3\mid a$, maka $a=3k$. Jadi $6\mid 2a$.” <strong>Kunci:</strong> Jawaban perlu menyatakan $k\in\mathbb{Z}$ dan memperlihatkan bentuk kelipatan enam. Revisi: “Karena $3\mid a$, terdapat $k\in\mathbb{Z}$ sehingga $a=3k$. Maka $2a=6k$. Karena $k\in\mathbb{Z}$, diperoleh $6\mid 2a$.”</li>
  <li><strong>Latihan 2:</strong> Gunakan rubrik untuk menilai klaim “Jika $x<y$, maka $-x<-y$.” <strong>Kunci:</strong> Klaim tersebut salah, karena mengalikan kedua ruas dengan $-1$ membalik arah ketaksamaan; kesimpulan yang benar ialah $-x>-y$. Perbaiki jawaban dengan mencatat perubahan arah akibat pengali negatif. Misalnya, untuk $x=1$ dan $y=2$, berlaku $1<2$, tetapi $-1<-2$ salah.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini memberikan kriteria pemeriksaan mutu penulisan dan kebenaran langkah dalam bukti pendek. Rubrik tidak menggantikan pembelajaran metode pembuktian pada Buku 15–19 atau materi logika proposisional dan predikat di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Rubrik merangkum keterampilan dari subbab A–E, termasuk penggunaan definisi, notasi, urutan langkah, dan alasan. Rubrik yang sama dapat dipakai dalam telaah sejawat untuk menilai bukti pendek secara terarah. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–8; Chartrand et al. (2018), Mathematical Proofs, Bab 3–4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama ialah menilai bukti hanya dari kebenaran kesimpulan; periksa pula apakah setiap langkah didukung alasan yang sah. Kesalahan kedua ialah memberi komentar seperti “kurang jelas” tanpa sasaran; tunjuk bagian yang perlu dilengkapi, misalnya variabel bilangan bulat yang belum dinyatakan.</p>

<p><strong>Catatan:</strong> Sediakan ruang bagi pembaca untuk menuliskan bukti atau baris yang perlu diperbaiki, bukan hanya memberi tanda centang.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Soal Cerita Menyusun Argumen Tertulis</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca mengubah informasi dalam cerita menjadi pernyataan matematis, lalu menuliskan hubungan antarinformasi hingga mencapai kesimpulan yang dapat diperiksa. Perhatian khusus diberikan pada relevansi data, asumsi yang digunakan, satuan, dan penyampaian kesimpulan dalam konteks soal.</p>

<details>
<summary><h3>A. Menerjemahkan klaim cerita menjadi pernyataan matematis</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi klaim utama dan menyatakannya menggunakan variabel, relasi, atau persamaan yang sesuai. Pembaca juga dapat menjelaskan arti setiap simbol berdasarkan konteks cerita.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Membedakan informasi yang diberikan dari hal yang diminta untuk dibuktikan atau ditentukan.</li>
  <li>Memilih variabel yang mewakili besaran dalam cerita dan menyertakan satuannya jika relevan.</li>
  <li>Mengubah kata seperti “dua kali”, “selisih”, dan “jumlah” menjadi relasi matematis yang tepat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Penerjemahan klaim adalah pemetaan informasi dalam bahasa sehari-hari ke pernyataan matematis yang mempertahankan makna konteks. Jika $x$ dan $y$ menyatakan dua besaran, frasa “$x$ lebih besar $k$ daripada $y$” diterjemahkan menjadi $x=y+k$, sedangkan “$x$ dua kali $y$” diterjemahkan menjadi $x=2y$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan besaran yang terlibat dan nyatakan dengan simbol. 2) Catat arti serta satuan setiap simbol. 3) Tandai kata relasional dalam cerita, lalu tulis persamaan atau pertidaksamaan yang menyatakan relasi tersebut. 4) Baca kembali pernyataan simbolik dalam kalimat biasa untuk memeriksa kesesuaian makna.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Sebuah toko menjual buku tulis seharga Rp4.000 per buah dan pensil seharga Rp2.000 per buah. Rani membeli 3 buku tulis dan beberapa pensil, lalu membayar Rp18.000 tanpa biaya lain. Misalkan $p$ adalah banyak pensil yang dibeli. Biaya buku tulis adalah $3(4.000)=12.000$ rupiah dan biaya pensil adalah $2.000p$ rupiah. Klaim bahwa total pembayaran Rp18.000 diterjemahkan menjadi $12.000+2.000p=18.000$. Setelah membagi kedua ruas dengan 2.000, diperoleh $6+p=9$, sehingga $p=3$. Arti $p$ tetap “banyak pensil”, bukan harga pensil.</li>
  <li><strong>Latihan 1:</strong> Sebuah pita sepanjang 50 cm dipotong menjadi dua bagian. Bagian pertama 8 cm lebih panjang daripada bagian kedua. Jika panjang bagian kedua adalah $x$ cm, tuliskan persamaan untuk panjang bagian pertama dan persamaan jumlah panjang kedua bagian. <strong>Kunci:</strong> Panjang bagian pertama adalah $x+8$ cm. Persamaan jumlah panjangnya adalah $x+(x+8)=50$.</li>
  <li><strong>Latihan 2:</strong> Umur Dita 4 tahun lebih muda daripada umur Sari. Jika umur Sari adalah $s$ tahun, nyatakan umur Dita. <strong>Kunci:</strong> Umur Dita adalah $s-4$ tahun. Ungkapan tersebut sesuai dengan “4 tahun lebih muda”, bukan $4-s$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penerjemahan klaim cerita menjadi relasi matematis dan penetapan arti simbol. Pembahasan logika proposisional dan predikat berada dalam Rumpun 01–02, sedangkan teknik pembuktian langsung atau kontraposisi dibahas dalam Buku 15, kontradiksi dalam Buku 16, contoh penyangkal, kasus, dan konstruktif dalam Buku 17, serta induksi dalam Buku 18–19.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar bagi Subbab B, yang memilah data dan asumsi sebelum argumen disusun. Ketepatan terjemahan juga mendukung pembelajaran notasi dan penulisan bukti dalam buku-buku lain di Rumpun 03. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–4; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7–1.8.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat keliru menerjemahkan “8 lebih panjang daripada $x$” sebagai $8-x$; bentuk yang tepat adalah $x+8$. Pembaca juga dapat memakai simbol tanpa menjelaskan artinya; perbaikannya adalah menambahkan keterangan seperti “misalkan $x$ menyatakan panjang bagian kedua dalam sentimeter.”</p>

<p><strong>Catatan:</strong> Pastikan setiap contoh menjelaskan arti variabel sebelum persamaan digunakan.</p>

</details>

<details>
<summary><h3>B. Menentukan data relevan dan memisahkan asumsi tersembunyi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengelompokkan informasi cerita sebagai data relevan, data yang tidak diperlukan, atau asumsi tambahan. Pembaca dapat menyatakan asumsi yang dibutuhkan agar hubungan matematis yang digunakan sah dalam konteks soal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memeriksa apakah setiap data mendukung perhitungan atau klaim yang dituju.</li>
  <li>Mengungkap asumsi seperti harga tetap, tidak ada biaya tambahan, atau besaran yang harus berupa bilangan bulat.</li>
  <li>Membedakan informasi yang tertulis jelas dari kondisi yang harus dinyatakan sebelum argumen dibuat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Data relevan adalah informasi yang diperlukan untuk menghubungkan kondisi dalam cerita dengan kesimpulan yang dituju. Asumsi adalah kondisi yang diterima untuk menyusun argumen dan ditulis, misalnya, sebagai $a>0$ atau $n\in\mathbb{Z}_{\ge 0}$; asumsi tersebut tidak boleh disamarkan sebagai fakta yang telah diberikan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Tuliskan kesimpulan yang hendak dicapai. 2) Tandai data yang diperlukan untuk memperoleh kesimpulan itu. 3) Periksa syarat yang membuat operasi atau model berlaku, seperti jumlah barang berupa bilangan bulat. 4) Nyatakan setiap syarat tambahan sebagai asumsi, lalu pastikan tidak ada kesimpulan yang bergantung pada data yang tidak tersedia.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Sebuah bus menempuh jarak 180 km dengan kecepatan tetap 60 km/jam. Waktu tempuh dihitung melalui $t=\frac{d}{v}=\frac{180\text{ km}}{60\text{ km/jam}}=3\text{ jam}$. Data jarak dan kecepatan relevan untuk menghitung waktu. Kata “kecepatan tetap” mendukung penggunaan rumus tersebut untuk seluruh perjalanan. Informasi tentang warna bus, jika ada, tidak memengaruhi perhitungan. Kesimpulan 3 jam berlaku dalam model soal dan tidak memasukkan waktu berhenti.</li>
  <li><strong>Latihan 1:</strong> Harga satu tiket dewasa Rp25.000. Empat orang dewasa membeli tiket dengan harga tersebut dan tidak ada biaya tambahan. Tentukan data relevan serta asumsi yang dinyatakan. <strong>Kunci:</strong> Data relevannya adalah harga satu tiket Rp25.000 dan jumlah pembeli empat orang dewasa. Asumsinya adalah setiap orang membeli satu tiket, harga setiap tiket sama, dan tidak ada biaya tambahan. Total biaya adalah $4(25.000)=100.000$ rupiah.</li>
  <li><strong>Latihan 2:</strong> Sebuah tangki berisi 12 liter air. Air ditambahkan dengan laju 3 liter per menit selama 5 menit. Tentukan volume akhir jika tidak ada air yang keluar. <strong>Kunci:</strong> Data relevan adalah volume awal 12 liter, laju penambahan 3 liter per menit, dan waktu 5 menit. Asumsi eksplisitnya adalah tidak ada air yang keluar dan laju penambahan tetap. Volume akhir adalah $12+(3)(5)=27$ liter.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemilahan data dan pengungkapan asumsi dalam soal cerita, bukan teknik pembuktian khusus. Strategi pembuktian langsung atau kontraposisi, kontradiksi, contoh penyangkal, pembuktian kasus atau konstruktif, serta induksi masing-masing termasuk Buku 15–19; perangkat formal logika proposisional dan predikat termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab B menggunakan pernyataan yang telah diterjemahkan dalam Subbab A dan menyiapkan premis yang akan dirangkai pada Subbab C. Pemisahan data dan asumsi juga membantu penulis menyajikan bukti dengan alasan yang dapat ditelusuri dalam Rumpun 03. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–4; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7–1.8.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menganggap “tidak ada biaya tambahan” tanpa memeriksa apakah soal menyebutkannya; perbaikannya adalah menandai hal itu sebagai asumsi atau membatasi kesimpulan pada model yang diberikan. Pembaca juga dapat memasukkan semua rincian cerita ke perhitungan; gunakan hanya data yang berhubungan dengan besaran yang dituju.</p>

<p><strong>Catatan:</strong> Tandai asumsi yang tidak dinyatakan langsung agar pembaca dapat membedakannya dari data eksplisit.</p>

</details>

<details>
<summary><h3>C. Menyusun langkah deduksi dari informasi cerita ke kesimpulan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun argumen tertulis dalam urutan yang menghubungkan data, model matematis, dan kesimpulan. Setiap langkah harus disertai alasan yang menunjukkan asal pernyataan tersebut.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menyusun langkah dari informasi yang diketahui menuju besaran atau klaim yang diminta.</li>
  <li>Menyebutkan alasan untuk setiap perubahan persamaan, substitusi, atau operasi hitung.</li>
  <li>Memeriksa apakah kesimpulan benar-benar mengikuti data dan asumsi yang telah dinyatakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Deduksi dalam argumen tertulis adalah rangkaian pernyataan yang setiap langkahnya didukung oleh data, definisi, relasi yang telah ditetapkan, atau aturan operasi yang sah. Jika $x$ menyatakan banyak benda yang dibeli dan setiap benda berharga $c$, biaya total dinyatakan dengan $T=cx$, dengan $c$ sebagai harga per benda dan $T$ sebagai biaya total.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis data dan asumsi. 2) Tetapkan simbol serta satuannya. 3) Tulis relasi yang mewakili situasi. 4) Lakukan operasi atau substitusi satu per satu dan sebutkan alasannya. 5) Nyatakan hasil yang diperoleh dan kaitkan kembali dengan pertanyaan. Contoh rantai hitung: dari $T=cx$ dan $T=24.000$, jika $c=3.000$, diperoleh $24.000=3.000x$ karena substitusi nilai $T$ dan $c$; membagi kedua ruas dengan $3.000$ memberi $x=8$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Sebuah kelompok menyewa ruangan dengan biaya tetap Rp40.000 dan membayar Rp10.000 untuk setiap peserta. Total biaya adalah Rp130.000. Misalkan $n$ menyatakan banyak peserta. Biaya total memenuhi $40.000+10.000n=130.000$, sebab biaya total terdiri atas biaya tetap dan biaya per peserta. Mengurangi kedua ruas dengan 40.000 menghasilkan $10.000n=90.000$. Membagi kedua ruas dengan 10.000 menghasilkan $n=9$. Karena $n$ menyatakan banyak peserta, kelompok tersebut memiliki 9 peserta.</li>
  <li><strong>Latihan 1:</strong> Sebuah persegi panjang memiliki keliling 30 cm. Panjangnya 9 cm dan lebarnya $w$ cm. Susun argumen untuk menentukan lebarnya. <strong>Kunci:</strong> Keliling persegi panjang memenuhi $2(p+w)=30$, dengan $p=9$ cm. Substitusi memberi $2(9+w)=30$. Membagi kedua ruas dengan 2 menghasilkan $9+w=15$. Mengurangi kedua ruas dengan 9 menghasilkan $w=6$ cm.</li>
  <li><strong>Latihan 2:</strong> Sebuah wadah berisi 5 liter air. Air dituang ke dalamnya dengan laju tetap 2 liter per menit selama $t$ menit. Setelah itu volume air menjadi 17 liter. Tentukan $t$ dan tuliskan alasan tiap langkah. <strong>Kunci:</strong> Volume akhir memenuhi $5+2t=17$ karena volume akhir adalah volume awal ditambah air yang masuk. Mengurangi kedua ruas dengan 5 memberi $2t=12$. Membagi kedua ruas dengan 2 memberi $t=6$ menit.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada urutan deduksi dan alasan untuk langkah dalam argumen cerita. Ia tidak mengajarkan strategi khusus pembuktian langsung atau kontraposisi dari Buku 15, kontradiksi dari Buku 16, contoh penyangkal, kasus, dan konstruktif dari Buku 17, induksi dari Buku 18–19, atau teori logika Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab C menggunakan data dan asumsi yang telah dipilah pada Subbab B. Setelah langkah deduksi tersusun, Subbab D memeriksa konsistensi satuan dan tafsir hasil sebelum kesimpulan dirumuskan untuk konteks soal. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–4; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7–1.8.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat melompat dari $40.000+10.000n=130.000$ langsung ke $n=9$ tanpa menunjukkan operasi; perbaikannya adalah menuliskan pengurangan dan pembagian pada kedua ruas. Kesalahan lain adalah memakai relasi tanpa menjelaskan asalnya; sebutkan, misalnya, bahwa total biaya merupakan biaya tetap ditambah biaya tiap peserta.</p>

<p><strong>Catatan:</strong> Minta penulis menambahkan alasan singkat di samping setiap transformasi penting, bukan hanya menampilkan hasil akhir.</p>

</details>

<details>
<summary><h3>D. Memverifikasi konsistensi satuan dan tafsir akhir</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa apakah operasi dalam argumen menghasilkan satuan yang sesuai dan apakah hasil hitung masuk akal berdasarkan konteks. Pembaca juga dapat mengenali hasil numerik yang perlu ditafsirkan dengan batasan tambahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memeriksa kesesuaian satuan pada penjumlahan, pengurangan, perkalian, dan pembagian.</li>
  <li>Menggunakan satuan laju, seperti kilometer per jam, untuk menafsirkan hasil perhitungan.</li>
  <li>Memeriksa apakah hasil seperti banyak benda atau durasi sesuai dengan ketentuan soal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Konsistensi satuan berarti setiap persamaan menghubungkan besaran dengan satuan yang sepadan. Contohnya, jarak dibagi kecepatan menghasilkan waktu: $\frac{\text{km}}{\text{km/jam}}=\text{jam}$. Untuk besaran sejenis, penjumlahan seperti $3\text{ m}+40\text{ cm}$ harus dilakukan setelah satuan disamakan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Tuliskan satuan pada setiap besaran. 2) Samakan satuan sebelum menjumlahkan atau mengurangkan besaran sejenis. 3) Lakukan operasi dan periksa satuan hasilnya. 4) Bandingkan hasil dengan konteks, termasuk batas seperti bilangan bulat untuk jumlah benda atau waktu yang tidak negatif.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Sebuah perjalanan menempuh 150 km dengan kecepatan rata-rata 50 km/jam. Waktu tempuhnya adalah $t=\frac{150\text{ km}}{50\text{ km/jam}}=3\text{ jam}$, sebab pembagian satuan km dengan km/jam menghasilkan jam. Hasil 3 jam sesuai dengan besaran yang dicari. Perhitungan ini menyatakan waktu perjalanan berdasarkan kecepatan rata-rata yang diberikan, bukan waktu termasuk istirahat kecuali istirahat telah dimasukkan ke dalam data.</li>
  <li><strong>Latihan 1:</strong> Seseorang berjalan 1,2 km, lalu 350 m. Tentukan jarak total dalam meter. <strong>Kunci:</strong> $1{,}2\text{ km}=1.200\text{ m}$. Jadi jarak total adalah $1.200\text{ m}+350\text{ m}=1.550\text{ m}$.</li>
  <li><strong>Latihan 2:</strong> Sebuah mesin menghasilkan 240 botol dalam 6 menit. Tentukan laju produksi dalam botol per menit dan banyak botol yang dihasilkan dalam 10 menit jika lajunya tetap. <strong>Kunci:</strong> Laju produksi adalah $\frac{240\text{ botol}}{6\text{ menit}}=40\text{ botol/menit}$. Dalam 10 menit, mesin menghasilkan $(40\text{ botol/menit})(10\text{ menit})=400\text{ botol}$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemeriksaan dimensi, satuan, dan kecocokan hasil dengan konteks cerita. Pemilihan strategi pembuktian tetap berada pada Buku 15–19 sesuai jenisnya, sedangkan logika proposisional dan predikat dibahas dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab D memeriksa hasil yang diperoleh melalui deduksi pada Subbab C. Pemeriksaan ini menyiapkan Subbab E, yang menyatakan hasil secara jelas dalam kalimat sesuai konteks awal. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–4; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7–1.8.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat menjumlahkan $1{,}2$ km dan 350 m seolah-olah satuannya sama; ubah salah satunya sebelum menjumlahkan. Pembaca juga dapat menafsirkan hasil 3 jam sebagai waktu keseluruhan kegiatan meskipun data hanya menyebut waktu perjalanan; batasi tafsir pada besaran yang benar-benar dimodelkan.</p>

<p><strong>Catatan:</strong> Pertahankan satuan pada baris perhitungan agar pembaca dapat memeriksa makna setiap hasil antara.</p>

</details>

<details>
<summary><h3>E. Menuliskan kesimpulan kembali dalam kalimat konteks</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah hasil simbolik menjadi kalimat yang menjawab pertanyaan cerita secara langsung. Kesimpulan harus menyebutkan besaran, nilai, satuan, dan batas tafsir yang diperlukan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menghubungkan hasil variabel dengan arti variabel yang telah ditetapkan.</li>
  <li>Menyertakan satuan dan merespons pertanyaan yang diajukan, bukan hanya menyalin nilai simbol.</li>
  <li>Menyatakan batas kesimpulan jika hasil berlaku dengan asumsi tertentu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kesimpulan kontekstual adalah kalimat yang menyatakan hasil matematis beserta arti hasil tersebut dalam situasi soal. Jika $t=6$ dan $t$ didefinisikan sebagai waktu dalam menit, kesimpulan yang sesuai adalah “Waktu yang diperlukan adalah 6 menit,” bukan sekadar “$t=6$.”</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Baca kembali definisi variabel. 2) Ganti simbol hasil dengan besaran yang diwakilinya. 3) Tambahkan satuan dan objek yang dimaksud. 4) Pastikan kalimat menjawab pertanyaan dan tidak menyatakan lebih dari yang didukung oleh data serta asumsi.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Sebuah paket berisi 5 kg beras. Setelah 3 kg beras digunakan, massa beras yang tersisa dimisalkan $r$ kg. Persamaannya adalah $r=5-3=2$, karena massa sisa sama dengan massa awal dikurangi massa yang digunakan. Karena $r$ menyatakan massa beras yang tersisa, kesimpulan kontekstualnya adalah “Massa beras yang tersisa dalam paket adalah 2 kg.” Kalimat tersebut menyebutkan objek, nilai, dan satuan.</li>
  <li><strong>Latihan 1:</strong> Diketahui $q=12$, dengan $q$ menyatakan banyak kotak yang diperlukan untuk mengemas seluruh 48 benda jika setiap kotak menampung 4 benda. Tuliskan kesimpulan dalam konteks. <strong>Kunci:</strong> “Diperlukan 12 kotak untuk mengemas 48 benda dengan kapasitas 4 benda per kotak.”</li>
  <li><strong>Latihan 2:</strong> Diketahui $d=7{,}5$, dengan $d$ menyatakan jarak dalam kilometer yang ditempuh seorang pelari dalam satu sesi latihan. Tuliskan kesimpulan kontekstual yang tepat. <strong>Kunci:</strong> “Pelari tersebut menempuh jarak 7,5 km dalam satu sesi latihan.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas perumusan kesimpulan cerita setelah argumen matematis disusun dan diperiksa. Subbab ini tidak mengajarkan metode pembuktian khusus dalam Buku 15–19 maupun sistem logika proposisional dan predikat dalam Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab E menutup rangkaian kerja dari penerjemahan klaim pada Subbab A, pemilahan data dan asumsi pada Subbab B, penyusunan deduksi pada Subbab C, hingga pemeriksaan satuan pada Subbab D. Kemampuan ini menunjang pembacaan, penulisan, dan penelaahan bukti matematis pada bagian lain dalam Rumpun 03. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–4; Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7–1.8.</p>

<h4>Kesalahan umum</h4>
<p>Pembaca dapat berhenti pada “$q=12$” tanpa menjelaskan arti $q$; tambahkan bahwa yang dicari adalah banyak kotak. Pembaca juga dapat menuliskan satuan yang tidak cocok dengan variabel; cocokkan kesimpulan dengan definisi variabel dan satuan yang digunakan dalam soal.</p>

<p><strong>Catatan:</strong> Akhiri setiap penyelesaian dengan kalimat yang menjawab pertanyaan cerita secara eksplisit.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Menilai Pekerjaan Teman</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca menelaah bukti sederhana dengan memeriksa ketepatan alasan, urutan langkah, dan kejelasan notasi. Hasil telaah diarahkan menjadi umpan balik yang spesifik serta versi revisi yang menjawab setiap catatan.</p>

  <details>
  <summary><h3>A. Protokol telaah sejawat pada lembar bukti sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca dapat menerapkan urutan pemeriksaan yang konsisten pada sebuah bukti satu paragraf. Pembaca juga dapat mencatat apakah setiap langkah memiliki alasan yang mendukung kesimpulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa kesesuaian antara pernyataan yang hendak dibuktikan dan kesimpulan pada akhir bukti.</li>
    <li>Menandai penggunaan definisi, hipotesis, dan hasil matematika yang menjadi alasan tiap langkah.</li>
    <li>Mencatat pertanyaan telaah pada lokasi teks yang tepat, bukan hanya memberi penilaian umum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Telaah sejawat adalah pemeriksaan naskah bukti oleh pembaca lain untuk menilai apakah setiap pernyataan didukung oleh hipotesis, definisi, atau hasil yang telah dibenarkan. Untuk bukti klaim berbentuk implikasi $P \Rightarrow Q$, penelaah memeriksa bahwa bukti menggunakan asumsi $P$ dan memberikan alasan yang cukup untuk memperoleh $Q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prosedur berikut: 1. Salin klaim yang hendak dibuktikan dan identifikasi hipotesis serta kesimpulannya. 2. Baca bukti per baris, lalu tandai alasan yang mendukung setiap pernyataan baru. 3. Periksa penggunaan definisi dan ketepatan notasi. 4. Cocokkan baris terakhir dengan kesimpulan yang diminta. 5. Catat masalah beserta lokasi dan pertanyaan atau saran perbaikannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Telaah bukti klaim: jika $n$ bilangan bulat genap, maka $n^2$ genap. Naskah: “Karena $n$ genap, terdapat $k \in \mathbb{Z}$ sehingga $n=2k$. Maka $n^2=(2k)^2=2(2k^2)$. Karena $2k^2$ bilangan bulat, definisi bilangan genap memberi bahwa $n^2$ genap.” Langkah pertama menyatakan hipotesis dalam bentuk definisi genap. Langkah kedua menghitung kuadrat dan menulisnya sebagai dua kali bilangan bulat. Langkah terakhir menggunakan definisi genap dan mencapai kesimpulan yang diminta. Telaah: bukti lengkap; penelaah dapat menyarankan agar naskah menyebutkan secara eksplisit bahwa $2k^2 \in \mathbb{Z}$ karena $k \in \mathbb{Z}$.</li>
    <li><strong>Latihan 1:</strong> Telaah naskah untuk klaim “Jika $a$ dan $b$ bilangan bulat ganjil, maka $a+b$ genap”: “Tuliskan $a=2r+1$ dan $b=2s+1$, dengan $r,s \in \mathbb{Z}$. Jadi, $a+b=2(r+s+1)$, sehingga $a+b$ genap.” Apakah bukti lengkap? <strong>Kunci:</strong> Ya. Dari $r,s \in \mathbb{Z}$ diperoleh $r+s+1 \in \mathbb{Z}$, sehingga $a+b$ merupakan dua kali bilangan bulat dan genap menurut definisi. Satu saran penyuntingan yang tepat ialah menuliskan alasan bahwa $r+s+1$ bilangan bulat.</li>
    <li><strong>Latihan 2:</strong> Pada bukti klaim “Jika $x&gt;2$, maka $x^2&gt;4$”, penulis menulis: “$x&gt;2$, jadi $x^2&gt;4$.” Tuliskan catatan telaah yang menunjukkan apa yang perlu diperiksa. <strong>Kunci:</strong> Catatan: “Baris ini belum memberi alasan yang cukup. Nyatakan bahwa $x&gt;2$ mengakibatkan $x&gt;0$, lalu gunakan bahwa mengalikan kedua ruas pertidaksamaan $x&gt;2$ dengan bilangan positif $x$ mempertahankan arah pertidaksamaan, sehingga $x^2&gt;2x$. Karena $x&gt;2$, diperoleh $2x&gt;4$, maka $x^2&gt;4$.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tata cara membaca dan mencatat telaah atas bukti yang sudah ditulis, bukan mengajarkan metode pembuktian baru. Pemilihan metode pembuktian langsung atau kontraposisi dibahas dalam Buku 15, kontradiksi dalam Buku 16, contoh penyangkal, kasus, dan konstruktif dalam Buku 17, induksi dalam Buku 18–19, sedangkan logika proposisional dan predikat termasuk Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Protokol ini menjadi dasar untuk membedakan tingkat kesalahan pada subbab B dan menemukan lokasi penyimpangan pada subbab C. Protokol yang sama dipakai untuk menyusun umpan balik pada subbab D dan memeriksa revisi pada subbab E, serta melengkapi pembahasan bahasa bukti dalam rumpun 03. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Penelaah kadang memberi komentar “bukti kurang jelas” tanpa menunjukkan lokasinya; perbaikannya ialah mengutip baris dan menyebut alasan yang belum diberikan. Penelaah juga dapat menganggap setiap baris yang benar secara numerik otomatis cukup; perbaikannya ialah memeriksa apakah baris itu menjawab klaim umum untuk semua objek yang memenuhi hipotesis.</p>

  <p><strong>Catatan:</strong> Sertakan pada tata letak lembar bukti ruang khusus untuk lokasi masalah, jenis catatan, dan saran tindak lanjut.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan kesalahan ketik minor dari cacat logika fatal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengelompokkan catatan telaah sebagai kesalahan penyajian minor atau cacat penalaran yang menghalangi kesimpulan. Pembaca dapat menjelaskan dampak masing-masing masalah terhadap keabsahan bukti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai apakah koreksi kesalahan ketik mengubah makna matematis pernyataan.</li>
    <li>Mengenali klaim yang tidak mengikuti hipotesis atau tidak didukung oleh alasan yang sah.</li>
    <li>Membedakan masalah yang dapat diperbaiki dengan penyuntingan dari masalah yang memerlukan langkah penalaran baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan minor adalah kekeliruan penyajian yang dapat diperbaiki tanpa mengubah rangkaian penalaran yang diperlukan, misalnya salah eja pada kata yang maknanya tetap jelas. Cacat logika fatal adalah kesalahan yang membuat kesimpulan tidak didukung oleh hipotesis dan langkah yang tertulis. Istilah “fatal” di sini menyatakan bahwa bukti dalam bentuk sekarang belum sah, bukan bahwa klaim yang hendak dibuktikan pasti salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap masalah, tanyakan: 1. Apakah maksud matematis masih dapat ditentukan? 2. Jika salah ketik diperbaiki, apakah alasan dan kesimpulan tetap sah? 3. Jika suatu langkah dihapus, apakah ada kesenjangan antara pernyataan sebelumnya dan sesudahnya? Catat sebagai minor bila hanya penyajian yang terganggu; catat sebagai cacat logika bila validitas atau kelengkapan penalaran terganggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Dalam bukti bahwa jumlah dua bilangan genap adalah genap, penulis menyatakan $a=2r$ dan $b=2s$ untuk $r,s \in \mathbb{Z}$, lalu menulis $a+b=2(r+s)$. Pada salinan naskah, kata “bilangan” salah ketik menjadi “bilanga”, tetapi persamaan dan alasan tetap jelas. Ini kesalahan minor karena koreksi ejaan tidak mengubah bukti. Sebaliknya, jika penulis menyimpulkan $a+b$ genap tanpa menunjukkan bahwa $r+s$ bilangan bulat, bukti memerlukan penjelasan tentang penutupan bilangan bulat terhadap penjumlahan. Catatan kedua menyasar kelengkapan alasan, bukan ejaan.</li>
    <li><strong>Latihan 1:</strong> Penulis membuktikan “Jika $m$ kelipatan 5, maka $m^2$ kelipatan 5” dengan $m=5k$, sehingga $m^2=5(5k^2)$. Baris terakhir salah ketik menyebut “$m^2$ kelipatan 6”. Klasifikasikan masalah. <strong>Kunci:</strong> Ini bukan sekadar salah ketik yang dapat dibiarkan karena angka 6 mengubah kesimpulan matematis dan membuatnya tidak mengikuti bukti. Jika klaim awal dan baris-baris sebelumnya memang menyatakan kelipatan 5, angka 6 pada baris terakhir harus dikoreksi menjadi 5; penelaah perlu meminta koreksi eksplisit karena teks yang ada menyimpulkan pernyataan berbeda.</li>
    <li><strong>Latihan 2:</strong> Untuk membuktikan bahwa hasil kali dua bilangan bulat genap adalah genap, penulis menulis $a=2r$, $b=2s$, lalu menyatakan $ab=2(r+s)$. Klasifikasikan masalah dan berikan perbaikan. <strong>Kunci:</strong> Ini cacat logika, bukan salah ketik, sebab persamaan itu umumnya salah. Perbaikan: $ab=(2r)(2s)=4rs=2(2rs)$. Karena $2rs \in \mathbb{Z}$, definisi bilangan genap memberikan bahwa $ab$ genap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengelompokkan masalah dalam naskah dan menilai akibatnya bagi bukti; subbab ini tidak membahas metode untuk mengganti seluruh strategi pembuktian. Metode langsung dan kontraposisi milik Buku 15, kontradiksi milik Buku 16, contoh penyangkal, kasus, dan konstruktif milik Buku 17, induksi milik Buku 18–19, dan logika proposisional serta predikat milik Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Klasifikasi masalah membantu penelaah memutuskan catatan mana yang perlu ditangani terlebih dahulu sebelum mencari baris penyimpangan pada subbab C. Hasil klasifikasi juga menentukan tingkat perbaikan yang diminta dalam umpan balik subbab D dan revisi subbab E, sejalan dengan fokus penulisan bukti dalam rumpun 03. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menganggap typo pada angka sebagai masalah kosmetik; perbaikannya ialah memeriksa apakah angka itu mengubah pernyataan matematis. Sebaliknya, pembaca dapat menyebut kurangnya satu alasan kecil sebagai bukti pasti salah; perbaikannya ialah membedakan klaim yang keliru dari argumen yang belum lengkap tetapi mungkin dapat dilengkapi.</p>

  <p><strong>Catatan:</strong> Gunakan contoh yang memperlihatkan dampak kesalahan terhadap makna, bukan hanya daftar kesalahan ejaan.</p>

  </details>

  <details>
  <summary><h3>C. Menandai baris pertama tempat penalaran mulai menyimpang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menemukan pernyataan pertama yang tidak didukung oleh baris sebelumnya atau oleh alasan yang dicantumkan. Pembaca dapat membedakan lokasi awal kesalahan dari kesimpulan keliru yang muncul kemudian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca urutan argumen dari hipotesis menuju kesimpulan tanpa melompat langsung ke baris terakhir.</li>
    <li>Menguji setiap persamaan dan implikasi menggunakan definisi serta syarat yang tersedia.</li>
    <li>Menandai baris pertama yang tidak berlaku, lalu menjelaskan mengapa baris sesudahnya terdampak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris pertama penyimpangan adalah pernyataan paling awal dalam suatu urutan bukti yang tidak mengikuti hipotesis, definisi, atau baris sebelumnya sebagaimana ditulis. Jika baris-baris dinomori $L_1,L_2,\ldots,L_n$, lokasi penyimpangan ialah indeks terkecil $i$ sehingga $L_i$ tidak memiliki dukungan yang sah dari informasi yang tersedia sebelum atau pada $L_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca klaim dan hipotesis terlebih dahulu. 2. Periksa $L_1$, lalu lanjutkan berurutan. 3. Untuk setiap baris baru, catat sumbernya: hipotesis, definisi, hasil sebelumnya, atau aturan aljabar yang sah. 4. Berhenti pada baris pertama yang gagal memenuhi pemeriksaan itu. 5. Nyatakan alasan kegagalannya tanpa menganggap semua baris berikutnya pasti salah secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Telaah naskah berikut untuk klaim “Jika $x&gt;2$, maka $x^2&gt;4$”: (1) $x&gt;2$. (2) Karena $x&gt;2$, maka $x$ positif. (3) Mengalikan $x&gt;2$ dengan $x$ positif memberi $x^2&gt;2x$. (4) Karena $x&gt;2$, maka $2x&gt;4$. (5) Maka $x^2&gt;4$. Semua baris didukung: baris (2) mengikuti dari $x&gt;2$; baris (3) menggunakan perkalian dengan bilangan positif; baris (4) mengalikan $x&gt;2$ dengan 2; dan baris (5) menggunakan transitivitas. Tidak ada baris penyimpangan. Jika penulis mengganti baris (3) dengan “mengalikan dengan $x$ mempertahankan pertidaksamaan” tanpa menyatakan bahwa $x$ positif, penelaah perlu meminta alasan itu; baris tersebut adalah lokasi pertama alasan penting belum dinyatakan.</li>
    <li><strong>Latihan 1:</strong> Temukan baris pertama yang salah dalam naskah: (1) $a=2r+1$ dan $b=2s+1$, dengan $r,s \in \mathbb{Z}$. (2) $a+b=2r+2s+2$. (3) $a+b=2(r+s)+1$. (4) Maka $a+b$ ganjil. <strong>Kunci:</strong> Baris (1) benar menurut definisi bilangan ganjil. Baris (2) benar dengan menjumlahkan kedua bentuk. Baris (3) salah karena $2r+2s+2=2(r+s+1)$, bukan $2(r+s)+1$. Jadi baris pertama yang menyimpang ialah (3), dan baris (4) tidak dapat disimpulkan dari perhitungan yang benar.</li>
    <li><strong>Latihan 2:</strong> Temukan baris pertama yang tidak didukung dalam naskah: (1) $u$ dan $v$ bilangan bulat. (2) $u+v$ bilangan bulat. (3) $2(u+v)$ bilangan ganjil. <strong>Kunci:</strong> Baris (1) menyatakan hipotesis. Baris (2) benar karena bilangan bulat tertutup terhadap penjumlahan. Baris (3) adalah baris pertama yang tidak didukung; bilangan berbentuk $2z$ dengan $z \in \mathbb{Z}$ justru genap menurut definisi, bukan ganjil. Jika penulis bermaksud menyatakan genap, baris (3) perlu diganti.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas diagnosis berurutan pada teks bukti dan tidak memperluasnya menjadi pembahasan metode pembuktian. Pembuktian langsung dan kontraposisi dibahas pada Buku 15, kontradiksi pada Buku 16, contoh penyangkal, kasus, dan konstruktif pada Buku 17, induksi matematis pada Buku 18–19, serta logika proposisional dan predikat pada Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan baris demi baris menerapkan protokol subbab A dan memakai pembedaan tingkat kesalahan dari subbab B. Lokasi penyimpangan yang ditemukan menjadi bahan umpan balik spesifik pada subbab D dan daftar pemeriksaan revisi pada subbab E, dalam kerangka penulisan bukti rumpun 03. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Penelaah sering menunjuk kesimpulan terakhir yang salah, padahal penyimpangan pertama terjadi pada baris sebelumnya; perbaikannya ialah memeriksa urutan dari awal. Penelaah juga dapat menandai suatu baris yang benar tetapi belum dijelaskan; perbaikannya ialah menulis catatan bahwa alasan perlu dinyatakan, bukan menyebut persamaannya salah.</p>

  <p><strong>Catatan:</strong> Sajikan naskah latihan dengan nomor baris agar lokasi penyimpangan dapat dirujuk secara tepat.</p>

  </details>

  <details>
  <summary><h3>D. Merumuskan umpan balik spesifik yang dapat ditindaklanjuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis umpan balik yang menyebut lokasi masalah, jenis masalah, dan tindakan revisi yang diperlukan. Pembaca dapat mengubah komentar umum menjadi pertanyaan atau saran yang membantu penulis memperbaiki bukti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merujuk pada baris, persamaan, atau kalimat tertentu agar penulis tahu bagian yang perlu ditinjau.</li>
    <li>Menyebutkan alasan matematis yang hilang atau aturan yang tidak dapat digunakan.</li>
    <li>Memisahkan kritik terhadap naskah dari penilaian terhadap kemampuan penulisnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Umpan balik yang dapat ditindaklanjuti adalah komentar yang mengidentifikasi lokasi dan masalah tertentu serta memberi petunjuk tentang langkah pemeriksaan atau perbaikan. Pola ringkasnya ialah “Pada bagian $L_i$, [masalah yang teramati]; periksa atau tambahkan [alasan atau pernyataan yang diperlukan].”</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun komentar dengan urutan: 1. Sebutkan lokasi spesifik. 2. Nyatakan masalah yang dapat diperiksa, misalnya definisi belum digunakan atau operasi belum dijustifikasi. 3. Tanyakan atau sarankan tindakan yang sesuai, tanpa menulis ulang seluruh bukti untuk penulis. 4. Jika bukti memiliki bagian yang sudah benar, sebutkan secara singkat bagian tersebut agar revisi dapat mempertahankannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Naskah untuk klaim “Jika $a$ dan $b$ genap, maka $a+b$ genap” menyatakan $a=2r$ dan $b=2s$, dengan $r,s \in \mathbb{Z}$, lalu langsung menulis “jadi $a+b$ genap”. Komentar umum “penjelasan kurang” tidak menunjukkan perbaikannya. Umpan balik yang dapat ditindaklanjuti: “Setelah menyatakan $a=2r$ dan $b=2s$, tambahkan perhitungan $a+b=2(r+s)$ dan jelaskan bahwa $r+s \in \mathbb{Z}$. Dengan begitu, definisi bilangan genap dapat diterapkan pada hasil penjumlahan.”</li>
    <li><strong>Latihan 1:</strong> Ubah komentar “baris ini salah” menjadi umpan balik spesifik untuk langkah $p^2=2(2q^2)$ setelah penulis menulis $p=2q$. <strong>Kunci:</strong> “Pada langkah $p^2=2(2q^2)$, hitung kembali kuadratnya: dari $p=2q$ diperoleh $p^2=(2q)^2=4q^2=2(2q^2)$. Persamaan akhirnya benar, tetapi tambahkan langkah perhitungan kuadrat agar alasan kesetaraan terlihat.”</li>
    <li><strong>Latihan 2:</strong> Naskah menyatakan “$x&gt;1$, maka $x^2&gt;x$” tanpa alasan. Tuliskan umpan balik yang bisa ditindaklanjuti. <strong>Kunci:</strong> “Pada langkah dari $x&gt;1$ ke $x^2&gt;x$, jelaskan bahwa $x&gt;1$ mengakibatkan $x&gt;0$, lalu kalikan pertidaksamaan $x&gt;1$ dengan $x$ yang positif. Hasilnya $x^2&gt;x$.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada cara menyampaikan hasil telaah secara jelas dan berguna, bukan menetapkan strategi pembuktian untuk setiap klaim. Metode langsung dan kontraposisi dibahas dalam Buku 15, kontradiksi dalam Buku 16, contoh penyangkal, kasus, dan konstruktif dalam Buku 17, induksi dalam Buku 18–19, serta logika proposisional dan predikat dalam Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Umpan balik menggunakan klasifikasi dari subbab B dan lokasi masalah dari subbab C. Komentar yang dihasilkan menjadi daftar tugas revisi pada subbab E dan mempertahankan kebiasaan memberi alasan yang jelas dalam penulisan bukti rumpun 03. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Komentar seperti “perjelas bukti” tidak menentukan tindakan; perbaikannya ialah menyebut langkah yang membutuhkan alasan dan alasan apa yang perlu ditambahkan. Komentar yang hanya memberi jawaban akhir juga kurang membantu; perbaikannya ialah mengarahkan penulis untuk memeriksa langkah tertentu dan mempertahankan bagian yang sudah benar.</p>

  <p><strong>Catatan:</strong> Contoh umpan balik sebaiknya menggunakan nada netral dan mengacu pada naskah, bukan pada pribadi penulis.</p>

  </details>

  <details>
  <summary><h3>E. Menulis versi revisi yang menutup semua catatan telaah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah catatan telaah menjadi revisi yang memperbaiki penalaran dan keterbacaan bukti. Pembaca dapat memeriksa bahwa setiap komentar telah dijawab tanpa mengubah klaim yang hendak dibuktikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencocokkan setiap catatan dengan perubahan tertentu pada naskah revisi.</li>
    <li>Menambahkan alasan yang hilang tanpa memasukkan kesimpulan yang tidak didukung.</li>
    <li>Membaca ulang versi akhir untuk memastikan hipotesis, notasi, dan kesimpulan tetap konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Revisi tertutup adalah versi naskah yang telah menanggapi setiap catatan telaah yang relevan, baik dengan perubahan teks maupun dengan alasan yang menjelaskan mengapa perubahan tidak diperlukan. Jika catatan telaah membentuk daftar $C=\{c_1,c_2,\ldots,c_n\}$, pemeriksaan revisi memastikan setiap $c_i$ memiliki tanggapan yang dapat ditemukan pada naskah atau pada keterangan respons.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Salin semua catatan ke daftar pemeriksaan. 2. Kelompokkan catatan menurut lokasi dan jenis masalah. 3. Revisi satu bagian pada satu waktu sambil mempertahankan langkah yang telah sah. 4. Cocokkan setiap catatan dengan bagian revisi yang menjawabnya. 5. Baca bukti dari awal sampai akhir dan verifikasi kembali definisi, persamaan, alasan, serta kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Klaim: jika $n$ bilangan bulat ganjil, maka $n^2$ ganjil. Naskah awal: “Karena $n$ ganjil, $n=2k+1$. Maka $n^2$ ganjil.” Catatan telaah meminta penulis menyebutkan bahwa $k$ bilangan bulat dan menunjukkan bentuk ganjil dari kuadratnya. Versi revisi: “Karena $n$ bilangan bulat ganjil, terdapat $k \in \mathbb{Z}$ sehingga $n=2k+1$. Maka
    $$
    n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1.
    $$
    Karena $k \in \mathbb{Z}$, bilangan $2k^2+2k$ juga bilangan bulat. Jadi, menurut definisi bilangan ganjil, $n^2$ ganjil.” Revisi menanggapi kedua catatan: nilai $k$ dinyatakan jelas dan kuadrat ditulis dalam bentuk dua kali bilangan bulat ditambah satu.</li>
    <li><strong>Latihan 1:</strong> Revisi naskah klaim “Jika $a$ dan $b$ bilangan bulat genap, maka $a+b$ genap” berdasarkan catatan: “Nyatakan bentuk $a$ dan $b$ menurut definisi dan jelaskan bilangan di dalam faktor 2.” <strong>Kunci:</strong> “Karena $a$ dan $b$ genap, terdapat $r,s \in \mathbb{Z}$ sehingga $a=2r$ dan $b=2s$. Maka $a+b=2r+2s=2(r+s)$. Karena $r+s \in \mathbb{Z}$, definisi bilangan genap menunjukkan bahwa $a+b$ genap.” Bentuk ini menjawab kedua bagian catatan.</li>
    <li><strong>Latihan 2:</strong> Revisi naskah klaim “Jika $m$ kelipatan 3, maka $m^2$ kelipatan 3” berdasarkan catatan: “Tunjukkan bentuk kelipatan 3 dan pastikan faktor pengalinya bilangan bulat.” <strong>Kunci:</strong> “Karena $m$ kelipatan 3, terdapat $k \in \mathbb{Z}$ sehingga $m=3k$. Maka $m^2=(3k)^2=9k^2=3(3k^2)$. Karena $k \in \mathbb{Z}$, diperoleh $3k^2 \in \mathbb{Z}$. Jadi, menurut definisi kelipatan 3, $m^2$ merupakan kelipatan 3.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyempurnaan teks dan pengecekan respons terhadap catatan telaah, bukan metode pembuktian baru. Pembuktian langsung dan kontraposisi termasuk Buku 15, kontradiksi Buku 16, contoh penyangkal, kasus, dan konstruktif Buku 17, induksi matematis Buku 18–19, sedangkan logika proposisional dan predikat termasuk Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Revisi menggunakan protokol subbab A, klasifikasi kesalahan subbab B, diagnosis baris subbab C, dan umpan balik subbab D. Tahap ini menutup siklus telaah sejawat dan menerapkan prinsip ketelitian bahasa serta penulisan bukti yang dibahas dalam rumpun 03. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 18; Chartrand et al. (2018), Mathematical Proofs, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Penulis kadang menambahkan kalimat tanpa memeriksa apakah catatan telaah benar-benar terjawab; perbaikannya ialah mencocokkan setiap catatan dengan perubahan tertentu. Penulis juga dapat mengubah notasi sehingga definisi yang dipakai tidak lagi jelas; perbaikannya ialah memeriksa ulang arti setiap variabel dan kesimpulan pada versi akhir.</p>

  <p><strong>Catatan:</strong> Sediakan tabel respons yang memasangkan setiap catatan penelaah dengan lokasi perubahan pada naskah revisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Menyeluruh: Menyunting Naskah Bukti</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menyunting draf bukti agar setiap simbol, alasan, dan transisi dapat diperiksa pembaca. Kajian berpusat pada naskah bukti singkat, dari diagnosis masalah hingga evaluasi akhir atas keabsahan dan keterbacaannya.</p>

<details>
<summary><h3>A. Mendiagnosis draf bukti multi-langkah yang berantakan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat menandai kekurangan pada draf bukti dengan mengelompokkan masalahnya sebagai masalah hipotesis, notasi, alasan, atau urutan langkah. Peserta didik juga dapat membedakan kesalahan matematis dari masalah penyajian.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memeriksa apakah objek yang digunakan, seperti bilangan bulat $n$, sudah diperkenalkan dan berasal dari semesta yang dinyatakan.</li>
  <li>Menilai apakah setiap persamaan atau implikasi memiliki alasan yang cukup, misalnya definisi genap atau sifat distributif.</li>
  <li>Mendeteksi lompatan dari pernyataan antara ke kesimpulan, serta membedakannya dari sekadar kalimat yang kurang rapi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Draf bukti adalah teks sementara yang dimaksudkan untuk membenarkan suatu kesimpulan dari hipotesis yang dinyatakan. Untuk bilangan bulat $n$, pernyataan bahwa $n$ genap berarti terdapat $k\in\mathbb{Z}$ sehingga $n=2k$; simbol $\mathbb{Z}$ menyatakan himpunan bilangan bulat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Diagnosis awal dapat dilakukan dengan urutan berikut: (1) tulis kembali hipotesis dan kesimpulan sebagai dua pernyataan terpisah; (2) lingkari setiap variabel dan pastikan semestanya jelas; (3) beri label pada setiap langkah yang menyatakan alasan, seperti definisi atau sifat aljabar; (4) tandai langkah yang belum didukung; (5) putuskan apakah kekurangan itu dapat diperbaiki dengan penjelasan atau memerlukan koreksi matematis.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Tinjau draf untuk klaim “Jika $n$ genap, maka $n^2$ genap”: “Ambil $n$. Karena $n=2k$, maka $n^2=2k^2$. Jadi, $n^2$ genap.” Diagnosis: semesta $n$ dan $k$ tidak disebutkan; jika klaimnya tentang bilangan bulat, keduanya perlu dinyatakan sebagai anggota $\mathbb{Z}$. Persamaan $n^2=2k^2$ tidak benar secara umum karena dari $n=2k$ diperoleh $n^2=4k^2$, bukan $2k^2$. Perbaikan: tulis $n^2=(2k)^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb{Z}$, definisi genap memberikan bahwa $n^2$ genap. Diagnosis ini menemukan kesalahan matematis, bukan hanya kekurangan gaya bahasa.</li>
  <li><strong>Latihan 1:</strong> Diagnosis draf berikut untuk klaim “Jika $a,b\in\mathbb{Z}$ genap, maka $a+b$ genap”: “$a=2r$, $b=2s$. Maka $a+b=2(r+s)$. Selesai.” Sebutkan satu informasi yang perlu diperjelas dan satu alasan yang tersirat. <strong>Kunci:</strong> Draf perlu menyatakan bahwa karena $a$ dan $b$ genap, menurut definisi terdapat $r,s\in\mathbb{Z}$ dengan $a=2r$ dan $b=2s$. Alasan yang tersirat adalah sifat distributif, yaitu $2r+2s=2(r+s)$. Karena $r+s\in\mathbb{Z}$, bentuk tersebut memenuhi definisi bilangan genap.</li>
  <li><strong>Latihan 2:</strong> Diagnosis langkah berikut untuk klaim “Jika $x\in\mathbb{R}$ dan $x&gt;3$, maka $x^2&gt;9$”: “Kuadratkan kedua ruas, sehingga $x^2&gt;9$.” <strong>Kunci:</strong> Alasan itu belum dijelaskan, tetapi kesimpulannya benar karena $x&gt;3&gt;0$. Perkalian kedua ruas pertidaksamaan $x&gt;3$ dengan bilangan positif $x$ memberi $x^2&gt;3x$; dari $x&gt;3$ dan $3&gt;0$, perkalian dengan $3$ memberi $3x&gt;9$. Maka $x^2&gt;3x&gt;9$. Pernyataan “kuadratkan kedua ruas” tanpa memperhatikan tanda dapat tidak sah untuk pertidaksamaan umum.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini mengajarkan diagnosis dan penyuntingan draf, bukan teori lengkap tentang metode pembuktian. Pembuktian langsung dan kontraposisi dibahas di Buku 15, kontradiksi di Buku 16, contoh penyangkal, kasus, dan konstruktif di Buku 17, induksi di Buku 18–19, sedangkan logika proposisional dan predikat berada di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Diagnosis pada subbab ini menjadi dasar perapian notasi di subbab B dan penyisipan alasan di subbab C. Pemeriksaan struktur juga mendukung pembahasan penulisan serta telaah bukti dalam Buku 14. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menganggap semua masalah draf sekadar masalah bahasa; perbaikannya ialah memeriksa kebenaran tiap persamaan sebelum memperhalus kalimat. Kesalahan kedua adalah menerima variabel tanpa semesta; perbaikannya ialah menuliskan, misalnya, “Ambil $n\in\mathbb{Z}$”.</p>

<p><strong>Catatan:</strong> Sajikan draf bermasalah dengan kesalahan yang dapat diidentifikasi secara terpisah agar pembaca berlatih membedakan cacat logika dari cacat redaksi.</p>

</details>

<details>
<summary><h3>B. Merapikan notasi, semesta variabel, dan penomoran persamaan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat menulis semesta variabel secara eksplisit, menggunakan simbol secara konsisten, dan memberi nomor pada persamaan yang akan dirujuk kembali. Peserta didik dapat memeriksa bahwa setiap variabel bantu memenuhi semesta yang diperlukan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menetapkan semesta pada awal pernyataan, misalnya $n\in\mathbb{Z}$ atau $x\in\mathbb{R}$.</li>
  <li>Mempertahankan makna simbol yang sama sepanjang bukti dan membedakan variabel bebas dari variabel bantu.</li>
  <li>Menggunakan nomor persamaan hanya ketika rujukan silang membantu pembaca mengikuti argumen.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Semesta variabel adalah himpunan tempat suatu variabel diambil, misalnya $x\in\mathbb{R}$. Persamaan berlabel seperti $(1)$ adalah persamaan yang diberi nomor agar dapat dirujuk secara tepat; label tersebut tidak mengubah nilai kebenaran persamaan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menata notasi: (1) nyatakan semesta semua variabel utama; (2) perkenalkan variabel bantu saat pertama kali digunakan; (3) cek bahwa operasi yang dilakukan sesuai dengan semestanya; (4) beri label pada persamaan penting; (5) rujuk label secara konsisten, misalnya “Dari persamaan (1)”. Contoh: jika $a,b\in\mathbb{R}$ dan $a=b$, maka $a+c=b+c$ untuk setiap $c\in\mathbb{R}$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Rapikan catatan “$x=2m$, lalu $x+1=2m+1$, jadi ganjil” untuk klaim bahwa bilangan bulat genap yang ditambah $1$ adalah ganjil. Tulis: “Ambil $x\in\mathbb{Z}$ yang genap. Menurut definisi bilangan genap, terdapat $m\in\mathbb{Z}$ sehingga
  \[
  x=2m. \tag{1}
  \]
  Dengan menambahkan $1$ pada kedua ruas (1), diperoleh
  \[
  x+1=2m+1=2m+1.
  \]
  Karena $m\in\mathbb{Z}$, bentuk $x+1=2m+1$ memenuhi definisi bilangan ganjil. Jadi, $x+1$ ganjil.” Variabel $m$ diperkenalkan bersama semestanya dan rujukan ke (1) jelas.</li>
  <li><strong>Latihan 1:</strong> Tulis ulang “Misal $p=3q$. Maka $p+6=3q+6$” dengan semesta yang sesuai dan alasan yang eksplisit, jika hendak membahas bilangan bulat. <strong>Kunci:</strong> “Ambil $p,q\in\mathbb{Z}$ dengan $p=3q$. Dengan menambahkan $6$ pada kedua ruas persamaan tersebut, diperoleh $p+6=3q+6$. Karena $3q+6=3(q+2)$ dan $q+2\in\mathbb{Z}$, bilangan $p+6$ merupakan kelipatan $3$.”</li>
  <li><strong>Latihan 2:</strong> Perbaiki notasi klaim “Untuk setiap $x$, jika $x&gt;0$, maka $x^2&gt;0$” agar semestanya jelas, lalu tulis satu rangkaian alasan yang cukup. <strong>Kunci:</strong> “Untuk setiap $x\in\mathbb{R}$, jika $x&gt;0$, maka $x^2&gt;0$. Sebab, $x^2=x\cdot x$ dan hasil kali dua bilangan real positif adalah positif.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemilihan dan konsistensi notasi, semesta, serta rujukan persamaan, bukan aturan formal semua sistem notasi matematika. Pembuktian langsung dan kontraposisi dibahas di Buku 15, kontradiksi di Buku 16, contoh penyangkal, kasus, dan konstruktif di Buku 17, induksi di Buku 18–19, serta logika proposisional dan predikat di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Notasi yang tertib mempermudah penyisipan definisi dan alasan pada subbab C. Perapian ini juga menyediakan bentuk naskah yang siap ditulis ulang dalam paragraf baku pada subbab D. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menggunakan $m$ tanpa menyatakan bahwa $m$ bilangan bulat; perbaikannya ialah menuliskan $m\in\mathbb{Z}$ ketika variabel itu diperkenalkan. Kesalahan kedua adalah memberi nomor pada setiap baris tanpa kebutuhan; berilah nomor pada persamaan yang memang akan dirujuk kembali.</p>

<p><strong>Catatan:</strong> Pastikan semua contoh mempertahankan semesta yang dinyatakan, termasuk untuk variabel bantu yang muncul dari definisi.</p>

</details>

<details>
<summary><h3>C. Menyisipkan definisi, alasan aljabar, dan transisi formal</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat menyisipkan definisi yang diperlukan dan menuliskan alasan aljabar pada langkah yang berpotensi menimbulkan pertanyaan pembaca. Peserta didik dapat menghubungkan hipotesis, langkah antara, dan kesimpulan dengan transisi yang menyatakan hubungan matematis secara tepat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menggunakan definisi secara eksplisit, seperti definisi kelipatan, bilangan genap, atau bilangan ganjil.</li>
  <li>Menyebutkan alasan perubahan bentuk, seperti sifat distributif atau penjumlahan bilangan bulat yang tetap bilangan bulat.</li>
  <li>Memilih transisi sesuai hubungan yang benar, misalnya “karena”, “akibatnya”, atau “menurut definisi”.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan bulat $a$ disebut kelipatan $d\in\mathbb{Z}$ jika terdapat $q\in\mathbb{Z}$ sehingga $a=dq$. Transisi formal adalah ungkapan yang menunjukkan dasar hubungan antara dua pernyataan; ungkapan seperti “maka” tidak menggantikan alasan yang belum diberikan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap perpindahan dari satu baris ke baris berikutnya: (1) tulis bentuk sebelum dan sesudah perubahan; (2) tentukan definisi atau sifat yang mengizinkan perubahan; (3) nyatakan alasan itu dengan kata atau simbol; (4) jelaskan bahwa objek baru tetap berada dalam semesta yang diperlukan; (5) hubungkan bentuk akhir dengan definisi kesimpulan. Sebagai pola aljabar, $2u+2v=2(u+v)$ karena sifat distributif.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Buktikan bahwa jumlah dua kelipatan $5$ adalah kelipatan $5$. Ambil $a,b\in\mathbb{Z}$ yang masing-masing merupakan kelipatan $5$. Menurut definisi kelipatan, terdapat $r,s\in\mathbb{Z}$ sehingga $a=5r$ dan $b=5s$. Maka $a+b=5r+5s=5(r+s)$, dengan persamaan kedua berdasarkan sifat distributif. Karena $r+s\in\mathbb{Z}$, definisi kelipatan $5$ menunjukkan bahwa $a+b$ adalah kelipatan $5$. Setiap transisi menyatakan definisi, sifat aljabar, atau keanggotaan semesta yang digunakan.</li>
  <li><strong>Latihan 1:</strong> Lengkapi alasan pada klaim bahwa jumlah dua bilangan genap adalah genap: $x=2r$, $y=2s$, sehingga $x+y=2(r+s)$. <strong>Kunci:</strong> Karena $x,y\in\mathbb{Z}$ genap, menurut definisi terdapat $r,s\in\mathbb{Z}$ sehingga $x=2r$ dan $y=2s$. Dengan sifat distributif, $x+y=2r+2s=2(r+s)$. Karena $r+s\in\mathbb{Z}$, definisi bilangan genap menyatakan bahwa $x+y$ genap.</li>
  <li><strong>Latihan 2:</strong> Tambahkan definisi dan alasan yang diperlukan untuk membuktikan bahwa jika $n\in\mathbb{Z}$ ganjil, maka $n+2$ ganjil. <strong>Kunci:</strong> Karena $n$ ganjil, menurut definisi terdapat $k\in\mathbb{Z}$ sehingga $n=2k+1$. Maka $n+2=2k+3=2(k+1)+1$. Karena $k+1\in\mathbb{Z}$, bentuk tersebut memenuhi definisi bilangan ganjil; jadi $n+2$ ganjil.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini menekankan penulisan alasan dan transisi dalam argumen singkat; subbab ini tidak mengembangkan teori metode pembuktian. Metode langsung dan kontraposisi merupakan cakupan Buku 15, kontradiksi Buku 16, contoh penyangkal, kasus, dan konstruktif Buku 17, induksi Buku 18–19, sedangkan logika proposisional dan predikat termasuk Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan diagnosis draf pada subbab A dan penerapan notasi pada subbab B. Kalimat-kalimat yang memiliki alasan lengkap kemudian dapat disusun menjadi paragraf final pada subbab D. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menulis “jelas” untuk menggantikan sifat distributif atau definisi yang diperlukan; perbaikannya ialah menyebutkan dasar perubahan secara konkret. Kesalahan kedua adalah memakai bentuk $2(k+1)+1$ tanpa memastikan $k+1\in\mathbb{Z}$; perbaikannya ialah menyatakan bahwa bilangan bulat tertutup terhadap penjumlahan.</p>

<p><strong>Catatan:</strong> Gunakan transisi yang mengungkap alasan sebenarnya dan hindari menjadikan kata penghubung sebagai pengganti pembenaran.</p>

</details>

<details>
<summary><h3>D. Menulis ulang paragraf final dalam Bahasa Indonesia baku</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat mengubah rangkaian catatan matematis menjadi paragraf bukti yang runtut, baku, dan tetap setara secara matematis. Peserta didik dapat mempertahankan definisi, semesta, serta alasan yang diperlukan tanpa mengulang informasi yang tidak berguna.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menyusun paragraf dengan urutan hipotesis, definisi yang digunakan, pengolahan aljabar, lalu kesimpulan.</li>
  <li>Menggunakan kalimat lengkap dan kata penghubung yang menunjukkan hubungan sebab, akibat, atau definisi.</li>
  <li>Menyeimbangkan notasi simbolik dengan uraian naratif agar pembaca dapat mengikuti peran setiap persamaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Paragraf bukti adalah rangkaian kalimat yang menghubungkan hipotesis dengan kesimpulan melalui pernyataan matematis yang beralasan. Notasi seperti $x=2k+1$ dapat memadatkan hubungan, tetapi perlu disertai keterangan apabila asal atau perannya belum jelas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan susunan: (1) nyatakan objek dan hipotesis; (2) perkenalkan bentuk yang diberikan oleh definisi; (3) lakukan perubahan aljabar beserta alasan; (4) cocokkan hasil dengan definisi kesimpulan; (5) nyatakan kesimpulan secara eksplisit. Pilih kalimat aktif dan rujukan yang jelas, misalnya “Menurut definisi bilangan genap” alih-alih “Dari definisi tersebut” jika ada lebih dari satu definisi di paragraf.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Tulis bukti bahwa jumlah dua bilangan ganjil adalah genap dalam paragraf baku. Ambil $a,b\in\mathbb{Z}$ yang ganjil. Menurut definisi bilangan ganjil, terdapat $r,s\in\mathbb{Z}$ sehingga $a=2r+1$ dan $b=2s+1$. Oleh karena itu, $a+b=(2r+1)+(2s+1)=2(r+s+1)$. Karena $r+s+1\in\mathbb{Z}$, persamaan tersebut menunjukkan bahwa $a+b$ memenuhi definisi bilangan genap. Jadi, jumlah dua bilangan ganjil adalah genap. Paragraf ini memperkenalkan hipotesis, menerapkan definisi, menunjukkan perhitungan, dan mengaitkan hasil dengan definisi kesimpulan.</li>
  <li><strong>Latihan 1:</strong> Tulis paragraf bukti baku bahwa jika $x,y\in\mathbb{Z}$ ganjil, maka $x-y$ genap. <strong>Kunci:</strong> Karena $x$ dan $y$ ganjil, terdapat $m,n\in\mathbb{Z}$ sehingga $x=2m+1$ dan $y=2n+1$. Maka $x-y=(2m+1)-(2n+1)=2(m-n)$. Karena $m-n\in\mathbb{Z}$, bentuk tersebut memenuhi definisi bilangan genap. Jadi, $x-y$ genap.</li>
  <li><strong>Latihan 2:</strong> Sunting menjadi satu paragraf baku: “$p=4t$. Tambah 4. Jadi kelipatan 4.” Nyatakan asumsi yang dibutuhkan dan beri alasan lengkap untuk klaim bahwa jika $p$ kelipatan $4$, maka $p+4$ kelipatan $4$. <strong>Kunci:</strong> Ambil $p\in\mathbb{Z}$ yang merupakan kelipatan $4$. Menurut definisi kelipatan, terdapat $t\in\mathbb{Z}$ sehingga $p=4t$. Maka $p+4=4t+4=4(t+1)$. Karena $t+1\in\mathbb{Z}$, definisi kelipatan $4$ menunjukkan bahwa $p+4$ juga merupakan kelipatan $4$.</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas mutu bahasa dan susunan paragraf bukti, bukan pembelajaran metode pembuktian baru. Metode langsung dan kontraposisi dibahas di Buku 15, kontradiksi di Buku 16, contoh penyangkal, kasus, dan konstruktif di Buku 17, induksi di Buku 18–19, serta logika proposisional dan predikat di Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan diagnosis, notasi, dan alasan yang dibahas pada subbab A–C menjadi paragraf final. Hasilnya menjadi naskah yang siap dinilai dengan rubrik pada subbab E. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah membuat paragraf berisi simbol tanpa menjelaskan asal variabel bantu; perbaikannya ialah memperkenalkan variabel melalui definisi. Kesalahan kedua adalah menutup bukti dengan “terbukti” tanpa mengulang kesimpulan yang dituju; perbaikannya ialah menyatakan kesimpulan secara eksplisit.</p>

<p><strong>Catatan:</strong> Pertahankan seluruh alasan matematis ketika mengubah catatan simbolik menjadi kalimat naratif, bukan hanya memperbaiki tata bahasanya.</p>

</details>

<details>
<summary><h3>E. Evaluasi akhir menggunakan rubrik keabsahan dan keterbacaan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Peserta didik dapat menilai naskah bukti berdasarkan kriteria keabsahan matematis dan keterbacaan yang terpisah. Peserta didik dapat menggunakan hasil penilaian untuk menentukan revisi yang konkret dan berurutan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memeriksa kesesuaian kesimpulan dengan hipotesis serta kebenaran setiap langkah matematis.</li>
  <li>Menilai kejelasan semesta variabel, definisi, alasan, notasi, dan transisi antarkalimat.</li>
  <li>Memberikan umpan balik sejawat yang menunjuk lokasi masalah dan mengusulkan perbaikan spesifik.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keabsahan bukti berarti bahwa kesimpulan mengikuti dari hipotesis melalui langkah-langkah yang dibenarkan. Keterbacaan berarti bahwa pembaca dapat mengenali objek, urutan argumen, dan alasan tiap langkah tanpa harus menebak maksud penulis. Skor rubrik dapat ditulis sebagai pasangan $(V,K)$, dengan $V$ skor keabsahan dan $K$ skor keterbacaan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rubrik empat kriteria, masing-masing bernilai $0$, $1$, atau $2$: (1) kebenaran matematis, dari “ada langkah salah” sampai “semua langkah benar”; (2) kelengkapan alasan, dari “alasan inti hilang” sampai “setiap langkah beralasan”; (3) ketertiban notasi dan semesta, dari “variabel ambigu” sampai “semua variabel jelas”; (4) keterbacaan bahasa, dari “urutan sulit diikuti” sampai “paragraf runtut dan baku”. Laporkan $V$ sebagai jumlah skor kriteria (1) dan (2), serta $K$ sebagai jumlah skor kriteria (3) dan (4), masing-masing pada rentang $0$–$4$. Revisi dimulai dari masalah pada $V$, lalu dilanjutkan dengan masalah pada $K$.</p>

<h4>Contoh &amp; latihan</h4>
<ul>
  <li><strong>Contoh:</strong> Nilai naskah: “Ambil $n\in\mathbb{Z}$ genap. Maka $n=2k$ untuk suatu $k$. Jadi $n+2=2k+2=2(k+1)$, sehingga genap.” Penilaian: kebenaran matematis $2$, karena kesimpulan benar; kelengkapan alasan $1$, karena penggunaan definisi genap pada kesimpulan tersirat; notasi dan semesta $1$, karena $k$ tidak dinyatakan sebagai anggota $\mathbb{Z}$; keterbacaan $1$, karena urutan dapat diikuti tetapi ada informasi penting yang hilang. Maka $(V,K)=(3,2)$. Revisi: tulis “Menurut definisi, terdapat $k\in\mathbb{Z}$ sehingga $n=2k$” dan “Karena $k+1\in\mathbb{Z}$, bentuk $n+2=2(k+1)$ memenuhi definisi bilangan genap.”</li>
  <li><strong>Latihan 1:</strong> Beri skor pada naskah berikut dengan rubrik di atas: “Ambil $u,v\in\mathbb{Z}$ genap. Ada $r,s\in\mathbb{Z}$ sehingga $u=2r$ dan $v=2s$. Maka $u+v=2(r+s)$, sehingga $u+v$ genap karena $r+s\in\mathbb{Z}$.” <strong>Kunci:</strong> Kebenaran matematis $2$; kelengkapan alasan $2$; notasi dan semesta $2$; keterbacaan $2$. Jadi, $(V,K)=(4,4)$. Penilaian ini sesuai karena definisi genap diterapkan, persamaan memakai sifat distributif, dan keanggotaan $r+s$ pada $\mathbb{Z}$ dinyatakan.</li>
  <li><strong>Latihan 2:</strong> Nilai naskah: “$x&gt;0$, jadi $x^2&gt;0$.” Anggap klaim yang dimaksud adalah “Untuk setiap $x\in\mathbb{R}$, jika $x&gt;0$, maka $x^2&gt;0$.” Berikan skor dan revisi minimal yang membuat alasannya jelas. <strong>Kunci:</strong> Dengan konteks klaim yang diberikan, skor kebenaran matematis $2$ karena kesimpulannya benar; kelengkapan alasan $1$ karena sifat hasil kali positif belum dinyatakan; notasi dan semesta $1$ karena semesta tidak muncul dalam naskah; keterbacaan $1$ karena alasan masih terlalu singkat. Jadi, $(V,K)=(3,2)$. Revisi: “Ambil $x\in\mathbb{R}$ dengan $x&gt;0$. Karena hasil kali dua bilangan positif adalah positif, $x^2=x\cdot x&gt;0$.”</li>
</ul>

<h4>Batas Cakupan</h4>
<p>Subbab ini memberi alat evaluasi dan umpan balik untuk naskah bukti, bukan menggantikan pemeriksaan matematis oleh pembaca. Cakupannya bukan pengajaran metode langsung atau kontraposisi dari Buku 15, kontradiksi dari Buku 16, contoh penyangkal, kasus, dan konstruktif dari Buku 17, induksi dari Buku 18–19, atau logika proposisional dan predikat dari Rumpun 01–02.</p>

<h4>Keterkaitan</h4>
<p>Rubrik ini mengevaluasi hasil penyuntingan yang dikerjakan pada subbab A–D dan dapat digunakan dalam telaah sejawat. Dalam lingkup Rumpun 03, rubrik melengkapi perhatian Buku 14 terhadap bahasa, alasan, dan keterbacaan bukti. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2; Hammack, R. (2018), Book of Proof, Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah memberi nilai keterbacaan tinggi sebagai pengganti pemeriksaan kebenaran; perbaikannya ialah menilai keabsahan secara terpisah sebelum memberi penilaian bahasa. Kesalahan kedua adalah memberi komentar “kurang jelas” tanpa menunjukkan bagian yang dimaksud; perbaikannya ialah menunjuk langkah tertentu dan menyarankan alasan atau definisi yang harus ditambahkan.</p>

<p><strong>Catatan:</strong> Saat menggunakan rubrik untuk telaah sejawat, mintalah penelaah menyertakan satu bukti tekstual untuk setiap skor yang diberikan.</p>

</details>
</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (3rd ed.). Virginia Commonwealth University.</li>
  <li>Velleman, D. J. (2019). <em>How to Prove It: A Structured Approach</em> (3rd ed.). Cambridge University Press.</li>
  <li>Chartrand, G., Polimeni, A. D., &amp; Zhang, P. (2018). <em>Mathematical Proofs: A Transition to Advanced Mathematics</em> (4th ed.). Pearson.</li>
  <li>Houston, K. (2009). <em>How to Think Like a Mathematician</em>. Cambridge University Press.</li>
  <li>Solow, D. (2014). <em>How to Read and Do Proofs: An Introduction to Mathematical Thought Processes</em> (6th ed.). Wiley.</li>
  <li>Krantz, S. G. (2015). <em>A Primer of Mathematical Writing</em> (2nd ed.). American Mathematical Society.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education.</li>
</ul>
