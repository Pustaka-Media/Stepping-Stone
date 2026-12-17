<h1>Pembuktian Langsung dan Kontraposisi</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Buku ini berfokus pada pembuktian langsung dan pembuktian kontraposisi untuk pernyataan bersyarat pada bilangan bulat, keterbagian, identitas aljabar, ketaksamaan, bilangan rasional, himpunan, serta soal cerita bersyarat. Bahasa dan penulisan umum bukti berada pada Buku 14, pembuktian kontradiksi pada Buku 16, contoh penyangkal, analisis kasus, dan bukti konstruktif pada Buku 17, induksi matematis pada Buku 18 dan Buku 19, serta logika proposisional dan predikat pada Rumpun 01 dan Rumpun 02.</p>

<p><strong>Posisi dalam Rumpun 03. Pembuktian Matematis:</strong> Buku 15 menerapkan tata tulis bukti dari Buku 14 pada dua strategi pembuktian pernyataan bersyarat paling mendasar: menurunkan $q$ langsung dari $p$, serta menurunkan $\neg p$ dari $\neg q$ melalui kesetaraan logis kontraposisi.</p>

<details>
<summary><h2>Bab 1: Gagasan Pembuktian Langsung</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca membangun bukti langsung dengan memulai dari asumsi yang diberikan dan mengolahnya hingga mencapai kesimpulan. Pembaca juga akan memeriksa arah implikasi agar tidak menganggap kebalikan suatu pernyataan otomatis benar.</p>

  <details>
  <summary><h3>A. Pola penalaran dari hipotesis menuju kesimpulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi hipotesis dan kesimpulan dalam pernyataan bersyarat, lalu menyusun rantai alasan yang menghubungkan keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan informasi yang diasumsikan dari hal yang harus dibuktikan.</li>
    <li>Mengubah definisi menjadi bentuk yang dapat digunakan dalam perhitungan.</li>
    <li>Menjelaskan mengapa setiap langkah membawa penalaran mendekati kesimpulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan pernyataan “jika $P$, maka $Q$” secara langsung, pembaca mengasumsikan $P$ benar dan menurunkan $Q$ melalui definisi, sifat yang telah diketahui, atau perhitungan yang sah. Jika $a\mid b$, maka menurut definisi keterbagian terdapat bilangan bulat $k$ sehingga $b=ak$, dengan syarat $a\ne 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun bukti dalam urutan ini: (1) tuliskan hipotesis; (2) nyatakan bentuk yang diberikan oleh definisi; (3) olah bentuk itu dengan operasi yang sah; (4) cocokkan hasilnya dengan definisi atau bentuk kesimpulan; (5) nyatakan kesimpulan. Setiap baris perlu mengikuti baris sebelumnya, bukan hanya menyatakan hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $5\mid n$, maka $5\mid 3n$. Ambil $n$ bilangan bulat dan asumsikan $5\mid n$. Karena $5\ne0$, ada $k\in\mathbb Z$ dengan $n=5k$. Maka $3n=3(5k)=5(3k)$. Karena $3k\in\mathbb Z$, definisi keterbagian memberi $5\mid 3n$.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $7\mid m$, maka $7\mid 2m$. <strong>Kunci:</strong> Tulis $m=7k$ untuk suatu $k\in\mathbb Z$. Maka $2m=7(2k)$ dan $2k\in\mathbb Z$, sehingga $7\mid 2m$.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $x$ kelipatan 4, maka $x+8$ kelipatan 4. <strong>Kunci:</strong> Tulis $x=4k$ dengan $k\in\mathbb Z$. Lalu $x+8=4k+8=4(k+2)$; karena $k+2\in\mathbb Z$, hasilnya kelipatan 4.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya adalah alur bukti langsung, bukan teori umum penulisan bukti dari Buku 14 atau pembahasan logika formal Rumpun 01–02. Bukti dengan kontradiksi, induksi, dan teknik lain di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Pola ini menjadi dasar subbab B dan C: asumsi perlu dinyatakan tepat sebelum definisinya digunakan. <strong>Sumber:</strong> Hammack, R. (2018), Book of Proof, Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang melompat dari hipotesis ke kesimpulan tanpa menunjukkan alasan. Perbaikannya ialah menuliskan definisi yang menghubungkan keduanya dan memeriksa bahwa faktor yang diperoleh tetap bilangan bulat.</p>

  <p><strong>Catatan:</strong> Dalam bukti langsung, kesimpulan harus muncul dari asumsi yang benar-benar diberikan.</p>

  </details>

  <details>
  <summary><h3>B. Menulis asumsi awal yang sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mencatat domain dan hipotesis secara eksplisit serta mengubah hipotesis menjadi bentuk matematis yang sesuai dengan definisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan jenis objek yang sedang dibahas, misalnya bilangan bulat.</li>
    <li>Membedakan asumsi dari hal yang masih harus dibuktikan.</li>
    <li>Memakai saksi bilangan bulat hanya setelah syarat definisinya terpenuhi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan “$n$ genap” berarti ada $k\in\mathbb Z$ sehingga $n=2k$. Pernyataan “$n$ ganjil” berarti ada $k\in\mathbb Z$ sehingga $n=2k+1$. Kedua bentuk ini dapat dipakai sebagai asumsi jika paritas bilangan bulat tersebut memang dinyatakan dalam hipotesis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung, tuliskan: (1) “Ambil objek dalam domain yang dinyatakan”; (2) “Asumsikan hipotesis”; (3) “Menurut definisi, terdapat ...”; (4) “Substitusikan bentuk itu ke ekspresi yang hendak dianalisis.” Jangan memilih bentuk untuk kesimpulan lalu memperlakukannya seolah-olah sudah diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika $n$ genap, maka $n^2$ genap. Ambil $n\in\mathbb Z$ dan asumsikan $n$ genap. Maka $n=2k$ untuk suatu $k\in\mathbb Z$. Jadi $n^2=(2k)^2=2(2k^2)$. Karena $2k^2\in\mathbb Z$, definisi genap memberi bahwa $n^2$ genap.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $r$ ganjil, maka $r+2$ ganjil. <strong>Kunci:</strong> Ambil $r\in\mathbb Z$ dan tulis $r=2k+1$ untuk $k\in\mathbb Z$. Maka $r+2=2k+3=2(k+1)+1$. Karena $k+1\in\mathbb Z$, $r+2$ ganjil.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $t$ genap, maka $t+5$ ganjil. <strong>Kunci:</strong> Tulis $t=2k$ dengan $k\in\mathbb Z$. Maka $t+5=2k+5=2(k+2)+1$. Karena $k+2\in\mathbb Z$, ekspresi itu berbentuk bilangan ganjil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada penulisan asumsi untuk bukti langsung. Definisi bilangan dan notasi umum diasumsikan telah dikenal dari Buku 14; pembahasan formal logika predikat termasuk Rumpun 02.</p>

  <h4>Keterkaitan</h4>
  <p>Asumsi yang sah menyediakan titik awal bagi pola pada subbab A dan membantu pembaca menulis contoh-contoh di subbab berikutnya. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah menyebut $n=2k$ tanpa memastikan $k$ bilangan bulat. Tuliskan kuantor “ada $k\in\mathbb Z$” agar syarat definisi jelas; jangan pula mengasumsikan kesimpulan.</p>

  <p><strong>Catatan:</strong> Asumsi yang ringkas tetap harus menyebut domain dan syarat yang relevan.</p>

  </details>

  <details>
  <summary><h3>C. Contoh bukti langsung sederhana pada bilangan bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyelesaikan bukti langsung tentang bilangan bulat dengan menggunakan bentuk definisi dan memeriksa bahwa parameter yang muncul tetap bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerjemahkan kondisi awal menjadi persamaan.</li>
    <li>Mengatur ulang ekspresi agar sesuai dengan bentuk kesimpulan.</li>
    <li>Menyebutkan alasan keanggotaan parameter pada bilangan bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat $a$ dan $b$, notasi $a\mid b$ berarti ada $q\in\mathbb Z$ sehingga $b=aq$, dengan syarat $a\ne0$. Jadi, bukti keterbagian perlu menghasilkan faktor pengali yang merupakan bilangan bulat, bukan sekadar menunjukkan hasil perkalian secara numerik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $a\mid b$: (1) pastikan $a\ne0$; (2) gunakan hipotesis keterbagian untuk menulis bilangan terkait sebagai kelipatan; (3) susun ulang ekspresi target menjadi $a$ dikali suatu bilangan bulat; (4) simpulkan dengan definisi. Jangan mengubah arah hubungan yang diasumsikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika $6\mid n$, maka $3\mid n$. Karena $6\ne0$, hipotesis memberi $n=6k$ untuk suatu $k\in\mathbb Z$. Maka $n=3(2k)$. Karena $2k\in\mathbb Z$ dan $3\ne0$, definisi keterbagian menyatakan $3\mid n$.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $8\mid u$, maka $4\mid u$. <strong>Kunci:</strong> Karena $8\ne0$, tulis $u=8k$ untuk $k\in\mathbb Z$. Maka $u=4(2k)$, dengan $2k\in\mathbb Z$ dan $4\ne0$. Jadi $4\mid u$.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $9\mid v$, maka $3\mid 2v$. <strong>Kunci:</strong> Tulis $v=9k$ untuk $k\in\mathbb Z$. Maka $2v=18k=3(6k)$. Karena $6k\in\mathbb Z$ dan $3\ne0$, diperoleh $3\mid 2v$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh hanya memakai definisi keterbagian pada bilangan bulat. Tidak dibahas pembuktian melalui kasus, konstruksi saksi sebagai teknik tersendiri, atau metode kontradiksi dari Buku 16–17.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan pola hipotesis-menuju-kesimpulan pada subbab A dan ketelitian asumsi pada subbab B. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan $3\mid n$ hanya karena $n$ tampak sebagai kelipatan 3; tunjukkan faktor pengali bulat. Jangan lupakan syarat pembagi tidak nol dalam notasi keterbagian.</p>

  <p><strong>Catatan:</strong> Baris terakhir bukti keterbagian harus cocok persis dengan definisinya.</p>

  </details>

  <details>
  <summary><h3>D. Kapan pembuktian langsung menjadi pilihan utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali situasi ketika hipotesis menyediakan bentuk yang mudah diolah langsung menjadi kesimpulan dan menjelaskan alasan pemilihan metode tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai apakah definisi hipotesis memberi representasi yang berguna.</li>
    <li>Mencari manipulasi aljabar yang mempertahankan kebenaran.</li>
    <li>Memilih bukti langsung bila rantai penalarannya singkat dan transparan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian langsung cocok ketika dari asumsi $P$ tersedia urutan langkah yang sah menuju $Q$. Pilihan metode bukan pengganti pembuktian: setelah memilihnya, pembaca tetap harus menunjukkan bahwa setiap langkah benar dan kesimpulan yang diperoleh memang $Q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemeriksaan berikut: (1) tulis bentuk definisi dari hipotesis; (2) tulis bentuk yang harus dicapai untuk kesimpulan; (3) cari hubungan aljabar di antara keduanya; (4) jika hubungan itu langsung dan semua syarat terjaga, susun bukti langsung; (5) jika belum tampak, tinjau metode lain yang sesuai tanpa mengubah pernyataan yang hendak dibuktikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jumlah dua bilangan bulat ganjil adalah genap. Ambil bilangan ganjil $p$ dan $q$. Menurut definisi, ada $r,s\in\mathbb Z$ sehingga $p=2r+1$ dan $q=2s+1$. Maka $p+q=2r+1+2s+1=2(r+s+1)$. Karena $r+s+1\in\mathbb Z$, jumlah tersebut genap. Bentuk definisi langsung menyediakan jalan menuju kesimpulan.</li>
    <li><strong>Latihan 1:</strong> Buktikan jumlah dua bilangan bulat genap adalah genap. <strong>Kunci:</strong> Tulis bilangan itu sebagai $2r$ dan $2s$, dengan $r,s\in\mathbb Z$. Jumlahnya $2r+2s=2(r+s)$; karena $r+s\in\mathbb Z$, jumlahnya genap.</li>
    <li><strong>Latihan 2:</strong> Buktikan jumlah bilangan bulat genap dan ganjil adalah ganjil. <strong>Kunci:</strong> Tulis bilangan genap sebagai $2r$ dan bilangan ganjil sebagai $2s+1$, dengan $r,s\in\mathbb Z$. Jumlahnya $2r+2s+1=2(r+s)+1$, sehingga ganjil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memberi kriteria praktis memilih bukti langsung, bukan katalog seluruh metode pembuktian. Kontraposisi dibahas terbatas pada pemeriksaan arah di subbab F; kontradiksi dan induksi berada di Buku 16 serta Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh memperlihatkan bahwa definisi dapat menjadi alat hitung sekaligus jembatan logis. Kriteria ini membantu pembaca menentukan bentuk asumsi yang akan dipakai. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Ekspresi yang terlihat cocok belum cukup jika parameter baru tidak dijelaskan sebagai bilangan bulat. Nyatakan keanggotaan parameter tersebut sebelum memakai definisi kesimpulan.</p>

  <p><strong>Catatan:</strong> Pilih metode yang membuat hubungan antara asumsi dan target terlihat, bukan sekadar yang menghasilkan tulisan paling singkat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat menyusun bukti langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis bukti langsung utuh dengan asumsi, penggunaan definisi, perhitungan, dan kesimpulan yang tersusun berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengawali bukti dengan domain dan hipotesis yang tepat.</li>
    <li>Menggunakan definisi untuk memperoleh bentuk aljabar yang berguna.</li>
    <li>Mengakhiri bukti dengan pernyataan yang sama dengan target.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $n$ disebut ganjil jika terdapat $k\in\mathbb Z$ sehingga $n=2k+1$. Bilangan bulat $n$ disebut kelipatan $d$ jika terdapat $j\in\mathbb Z$ sehingga $n=dj$. Menyatakan saksi bilangan bulat secara eksplisit membuat penggunaan definisi dapat diperiksa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kerangka: “Ambil ... dan asumsikan ... . Berdasarkan definisi, ... . Maka ... . Karena ... merupakan bilangan bulat, ekspresi tersebut memenuhi definisi ... . Jadi ... .” Setelah menulis draf, periksa bahwa tidak ada langkah yang memakai kesimpulan sebagai asumsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika $n$ ganjil, maka $n+6$ ganjil. Ambil $n\in\mathbb Z$ ganjil. Ada $k\in\mathbb Z$ dengan $n=2k+1$. Maka $n+6=2k+7=2(k+3)+1$. Karena $k+3\in\mathbb Z$, $n+6$ ganjil.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $x$ ganjil, maka $x+10$ ganjil. <strong>Kunci:</strong> Tulis $x=2k+1$ untuk $k\in\mathbb Z$. Maka $x+10=2k+11=2(k+5)+1$. Karena $k+5\in\mathbb Z$, hasilnya ganjil.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $y$ kelipatan 6, maka $y+12$ kelipatan 6. <strong>Kunci:</strong> Tulis $y=6k$ dengan $k\in\mathbb Z$. Maka $y+12=6k+12=6(k+2)$. Karena $k+2\in\mathbb Z$, $y+12$ kelipatan 6.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan menilai penyusunan bukti langsung, bukan pembuktian dengan contoh numerik atau generalisasi melalui induksi. Induksi dibahas di Buku 18–19; latihan tentang penyangkal dan pembagian kasus berada di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka penulisan ini menggabungkan pemilihan metode pada subbab D dengan penggunaan asumsi sah pada subbab B. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa beberapa nilai saja tidak membuktikan pernyataan untuk semua bilangan bulat. Gunakan variabel umum dan pastikan setiap parameter hasil manipulasi tetap bulat.</p>

  <p><strong>Catatan:</strong> Latihan singkat tetap memerlukan alasan, bukan hanya jawaban akhir.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa arah implikasi agar tidak terbalik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan implikasi dari kebalikannya serta memilih bukti langsung atau kontraposisi tanpa menukar pernyataan yang harus dibuktikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menandai hipotesis $P$ dan kesimpulan $Q$ dalam “jika $P$, maka $Q$”.</li>
    <li>Membedakan $P\Rightarrow Q$ dari $Q\Rightarrow P$.</li>
    <li>Menggunakan kontraposisi $\,\neg Q\Rightarrow\neg P\,$ sebagai bentuk setara, bukan membuktikan kebalikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi $P\Rightarrow Q$ menyatakan bahwa jika $P$ berlaku, maka $Q$ berlaku. Kebalikannya adalah $Q\Rightarrow P$ dan tidak otomatis setara. Kontraposisi $\,\neg Q\Rightarrow\neg P\,$ setara dengan implikasi asal; pembaca dapat membuktikan bentuk ini bila lebih mudah memperoleh $\neg P$ dari $\neg Q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa arah: (1) garis bawahi syarat “jika” sebagai hipotesis; (2) tandai bagian “maka” sebagai target; (3) pastikan bukti langsung berangkat dari hipotesis; (4) jika memakai kontraposisi, mulai dari negasi target dan buktikan negasi hipotesis; (5) tulis kembali kesimpulan dalam arah semula.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika $n^2$ ganjil, maka $n$ ganjil. Gunakan kontraposisi: jika $n$ tidak ganjil, maka $n^2$ tidak ganjil. Untuk $n\in\mathbb Z$, tidak ganjil berarti genap, sehingga $n=2k$ untuk suatu $k\in\mathbb Z$. Maka $n^2=4k^2=2(2k^2)$ genap. Jadi kontraposisi benar, dan implikasi yang diminta terbukti.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $n^2$ ganjil, maka $n$ ganjil, dengan mengenali bentuk yang lebih mudah dibuktikan. <strong>Kunci:</strong> Ambil kontraposisi. Jika $n$ genap, tulis $n=2k$ untuk $k\in\mathbb Z$. Maka $n^2=2(2k^2)$ genap. Jadi kontraposisinya benar dan pernyataan asal berlaku.</li>
    <li><strong>Latihan 2:</strong> Apakah “jika $n$ genap, maka $n^2$ genap” boleh dibalik menjadi “jika $n^2$ genap, maka $n$ genap” tanpa bukti? <strong>Kunci:</strong> Tidak. Pernyataan kedua adalah kebalikan, bukan pernyataan yang sama. Ia memerlukan bukti tersendiri; salah satu jalannya ialah membuktikan kontraposisinya: jika $n$ ganjil, maka $n^2$ ganjil. Untuk $n=2k+1$, $n^2=4k^2+4k+1=2(2k^2+2k)+1$, sehingga ganjil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas arah implikasi dan kontraposisi saja. Kontradiksi sebagai metode berbeda dibahas di Buku 16; pembahasan logika proposisional formal berada di Rumpun 01.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan arah melengkapi pola bukti langsung pada subbab A dan membantu pembaca memilih kontraposisi saat bentuk negasinya lebih mudah diolah. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan utama ialah menganggap $P\Rightarrow Q$ otomatis membuktikan $Q\Rightarrow P$. Perbaiki dengan menuliskan hipotesis dan target secara eksplisit, atau gunakan kontraposisi yang benar-benar setara.</p>

  <p><strong>Catatan:</strong> Sumber: Hammack, R. (2018), Book of Proof, Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Membuktikan Pernyataan Bersyarat</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca membuktikan pernyataan “jika $p$, maka $q$” dengan memakai hipotesis untuk mencapai kesimpulan. Fokusnya mencakup penguraian bentuk pernyataan, penggunaan definisi, dan pemeriksaan keterhubungan langkah bukti.</p>

  <details>
  <summary><h3>A. Mengurai pernyataan berbentuk jika $p$ maka $q$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memisahkan hipotesis dan kesimpulan dari kalimat bersyarat serta menuliskan keduanya secara jelas sebelum menyusun bukti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali bagian “jika” sebagai hipotesis $p$ dan bagian “maka” sebagai kesimpulan $q$.</li>
    <li>Menerjemahkan kalimat matematika ke bentuk bersyarat tanpa mengubah maknanya.</li>
    <li>Membedakan apa yang diasumsikan dari apa yang harus dibuktikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan bersyarat berbentuk “jika $p$, maka $q$” memiliki hipotesis $p$ dan kesimpulan $q$. Dalam bukti langsung, pembaca menganggap $p$ berlaku, lalu menunjukkan bahwa $q$ mengikuti dari asumsi itu. Bentuk simboliknya ditulis $p\Rightarrow q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai klausa yang diawali “jika” sebagai hipotesis. 2. Tandai klausa setelah “maka” sebagai kesimpulan. 3. Nyatakan bukti sebagai: “Andaikan $p$. Kita akan menunjukkan $q$.” Jangan membuktikan kebalikan $q\Rightarrow p$ kecuali itu memang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Pernyataan “Jika $n$ bilangan bulat yang merupakan kelipatan 6, maka $n$ genap” memiliki hipotesis “$n$ kelipatan 6” dan kesimpulan “$n$ genap”. Bukti: andaikan $n=6k$ untuk suatu bilangan bulat $k$. Karena $n=2(3k)$ dan $3k$ bilangan bulat, $n$ genap.</li>
    <li><strong>Latihan 1:</strong> Uraikan “Jika $x>5$, maka $x>2$” menjadi hipotesis dan kesimpulan. <strong>Kunci:</strong> Hipotesisnya $x>5$; kesimpulannya $x>2$.</li>
    <li><strong>Latihan 2:</strong> Uraikan “Setiap bilangan bulat yang habis dibagi 10 habis dibagi 5.” <strong>Kunci:</strong> Untuk bilangan bulat $n$, hipotesisnya $10\mid n$ dan kesimpulannya $5\mid n$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya mengurai struktur pernyataan bersyarat, bukan mengembangkan teori logika proposisional atau predikat dari Rumpun 01–02. Konvensi $a\mid b$ mensyaratkan $a\ne 0$; tata bahasa umum bukti mengacu pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Penguraian ini menjadi langkah awal subbab B–E, sebab bukti langsung memerlukan hipotesis yang tepat dan kesimpulan yang jelas. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menukar hipotesis dengan kesimpulan atau membuktikan arah sebaliknya. Perbaikannya ialah menuliskan “diketahui” dan “akan dibuktikan” sebelum memulai penalaran.</p>

  <p><strong>Catatan:</strong> Pastikan isi hipotesis dan kesimpulan tetap sama ketika kalimat diubah ke notasi simbolik.</p>

  </details>

  <details>
  <summary><h3>B. Mengolah hipotesis $p$ menggunakan definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengganti istilah dalam hipotesis dengan definisinya, lalu memperoleh bentuk aljabar yang berguna untuk membuktikan kesimpulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali istilah yang memiliki definisi matematis.</li>
    <li>Mengubah hipotesis menjadi persamaan atau bentuk yang dapat diolah.</li>
    <li>Menjaga syarat bilangan dan domain saat menggunakan definisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $n$ disebut ganjil jika terdapat bilangan bulat $k$ sehingga $n=2k+1$. Definisi ini mengubah keterangan “$n$ ganjil” menjadi bentuk aljabar dengan variabel saksi $k\in\mathbb Z$. Definisi keterbagian adalah $a\mid b$ jika terdapat bilangan bulat $k$ dengan $b=ak$, dengan syarat $a\ne0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat hipotesis dan domain objeknya. 2. Ganti istilah khusus dengan definisinya, termasuk kuantor “terdapat” bila diperlukan. 3. Gunakan bentuk baru itu untuk menghitung atau menyusun hubungan. 4. Pertahankan syarat bahwa saksi yang diperoleh berada pada domain yang ditentukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika bilangan bulat $n$ ganjil, maka $n^2$ ganjil. Dari hipotesis dan definisi ganjil, $n=2k+1$ untuk suatu $k\in\mathbb Z$. Maka $n^2=(2k+1)^2=2(2k^2+2k)+1$. Karena $2k^2+2k\in\mathbb Z$, definisi ganjil memberi bahwa $n^2$ ganjil.</li>
    <li><strong>Latihan 1:</strong> Tulis bentuk definisi dari “$7\mid m$”. <strong>Kunci:</strong> Karena $7\ne0$, pernyataan itu berarti terdapat $k\in\mathbb Z$ sehingga $m=7k$.</li>
    <li><strong>Latihan 2:</strong> Jika $r$ genap, tulis bentuk definisinya. <strong>Kunci:</strong> Terdapat $t\in\mathbb Z$ sehingga $r=2t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai definisi sebagai bahan untuk bukti langsung, bukan membahas pembuktian dengan kontradiksi di Buku 16. Penyangkal, bukti kasus, dan bukti konstruktif berada di Buku 17; konvensi keterbagian $a\mid b$ mensyaratkan $a\ne0$.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk yang diperoleh dari definisi menjadi bahan bagi penurunan deduktif pada subbab C dan pemeriksaan langkah pada subbab E. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering muncul ialah menyatakan “ganjil berarti tidak habis dibagi dua” tanpa memperoleh bentuk yang dapat dihitung. Gunakan definisi $n=2k+1$ dengan $k$ bilangan bulat.</p>

  <p><strong>Catatan:</strong> Setiap variabel saksi yang diperkenalkan harus disertai domain yang tepat.</p>

  </details>

  <details>
  <summary><h3>C. Menurunkan kesimpulan $q$ secara deduktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun rangkaian alasan yang menghubungkan hipotesis dengan kesimpulan, serta menjelaskan dasar setiap inferensi yang digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan hipotesis dan fakta yang telah diketahui sebagai premis.</li>
    <li>Menghubungkan transformasi aljabar dengan sifat yang berlaku.</li>
    <li>Mengakhiri bukti dengan pernyataan yang tepat sesuai sasaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan deduktif ialah rangkaian pernyataan yang setiap langkahnya mengikuti dari hipotesis atau hasil sebelumnya melalui aturan yang sah. Untuk membuktikan $p\Rightarrow q$ secara langsung, pembaca memulai dengan menganggap $p$ benar dan menurunkan $q$ tanpa menyisipkan asumsi baru yang tidak beralasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan hipotesis. 2. Pilih fakta atau operasi yang mengarahkan ke kesimpulan. 3. Tuliskan alasan pada setiap perubahan, misalnya sifat urutan atau identitas aljabar. 4. Tunjukkan bahwa hasil akhir persis menyatakan $q$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika bilangan real $x>2$, maka $x^2>4$. Dari $x>2$ diperoleh $x-2>0$ dan $x+2>4>0$. Hasil kali dua bilangan positif positif, sehingga $(x-2)(x+2)>0$. Karena $(x-2)(x+2)=x^2-4$, maka $x^2-4>0$, yaitu $x^2>4$.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $u>1$ dan $v>3$, maka $u+v>4$. <strong>Kunci:</strong> Jumlahkan pertidaksamaan $u>1$ dan $v>3$. Sifat penjumlahan pertidaksamaan memberi $u+v>1+3=4$.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $y\ge 6$, maka $y+2\ge 8$. <strong>Kunci:</strong> Tambahkan 2 pada kedua ruas $y\ge6$. Penambahan bilangan yang sama mempertahankan urutan, jadi $y+2\ge6+2=8$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Yang dibahas ialah rantai deduksi dalam bukti langsung. Tidak ada penggunaan kontradiksi dari Buku 16, induksi dari Buku 18–19, ataupun pembahasan teori logika dari Rumpun 01–02; notasi dan penyajian umum mengikuti Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penguraian hipotesis pada A dan penggunaan definisi pada B, lalu menjadi dasar untuk bukti universal pada D. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat melompat dari hipotesis langsung ke kesimpulan tanpa menyebut sifat yang dipakai. Tambahkan alasan, terutama ketika mengalikan pertidaksamaan atau mengubah bentuk aljabar.</p>

  <p><strong>Catatan:</strong> Alasan singkat pada tiap langkah membuat arah penalaran dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>D. Bukti langsung pada kalimat bersyarat berkuantor universal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan pernyataan universal bersyarat dengan mengambil objek sembarang dari domain, lalu membuktikan implikasi untuk objek tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali cakupan “untuk setiap” dan syarat yang harus dipenuhi objek.</li>
    <li>Memilih objek sembarang dalam domain, bukan objek khusus.</li>
    <li>Menggunakan asumsi bersyarat untuk menyimpulkan hasil bagi objek itu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan universal bersyarat dapat ditulis $\forall x\in D,\; p(x)\Rightarrow q(x)$, dengan $D$ sebagai domain. Bukti langsung mengambil $x$ sembarang dari $D$, mengandaikan $p(x)$, lalu menurunkan $q(x)$. Karena $x$ tidak dipilih secara khusus, hasilnya berlaku untuk setiap anggota domain yang memenuhi syarat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan domain dan ambil $x$ sembarang di dalamnya. 2. Andaikan syarat $p(x)$. 3. Turunkan $q(x)$ dengan definisi dan deduksi. 4. Nyatakan bahwa karena $x$ sembarang, pernyataan universal terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan untuk setiap bilangan bulat $n$, jika $4\mid n$ maka $2\mid n$. Ambil $n\in\mathbb Z$ sembarang dan andaikan $4\mid n$. Menurut definisi keterbagian, karena $4\ne0$, terdapat $k\in\mathbb Z$ sehingga $n=4k$. Maka $n=2(2k)$, dengan $2k\in\mathbb Z$ dan $2\ne0$. Jadi $2\mid n$.</li>
    <li><strong>Latihan 1:</strong> Buktikan untuk setiap real $x$, jika $x>0$ maka $x+1>0$. <strong>Kunci:</strong> Ambil $x\in\mathbb R$ sembarang dan andaikan $x>0$. Karena $1>0$, penjumlahan memberi $x+1>0+1=1>0$. Maka berlaku untuk setiap $x$.</li>
    <li><strong>Latihan 2:</strong> Buktikan untuk setiap bilangan bulat $m$, jika $6\mid m$ maka $3\mid m$. <strong>Kunci:</strong> Ambil $m\in\mathbb Z$ sembarang dan andaikan $6\mid m$. Karena $6\ne0$, ada $k\in\mathbb Z$ dengan $m=6k=3(2k)$. Karena $2k\in\mathbb Z$ dan $3\ne0$, definisi memberi $3\mid m$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menerapkan bukti langsung pada pernyataan universal, bukan mengembangkan teori kuantor dari Rumpun 02. Bukti dengan induksi berada di Buku 18–19, sedangkan definisi keterbagian selalu mensyaratkan pembagi tidak nol.</p>

  <h4>Keterkaitan</h4>
  <p>Polanya menggabungkan penguraian pada A, definisi pada B, dan deduksi pada C. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih satu contoh angka tertentu tidak membuktikan klaim untuk semua objek. Ambil objek sembarang dan jangan tambahkan syarat yang tidak tercantum dalam pernyataan.</p>

  <p><strong>Catatan:</strong> Sebutkan domain agar kata “sembarang” memiliki arti yang jelas.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelengkapan setiap langkah implikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengaudit bukti bersyarat dengan memeriksa apakah setiap langkah mengikuti dari informasi sebelumnya dan apakah kesimpulan akhir menjawab sasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan hipotesis digunakan secara sah dan tidak berubah di tengah bukti.</li>
    <li>Memeriksa alasan serta syarat pada setiap transformasi.</li>
    <li>Mencocokkan pernyataan terakhir dengan kesimpulan yang diminta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah langkah bukti lengkap apabila pernyataan baru mengikuti dari hipotesis, definisi, atau langkah terdahulu dengan alasan yang berlaku. Rantai $A_0,A_1,\ldots,A_n$ mengarah ke bukti langsung apabila $A_0$ adalah hipotesis, setiap $A_{i+1}$ mengikuti dari informasi sebelumnya, dan $A_n$ menyatakan kesimpulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai hipotesis dan target. 2. Untuk setiap baris, tanyakan apa dasar inferensinya. 3. Periksa syarat operasi, domain, dan definisi yang dipakai. 4. Pastikan tidak ada lompatan atau asumsi tambahan. 5. Cocokkan baris terakhir dengan kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Periksa bukti: jika $3\mid a$ dan $3\mid b$ untuk bilangan bulat $a,b$, maka $3\mid(a+b)$. Dari hipotesis dan $3\ne0$, ada $r,s\in\mathbb Z$ sehingga $a=3r$ dan $b=3s$. Maka $a+b=3r+3s=3(r+s)$. Karena $r+s\in\mathbb Z$ dan $3\ne0$, definisi keterbagian memberi $3\mid(a+b)$. Setiap langkah memakai definisi atau sifat penjumlahan, dan baris akhir tepat sama dengan target.</li>
    <li><strong>Latihan 1:</strong> Periksa klaim: jika $5\mid c$, maka $5\mid 2c$. <strong>Kunci:</strong> Klaim benar. Karena $5\ne0$, tulis $c=5k$ untuk $k\in\mathbb Z$. Maka $2c=10k=5(2k)$, dengan $2k\in\mathbb Z$. Jadi $5\mid2c$.</li>
    <li><strong>Latihan 2:</strong> Temukan kekurangan pada argumen: “Jika $x>0$, maka $x^2>0$ karena kuadrat selalu positif.” <strong>Kunci:</strong> Kesimpulannya benar, tetapi alasan “kuadrat selalu positif” keliru karena kuadrat bilangan nol adalah nol. Perbaiki: dari $x>0$ diperoleh $x\ne0$; hasil kali dua bilangan positif $x\cdot x$ positif, sehingga $x^2>0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan di sini berfokus pada validitas langkah bukti langsung dan kontraposisi dalam bab ini. Penyangkal, bukti kasus, dan konstruktif dibahas di Buku 17; bukti kontradiksi di Buku 16; notasi umum mengikuti Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar pemeriksaan ini dapat diterapkan pada semua bukti langsung di subbab A–D dan pada bukti kontraposisi di bab terkait. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Langkah yang tampak masuk akal belum tentu benar jika syaratnya tidak diperiksa, misalnya membagi dengan ekspresi yang mungkin nol. Nyatakan syarat operasi dan berikan alasan yang tepat untuk tiap inferensi.</p>

  <p><strong>Catatan:</strong> Pemeriksaan yang baik menilai validitas alasan, bukan sekadar kecocokan jawaban akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pembuktian Langsung Paritas Bilangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan sifat genap dan ganjil dengan menuliskan bilangan bulat dalam bentuk yang ditentukan oleh definisinya. Pembaca berlatih menyusun bukti langsung dan, ketika sesuai, kontraposisi tanpa mengandalkan pemeriksaan beberapa nilai saja.</p>

  <details>
  <summary><h3>A. Definisi bilangan genap dan ganjil yang presisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan definisi genap dan ganjil untuk bilangan bulat, termasuk bilangan negatif dan nol. Pembaca juga dapat memakai definisi itu untuk membuktikan paritas suatu bilangan tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Genap berarti berbentuk $2k$ untuk suatu $k\in\mathbb Z$.</li>
    <li>Ganjil berarti berbentuk $2k+1$ untuk suatu $k\in\mathbb Z$.</li>
    <li>Dalam bukti, parameter harus dinyatakan sebagai bilangan bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $n$ disebut genap jika terdapat $k\in\mathbb Z$ sehingga $n=2k$. Bilangan bulat $n$ disebut ganjil jika terdapat $k\in\mathbb Z$ sehingga $n=2k+1$. Parameter $k$ boleh negatif atau nol; karena itu definisi berlaku pada seluruh $\mathbb Z$, bukan hanya bilangan positif. Bentuk $2k$ dan $2k+1$ adalah definisi, bukan sekadar pola dari contoh. Setiap penggunaan definisi dalam bukti perlu menyebut bilangan bulat yang menjadi parameternya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $n$ genap, tulis $n=2k$ dan tunjukkan $k\in\mathbb Z$. Untuk membuktikan $n$ ganjil, tulis $n=2k+1$ dengan syarat yang sama. Contoh format langsung: jika $n=2k$, maka $n+6=2k+6=2(k+3)$; karena $k+3\in\mathbb Z$, bilangan itu genap. Identitas aljabar saja belum cukup jika keutuhan parameter baru tidak diperiksa.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $-14$ genap. Karena $-14=2(-7)$ dan $-7\in\mathbb Z$, definisi genap terpenuhi.</li>
    <li><strong>Latihan 1:</strong> Tunjukkan $0$ genap. <strong>Kunci:</strong> $0=2\cdot0$, dengan $0\in\mathbb Z$.</li>
    <li><strong>Latihan 2:</strong> Tunjukkan $-9$ ganjil. <strong>Kunci:</strong> $-9=2(-5)+1$ dan $-5\in\mathbb Z$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menetapkan definisi dan pemakaian aljabarnya, bukan mengembangkan bahasa umum penyusunan bukti Buku 14. Tidak dibahas pembuktian dengan kontradiksi Buku 16, metode penyangkal, kasus, atau konstruktif Buku 17, induksi Buku 18–19, maupun teori logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi landasan langsung bagi operasi paritas pada subbab berikutnya. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ganjil harus positif keliru, sebab parameter bulat dapat negatif. Menulis $n=2k+1$ tanpa menyatakan $k\in\mathbb Z$ membuat syarat definisi belum lengkap; nyatakan keutuhan parameter secara eksplisit.</p>

  <p><strong>Catatan:</strong> Periksa bentuk aljabar sekaligus domain parameternya.</p>

  </details>

  <details>
  <summary><h3>B. Operasi penjumlahan dan pengurangan pada paritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan paritas hasil penjumlahan atau pengurangan berdasarkan paritas operand. Pembaca dapat menjelaskan mengapa jumlah dua bilangan ganjil genap, sedangkan selisih bilangan dengan paritas berbeda ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah atau selisih dua bilangan genap adalah genap.</li>
    <li>Jumlah atau selisih satu bilangan genap dan satu bilangan ganjil adalah ganjil.</li>
    <li>Jumlah atau selisih dua bilangan ganjil adalah genap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil $a,b\in\mathbb Z$. Untuk membuktikan hasil operasi genap, susun hasil sebagai $2m$ dengan $m\in\mathbb Z$; untuk membuktikan hasil ganjil, susun sebagai $2m+1$. Jika $a=2r$ dan $b=2s+1$, maka jumlah maupun selisihnya memiliki satu suku ganjil yang tersisa setelah faktor $2$ dikeluarkan. Parameter hasil, misalnya $r-s-1$, tetap bulat karena tertutup terhadap penjumlahan dan pengurangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti setiap operand dengan bentuk definisinya. 2. Lakukan operasi dan kelompokkan suku yang memuat faktor $2$. 3. Tunjukkan parameter yang tersisa bulat. Secara umum, $2r+2s=2(r+s)$ dan $(2r+1)+(2s+1)=2(r+s+1)$. Untuk pengurangan, $(2r+1)-(2s+1)=2(r-s)$, sedangkan $(2r)-(2s+1)=2(r-s-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan selisih bilangan ganjil $31$ dan $12$ ganjil. Tulis $31=2(15)+1$ dan $12=2(6)$. Maka $31-12=2(15-6-1)+1=2(8)+1$, sehingga selisihnya ganjil.</li>
    <li><strong>Latihan 1:</strong> Buktikan jumlah bilangan genap dan ganjil genap? <strong>Kunci:</strong> Pernyataan salah. Jika $a=2r$ dan $b=2s+1$, maka $a+b=2(r+s)+1$, yang ganjil.</li>
    <li><strong>Latihan 2:</strong> Tentukan paritas $u-v$ jika $u,v$ genap. <strong>Kunci:</strong> Tulis $u=2r$, $v=2s$. Maka $u-v=2(r-s)$, genap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya hanya sifat penjumlahan dan pengurangan yang dibuktikan langsung dari definisi. Tidak digunakan kontradiksi Buku 16, metode penyangkal atau pembagian kasus Buku 17, induksi Buku 18–19, maupun materi umum Buku 14 dan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik mengelompokkan faktor $2$ dipakai kembali untuk hasil kali dan ekspresi aljabar pada subbab C–D. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang kerap muncul ialah menyimpulkan selisih dua ganjil ganjil karena operandnya ganjil. Substitusi $2r+1$ dan $2s+1$ menunjukkan bahwa selisihnya justru $2(r-s)$, sehingga genap.</p>

  <p><strong>Catatan:</strong> Tanda pengurangan perlu dipertahankan saat mengelompokkan suku.</p>

  </details>

  <details>
  <summary><h3>C. Operasi perkalian dan perpangkatan pada paritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan dan membuktikan paritas hasil kali bilangan bulat berdasarkan paritas faktornya. Pembaca dapat membedakan pangkat positif dari pangkat nol saat membahas paritas perpangkatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali yang memiliki faktor genap adalah genap.</li>
    <li>Hasil kali dua bilangan ganjil adalah ganjil.</li>
    <li>Pangkat positif mempertahankan paritas bilangan dasar; pangkat nol perlu diperiksa tersendiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a,b\in\mathbb Z$, gunakan $a=2r$ atau $a=2r+1$, dan demikian pula untuk $b$, dengan parameter bulat. Hasil kali genap bila dapat ditulis $2m$; hasil kali ganjil bila berbentuk $2m+1$. Untuk pangkat, $a^n$ dibahas dengan eksponen bilangan bulat $n\geq 1$. Konvensi $a^0=1$ berlaku, sehingga paritas pangkat nol adalah paritas $1$, terlepas dari paritas bilangan dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $a=2r$, maka $ab=2(rb)$ dan $rb\in\mathbb Z$. Jika kedua faktor ganjil, $(2r+1)(2s+1)=2(2rs+r+s)+1$, sehingga hasilnya ganjil. Untuk $n\geq1$, bilangan genap $a=2r$ memenuhi $a^n=2(2^{n-1}r^n)$, sedangkan pangkat bilangan ganjil tetap ganjil karena hasil kali dua bilangan ganjil ganjil. Parameter pada bentuk genap itu bulat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $(-5)^3$ ganjil. Tulis $-5=2(-3)+1$. Rumus hasil kali ganjil memberi bahwa hasil kali tiga faktor ganjil tetap ganjil; secara eksplisit $(-5)^3=-125=2(-63)+1$.</li>
    <li><strong>Latihan 1:</strong> Buktikan hasil kali $18$ dan bilangan bulat $t$ genap. <strong>Kunci:</strong> $18t=2(9t)$, dengan $9t\in\mathbb Z$.</li>
    <li><strong>Latihan 2:</strong> Tentukan paritas $7^0$. <strong>Kunci:</strong> $7^0=1=2(0)+1$, jadi ganjil; kasus ini bukan pangkat positif dari aturan sebelumnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas produk dan pangkat melalui bentuk definisi, bukan induksi untuk membuktikan aturan pangkat. Induksi termasuk Buku 18–19; kontradiksi Buku 16, metode lain Buku 17, bahasa bukti Buku 14, dan logika Rumpun 01–02 berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Faktorisasi dan pengelompokan faktor $2$ menjadi alat untuk menganalisis ekspresi lebih panjang pada subbab D. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyatakan setiap pangkat bilangan genap selalu mempunyai faktor $2$ yang sama setelah pemfaktoran tanpa memeriksa eksponennya. Rumus yang diberikan berlaku untuk $n\geq1$; eksponen nol menghasilkan $1$.</p>

  <p><strong>Catatan:</strong> Nyatakan syarat eksponen sebelum menggunakan aturan perpangkatan.</p>

  </details>

  <details>
  <summary><h3>D. Ekspresi aljabar yang selalu genap atau selalu ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan paritas ekspresi aljabar untuk semua nilai bulat variabelnya. Pembaca dapat mengubah ekspresi menjadi bentuk $2k$ atau $2k+1$ dengan parameter bulat yang dinyatakan jelas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi bentuk genap atau ganjil untuk variabel.</li>
    <li>Pengelompokan suku agar faktor $2$ terlihat.</li>
    <li>Pemeriksaan domain parameter hasil sebagai bilangan bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi $E(x)$ disebut selalu genap pada bilangan bulat jika untuk setiap $x\in\mathbb Z$, nilai $E(x)$ berbentuk $2k$ untuk suatu $k\in\mathbb Z$. Definisi selalu ganjil serupa, dengan bentuk $2k+1$. Kuantor “setiap” berarti bukti tidak cukup memeriksa beberapa substitusi numerik. Untuk membuktikan klaim universal secara langsung, pilih $x\in\mathbb Z$ sembarang lalu turunkan bentuk yang diperlukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan variabel bulat sembarang. 2. Ganti variabel dengan representasi paritas yang sesuai. 3. Kembangkan dan kelompokkan suku. 4. Nyatakan parameter baru serta buktikan ia bulat. Misalnya, jika $x=2r$, maka $x^2+3x=4r^2+6r=2(2r^2+3r)$; ekspresi itu genap karena parameter di dalam kurung bulat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $x^2+x$ genap untuk setiap $x\in\mathbb Z$. Jika $x=2r$, maka $x^2+x=2(2r^2+r)$. Jika $x=2r+1$, maka $x^2+x=2(2r^2+3r+1)$. Kedua parameter bulat, jadi klaim berlaku untuk kedua kemungkinan paritas.</li>
    <li><strong>Latihan 1:</strong> Buktikan $4y+7$ ganjil untuk setiap $y\in\mathbb Z$. <strong>Kunci:</strong> $4y+7=2(2y+3)+1$; parameter $2y+3$ bulat.</li>
    <li><strong>Latihan 2:</strong> Buktikan $z^2+2z$ genap untuk setiap $z\in\mathbb Z$. <strong>Kunci:</strong> $z^2+2z=z(z+2)$. Jika $z=2r$, hasilnya $2r(2r+2)=2[2r(r+1)]$. Jika $z=2r+1$, hasilnya $(2r+1)(2r+3)=2(2r^2+4r+1)+1$; ini ganjil, sehingga klaim soal salah. Contoh $z=1$ memberi $3$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada ekspresi aljabar dan bukti langsung melalui substitusi definisi. Pembahasan bukan materi logika formal Rumpun 01–02 atau bahasa umum Buku 14, dan tidak memakai kontradiksi Buku 16, metode Buku 17, maupun induksi Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum sifat penjumlahan dan perkalian dari B–C dalam identitas aljabar yang berlaku untuk semua bilangan bulat. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Contoh numerik tidak membuktikan pernyataan “untuk setiap” bilangan bulat. Selain itu, latihan 2 sengaja memuat klaim keliru: verifikasi aljabar harus berujung pada kesimpulan yang sesuai, bukan memaksakan bentuk genap.</p>

  <p><strong>Catatan:</strong> Pemeriksaan kedua paritas dapat mengungkap klaim yang perlu diperbaiki.</p>

  </details>

  <details>
  <summary><h3>E. Latihan dan verifikasi paritas bilangan bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih representasi definisional yang tepat untuk memverifikasi klaim paritas. Pembaca dapat menyusun bukti langsung atau kontraposisi sederhana dan membedakan bukti umum dari pemeriksaan contoh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan asumsi dan kesimpulan paritas secara jelas.</li>
    <li>Menyusun bukti langsung dengan parameter bulat.</li>
    <li>Membuktikan implikasi melalui kontraposisi yang ekuivalen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat, genap berarti $n=2k$ dan ganjil berarti $n=2k+1$, dengan $k\in\mathbb Z$. Kontraposisi implikasi “jika $P$, maka $Q$” berbunyi “jika bukan $Q$, maka bukan $P$”; keduanya ekuivalen. Dalam penerapan paritas, negasi dari “$n$ ganjil” untuk bilangan bulat dapat dinyatakan sebagai “$n$ genap”, setelah sifat bahwa bilangan bulat memiliki salah satu dari dua bentuk paritas itu tersedia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bukti langsung, mulai dari asumsi, substitusikan bentuk $2k$ atau $2k+1$, lalu capai bentuk kesimpulan. Untuk kontraposisi, tulis dahulu implikasi kebalikan yang ekuivalen, nyatakan asumsi negasinya, dan buktikan kesimpulan negasinya. Jangan menukar kontraposisi dengan konvers: “jika $Q$, maka $P$” bukan kontraposisi dari “jika $P$, maka $Q$”.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan langsung bahwa jika $n$ genap, maka $n^2+4n$ genap. Tulis $n=2k$. Maka $n^2+4n=4k^2+8k=2(2k^2+4k)$; parameter bulat, sehingga hasilnya genap.</li>
    <li><strong>Latihan 1:</strong> Buktikan dengan kontraposisi: jika $m^2$ ganjil, maka $m$ ganjil. <strong>Kunci:</strong> Kontraposisinya: jika $m$ genap, maka $m^2$ genap. Tulis $m=2k$; maka $m^2=4k^2=2(2k^2)$, jadi genap. Karena kontraposisi ekuivalen, klaim terbukti.</li>
    <li><strong>Latihan 2:</strong> Buktikan langsung bahwa jumlah tiga bilangan genap genap. <strong>Kunci:</strong> Tulis bilangan itu $2a,2b,2c$, dengan $a,b,c\in\mathbb Z$. Jumlahnya $2a+2b+2c=2(a+b+c)$; parameter bulat, maka jumlah genap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan terbatas pada bukti langsung dan kontraposisi mengenai paritas. Pembahasan umum tentang struktur bukti milik Buku 14; kontradiksi milik Buku 16; penyangkal, kasus, dan konstruktif milik Buku 17; induksi milik Buku 18–19; sedangkan logika proposisional dan predikat termasuk Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan ini menggabungkan definisi A dan aturan operasi B–D, sekaligus melatih pemilihan bentuk bukti yang sesuai. Sumber: Hammack, R. (2018), Book of Proof, Bab 4.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa beberapa nilai saja tidak membuktikan klaim untuk semua bilangan bulat. Dalam kontraposisi, pembaca perlu menegasikan kesimpulan dan asumsi secara tepat, bukan sekadar membalik urutan keduanya.</p>

  <p><strong>Catatan:</strong> Sebelum menulis aljabar, pastikan bentuk bukti yang dipakai sesuai dengan klaim.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pembuktian Langsung Keterbagian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun bukti keterbagian dari definisi hasil kali dengan bilangan bulat, lalu menggunakan definisi itu untuk membuktikan sifat linear, transitivitas, dan identitas polinomial. Setiap pernyataan $a\mid b$ di bab ini mensyaratkan $a\ne 0$.</p>

  <details>
  <summary><h3>A. Definisi habis dibagi dengan syarat pembagi tak nol ($a\ne 0$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan $a\mid b$ menjadi persamaan hasil kali dengan faktor bulat. Pembaca juga dapat memeriksa syarat bahwa pembagi tidak nol sebelum menggunakan notasi keterbagian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna pembagi dan hasil bagi bulat.</li>
    <li>Peran syarat $a\ne 0$ dalam notasi.</li>
    <li>Penggunaan definisi untuk membuktikan keterbagian langsung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a,b\in\mathbb Z$, pernyataan $a\mid b$ berarti $a\ne 0$ dan terdapat $k\in\mathbb Z$ sehingga $b=ak$. Bilangan $a$ disebut pembagi, $b$ disebut yang dibagi, dan $k$ adalah hasil bagi bulat yang menjadi saksi. Karena $0\cdot k=0$ untuk setiap bilangan bulat $k$, definisi tanpa syarat $a\ne0$ akan membuat $0\mid0$ tampak benar; konvensi bab ini secara tegas mengecualikannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $a\mid b$: (1) nyatakan bahwa $a\ne0$; (2) cari suatu $k\in\mathbb Z$; (3) tunjukkan persis bahwa $b=ak$. Untuk membuktikan bahwa $a\nmid b$, cukup tunjukkan tidak ada hasil bagi bulat yang memenuhi persamaan tersebut. Jangan mengganti syarat hasil bagi bulat dengan hasil bagi real.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $7\mid -42$. Karena $7\ne0$ dan $-42=7(-6)$ dengan $-6\in\mathbb Z$, definisi memberi $7\mid-42$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $-8\mid 56$. <strong>Kunci:</strong> $-8\ne0$ dan $56=(-8)(-7)$, dengan $-7\in\mathbb Z$. Jadi $-8\mid56$.</li>
    <li><strong>Latihan 2:</strong> Apakah $0\mid0$ berlaku menurut konvensi bab ini? <strong>Kunci:</strong> Tidak. Notasi $a\mid b$ mensyaratkan $a\ne0$, sedangkan pembaginya di sini $0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menetapkan definisi dan pemakaian saksi hasil bagi bulat. Notasi dan bahasa umum bukti dirujuk ke Buku 14; pembuktian dengan kontradiksi, kasus, konstruksi, induksi, atau pengembangan logika tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar bagi linearitas, transitivitas, dan identitas polinomial pada subbab berikutnya. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menyebut hasil bagi pecahan sebagai saksi; perbaikannya, pastikan saksi berada di $\mathbb Z$. Kesalahan lain ialah menulis $0\mid b$; notasi tersebut tidak sah menurut konvensi karena pembaginya nol.</p>

  <p><strong>Catatan:</strong> Dalam setiap bukti, tuliskan saksi bulat secara eksplisit agar penggunaan definisi dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Sifat linearitas keterbagian $a\mid b$ dan $a\mid c$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa pembagi bersama tetap membagi kombinasi linear bilangan-bilangan yang dibaginya. Pembaca dapat menunjukkan saksi hasil bagi untuk kombinasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi dua keterbagian memakai hasil bagi bulat.</li>
    <li>Penjumlahan, pengurangan, dan pengalian dengan bilangan bulat.</li>
    <li>Penulisan saksi bagi kombinasi linear.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $a,b,c\in\mathbb Z$, dengan $a\ne0$. Jika $a\mid b$ dan $a\mid c$, maka ada $m,n\in\mathbb Z$ sehingga $b=am$ dan $c=an$. Untuk sembarang $r,s\in\mathbb Z$, kombinasi linear $rb+sc$ juga merupakan kelipatan $a$, sebab $rb+sc=a(rm+sn)$ dan $rm+sn\in\mathbb Z$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $a\mid(rb+sc)$: (1) gunakan $a\mid b$ untuk memperoleh $b=am$; (2) gunakan $a\mid c$ untuk memperoleh $c=an$; (3) substitusikan: $rb+sc=ram+san=a(rm+sn)$; (4) periksa $rm+sn\in\mathbb Z$ serta $a\ne0$. Kasus khususnya mencakup $a\mid(b+c)$, $a\mid(b-c)$, dan $a\mid rb$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Diketahui $6\mid18$ dan $6\mid30$. Buktikan $6\mid(2\cdot18-30)$. Tulis $18=6\cdot3$ dan $30=6\cdot5$. Maka $2\cdot18-30=6(2\cdot3-5)=6\cdot1$. Karena $1\in\mathbb Z$ dan $6\ne0$, keterbagian terbukti.</li>
    <li><strong>Latihan 1:</strong> Jika $4\mid x$ dan $4\mid y$, buktikan $4\mid(3x+2y)$. <strong>Kunci:</strong> Ambil $x=4m$ dan $y=4n$, dengan $m,n\in\mathbb Z$. Maka $3x+2y=4(3m+2n)$; faktor dalam kurung bulat dan $4\ne0$.</li>
    <li><strong>Latihan 2:</strong> Jika $-5\mid u$ dan $-5\mid v$, buktikan $-5\mid(7u-v)$. <strong>Kunci:</strong> Ada $p,q\in\mathbb Z$ dengan $u=-5p$ dan $v=-5q$. Jadi $7u-v=(-5)(7p-q)$, dengan $7p-q\in\mathbb Z$ dan $-5\ne0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya adalah membangun saksi dari dua keterbagian yang diketahui. Subbab ini tidak membahas cara menemukan pembagi bersama; logika umum bukti milik Rumpun 01–02, sedangkan kontradiksi, induksi, dan bukti berbasis kasus berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Linearitas akan dipakai ketika suatu ekspresi diuraikan menjadi jumlah atau selisih kelipatan pembagi yang sama. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah tidak menyebutkan bahwa hasil bagi gabungan, seperti $rm+sn$, masih bulat; tuliskan alasan itu. Pastikan pula pembagi bersama tidak nol sebelum menyimpulkan keterbagian.</p>

  <p><strong>Catatan:</strong> Koefisien $r$ dan $s$ harus bulat agar saksi yang dibentuk tetap dijamin bulat.</p>

  </details>

  <details>
  <summary><h3>C. Sifat transitivitas keterbagian pada bilangan bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa keterbagian berantai pada bilangan bulat menghasilkan keterbagian langsung. Pembaca dapat menelusuri bagaimana dua hasil bagi bulat membentuk saksi baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis $a\mid b$ dan $b\mid c$.</li>
    <li>Perkalian saksi hasil bagi.</li>
    <li>Pemeriksaan syarat pembagi tak nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a,b,c\in\mathbb Z$, transitivitas menyatakan bahwa jika $a\mid b$ dan $b\mid c$, maka $a\mid c$. Dari $a\mid b$ diketahui $a\ne0$ dan terdapat $m\in\mathbb Z$ dengan $b=am$. Dari $b\mid c$ diketahui $b\ne0$ dan terdapat $n\in\mathbb Z$ dengan $c=bn$. Syarat $b\ne0$ adalah bagian dari hipotesis kedua, bukan asumsi yang boleh diabaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari saksi $m,n$ tersebut, substitusikan persamaan pertama ke persamaan kedua: $c=bn=(am)n=a(mn)$. Karena hasil kali dua bilangan bulat $mn$ adalah bilangan bulat, dan $a\ne0$, definisi memberi $a\mid c$. Susunan ini merupakan bukti langsung: hipotesis diubah bertahap menjadi bentuk definisi untuk kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $9\mid27$ dan $27\mid135$, maka $9\mid135$. Memang, $27=9\cdot3$ dan $135=27\cdot5$. Substitusi memberi $135=9(3\cdot5)=9\cdot15$, dengan $15\in\mathbb Z$ dan $9\ne0$.</li>
    <li><strong>Latihan 1:</strong> Jika $-4\mid20$ dan $20\mid100$, buktikan $-4\mid100$. <strong>Kunci:</strong> Tulis $20=(-4)(-5)$ dan $100=20\cdot5$. Maka $100=(-4)((-5)5)=(-4)(-25)$; saksi $-25$ bulat dan $-4\ne0$.</li>
    <li><strong>Latihan 2:</strong> Jika $a\mid b$ dan $b\mid c$, jelaskan mengapa $a=0$ tidak mungkin. <strong>Kunci:</strong> Dari $a\mid b$ menurut konvensi diperoleh $a\ne0$. Jadi hipotesis itu sendiri menyingkirkan $a=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan satu sifat berantai melalui substitusi saksi. Tidak dibahas pembuktian dengan kontradiksi dari Buku 16, induksi dari Buku 18–19, atau teori urutan pembagi.</p>

  <h4>Keterkaitan</h4>
  <p>Transitivitas memungkinkan pembaca menggabungkan dua tahap keterbagian tanpa mengubah makna hasil bagi bulat. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyatakan $c=a(m+n)$; substitusi yang benar menghasilkan $c=a(mn)$. Jangan pula menganggap $b$ boleh nol, sebab $b\mid c$ mensyaratkan $b\ne0$.</p>

  <p><strong>Catatan:</strong> Perhatikan urutan saksi: saksi dari $a\mid b$ dikalikan dengan saksi dari $b\mid c$.</p>

  </details>

  <details>
  <summary><h3>D. Keterbagian pada ekspresi polinomial sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali faktor yang membuat suatu ekspresi polinomial menjadi kelipatan pembagi. Pembaca dapat menggunakan identitas aljabar dan saksi bulat untuk menyusun bukti langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas selisih kuadrat dan faktor bersama.</li>
    <li>Perubahan bentuk polinomial menjadi hasil kali.</li>
    <li>Pemeriksaan bahwa faktor pendamping bernilai bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a\ne0$, menyatakan $a\mid P(n)$ berarti mencari $q\in\mathbb Z$ sehingga $P(n)=aq$. Jika suatu identitas menghasilkan $P(n)=aQ(n)$ dan $Q(n)\in\mathbb Z$ untuk $n$ bulat, maka definisi keterbagian langsung terpenuhi. Identitas aljabar saja belum cukup jika faktor yang tersisa tidak terbukti bulat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkahnya: (1) tulis ekspresi yang hendak dibuktikan habis dibagi; (2) faktorkan atau gunakan identitas yang tepat; (3) pisahkan faktor $a$; (4) tunjukkan faktor sisanya bilangan bulat; (5) nyatakan $a\ne0$. Misalnya, $x^2-y^2=(x-y)(x+y)$, sehingga bila $a\mid(x-y)$ dan $x+y\in\mathbb Z$, maka $a\mid(x^2-y^2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $5\mid(x-2)$ untuk $x\in\mathbb Z$, buktikan $5\mid(x^2-4)$. Ada $k\in\mathbb Z$ dengan $x-2=5k$. Karena $x^2-4=(x-2)(x+2)$, diperoleh $x^2-4=5[k(x+2)]$. Faktor dalam kurung bulat dan $5\ne0$, jadi keterbagian terbukti.</li>
    <li><strong>Latihan 1:</strong> Buktikan $3\mid(n^2+n)$ untuk setiap $n\in\mathbb Z$ yang memenuhi $3\mid n$. <strong>Kunci:</strong> Tulis $n=3k$, $k\in\mathbb Z$. Maka $n^2+n=3k(3k+1)=3[k(3k+1)]$; faktor kurung bulat dan $3\ne0$.</li>
    <li><strong>Latihan 2:</strong> Jika $7\mid(t+1)$, buktikan $7\mid(t^2-1)$. <strong>Kunci:</strong> Ada $r\in\mathbb Z$ dengan $t+1=7r$. Karena $t^2-1=(t+1)(t-1)$, diperoleh $t^2-1=7[r(t-1)]$. Saksi itu bulat dan $7\ne0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Yang dibahas hanya pemfaktoran sederhana dan penggantian dengan saksi keterbagian. Pembahasan tidak mencakup metode konstruktif umum, induksi polinomial, maupun teori polinomial di luar identitas yang diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas aljabar menghubungkan bentuk polinomial dengan sifat linear dan definisi keterbagian pada subbab sebelumnya. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat berhenti setelah memfaktorkan tanpa menunjukkan faktor pembagi yang dituju; tuliskan bentuk $P(n)=aQ(n)$. Pastikan pula semua variabel dan faktor saksi bernilai bulat.</p>

  <p><strong>Catatan:</strong> Pilih identitas yang benar-benar menghasilkan faktor yang sesuai dengan pembagi pada klaim.</p>

  </details>

  <details>
  <summary><h3>E. Bukti langsung kelipatan bilangan prima kecil ($3, 5, 7$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbagian oleh $3$, $5$, atau $7$ dengan menampilkan hasil bagi bulat. Pembaca dapat membedakan bukti kelipatan tertentu dari aturan uji habis dibagi yang lebih luas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan bentuk hasil kali untuk pembagi prima kecil.</li>
    <li>Pemeriksaan hasil bagi berupa bilangan bulat.</li>
    <li>Pembuktian klaim spesifik tanpa mengandalkan aturan hafalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $p\in\{3,5,7\}$, pernyataan $p\mid N$ berarti $p\ne0$ dan ada $q\in\mathbb Z$ dengan $N=pq$. Bilangan $3,5,7$ memang tidak nol, tetapi bukti tetap perlu menunjukkan $q$ bulat. Sebutan prima tidak mengubah definisi keterbagian dan tidak menggantikan penulisan saksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk klaim numerik, cari atau hitung $q=N/p$, lalu verifikasi persamaan $N=pq$ dan $q\in\mathbb Z$. Untuk klaim yang melibatkan parameter bulat, uraikan ekspresi hingga tampak faktor $p$ dan pastikan faktor sisanya bulat. Hindari membulatkan hasil bagi atau menyimpulkan keterbagian hanya dari kedekatan nilai.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $3\mid(3n+12)$ untuk setiap $n\in\mathbb Z$. Faktorkan $3n+12=3(n+4)$. Karena $n+4\in\mathbb Z$ dan $3\ne0$, definisi memberi $3\mid(3n+12)$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $5\mid(20m-15)$ untuk setiap $m\in\mathbb Z$. <strong>Kunci:</strong> $20m-15=5(4m-3)$. Untuk $m$ bulat, $4m-3$ bulat; selain itu $5\ne0$. Jadi $5\mid(20m-15)$.</li>
    <li><strong>Latihan 2:</strong> Buktikan $7\mid(14r+21)$ untuk setiap $r\in\mathbb Z$. <strong>Kunci:</strong> $14r+21=7(2r+3)$ dan $2r+3\in\mathbb Z$. Karena $7\ne0$, definisi memberi $7\mid(14r+21)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan bukti langsung untuk contoh bentuk kelipatan tertentu, bukan merumuskan atau membuktikan seluruh kriteria desimal keterbagian. Logika umum berada di Rumpun 01–02; pembuktian melalui kasus atau kontradiksi berada di luar bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh-contoh ini menerapkan definisi pada subbab A serta pemfaktoran yang dibahas pada subbab D. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyatakan suatu ekspresi habis dibagi hanya karena koefisiennya tampak terkait dengan pembagi; faktorkan secara tepat. Pastikan parameter bulat agar hasil bagi yang ditunjukkan benar-benar bulat.</p>

  <p><strong>Catatan:</strong> Bukti setiap contoh cukup berdiri pada persamaan hasil kali dan saksi yang memenuhi definisi.</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa syarat $a\ne 0$ dan hasil bagi bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa bukti keterbagian dengan daftar syarat yang eksplisit. Pembaca dapat menemukan apakah pembagi tak nol dan apakah saksi hasil bagi benar-benar bilangan bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan pembagi pada klaim dan setiap penggunaan notasi.</li>
    <li>Pemeriksaan persamaan hasil kali dan domain saksi.</li>
    <li>Pemisahan antara bentuk aljabar benar dan kesimpulan keterbagian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klaim $a\mid b$ sah menurut konvensi bab ini apabila $a,b\in\mathbb Z$, $a\ne0$, dan tersedia $k\in\mathbb Z$ dengan $b=ak$. Ketiga hal itu, yaitu domain bilangan bulat, syarat pembagi tak nol, dan saksi hasil bagi bulat, merupakan pemeriksaan inti. Persamaan numerik tanpa pemeriksaan domain belum lengkap sebagai bukti keterbagian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa berikut sebelum menutup bukti: (1) apakah semua variabel yang relevan dinyatakan bulat? (2) apakah pembagi yang ditulis di sebelah kiri $\mid$ tidak nol? (3) apakah bentuk yang dibuktikan sama dengan $ak$? (4) apakah $k$ telah ditunjukkan sebagai bilangan bulat, bukan sekadar bilangan real? (5) apakah substitusi dan penyederhanaan mempertahankan kesamaan? Jika semua jawaban ya, definisi keterbagian dapat diterapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Periksa klaim $a\mid(3a+2)$ untuk $a=4$. Pembaginya $4\ne0$, dan $3(4)+2=14$ bukan kelipatan $4$: jika $14=4k$, maka $k=14/4=7/2$, yang bukan bilangan bulat. Jadi klaim $4\mid14$ tidak benar.</li>
    <li><strong>Latihan 1:</strong> Periksa bukti yang mengklaim $6\mid(18x)$ dengan saksi $3x$, untuk $x\in\mathbb Z$. <strong>Kunci:</strong> Pembagi $6$ tidak nol; $18x=6(3x)$; dan $3x\in\mathbb Z$ karena $x$ bulat. Semua syarat terpenuhi, sehingga klaim benar.</li>
    <li><strong>Latihan 2:</strong> Tentukan cacat pada klaim $0\mid10$ yang didasarkan pada persamaan $10=0k$. <strong>Kunci:</strong> Tidak ada $k$ yang membuat $0k=10$, dan, lebih mendasar, notasi $0\mid10$ tidak diizinkan karena pembagi harus tak nol. Jadi klaim tersebut tidak berlaku.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa ini menilai bukti keterbagian langsung dan tidak membahas penyangkal umum, pembuktian per kasus, atau konstruksi bukti dari Buku 17. Kontradiksi dan induksi masing-masing menjadi cakupan Buku 16 serta Buku 18–19, bukan alat yang dikembangkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini merangkum syarat yang dipakai dalam definisi, linearitas, transitivitas, dan contoh polinomial pada bab ini. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah memeriksa persamaan tetapi melewatkan $a\ne0$; periksa pembagi sebelum menerapkan definisi. Kesalahan kedua ialah menerima hasil bagi pecahan; tuntut bukti bahwa saksinya anggota $\mathbb Z$.</p>

  <p><strong>Catatan:</strong> Terapkan daftar periksa ini pada setiap klaim $a\mid b$, bukan hanya pada contoh numerik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pembuktian Langsung Kesamaan dan Identitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca membuktikan kesamaan dengan aturan aljabar yang sah, baik dengan mengolah satu ruas maupun dengan membandingkan bentuk kedua ruas. Fokusnya mencakup identitas dan kesamaan rasional, dengan perhatian khusus agar langkah pembuktian tidak mengasumsikan kesimpulan yang hendak dibuktikan.</p>

  <details>
  <summary><h3>A. Strategi mengubah satu ruas menuju ruas lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun pembuktian kesamaan dengan memulai dari satu ruas dan menerapkan aturan aljabar hingga memperoleh ruas lainnya. Pembaca juga dapat menyebutkan alasan bagi setiap transformasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih ruas yang paling mudah diolah berdasarkan bentuknya.</li>
    <li>Menggunakan ekspansi, pengelompokan, atau pemfaktoran secara berurutan.</li>
    <li>Memastikan setiap perubahan mempertahankan nilai ekspresi pada domain yang dinyatakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan ekspresi $L=R$ berarti kedua ekspresi memiliki nilai sama untuk setiap masukan yang memenuhi domain pernyataan. Dalam strategi satu ruas, pembaca menunjukkan rantai kesamaan $L=E_1=E_2=\cdots=R$; setiap tanda sama dengan harus dibenarkan oleh aturan aljabar yang berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat domain dan kesamaan yang akan dibuktikan. 2. Pilih satu ruas yang bentuknya lebih rumit. 3. Terapkan satu identitas atau operasi sah pada satu langkah. 4. Ulangi hingga bentuk ruas lain diperoleh. Contohnya, $(u+v)^2-(u-v)^2=4uv$: mulai dari ruas kiri, ekspansi memberi $u^2+2uv+v^2-(u^2-2uv+v^2)=4uv$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $(x+3)^2-(x-1)^2=8x+8$ untuk setiap $x\in\mathbb R$. Dari ruas kiri, gunakan selisih kuadrat: $[(x+3)-(x-1)][(x+3)+(x-1)]=4(2x+2)=8x+8$. Jadi kesamaan terbukti.</li>
    <li><strong>Latihan 1:</strong> Buktikan $(t+4)^2-t^2=8t+16$. <strong>Kunci:</strong> Ruas kiri $=t^2+8t+16-t^2=8t+16$.</li>
    <li><strong>Latihan 2:</strong> Buktikan $3(y-2)+2(y+5)=5y+4$. <strong>Kunci:</strong> Ruas kiri $=3y-6+2y+10=5y+4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rantai transformasi kesamaan, bukan teori bahasa dan notasi bukti umum Buku 14. Pembuktian dengan kontradiksi, induksi, atau pembagian kasus berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Strategi ini menjadi dasar untuk melihat kesamaan sebagai rangkaian bentuk ekuivalen dan melengkapi strategi bentuk bersama pada Subbab B. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah melompati transformasi sehingga alasan kesamaan tidak tampak. Pembaca dapat menuliskan ekspansi antara; kesalahan lain ialah membagi dengan ekspresi yang mungkin nol, sehingga syarat ketaknolannya perlu diperiksa terlebih dahulu.</p>

  <p><strong>Catatan:</strong> Pilih langkah yang membuat bentuk makin dekat ke tujuan, bukan sekadar menambah panjang perhitungan.</p>

  </details>

  <details>
  <summary><h3>B. Strategi menyederhanakan kedua ruas ke bentuk bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kesamaan dengan menyederhanakan masing-masing ruas secara terpisah hingga keduanya menjadi bentuk yang sama. Pembaca dapat menjaga agar penyederhanaan pada satu ruas tidak bergantung pada kesimpulan tentang ruas lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan bentuk sederhana yang dapat dicapai dari kedua ruas.</li>
    <li>Menyederhanakan setiap ruas menggunakan aturan yang berlaku.</li>
    <li>Menyatakan secara eksplisit bahwa hasil akhir kedua ruas identik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk bersama adalah ekspresi $C$ yang diperoleh secara sah dari kedua ruas: $L=C$ dan $R=C$. Dengan transitivitas kesamaan, diperoleh $L=R$. Bentuk bersama tidak harus paling pendek; yang diperlukan ialah kesamaan transformasi dan keberlakuannya pada domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis transformasi ruas kiri tanpa mengubah ruas kanan. 2. Sederhanakan ruas kanan secara terpisah. 3. Bandingkan hasil akhir. Misalnya, jika $L=4(x+1)-2x+3$ dan $R=3x+2+(5-x)$, maka $L=4x+4-2x+3=2x+7$, sedangkan $R=3x+2+5-x=2x+7$; jadi $L=R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $2(a+3)+a-1=4a+5-(a-2)$. Ruas kiri menyederhana menjadi $3a+5$. Ruas kanan menjadi $4a+5-a+2=3a+7$, sehingga pernyataan ini tidak benar. Contoh ini menunjukkan bahwa bentuk bersama yang berbeda tidak membuktikan kesamaan; untuk bentuk yang benar, ubah ruas kanan menjadi $4a+3-(a-2)=3a+5$. Maka kedua ruas sama dengan $3a+5$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $5(p-1)+2p=3p+2(p-1)-3$. <strong>Kunci:</strong> Ruas kiri $=5p-5+2p=7p-5$. Ruas kanan $=3p+2p-2-3=5p-5$. Karena hasilnya berbeda, pernyataan tersebut salah, misalnya saat $p=0$.</li>
    <li><strong>Latihan 2:</strong> Buktikan $2(q+4)+3q=4q+2(q+2)$. <strong>Kunci:</strong> Ruas kiri $=2q+8+3q=5q+8$. Ruas kanan $=4q+2q+4=6q+4$. Kesamaan tidak berlaku umum, misalnya $q=0$ memberi $8\ne4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus subbab ini adalah membandingkan dua penyederhanaan langsung, bukan mencari contoh penyangkal sebagai metode pembuktian. Pembahasan penyangkal dan kasus ditempatkan di Buku 17; logika formal mengikuti Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk bersama merupakan alternatif dari strategi satu ruas pada Subbab A. Pemeriksaan kedua ruas juga membantu pembaca mendeteksi pernyataan yang keliru sebelum menyusun pembuktian panjang. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua ruas sama hanya karena tampak mirip adalah keliru; sederhanakan keduanya secara terpisah. Contoh di atas sengaja memperlihatkan bahwa hasil yang berbeda justru menolak klaim kesamaan umum, bukan membuktikannya.</p>

  <p><strong>Catatan:</strong> Contoh dan kunci latihan pada subbab ini mencakup pemeriksaan kesamaan yang benar maupun klaim yang gagal.</p>

  </details>

  <details>
  <summary><h3>C. Identitas aljabar dan pemfaktoran dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali identitas aljabar dasar dan menggunakannya untuk membuktikan kesamaan polinomial. Pembaca dapat memilih antara ekspansi dan pemfaktoran sesuai bentuk yang hendak diperoleh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas kuadrat jumlah dan kuadrat selisih.</li>
    <li>Identitas selisih dua kuadrat.</li>
    <li>Faktor persekutuan dan distribusi sebagai operasi yang saling terkait.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas aljabar adalah kesamaan yang benar untuk setiap nilai variabel pada domainnya. Identitas dasar meliputi $(r+s)^2=r^2+2rs+s^2$, $(r-s)^2=r^2-2rs+s^2$, dan $r^2-s^2=(r-s)(r+s)$. Pemfaktoran menulis suatu polinomial sebagai hasil kali ekspresi yang lebih sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah suku-suku membentuk pola identitas. 2. Jika ada faktor persekutuan, keluarkan terlebih dahulu. 3. Gunakan identitas yang sesuai dan tunjukkan kesamaan hasilnya. Sebagai contoh pola, $m^2+2mn+n^2$ dapat dikenali sebagai $(m+n)^2$, sedangkan $m^2-n^2$ difaktorkan menjadi $(m-n)(m+n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $6z^2-24=6(z-2)(z+2)$. Ruas kiri dapat ditulis $6(z^2-4)$. Karena $z^2-4=z^2-2^2=(z-2)(z+2)$, ruas kiri menjadi $6(z-2)(z+2)$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $(w-5)^2=w^2-10w+25$. <strong>Kunci:</strong> Ekspansi ruas kiri memberi $w^2-2(w)(5)+25=w^2-10w+25$.</li>
    <li><strong>Latihan 2:</strong> Faktorkan $9c^2+12c+4$. <strong>Kunci:</strong> Karena $9c^2=(3c)^2$, $4=2^2$, dan suku tengah $2(3c)(2)=12c$, bentuk tersebut sama dengan $(3c+2)^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan identitas polinomial dasar dalam pembuktian langsung. Ia tidak mengembangkan teori persamaan, pembuktian dengan kontradiksi, atau metode induksi yang dibahas pada buku lain.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas dapat dibuktikan dengan strategi satu ruas pada Subbab A atau dengan menyederhanakan kedua ruas seperti pada Subbab B. Pemfaktoran juga mendukung manipulasi kesamaan rasional pada Subbab D, setelah syarat domain diperiksa. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan lazim ialah menulis $(r+s)^2=r^2+s^2$ dengan menghilangkan suku tengah. Perbaikannya ialah mengalikan $(r+s)(r+s)$ atau memakai rumus lengkap $r^2+2rs+s^2$.</p>

  <p><strong>Catatan:</strong> Identitas yang dipakai harus dicocokkan dengan tanda dan koefisien setiap suku.</p>

  </details>

  <details>
  <summary><h3>D. Kesamaan bilangan rasional dengan syarat penyebut tak nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kesamaan ekspresi rasional dengan memperhatikan domain dan aturan perkalian silang. Pembaca dapat menjelaskan mengapa penyebut harus tak nol sebelum menggunakan sifat perkalian atau pembagian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain ekspresi rasional ditentukan oleh penyebut.</li>
    <li>Perkalian silang mempertahankan kesamaan jika penyebut terkait tak nol.</li>
    <li>Faktorisasi dapat memperjelas kesamaan, tetapi tidak menghapus larangan nilai yang membuat penyebut nol pada ekspresi asal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi $a/b$ terdefinisi hanya jika $b\ne0$. Untuk $b\ne0$ dan $d\ne0$, kesamaan $a/b=c/d$ setara dengan $ad=bc$, sebab kedua ruas dapat dikalikan dengan $bd$, yang tak nol. Syarat domain tetap melekat meskipun faktor penyebut kemudian dapat dicoret.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat nilai yang dilarang oleh setiap penyebut. 2. Kalikan kedua ruas dengan hasil kali penyebut yang tak nol, atau gunakan perkalian silang dengan syaratnya. 3. Sederhanakan dan simpulkan kesamaan hanya pada domain asal. Contoh: untuk $x\ne0$ dan $x+1\ne0$, $\frac{2}{x}=\frac{6}{3x}$, sebab perkalian silang memberi $2(3x)=6x$, suatu kesamaan benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $\frac{y+2}{y-1}=1+\frac{3}{y-1}$ untuk $y\ne1$. Ruas kanan dapat ditulis $\frac{y-1}{y-1}+\frac{3}{y-1}=\frac{y+2}{y-1}$. Syarat $y\ne1$ memastikan penyebut tak nol.</li>
    <li><strong>Latihan 1:</strong> Buktikan $\frac{5}{r+2}=\frac{10}{2r+4}$ untuk $r\ne-2$. <strong>Kunci:</strong> Karena $2r+4=2(r+2)$, ruas kanan $=\frac{10}{2(r+2)}=\frac{5}{r+2}$; pembatalan sah sebab $r+2\ne0$.</li>
    <li><strong>Latihan 2:</strong> Apakah $\frac{s}{s-3}=\frac{2s}{2s-6}$ berlaku? <strong>Kunci:</strong> Ya, untuk $s\ne3$. Penyebut kanan $2(s-3)$, sehingga ruas kanan sama dengan $\frac{2s}{2(s-3)}=\frac{s}{s-3}$; nilai $s=3$ tetap dikecualikan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada kesamaan ekspresi rasional dan syarat penyebut tak nol. Notasi keterbagian $a\mid b$ tidak menjadi alat di sini; jika digunakan dalam konteks lain, konvensi buku mensyaratkan $a\ne0$.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah pembuktian menggabungkan transformasi satu ruas dan pemfaktoran dasar, tetapi menambahkan pemeriksaan domain yang tidak boleh diabaikan. Keterampilan ini melengkapi identitas aljabar pada Subbab C. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor $y-1$ tanpa menyatakan $y\ne1$ dapat memasukkan nilai yang membuat ekspresi asal tak terdefinisi. Nyatakan syarat domain sebelum mencoret, lalu pertahankan syarat itu dalam kesimpulan.</p>

  <p><strong>Catatan:</strong> Kesamaan rasional berlaku pada domain yang dinyatakan, bukan otomatis untuk semua bilangan real.</p>

  </details>

  <details>
  <summary><h3>E. Menghindari jebakan mengandaikan kesamaan di awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan penggunaan kesamaan yang telah diketahui dari penggunaan kesimpulan yang belum terbukti. Pembaca dapat menyusun pembuktian langsung yang menghasilkan kesamaan sasaran melalui transformasi beralasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan titik awal dari hipotesis atau definisi yang tersedia.</li>
    <li>Tidak memakai kesamaan sasaran sebagai alasan bagi langkah antara.</li>
    <li>Memeriksa arah implikasi ketika melakukan operasi pada kedua ruas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian langsung kesamaan harus menurunkan $L=R$ dari fakta yang tersedia dengan aturan sah. Penalaran melingkar terjadi jika suatu langkah dibenarkan hanya dengan menganggap $L=R$, padahal $L=R$ itulah yang sedang dibuktikan. Transformasi ekuivalen dapat dibalik hanya bila syaratnya, seperti pembagi tak nol, dipenuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan asumsi yang memang diberikan. 2. Mulai dari ekspresi atau fakta yang dapat dibenarkan, bukan dari klaim sasaran sebagai fakta. 3. Tunjukkan alasan tiap perubahan. 4. Akhiri dengan bentuk yang diminta. Contoh: untuk membuktikan $5(2n+1)-3(3n-2)=n+11$, hitung ruas kiri: $10n+5-9n+6=n+11$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Seorang penulis hendak membuktikan $2(k+1)+k=3k+2$. Pembuktian yang sah dimulai dari ruas kiri: $2(k+1)+k=2k+2+k=3k+2$. Menulis “karena kedua ruas sama” sebagai alasan langkah pertama hanya mengulang kesimpulan, bukan membuktikannya.</li>
    <li><strong>Latihan 1:</strong> Buktikan $4(m-2)+m=5m-8$. <strong>Kunci:</strong> Ruas kiri $=4m-8+m=5m-8$, sehingga sama dengan ruas kanan.</li>
    <li><strong>Latihan 2:</strong> Periksa klaim $3(v+1)-v=2v+4$. <strong>Kunci:</strong> Ruas kiri $=3v+3-v=2v+3$, bukan $2v+4$. Jadi klaim tidak benar; jangan menjadikan kesamaan itu sebagai asumsi untuk membuktikannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyoroti ketelitian dalam pembuktian langsung kesamaan. Pembuktian dengan kontradiksi termasuk Buku 16, sedangkan teori umum penyusunan bukti mengikuti Buku 14; metode lain seperti penyangkal dan induksi berada di luar bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan langkah yang sah melengkapi seluruh strategi bab ini: transformasi satu ruas, bentuk bersama, identitas, dan kesamaan rasional. Pembaca dapat memakai aturan aljabar yang dipelajari tanpa menjadikan target sebagai premis. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah menulis $L=R$ lalu memanipulasinya seolah-olah sudah diketahui benar. Perbaikannya ialah mulai dari salah satu ruas atau fakta yang diberikan dan menurunkan ruas lain langkah demi langkah.</p>

  <p><strong>Catatan:</strong> Kelancaran aljabar tidak menggantikan kebutuhan untuk menjelaskan dasar setiap langkah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pembuktian Langsung Ketaksamaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun pembuktian langsung ketaksamaan real dengan bertumpu pada sifat urutan, operasi, dan kuadrat nonnegatif. Pembaca juga berlatih menentukan arah perkalian, mengenali kesamaan, dan menuliskan kesimpulan yang sesuai dengan hipotesis.</p>

  <details>
  <summary><h3>A. Aksioma urutan dan sifat penjumlahan pada bilangan real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan sifat urutan real dan sifat penjumlahan untuk membuktikan ketaksamaan langsung. Pembaca juga dapat menjelaskan mengapa penambahan bilangan yang sama mempertahankan arah ketaksamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan real bersifat transitif dan konsisten dengan penjumlahan.</li>
    <li>Ketaksamaan lemah dan ketat perlu dibedakan.</li>
    <li>Penjumlahan suku yang sama pada kedua ruas mempertahankan arah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan real $x,y$, notasi $x\le y$ berarti $x<y$ atau $x=y$. Sifat penjumlahan menyatakan bahwa jika $x\le y$, maka $x+c\le y+c$ untuk setiap $c\in\mathbb R$. Sifat ini juga berlaku untuk $<$: jika $x<y$, maka $x+c<y+c$. Urutan bersifat transitif: jika $x\le y$ dan $y\le z$, maka $x\le z$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $P\le Q$ secara langsung, pembaca dapat: (1) mulai dari hipotesis yang diberikan; (2) tambahkan bilangan yang sama pada kedua ruas, atau gunakan transitivitas; (3) tuliskan setiap penerapan sifat yang diperlukan; (4) akhiri dengan ketaksamaan yang diminta. Pengurangan $c$ dipahami sebagai penambahan $-c$, sehingga arah tidak berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $x\le y$, buktikan $2x+5\le 2y+5$. Dari $x\le y$, penambahan $x$ memberi $2x\le x+y$, sedangkan penambahan $y$ memberi $x+y\le 2y$. Dengan transitivitas, $2x\le2y$. Menambahkan $5$ pada kedua ruas menghasilkan $2x+5\le2y+5$.</li>
    <li><strong>Latihan 1:</strong> Jika $r<s$, buktikan $r-7<s-7$. <strong>Kunci:</strong> Karena $-7$ ditambahkan pada kedua ruas ketaksamaan $r<s$, sifat penjumlahan menghasilkan $r+(-7)<s+(-7)$, yaitu $r-7<s-7$.</li>
    <li><strong>Latihan 2:</strong> Jika $u\le v$ dan $v\le w$, buktikan $u+3\le w+3$. <strong>Kunci:</strong> Transitivitias memberi $u\le w$. Menambahkan $3$ pada kedua ruas menghasilkan $u+3\le w+3$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai sifat urutan real yang diperlukan untuk pembuktian langsung, bukan pengembangan bahasa atau notasi umum bukti yang menjadi cakupan Buku 14. Pembahasan tidak beralih ke kontradiksi, penyangkal, pembuktian kasus, konstruktif, induksi, atau teori logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat penjumlahan menjadi dasar untuk mengolah ketaksamaan sebelum memakai perkalian atau kuadrat pada subbab berikutnya. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang mengubah arah ketaksamaan setelah menambahkan bilangan yang sama; arah justru tetap. Kesalahan lain ialah menganggap $x\le y$ berarti $x<y$; tanda sama dengan harus tetap diperhitungkan.</p>

  <p><strong>Catatan:</strong> Setiap perubahan pada kedua ruas perlu disertai alasan sifat urutan yang digunakan.</p>

  </details>

  <details>
  <summary><h3>B. Perkalian ketaksamaan dengan bilangan positif dan negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah arah ketaksamaan dipertahankan atau dibalik saat kedua ruas dikalikan. Pembaca dapat menyusun pembuktian langsung yang menyebutkan tanda pengali secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengali positif mempertahankan arah ketaksamaan.</li>
    <li>Pengali negatif membalik arah ketaksamaan.</li>
    <li>Pengali nol menghasilkan kesamaan, bukan ketaksamaan ketat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $x<y$ dan $c>0$, maka $cx<cy$. Jika $x<y$ dan $c<0$, maka $cx>cy$. Untuk ketaksamaan lemah, $x\le y$ memberi $cx\le cy$ ketika $c>0$, dan $cx\ge cy$ ketika $c<0$. Jika $c=0$, kedua hasil kali sama dengan nol. Pembalikan arah terjadi karena perkalian dengan bilangan negatif mengubah urutan pada garis real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pembuktian, pembaca sebaiknya: (1) identifikasi kedua ruas yang dibandingkan; (2) nyatakan tanda pengali; (3) kalikan kedua ruas; (4) pertahankan arah jika pengali positif, balik arah jika negatif; dan (5) periksa kasus nol bila tanda pengali belum diketahui. Jangan membagi dengan suatu bilangan sebelum memastikan bilangan itu tidak nol dan tandanya diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $p<q$ dan $t<0$, buktikan $tp>tq$. Karena $t$ negatif, aturan perkalian ketaksamaan menyatakan bahwa mengalikan $p<q$ dengan $t$ membalik arah. Jadi $tp>tq$.</li>
    <li><strong>Latihan 1:</strong> Jika $m\le n$ dan $k>0$, buktikan $-km\ge-kn$. <strong>Kunci:</strong> Mengalikan $m\le n$ dengan $k>0$ memberi $km\le kn$. Mengalikan kedua ruas hasil itu dengan $-1$ membalik arah, sehingga $-km\ge-kn$.</li>
    <li><strong>Latihan 2:</strong> Jika $a<b$ dan $c<0$, tentukan hubungan antara $a/c$ dan $b/c$. <strong>Kunci:</strong> Karena $c<0$, maka $1/c<0$. Mengalikan $a<b$ dengan $1/c$ membalik arah, sehingga $a/c>b/c$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aturan operasi pada ketaksamaan dalam bilangan real, bukan pembuktian dengan kontradiksi dari Buku 16. Penanganan kasus yang luas, konstruksi, penyangkal, dan induksi berada di luar cakupan; bahasa dan notasi umum bukti dirujuk ke Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Aturan tanda ini melengkapi sifat penjumlahan pada Subbab A dan diperlukan saat suatu ketaksamaan dikalikan dengan faktor bertanda. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah mengalikan dengan bilangan negatif tanpa membalik arah. Pembaca juga dapat membagi dengan faktor yang mungkin nol; perbaikannya adalah memastikan tanda dan ketidaknolannya lebih dahulu.</p>

  <p><strong>Catatan:</strong> Tanda pengali merupakan bagian dari alasan, bukan detail yang boleh dihilangkan.</p>

  </details>

  <details>
  <summary><h3>C. Memanfaatkan sifat kuadrat nonnegatif $(a-b)^2\ge 0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengembangkan kuadrat selisih untuk memperoleh hubungan antara suku-suku real. Pembaca dapat menyatakan kondisi tepat saat kuadrat tersebut bernilai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat setiap bilangan real tidak negatif.</li>
    <li>Pengembangan $(a-b)^2$ menghasilkan ketaksamaan antara $a^2+b^2$ dan $2ab$.</li>
    <li>Kesamaan terjadi tepat ketika kedua bilangan sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $a,b\in\mathbb R$, berlaku $(a-b)^2\ge0$, sebab kuadrat bilangan real tidak negatif. Dengan mengembangkan kuadrat, diperoleh $a^2-2ab+b^2\ge0$, sehingga $a^2+b^2\ge2ab$. Kesamaan berlaku jika dan hanya jika $(a-b)^2=0$, yang ekuivalen dengan $a=b$. Pernyataan ini berlaku tanpa syarat bahwa $a$ dan $b$ positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperoleh ketaksamaan dari kuadrat selisih: (1) pilih selisih yang sesuai dengan bentuk sasaran; (2) nyatakan kuadratnya tidak negatif; (3) kembangkan; (4) susun ulang suku menggunakan sifat penjumlahan; (5) tentukan syarat kesamaan dari syarat kuadrat bernilai nol. Pembaca perlu memeriksa bahwa susunan ulang tidak melibatkan pembagian dengan bilangan yang tandanya belum diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $x^2+y^2\ge2xy$ untuk semua real $x,y$. Karena $(x-y)^2\ge0$, pengembangan memberi $x^2-2xy+y^2\ge0$. Menambahkan $2xy$ pada kedua ruas menghasilkan $x^2+y^2\ge2xy$. Kesamaan terjadi tepat ketika $x=y$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $r^2+s^2\ge-2rs$. <strong>Kunci:</strong> Dari $(r+s)^2\ge0$, diperoleh $r^2+2rs+s^2\ge0$. Mengurangi $2rs$ pada kedua ruas memberi $r^2+s^2\ge-2rs$. Kesamaan tepat saat $r=-s$.</li>
    <li><strong>Latihan 2:</strong> Buktikan $(u+v)^2\le2(u^2+v^2)$. <strong>Kunci:</strong> Karena $(u-v)^2\ge0$, maka $u^2-2uv+v^2\ge0$, sehingga $2uv\le u^2+v^2$. Menambahkan $u^2+v^2$ pada kedua ruas memberi $u^2+2uv+v^2\le2u^2+2v^2$, yaitu $(u+v)^2\le2(u^2+v^2)$. Kesamaan tepat saat $u=v$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya adalah penggunaan langsung kuadrat nonnegatif, bukan teori lengkap tentang ketaksamaan atau pembuktian dengan kontradiksi. Pembahasan tidak mencakup penyangkal, pembuktian kasus sebagai metode umum, konstruktif, induksi, maupun materi logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Kuadrat nonnegatif menjadi alat aljabar untuk menghasilkan ketaksamaan yang kemudian dapat digunakan dalam pembuktian rata-rata pada Subbab D. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat keliru menyimpulkan bahwa $2ab$ selalu nonnegatif; hal itu tidak benar jika tanda $a$ dan $b$ berbeda. Kesimpulan yang dijamin ialah $a^2+b^2\ge2ab$, bukan bahwa setiap suku di dalamnya positif.</p>

  <p><strong>Catatan:</strong> Pemeriksaan kondisi kesamaan harus mengikuti bentuk kuadrat yang digunakan.</p>

  </details>

  <details>
  <summary><h3>D. Ketaksamaan rata-rata aritmetika dan geometri dua variabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaksamaan rata-rata aritmetika dan geometri untuk dua bilangan real nonnegatif. Pembaca dapat menyebutkan syarat kesamaan serta menjelaskan mengapa asumsi nonnegatif diperlukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata aritmetika dua bilangan nonnegatif adalah $(x+y)/2$.</li>
    <li>Rata-rata geometri adalah $\sqrt{xy}$ untuk $x,y\ge0$.</li>
    <li>Kuadrat selisih akar menghasilkan hubungan kedua rata-rata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $x,y\ge0$, rata-rata aritmetika dua bilangan tersebut adalah $(x+y)/2$, sedangkan rata-rata geometrinya adalah $\sqrt{xy}$, dengan akar kuadrat nonnegatif. Ketaksamaan yang dimaksud ialah $(x+y)/2\ge\sqrt{xy}$. Syarat $x,y\ge0$ memastikan akar terdefinisi dalam bilangan real dan memungkinkan penggunaan akar nonnegatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti langsungnya: (1) karena $x,y\ge0$, akar $\sqrt{x}$ dan $\sqrt{y}$ terdefinisi; (2) gunakan $(\sqrt{x}-\sqrt{y})^2\ge0$; (3) kembangkan menjadi $x-2\sqrt{xy}+y\ge0$; (4) susun ulang sehingga $x+y\ge2\sqrt{xy}$; (5) bagi kedua ruas dengan $2>0$, sehingga arah tetap. Kesamaan terjadi jika dan hanya jika $\sqrt{x}=\sqrt{y}$, atau $x=y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan rata-rata aritmetika dari $4$ dan $9$ tidak kurang dari rata-rata geometrinya. Keduanya nonnegatif, sehingga ketaksamaan berlaku: $(4+9)/2\ge\sqrt{4\cdot9}$. Secara numerik, $13/2\ge6$, atau $6{,}5\ge6$. Ketaksamaan ketat karena $4\ne9$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $(1+t)/2\ge\sqrt t$ untuk $t\ge0$, dan tentukan kesamaannya. <strong>Kunci:</strong> Dari $(1-\sqrt t)^2\ge0$ diperoleh $1-2\sqrt t+t\ge0$, jadi $1+t\ge2\sqrt t$. Membagi dengan $2>0$ memberi hasil. Kesamaan tepat saat $t=1$.</li>
    <li><strong>Latihan 2:</strong> Bandingkan rata-rata aritmetika dan geometri dari $2$ dan $8$. <strong>Kunci:</strong> Rata-rata aritmetika ialah $(2+8)/2=5$, dan rata-rata geometri ialah $\sqrt{16}=4$. Jadi $5\ge4$, dengan ketaksamaan ketat karena $2\ne8$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hasil di sini hanya untuk dua variabel nonnegatif dan dibuktikan langsung melalui kuadrat selisih akar. Generalisasi ke lebih banyak variabel, teknik induksi, kontradiksi, pembuktian kasus, dan materi di luar ketaksamaan langsung tidak dibahas; bahasa bukti umum dirujuk ke Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti rata-rata ini menerapkan sifat kuadrat nonnegatif pada Subbab C dan menjadi contoh pembuktian ketaksamaan langsung dengan syarat domain yang jelas. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering muncul ialah memakai $\sqrt{xy}$ tanpa memastikan $xy\ge0$, atau melupakan syarat masing-masing variabel nonnegatif. Pembaca perlu menyatakan domain sebelum menggunakan akar real.</p>

  <p><strong>Catatan:</strong> Kesamaan pada ketaksamaan ini perlu dibedakan dari sekadar kedua sisi sama-sama terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Menulis kesimpulan ketaksamaan dan memeriksa kasus sama dengan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menutup pembuktian dengan kesimpulan yang tepat mengikuti asumsi dan manipulasi sebelumnya. Pembaca dapat memeriksa apakah kesamaan mungkin terjadi dan menyebutkan syaratnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesimpulan harus sama dengan klaim yang dibuktikan, termasuk tanda ketat atau lemah.</li>
    <li>Rantai ketaksamaan perlu memiliki alasan pada setiap langkah.</li>
    <li>Kasus sama dengan diperiksa pada langkah yang dapat menghasilkan kesamaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan ketat $P<Q$ menyatakan bahwa $P\le Q$ dan $P\ne Q$, sedangkan ketaksamaan lemah $P\le Q$ mengizinkan kesamaan. Kondisi kesamaan adalah syarat yang membuat kedua ruas bernilai sama. Dalam rantai $P\le R\le Q$, kesimpulan $P\le Q$ mengikuti transitivitas; kesamaan $P=Q$ hanya mungkin jika kedua ketaksamaan antara juga sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menyelesaikan bukti, pembaca dapat: (1) tulis hasil akhir dengan tanda yang diminta; (2) pastikan semua syarat hipotesis dipakai; (3) periksa setiap langkah, terutama perkalian dengan faktor bertanda; (4) tentukan kapan langkah-langkah yang memberi ketaksamaan menjadi kesamaan; (5) simpulkan apakah hasil selalu ketat atau dapat sama. Jangan menyimpulkan kesamaan hanya dari contoh numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk setiap $z\in\mathbb R$, buktikan $z^2+1\ge2z$ dan tentukan kesamaan. Dari $(z-1)^2\ge0$, diperoleh $z^2-2z+1\ge0$. Menambahkan $2z$ pada kedua ruas memberi $z^2+1\ge2z$. Kesamaan berlaku tepat ketika $(z-1)^2=0$, yaitu $z=1$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $q^2+4\ge4q$ untuk semua real $q$, dan tentukan kesamaan. <strong>Kunci:</strong> Karena $(q-2)^2\ge0$, maka $q^2-4q+4\ge0$. Jadi $q^2+4\ge4q$. Kesamaan tepat saat $q=2$.</li>
    <li><strong>Latihan 2:</strong> Buktikan $h^2+9\ge6h$ untuk semua real $h$, dan tentukan kesamaan. <strong>Kunci:</strong> Dari $(h-3)^2\ge0$ diperoleh $h^2-6h+9\ge0$, sehingga $h^2+9\ge6h$. Kesamaan tepat saat $h=3$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum penulisan hasil dan pemeriksaan kesamaan dalam bukti langsung ketaksamaan, bukan mengajarkan metode kasus atau penyangkal dari Buku 17. Kontradiksi, induksi, bahasa umum bukti, dan logika formal tetap berada pada buku atau rumpun yang telah ditentukan.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan kesamaan melengkapi teknik penjumlahan, perkalian, dan kuadrat pada Subbab A–D agar kesimpulan bukti tidak lebih kuat daripada yang telah dibuktikan. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menulis $P<Q$ padahal bukti hanya menghasilkan $P\le Q$; periksa kondisi kesamaan sebelum memilih tanda. Kesalahan lain ialah mengabaikan syarat yang membuat suatu langkah menjadi kesamaan; telusuri setiap langkah yang digunakan.</p>

  <p><strong>Catatan:</strong> Pemeriksaan kesamaan merupakan bagian dari ketepatan kesimpulan, bukan tambahan dekoratif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pembuktian Langsung pada Himpunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca membuktikan inklusi dan kesamaan himpunan dengan mengikuti definisi keanggotaan. Fokusnya adalah memilih elemen sembarang secara sah, lalu menurunkan keanggotaan yang diperlukan tanpa mengganti objek di tengah bukti.</p>

  <details>
  <summary><h3>A. Metode ambil elemen sembarang untuk $A\subseteq B$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan $A\subseteq B$ dengan memulai dari elemen sembarang $x\in A$ dan menunjukkan bahwa $x\in B$. Pembaca juga dapat membedakan elemen sembarang dari elemen yang dipilih dengan syarat khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti inklusi sebagai hubungan keanggotaan.</li>
    <li>Urutan asumsi dan sasaran dalam bukti langsung.</li>
    <li>Penggunaan definisi himpunan untuk memperoleh keanggotaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan $A$ dan $B$, notasi $A\subseteq B$ berarti setiap elemen $A$ juga merupakan elemen $B$. Secara formal, pembaca harus menunjukkan bahwa untuk setiap objek $x$, jika $x\in A$, maka $x\in B$. Objek $x$ yang digunakan dalam argumen dipilih sembarang dari $A$, bukan dipilih karena kebetulan memenuhi sifat tambahan yang tidak dijamin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $A\subseteq B$: (1) nyatakan ambil $x\in A$ sembarang; (2) uraikan arti $x\in A$ memakai definisi $A$; (3) turunkan sifat yang menjamin $x\in B$; (4) simpulkan $A\subseteq B$. Jika $A$ kosong, tidak ada elemen yang perlu diperiksa dan inklusi tetap benar, sebab tidak ada elemen $A$ yang melanggar syarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $\{n\in\mathbb Z: n\text{ habis dibagi }6\}\subseteq\{n\in\mathbb Z: n\text{ habis dibagi }3\}$. Ambil $n$ sembarang dari himpunan pertama. Maka $n=6k$ untuk suatu $k\in\mathbb Z$. Karena $n=3(2k)$ dan $2k\in\mathbb Z$, $n$ habis dibagi $3$. Jadi inklusi terbukti.</li>
    <li><strong>Latihan 1:</strong> Buktikan $\{n\in\mathbb Z:n>5\}\subseteq\{n\in\mathbb Z:n>0\}$. <strong>Kunci:</strong> Ambil $n>5$ sembarang. Karena $5>0$, diperoleh $n>0$. Jadi setiap elemen himpunan pertama berada di himpunan kedua.</li>
    <li><strong>Latihan 2:</strong> Buktikan $\{x\in\mathbb R:x^2=0\}\subseteq\{0\}$. <strong>Kunci:</strong> Ambil $x$ dengan $x^2=0$. Dalam bilangan real, ini mengakibatkan $x=0$, sehingga $x\in\{0\}$. Maka inklusi berlaku.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembuktian inklusi langsung, bukan bahasa dan notasi umum bukti yang menjadi cakupan Buku 14. Argumen tidak menggunakan kontradiksi dari Buku 16, metode penyangkal atau pembuktian konstruktif dari Buku 17, induksi dari Buku 18–19, maupun pengembangan logika formal Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Metode elemen sembarang menjadi dasar pembuktian kesamaan melalui dua inklusi pada Subbab B. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama adalah memilih elemen tertentu, lalu menyimpulkan bahwa semua elemen memenuhi sasaran; perbaikannya ialah menyatakan bahwa elemen yang diambil sembarang. Kesalahan kedua ialah menganggap definisi $A$ otomatis sama dengan definisi $B$; pembaca perlu menuliskan alasan yang menghubungkan keduanya.</p>

  <p><strong>Catatan:</strong> Pastikan sasaran $x\in B$ benar-benar diperoleh untuk elemen sembarang yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan kesamaan himpunan melalui dua inklusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan $A=B$ dengan menunjukkan $A\subseteq B$ dan $B\subseteq A$. Pembaca dapat menata dua arah pembuktian secara terpisah agar asumsi pada masing-masing arah tidak tertukar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan himpunan ditentukan oleh elemen yang sama.</li>
    <li>Dua arah inklusi mempunyai asumsi awal yang berbeda.</li>
    <li>Definisi himpunan dapat diuraikan dalam masing-masing arah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $A$ dan $B$ sama, ditulis $A=B$, tepat ketika keduanya mempunyai anggota yang sama. Untuk membuktikan kesamaan, cukup dan perlu membuktikan $A\subseteq B$ serta $B\subseteq A$. Arah pertama menyatakan setiap elemen $A$ berada di $B$; arah kedua memastikan tidak ada elemen $B$ yang tertinggal dari $A$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun bukti dalam dua bagian: (1) ambil $x\in A$ sembarang, lalu buktikan $x\in B$; (2) ambil $y\in B$ sembarang, lalu buktikan $y\in A$. Setelah kedua inklusi diperoleh, simpulkan $A=B$. Pembaca boleh memakai variabel berbeda untuk memperjelas bahwa elemen awal setiap arah berasal dari himpunan yang berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $\{x\in\mathbb R:|x|<2\}=\{x\in\mathbb R:-2<x<2\}$. Jika $|x|<2$, sifat nilai mutlak memberi $-2<x<2$. Sebaliknya, jika $-2<x<2$, maka $|x|<2$. Kedua inklusi berlaku, jadi himpunan sama.</li>
    <li><strong>Latihan 1:</strong> Buktikan $\{n\in\mathbb Z:n\text{ genap}\}=\{2k:k\in\mathbb Z\}$. <strong>Kunci:</strong> Jika $n$ genap, definisinya memberi $n=2k$ untuk suatu $k\in\mathbb Z$, sehingga $n$ ada di himpunan kanan. Jika $n=2k$ untuk $k\in\mathbb Z$, maka $n$ genap, sehingga ada di himpunan kiri. Jadi kedua inklusi berlaku.</li>
    <li><strong>Latihan 2:</strong> Buktikan $\{x\in\mathbb R:x\geq 1\}=\{1+t:t\in\mathbb R,\ t\geq0\}$. <strong>Kunci:</strong> Jika $x\geq1$, ambil $t=x-1\geq0$, maka $x=1+t$. Jika $x=1+t$ dengan $t\geq0$, maka $x\geq1$. Jadi kedua himpunan sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan dibuktikan melalui dua inklusi langsung; subbab ini tidak memakai pembuktian dengan kontradiksi yang dibahas dalam Buku 16. Notasi dasar bukti, metode penyangkal, induksi, serta teori logika formal tetap berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan pola inklusi pada Subbab A dalam dua arah. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunjukkan hanya $A\subseteq B$ belum membuktikan $A=B$; pembaca harus menyelesaikan arah sebaliknya. Kesalahan lain ialah memakai asumsi $x\in A$ pada kedua arah; pada arah kedua, titik awal harus berasal dari $B$.</p>

  <p><strong>Catatan:</strong> Beri label yang jelas untuk masing-masing inklusi sebelum menyajikan argumennya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti langsung untuk irisan dan gabungan himpunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan keanggotaan irisan dan gabungan ke dalam syarat keanggotaan himpunan asal. Pembaca dapat membuktikan inklusi yang melibatkan operasi tersebut dengan bukti langsung dari definisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keanggotaan irisan memerlukan keanggotaan pada setiap himpunan yang diiris.</li>
    <li>Keanggotaan gabungan memerlukan keanggotaan pada setidaknya satu himpunan.</li>
    <li>Definisi operasi menentukan jalur pembuktian yang sesuai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan $A\cap B$ adalah himpunan objek yang berada di $A$ dan di $B$. Gabungan $A\cup B$ adalah himpunan objek yang berada di $A$ atau di $B$, dengan “atau” yang mengizinkan keduanya sekaligus. Karena itu, $x\in A\cap B$ setara dengan $x\in A$ dan $x\in B$, sedangkan $x\in A\cup B$ setara dengan $x\in A$ atau $x\in B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk inklusi menuju irisan, ambil elemen sembarang dari himpunan awal dan buktikan dua keanggotaan sekaligus. Untuk inklusi menuju gabungan, cukup buktikan keanggotaan pada salah satu komponen. Untuk inklusi dari gabungan, gunakan definisi gabungan dan tangani keanggotaan pada komponen yang dipenuhi, lalu simpulkan keanggotaan pada sasaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $A\cap B\subseteq A$. Ambil $x\in A\cap B$. Berdasarkan definisi irisan, $x\in A$ dan $x\in B$. Khususnya $x\in A$. Karena $x$ sembarang, diperoleh $A\cap B\subseteq A$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $A\subseteq A\cup B$. <strong>Kunci:</strong> Ambil $x\in A$. Maka pernyataan “$x\in A$ atau $x\in B$” benar, sehingga $x\in A\cup B$. Jadi inklusi terbukti.</li>
    <li><strong>Latihan 2:</strong> Buktikan $(A\cap B)\cup C\subseteq A\cup C$. <strong>Kunci:</strong> Ambil $x\in(A\cap B)\cup C$. Maka $x\in A\cap B$ atau $x\in C$. Pada kemungkinan pertama, $x\in A$, sehingga $x\in A\cup C$. Pada kemungkinan kedua, $x\in C$, sehingga juga $x\in A\cup C$. Jadi inklusi berlaku.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Yang digunakan hanya definisi keanggotaan irisan dan gabungan serta penalaran langsung. Pembahasan ini tidak mengembangkan logika proposisional formal Rumpun 01–02, tidak memakai kontradiksi Buku 16, dan tidak mencakup metode kasus atau konstruktif Buku 17 di luar penguraian definisi operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi operasi ini dipakai kembali untuk membuktikan hukum distributif pada Subbab E. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada irisan, membuktikan hanya $x\in A$ belum membuktikan $x\in A\cap B$; kedua keanggotaan harus ada. Pada gabungan, pembaca tidak perlu menunjukkan keanggotaan pada kedua komponen, tetapi wajib memastikan setidaknya satu komponen berlaku.</p>

  <p><strong>Catatan:</strong> Uraikan simbol operasi menjadi syarat keanggotaan sebelum menarik kesimpulan.</p>

  </details>

  <details>
  <summary><h3>D. Bukti langsung untuk selisih dan komplemen himpunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai definisi selisih dan komplemen untuk menurunkan syarat keanggotaan secara tepat. Pembaca dapat membuktikan inklusi yang berkaitan dengan objek yang termasuk dalam satu himpunan tetapi tidak termasuk dalam himpunan lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keanggotaan selisih memuat syarat masuk dan syarat tidak masuk.</li>
    <li>Komplemen selalu ditentukan relatif terhadap himpunan semesta.</li>
    <li>Negasi keanggotaan harus tetap merujuk pada himpunan yang tepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $A\setminus B$ terdiri atas elemen yang berada di $A$ tetapi tidak berada di $B$: $x\in A\setminus B$ tepat ketika $x\in A$ dan $x\notin B$. Jika himpunan semesta ditetapkan sebagai $U$, komplemen $A$ relatif terhadap $U$ adalah $A^{c}=U\setminus A$. Jadi $x\in A^c$ tepat ketika $x\in U$ dan $x\notin A$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan inklusi yang melibatkan $A\setminus B$, mulai dengan menuliskan dua syarat: keanggotaan di $A$ serta bukan keanggotaan di $B$. Untuk komplemen, tambahkan pemeriksaan $x\in U$. Gunakan hanya syarat yang relevan untuk sasaran, tetapi jangan menghilangkan syarat yang menjadi bagian definisi himpunan awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $A\setminus B\subseteq A$. Ambil $x\in A\setminus B$. Definisi selisih memberi $x\in A$ dan $x\notin B$. Syarat pertama langsung memenuhi sasaran, sehingga $A\setminus B\subseteq A$.</li>
    <li><strong>Latihan 1:</strong> Dengan semesta $U$, buktikan $A\setminus B\subseteq B^c$. <strong>Kunci:</strong> Ambil $x\in A\setminus B$. Maka $x\notin B$. Selain itu, karena $A\subseteq U$, $x\in U$. Jadi $x\in U\setminus B=B^c$.</li>
    <li><strong>Latihan 2:</strong> Buktikan $(A\cap B)\setminus C\subseteq A\setminus C$. <strong>Kunci:</strong> Ambil $x\in(A\cap B)\setminus C$. Maka $x\in A\cap B$ dan $x\notin C$. Dari $x\in A\cap B$ diperoleh $x\in A$. Jadi $x\in A$ dan $x\notin C$, sehingga $x\in A\setminus C$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Komplemen di sini selalu relatif terhadap semesta yang dinyatakan, bukan komplemen tanpa acuan. Subbab ini tidak membahas pembuktian dengan kontradiksi, teori logika formal, atau hukum komplemen secara menyeluruh; fokusnya adalah penggunaan definisi secara langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi selisih dan komplemen menyatukan keanggotaan positif dengan ketidakanggotaan, dan dapat dipakai bersama definisi irisan serta gabungan. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan $x\in B^c$ hanya dari $x\notin B$ tanpa memastikan $x\in U$. Perbaikannya ialah menyebut semesta dan menunjukkan kedua syarat. Pada selisih, jangan menukar syarat: $A\setminus B$ berarti di $A$, bukan di $B$.</p>

  <p><strong>Catatan:</strong> Tulis semesta setiap kali menggunakan komplemen agar acuan keanggotaan jelas.</p>

  </details>

  <details>
  <summary><h3>E. Hukum distributif himpunan dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan dua hukum distributif himpunan dengan membandingkan syarat keanggotaan pada kedua sisi. Pembaca dapat menggunakan dua inklusi untuk menyimpulkan kesamaan himpunan tanpa mengandalkan gambar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distributivitas irisan terhadap gabungan.</li>
    <li>Distributivitas gabungan terhadap irisan.</li>
    <li>Penerjemahan tiap sisi menjadi kondisi keanggotaan yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua hukum distributif dasar adalah $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ dan $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$. Kesamaan pertama menyatakan bahwa anggota harus berada di $A$ dan berada di setidaknya salah satu dari $B,C$. Kesamaan kedua menyatakan bahwa anggota berada di $A$ atau sekaligus berada di $B$ dan $C$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap hukum: (1) buktikan inklusi kiri ke kanan dengan mengambil $x$ di sisi kiri dan menguraikan definisi; (2) buktikan inklusi kanan ke kiri dengan mengambil $x$ di sisi kanan; (3) simpulkan kesamaan. Pada hukum pertama, pilihan antara $B$ dan $C$ menghasilkan salah satu irisan di sisi kanan. Pada hukum kedua, periksa apakah keanggotaan pada sisi kanan berasal dari $A$ atau dari kedua himpunan $B,C$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$. Jika $x$ di sisi kiri, maka $x\in A$ dan ($x\in B$ atau $x\in C$); akibatnya ($x\in A$ dan $x\in B$) atau ($x\in A$ dan $x\in C$), sehingga $x$ di sisi kanan. Sebaliknya, jika $x$ di sisi kanan, maka $x\in A$ dan salah satu dari $x\in B,C$; jadi $x\in A\cap(B\cup C)$. Dua inklusi memberi kesamaan.</li>
    <li><strong>Latihan 1:</strong> Buktikan $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$. <strong>Kunci:</strong> Jika $x\in A\cup(B\cap C)$, maka $x\in A$ atau ($x\in B$ dan $x\in C$). Pada kasus pertama, $x$ berada di kedua gabungan; pada kasus kedua, juga berada di kedua gabungan. Jadi berada di sisi kanan. Sebaliknya, jika $x$ berada di kedua gabungan dan $x\notin A$, syarat gabungan memaksa $x\in B$ serta $x\in C$, sehingga $x\in B\cap C$. Maka $x$ di sisi kiri.</li>
    <li><strong>Latihan 2:</strong> Buktikan $A\cap(B\cup C)\subseteq A$. <strong>Kunci:</strong> Ambil $x$ di sisi kiri. Definisi irisan langsung memberi $x\in A$. Maka inklusi berlaku.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hukum distributif dibuktikan dari definisi operasi himpunan, bukan dari tabel kebenaran atau teori logika formal Rumpun 01–02. Tidak digunakan kontradiksi Buku 16, dan pembahasan tidak diperluas ke hukum himpunan lain di luar cakupan subbab.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan metode dua inklusi dari Subbab B dan definisi operasi dari Subbab C. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada hukum kedua, pembaca dapat keliru menganggap cukup menunjukkan $x\in B$ atau $x\in C$ ketika $x\notin A$; syarat yang diperlukan adalah keduanya. Periksa setiap sisi dengan menguraikan operator dari bagian terluar ke bagian dalam.</p>

  <p><strong>Catatan:</strong> Menulis kondisi keanggotaan antara membantu menjaga arah implikasi tetap terbaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa konsistensi pengenalan elemen sembarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa apakah sebuah bukti himpunan memakai elemen sembarang yang sesuai dengan inklusi yang hendak dibuktikan. Pembaca dapat mengenali pergantian elemen atau asumsi yang tidak sah sebelum menerima kesimpulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal elemen harus cocok dengan himpunan di sisi kiri inklusi.</li>
    <li>Variabel yang sama harus dipertahankan sepanjang satu arah bukti.</li>
    <li>Kesimpulan harus berlaku tanpa syarat khusus pada elemen sembarang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bukti $A\subseteq B$, elemen yang diperkenalkan secara sembarang harus memenuhi $x\in A$, lalu argumen harus menghasilkan $x\in B$. Untuk membuktikan kesamaan, setiap inklusi memiliki titik awalnya sendiri. Mengubah nama variabel tidak mengubah objek yang sedang ditinjau, tetapi mengganti elemen dengan objek lain tanpa alasan memutus rantai bukti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit bukti dengan urutan berikut: (1) tandai inklusi yang diklaim; (2) cocokkan himpunan asal elemen sembarang dengan sisi kiri; (3) lacak setiap syarat yang dipakai; (4) pastikan elemen pada kesimpulan adalah elemen yang sama; (5) pastikan definisi sisi kanan benar-benar terpenuhi. Untuk kesamaan, lakukan pemeriksaan ini secara terpisah pada kedua inklusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Periksa klaim bukti “Ambil $x\in A\cup B$. Maka $x\in A$, jadi $x\in A\cap B$.” Klaim ini tidak sah: dari $x\in A\cup B$ hanya diketahui $x\in A$ atau $x\in B$, bukan selalu $x\in A$. Bahkan jika $x\in A$, belum diketahui $x\in B$. Perbaikan bergantung pada sasaran; untuk membuktikan $A\cup B\subseteq A\cup B$, cukup simpulkan keanggotaan yang sama seperti asumsi.</li>
    <li><strong>Latihan 1:</strong> Periksa bukti $A\cap B\subseteq B$: “Ambil $x\in A\cap B$. Maka $x\in B$, jadi inklusi berlaku.” <strong>Kunci:</strong> Sah. Definisi irisan memberikan $x\in A$ dan $x\in B$; syarat kedua tepat sasaran. Elemen tetap sama dan diambil sembarang.</li>
    <li><strong>Latihan 2:</strong> Periksa klaim $A\subseteq B$: “Ambil $x\in B$. Maka $x\in A$.” <strong>Kunci:</strong> Tidak membuktikan klaim tersebut, sebab elemen awal berasal dari $B$, sedangkan inklusi $A\subseteq B$ menuntut elemen awal sembarang dari $A$. Perbaikan: mulai dengan $x\in A$ dan turunkan $x\in B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Audit ini hanya memeriksa konsistensi struktur bukti langsung pada himpunan. Ini bukan pembahasan umum tentang gaya penulisan bukti Buku 14, bukan metode kontradiksi Buku 16, dan bukan materi penyangkal, konstruktif, induksi, atau logika formal dari cakupan buku dan rumpun lain.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini melengkapi metode elemen sembarang pada Subbab A dan prosedur dua inklusi pada Subbab B. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah memulai dari elemen himpunan yang salah atau menyimpulkan keanggotaan tambahan yang tidak diberikan definisi. Perbaikannya adalah mencocokkan titik awal dengan sasaran inklusi dan menandai alasan bagi setiap perubahan keanggotaan.</p>

  <p><strong>Catatan:</strong> Dalam satu arah bukti, pertahankan elemen yang sama dari awal sampai kesimpulan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pembuktian Langsung dengan Banyak Hipotesis</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca memakai beberapa hipotesis secara terkoordinasi dalam satu pembuktian langsung. Perhatian diberikan pada pencatatan asumsi, pemilihan variabel, dan penggunaan konstanta yang tidak tertukar.</p>

  <details>
  <summary><h3>A. Mencatat dan menggabungkan dua atau lebih hipotesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan setiap hipotesis secara terpisah, lalu memilih fakta yang diperlukan untuk mencapai kesimpulan. Pembaca juga dapat menunjukkan secara jelas di bagian mana setiap hipotesis digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah setiap asumsi menjadi hubungan atau bentuk aljabar yang bisa dipakai.</li>
    <li>Menggabungkan informasi tanpa menghilangkan syarat awal.</li>
    <li>Memeriksa bahwa kesimpulan mengikuti seluruh hipotesis, bukan hanya salah satunya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pembuktian langsung suatu implikasi, pembaca mengasumsikan hipotesis-hipotesisnya dan menurunkan kesimpulan dari sana. Jika $a\mid b$, maka menurut konvensi di buku ini $a\ne 0$ dan terdapat $k\in\mathbb Z$ sehingga $b=ak$. Untuk dua hipotesis, misalnya $P$ dan $Q$, keduanya harus tersedia ketika menyusun rantai penalaran menuju $R$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Salin semua hipotesis sebagai daftar terpisah. 2. Nyatakan arti setiap hipotesis dengan definisi yang relevan. 3. Tandai besaran yang muncul bersama. 4. Susun persamaan atau pertidaksamaan yang menghubungkannya. 5. Akhiri dengan kalimat yang menyatakan kesimpulan terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $x\mid y$ dan $y\mid z$, maka $x\mid z$. Dari hipotesis pertama, $x\ne0$ dan $y=xr$ untuk suatu $r\in\mathbb Z$. Dari hipotesis kedua, $y\ne0$ dan $z=ys$ untuk suatu $s\in\mathbb Z$. Maka $z=(xr)s=x(rs)$, dengan $rs\in\mathbb Z$. Karena $x\ne0$, definisi keterbagian memberi $x\mid z$.</li>
    <li><strong>Latihan 1:</strong> Jika $u\mid v$ dan $u\mid w$, tunjukkan $u\mid(v+w)$. <strong>Kunci:</strong> Karena $u\ne0$, ada $r,s\in\mathbb Z$ dengan $v=ur$ dan $w=us$. Jadi $v+w=u(r+s)$, dan $r+s\in\mathbb Z$; maka $u\mid(v+w)$.</li>
    <li><strong>Latihan 2:</strong> Jika $a\mid b$ dan $a\mid c$, tunjukkan $a\mid(2b-c)$. <strong>Kunci:</strong> Tulis $b=ar$ dan $c=as$, dengan $r,s\in\mathbb Z$ dan $a\ne0$. Maka $2b-c=a(2r-s)$; karena $2r-s\in\mathbb Z$, diperoleh $a\mid(2b-c)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya ialah penggunaan beberapa hipotesis dalam bukti langsung, bukan kaidah logika formal dari Rumpun 01–02. Notasi umum mengikuti Buku 14; pembuktian dengan kontradiksi, kasus, konstruksi, dan induksi berada di Buku 16–19.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi dasar bagi penggabungan syarat pada subbab C dan D. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang memakai hanya satu hipotesis lalu menyatakan semua syarat telah digunakan. Perbaikannya ialah menuliskan bentuk yang diberikan oleh tiap hipotesis dan memeriksa perannya dalam rantai bukti.</p>

  <p><strong>Catatan:</strong> Daftar hipotesis di awal bukti membantu mencegah asumsi terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun keterkaitan antarvariabel dengan indeks terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan hipotesis tentang beberapa variabel ke dalam bentuk aljabar dengan indeks yang konsisten. Pembaca dapat membedakan konstanta pengali yang berasal dari variabel berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasangkan setiap variabel dengan konstanta bilangan bulatnya sendiri.</li>
    <li>Menggunakan indeks untuk menjaga korespondensi antarpersamaan.</li>
    <li>Menggabungkan bentuk-bentuk aljabar sambil mempertahankan domain variabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks seperti $i$ dan $j$ berfungsi sebagai label agar konstanta yang berbeda tidak tertukar. Jika $a\mid b$ dan $c\mid d$, bentuk definisionalnya ialah $b=ai$ dan $d=cj$ untuk beberapa $i,j\in\mathbb Z$, dengan $a\ne0$ dan $c\ne0$. Tidak ada alasan untuk menganggap $i=j$ kecuali kesamaan itu dibuktikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis hipotesis pertama dan pasangkan dengan indeks pertama. 2. Tulis hipotesis berikutnya dengan indeks berbeda. 3. Substitusikan hanya setelah pasangan variabel dan konstanta jelas. 4. Sederhanakan, lalu pastikan faktor yang tersisa berada dalam himpunan yang disyaratkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $p\mid q$ dan $r\mid s$, buktikan $pr\mid qs$. Dari hipotesis diperoleh $q=pi$ dan $s=rj$ untuk $i,j\in\mathbb Z$. Karena $p\ne0$ dan $r\ne0$, maka $pr\ne0$. Selanjutnya $qs=(pi)(rj)=pr(ij)$, dan $ij\in\mathbb Z$. Jadi $pr\mid qs$.</li>
    <li><strong>Latihan 1:</strong> Jika $x\mid y$ dan $z\mid w$, tunjukkan $xz\mid yw$. <strong>Kunci:</strong> Ada $i,j\in\mathbb Z$ sehingga $y=xi$ dan $w=zj$. Karena $x,z\ne0$, $xz\ne0$. Maka $yw=xz(ij)$ dengan $ij\in\mathbb Z$, sehingga $xz\mid yw$.</li>
    <li><strong>Latihan 2:</strong> Jika $a\mid b$ dan $c\mid d$, tunjukkan $ac\mid(bd)$. <strong>Kunci:</strong> Tulis $b=ai$, $d=cj$ untuk $i,j\in\mathbb Z$. Karena $a,c\ne0$, $ac\ne0$, dan $bd=(ai)(cj)=ac(ij)$. Maka $ac\mid bd$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penataan indeks dalam bukti langsung, bukan teori indeks atau notasi umum yang menjadi materi Buku 14. Tidak digunakan kontradiksi, pembagian kasus, konstruksi, maupun induksi.</p>

  <h4>Keterkaitan</h4>
  <p>Penataan variabel ini mendukung latihan menggabungkan banyak syarat pada subbab C. Indeks yang berbeda merupakan pengingat bahwa konstanta berasal dari hipotesis berbeda. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu huruf untuk semua konstanta dapat menyiratkan kesamaan yang tidak diketahui. Gunakan indeks atau nama berlainan, lalu jangan menyamakan nilainya tanpa alasan.</p>

  <p><strong>Catatan:</strong> Indeks membantu pembaca mengaudit setiap substitusi.</p>

  </details>

  <details>
  <summary><h3>C. Contoh gabungan syarat keterbagian dan ketaksamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai syarat keterbagian dan batas ukuran secara bersamaan. Pembaca dapat menghasilkan kesimpulan yang memerlukan representasi bilangan bulat sekaligus pengendalian nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah keterbagian menjadi persamaan dengan pengali bulat.</li>
    <li>Menggabungkan persamaan tersebut dengan ketaksamaan hipotesis.</li>
    <li>Menghindari kesimpulan yang hanya memakai salah satu syarat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat $a,b$, pernyataan $a\mid b$ berarti $a\ne0$ dan $b=ak$ untuk suatu $k\in\mathbb Z$. Ketaksamaan seperti $0\le b<a$ membatasi nilai $b$ relatif terhadap $a$; saat membandingkan dengan $a$, perlu memperhatikan bahwa tanda $a$ tidak otomatis positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan keterbagian sebagai $b=ak$. 2. Masukkan representasi itu ke ketaksamaan yang tersedia. 3. Gunakan batas untuk membatasi kemungkinan $k$. 4. Tarik kesimpulan hanya setelah mempertimbangkan tanda dan domain semua besaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $n\in\mathbb Z$, $n\ne0$, $n\mid m$, dan $0\le m<|n|$, maka $m=0$. Tulis $m=nk$ dengan $k\in\mathbb Z$. Jika $n>0$, maka $0\le nk<n$, sehingga $0\le k<1$ dan bilangan bulat $k$ harus $0$. Jika $n<0$, tulis $|n|=-n$; dari $0\le nk<|n|$ diperoleh $0\le k(-|n|)<|n|$, yang memaksa $k=0$ juga: untuk $k\ge1$, hasil kali negatif, sedangkan untuk $k\le-1$, hasil kali setidaknya $|n|$. Jadi $m=nk=0$.</li>
    <li><strong>Latihan 1:</strong> Jika $d\in\mathbb Z$, $d>0$, $d\mid t$, dan $0<t<d$, buktikan bahwa syarat-syarat itu tidak dapat terpenuhi. <strong>Kunci:</strong> Tulis $t=dk$ dengan $k\in\mathbb Z$. Dari $0<dk<d$ dan $d>0$, diperoleh $0<k<1$, mustahil bagi bilangan bulat. Jadi tidak ada $t$ yang memenuhi semua syarat.</li>
    <li><strong>Latihan 2:</strong> Jika $c>0$, $c\mid v$, dan $-c<v\le0$, tentukan $v$. <strong>Kunci:</strong> Tulis $v=ck$, $k\in\mathbb Z$. Membagi ketaksamaan dengan $c>0$ memberi $-1<k\le0$. Satu-satunya bilangan bulat pada rentang itu ialah $k=0$, sehingga $v=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh dan latihan hanya menggabungkan keterbagian dengan ketaksamaan dalam pembuktian langsung. Tidak membahas algoritma pembagian, bukti dengan kontradiksi dari Buku 16, atau pembagian kasus sebagai metode umum dari Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan pencatatan hipotesis pada A dan penggunaan representasi berindeks pada B. Ketelitian terhadap tanda diperlukan saat mengolah ketaksamaan. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi ketaksamaan dengan bilangan yang tandanya belum diketahui tanpa mengubah arah secara tepat dapat merusak bukti. Periksa tanda terlebih dahulu atau gunakan $|n|$ saat batas melibatkan besar bilangan.</p>

  <p><strong>Catatan:</strong> Nilai mutlak pada batas membuat kasus tanda terlihat eksplisit.</p>

  </details>

  <details>
  <summary><h3>D. Contoh gabungan sifat paritas dan rasionalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggabungkan representasi rasional dengan informasi paritas bilangan bulat. Pembaca dapat menunjukkan bagaimana syarat genap menghasilkan faktor dua yang dapat disederhanakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan rasionalitas sebagai hasil bagi bilangan bulat dengan penyebut tak nol.</li>
    <li>Mengubah ke-genap-an menjadi bentuk $2k$.</li>
    <li>Menggunakan kedua bentuk tersebut untuk memperoleh kesimpulan tentang bilangan asal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan $r$ rasional jika terdapat $p,q\in\mathbb Z$, $q\ne0$, sehingga $r=p/q$. Bilangan bulat $m$ genap jika ada $k\in\mathbb Z$ dengan $m=2k$. Bentuk-bentuk ini dapat disubstitusikan ke dalam hipotesis lain; penyebut tidak boleh nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti rasionalitas dengan pecahan yang penyebutnya tak nol. 2. Ganti ke-genap-an dengan kelipatan dua. 3. Samakan kedua representasi. 4. Sederhanakan faktor dua, lalu nyatakan kesimpulan dengan domain yang tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $r\in\mathbb Q$ dan $2r$ adalah bilangan bulat genap, maka $r\in\mathbb Z$. Karena $r\in\mathbb Q$, tulis $r=p/q$ dengan $p,q\in\mathbb Z$ dan $q\ne0$. Karena $2r$ genap, terdapat $k\in\mathbb Z$ sehingga $2r=2k$. Maka $2p/q=2k$. Karena $q\ne0$, persamaan ini memberi $p=kq$, sehingga $r=p/q=k\in\mathbb Z$.</li>
    <li><strong>Latihan 1:</strong> Jika $x\in\mathbb Q$ dan $4x$ adalah bilangan bulat genap, buktikan $2x\in\mathbb Z$. <strong>Kunci:</strong> Tulis $x=p/q$ dengan $p,q\in\mathbb Z$, $q\ne0$. Ada $k\in\mathbb Z$ dengan $4x=2k$. Jadi $4p/q=2k$, sehingga $2p=kq$. Maka $2x=2p/q=k\in\mathbb Z$.</li>
    <li><strong>Latihan 2:</strong> Jika $y\in\mathbb Q$ dan $6y$ genap, tunjukkan $3y\in\mathbb Z$. <strong>Kunci:</strong> Tulis $y=a/b$, dengan $a,b\in\mathbb Z$ dan $b\ne0$. Karena $6y$ genap, $6y=2j$ untuk $j\in\mathbb Z$. Maka $6a/b=2j$, sehingga $3a=jb$. Jadi $3y=3a/b=j\in\mathbb Z$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai definisi dasar bilangan rasional dan paritas dalam bukti langsung. Pembahasan logika predikat berada di Rumpun 02; kontradiksi, konstruksi, dan induksi tidak dikembangkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperlihatkan bahwa bentuk definisional dari dua hipotesis dapat saling melengkapi, sebagaimana prosedur pada A. Materi paritas dan bilangan rasional digunakan hanya sebagai isi hipotesis. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus penyebut tanpa memastikan ia tak nol membuat langkah tidak sah. Tuliskan syarat $q\ne0$ sebelum mengalikan persamaan dengan $q$.</p>

  <p><strong>Catatan:</strong> Ke-genap-an diterapkan pada bilangan bulat yang disebut dalam hipotesis, bukan otomatis pada bilangan rasional.</p>

  </details>

  <details>
  <summary><h3>E. Mencegah pemakaian nama konstanta yang sama untuk dua variabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih nama konstanta yang berlainan ketika dua variabel memenuhi syarat eksistensial yang serupa. Pembaca dapat mendeteksi dan memperbaiki substitusi yang keliru akibat menyamakan konstanta tanpa bukti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan konstanta yang diperoleh dari dua hipotesis berbeda.</li>
    <li>Menjaga korespondensi antara variabel dan representasinya.</li>
    <li>Memeriksa apakah kesimpulan tetap berlaku untuk konstanta yang tidak sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu hipotesis menyatakan bahwa tiap variabel memiliki representasi tertentu, konstanta yang menyaksikan representasi itu dapat berbeda. Contohnya, bilangan ganjil $m$ dapat ditulis $m=2u+1$ dan bilangan genap $n$ dapat ditulis $n=2v$, dengan $u,v\in\mathbb Z$. Menulis satu konstanta yang sama memerlukan alasan tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat variabel mana yang memenuhi tiap syarat. 2. Beri konstanta berbeda, misalnya $u$ dan $v$. 3. Substitusikan bentuk masing-masing secara terpisah. 4. Gabungkan hasilnya tanpa mengganti satu konstanta dengan yang lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $m$ ganjil dan $n$ genap, buktikan $m+n$ ganjil. Tulis $m=2u+1$ dan $n=2v$, dengan $u,v\in\mathbb Z$. Maka $m+n=2u+1+2v=2(u+v)+1$. Karena $u+v\in\mathbb Z$, definisi bilangan ganjil memberi bahwa $m+n$ ganjil. Tidak diperlukan asumsi $u=v$.</li>
    <li><strong>Latihan 1:</strong> Jika $a$ dan $b$ ganjil, tunjukkan $a+b$ genap. <strong>Kunci:</strong> Tulis $a=2r+1$ dan $b=2s+1$, dengan $r,s\in\mathbb Z$. Maka $a+b=2(r+s+1)$; faktor dalam kurung bulat, sehingga $a+b$ genap.</li>
    <li><strong>Latihan 2:</strong> Jika $c$ genap dan $d$ ganjil, tunjukkan $c-d$ ganjil. <strong>Kunci:</strong> Ambil $c=2r$ dan $d=2s+1$, dengan $r,s\in\mathbb Z$. Maka $c-d=2r-(2s+1)=2(r-s-1)+1$. Karena $r-s-1\in\mathbb Z$, diperoleh $c-d$ ganjil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus subbab ini adalah ketepatan nama konstanta dalam pembuktian langsung. Definisi umum variabel dan kuantor mengacu pada Buku 14 serta Rumpun 02; metode kontradiksi, kasus, konstruksi, dan induksi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperjelas praktik penggunaan indeks terpisah pada B dan mencegah kesalahan saat menggabungkan hipotesis seperti pada C dan D. Penulisan konstanta yang berbeda membuat bukti dapat diperiksa baris demi baris. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menulis $m=2k+1$ dan $n=2k$ seolah konstanta yang muncul pasti sama. Perbaikannya ialah memakai $u$ dan $v$; kesamaan keduanya tidak diberikan oleh hipotesis.</p>

  <p><strong>Catatan:</strong> Nama konstanta yang berbeda menyatakan kebebasan nilainya, bukan bahwa nilainya pasti berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pembuktian Langsung pada Bilangan Rasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan representasi pecahan untuk membuktikan secara langsung beberapa sifat bilangan rasional. Perhatian khusus diberikan pada syarat penyebut tidak nol agar setiap langkah aljabar sah.</p>

  <details>
  <summary><h3>A. Definisi bilangan rasional $r=p/q$ dengan $q\ne 0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan definisi bilangan rasional dengan tepat dan mengenali peran pembilang serta penyebut. Pembaca juga dapat memeriksa bahwa penyebut pada representasi yang digunakan tidak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasional sebagai hasil bagi dua bilangan bulat dengan penyebut tak nol.</li>
    <li>Perbedaan antara bilangan rasional dan satu representasi pecahannya.</li>
    <li>Alasan syarat penyebut tak nol diperlukan sebelum pembagian atau perkalian silang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan real $r$ disebut rasional jika terdapat bilangan bulat $p$ dan $q$ dengan $q\ne 0$ sehingga $r=p/q$. Notasi ini berarti $q r=p$. Pasangan $p,q$ adalah saksi representasi; satu bilangan rasional dapat memiliki beberapa representasi, misalnya $2/3=4/6$. Definisi tersebut tidak mengharuskan pecahan berada dalam bentuk paling sederhana. Syarat $q\ne 0$ mutlak karena pembagian dengan nol tidak terdefinisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menunjukkan bahwa suatu bilangan adalah rasional, nyatakan bilangan itu sebagai $p/q$, lalu periksa bahwa $p,q\in\mathbb Z$ dan $q\ne0$. Untuk mengubah representasi, kalikan pembilang dan penyebut dengan bilangan bulat tak nol $k$: $p/q=(kp)/(kq)$. Kesamaan ini sah karena $kq\ne0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Tunjukkan $-7/5$ rasional. Ambil $p=-7$ dan $q=5$. Keduanya bilangan bulat dan $5\ne0$, sehingga definisi terpenuhi.</li>
    <li><strong>Latihan 1:</strong> Nyatakan $0,125$ sebagai rasional. <strong>Kunci:</strong> $0,125=125/1000=1/8$; pembilang dan penyebut bulat serta $8\ne0$.</li>
    <li><strong>Latihan 2:</strong> Apakah $9/0$ merupakan representasi rasional? <strong>Kunci:</strong> Tidak. Penyebutnya nol, sehingga hasil bagi tersebut tidak terdefinisi dan tidak memenuhi definisi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menetapkan definisi yang diperlukan untuk pembuktian pada bab ini, bukan membahas logika formal Rumpun 01–02 atau seluruh konvensi bahasa bukti Buku 14. Tidak dibahas pembuktian dengan kontradiksi Buku 16, penyangkal, kasus, dan konstruksi Buku 17, maupun induksi Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar bagi bukti ketertutupan, invers, dan sifat rata-rata pada subbab berikutnya. Representasi pecahan memungkinkan pembaca menerjemahkan klaim tentang rasional menjadi perhitungan bilangan bulat. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menganggap setiap simbol pecahan sah, termasuk yang berpenyebut nol. Perbaikannya, periksa $q\ne0$ sebelum menggunakan $p/q$; bentuk paling sederhana tidak disyaratkan.</p>

  <p><strong>Catatan:</strong> Dalam bab ini, setiap klaim “rasional” harus didukung oleh representasi dengan penyebut tak nol.</p>

  </details>

  <details>
  <summary><h3>B. Ketertutupan penjumlahan dan perkalian bilangan rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa jumlah dan hasil kali dua bilangan rasional tetap rasional. Pembaca dapat menunjukkan secara eksplisit bahwa penyebut hasil yang dipilih tidak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih representasi pecahan bagi kedua bilangan.</li>
    <li>Menggunakan penyebut hasil kali untuk penjumlahan.</li>
    <li>Menggunakan hasil kali pembilang dan penyebut untuk perkalian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan rasional tertutup terhadap suatu operasi jika menerapkan operasi itu pada anggota-anggota himpunan menghasilkan anggota himpunan yang sama. Ambil $x=a/b$ dan $y=c/d$, dengan $a,b,c,d\in\mathbb Z$, $b\ne0$, dan $d\ne0$. Untuk penjumlahan, bentuk pecahan bersama menghasilkan $x+y=(ad+bc)/(bd)$. Untuk perkalian, $xy=ac/(bd)$. Karena hasil kali dua bilangan bulat tak nol tak nol, $bd\ne0$ pada kedua rumus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis saksi $x=a/b$ dan $y=c/d$ beserta syarat penyebutnya. 2. Untuk jumlah, samakan penyebut: $a/b+c/d=(ad+bc)/(bd)$. Pembilang $ad+bc$ bilangan bulat. 3. Untuk hasil kali, gunakan $ac/(bd)$; pembilang dan penyebutnya bilangan bulat. 4. Nyatakan $bd\ne0$, lalu simpulkan bahwa kedua hasil memenuhi definisi rasional. Tidak diperlukan syarat bahwa pecahan awal telah disederhanakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jumlah $5/8$ dan $-1/6$ rasional. Perhitungan memberi $(5\cdot6+(-1)\cdot8)/(8\cdot6)=22/48$. Pembilang dan penyebut bulat, dan $48\ne0$, maka jumlah itu rasional.</li>
    <li><strong>Latihan 1:</strong> Tunjukkan $7/9+2/11$ rasional. <strong>Kunci:</strong> Hasilnya $(77+18)/99=95/99$; $95,99\in\mathbb Z$ dan $99\ne0$.</li>
    <li><strong>Latihan 2:</strong> Tunjukkan $-3/10$ dikali $4/7$ rasional. <strong>Kunci:</strong> Hasil kali $(-3\cdot4)/(10\cdot7)=-12/70$; penyebut $70\ne0$, sehingga hasil rasional.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya hanya ketertutupan penjumlahan dan perkalian, bukan pembuktian semua hukum operasi atau klasifikasi bilangan. Metode yang digunakan langsung dari definisi, bukan kontradiksi Buku 16, teknik Buku 17, induksi Buku 18–19, ataupun logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Ketertutupan ini menyediakan hasil rasional yang dapat dipakai dalam konstruksi rata-rata pada subbab D. Syarat penyebut yang sama juga menjadi perhatian khusus dalam subbab E. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menulis rumus hasil tanpa menyebut bahwa $bd\ne0$. Perbaikannya ialah merujuk pada $b\ne0$ dan $d\ne0$, sehingga hasil kali penyebut tidak nol; pembilang nol tetap diperbolehkan.</p>

  <p><strong>Catatan:</strong> Kesimpulan ketertutupan mengikuti langsung dari satu representasi yang memenuhi definisi.</p>

  </details>

  <details>
  <summary><h3>C. Kebalikan bilangan rasional tak nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa kebalikan bilangan rasional tak nol adalah rasional. Pembaca dapat menjelaskan mengapa asumsi bilangan asal tak nol memastikan pembilang representasinya dapat menjadi penyebut baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menafsirkan syarat bilangan rasional tak nol pada representasi pecahan.</li>
    <li>Membalik pembilang dan penyebut dengan tetap memenuhi definisi.</li>
    <li>Membedakan kebalikan dari lawan aditif suatu bilangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $x\ne0$, kebalikan perkaliannya adalah bilangan $x^{-1}$ yang memenuhi $xx^{-1}=1$. Misalkan $x=p/q$, dengan $p,q\in\mathbb Z$ dan $q\ne0$. Dari $x\ne0$ diperoleh $p\ne0$, sebab $p=0$ akan memberi $x=0/q=0$. Karena itu $q/p$ terdefinisi dan merupakan calon kebalikan. Syarat tidak nol pada bilangan asal penting; nol tidak memiliki kebalikan perkalian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil representasi $x=p/q$ dengan $q\ne0$. 2. Gunakan asumsi $x\ne0$ untuk menyimpulkan $p\ne0$. 3. Bentuk $q/p$, yang sah karena $p\ne0$. 4. Periksa $x(q/p)=(p/q)(q/p)=1$, dengan pembatalan faktor tak nol. Karena $q,p$ bilangan bulat dan penyebut baru $p$ tak nol, $q/p$ rasional; maka $x^{-1}$ rasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Tentukan dan verifikasi kebalikan $-11/4$. Kebalikannya $-4/11$, sebab $(-11/4)(-4/11)=1$; penyebut $11$ tidak nol, sehingga kebalikan itu rasional.</li>
    <li><strong>Latihan 1:</strong> Buktikan kebalikan $13/5$ rasional. <strong>Kunci:</strong> $13\ne0$, sehingga kebalikannya $5/13$ terdefinisi; kedua bilangan bulat dan penyebut $13\ne0$.</li>
    <li><strong>Latihan 2:</strong> Apakah kebalikan $0/9$ dapat dibentuk dengan membalik pecahan? <strong>Kunci:</strong> Tidak. Nilainya nol dan pembalikan memberi $9/0$, yang tidak terdefinisi. Kebalikan perkalian hanya ada untuk bilangan tak nol.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan keberadaan kebalikan untuk rasional tak nol, bukan membahas seluruh struktur aljabar bilangan. Pembuktiannya langsung dari definisi pecahan; tidak memakai kontradiksi Buku 16, konstruksi umum Buku 17, induksi Buku 18–19, atau teori logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini melengkapi ketertutupan operasi pada subbab B dengan menjelaskan kapan pembagian melalui kebalikan mempertahankan sifat rasional. Pemeriksaan pembilang yang tidak nol berhubungan erat dengan subbab E. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah membalik pecahan tanpa memastikan pembilangnya tak nol. Perbaikannya, gunakan asumsi $x\ne0$ untuk memperoleh $p\ne0$ sebelum menulis $q/p$; kebalikan juga bukan sekadar mengganti tanda.</p>

  <p><strong>Catatan:</strong> Syarat “tak nol” merujuk pada bilangan yang dibalik, bukan hanya pada penyebut representasi awal.</p>

  </details>

  <details>
  <summary><h3>D. Sifat kepadatan rata-rata dua bilangan rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa rata-rata dua bilangan rasional adalah rasional. Jika kedua bilangan berbeda, pembaca dapat menunjukkan bahwa rata-ratanya terletak ketat di antara keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengonstruksi rata-rata dengan menjumlahkan lalu membagi dua.</li>
    <li>Membuktikan kerasionalan rata-rata menggunakan representasi pecahan.</li>
    <li>Memeriksa letak rata-rata ketika kedua masukan berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan $x,y$, rata-rata aritmetiknya adalah $m=(x+y)/2$. Jika $x,y\in\mathbb Q$, subbab B menunjukkan $x+y\in\mathbb Q$, dan $1/2$ rasional. Secara langsung, dengan $x=a/b$ dan $y=c/d$, diperoleh $m=(ad+bc)/(2bd)$. Pembaca harus memastikan $b,d\ne0$, sehingga $2bd\ne0$. Jika $x<y$, maka $x<(x+y)/2<y$; ketaksamaan ini berasal dari menjumlahkan atau membagi ketaksamaan dengan bilangan positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih representasi $x=a/b$ dan $y=c/d$ dengan penyebut tak nol. 2. Hitung $m=(x+y)/2=(ad+bc)/(2bd)$. Pembilangnya bilangan bulat dan penyebutnya tak nol, jadi $m$ rasional. 3. Untuk posisi, andaikan $x<y$. Dari $x<x+y-x$ lebih langsung diperoleh $0<y-x$; maka $0<(y-x)/2$. Karena $m-x=(y-x)/2$ dan $y-m=(y-x)/2$, diperoleh $x<m<y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Cari rata-rata $-2/7$ dan $5/7$. Nilainya $((-2/7)+(5/7))/2=(3/7)/2=3/14$. Karena $-2/7<3/14<5/7$, rata-rata rasional itu berada di antara kedua bilangan.</li>
    <li><strong>Latihan 1:</strong> Tentukan rata-rata $1/3$ dan $5/6$, lalu periksa posisinya. <strong>Kunci:</strong> $m=(2/6+5/6)/2=7/12$. Perbandingan memberi $1/3=4/12<7/12<10/12=5/6$.</li>
    <li><strong>Latihan 2:</strong> Apakah rata-rata dua bilangan rasional sama selalu berada ketat di antaranya? <strong>Kunci:</strong> Tidak. Jika keduanya sama dengan $r$, rata-ratanya $r$, sehingga sama dengan kedua bilangan, bukan terletak ketat di antaranya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membuktikan sifat rata-rata dua bilangan rasional dan posisi rata-rata pada garis bilangan. Ini bukan pembahasan konstruksi umum Buku 17 atau pembuktian dengan kontradiksi Buku 16; induksi Buku 18–19 serta logika Rumpun 01–02 juga tidak digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Rasionalitas rata-rata mengikuti ketertutupan penjumlahan dan representasi pecahan, sedangkan argumen posisi memakai urutan bilangan. Gagasan ini mengilustrasikan bahwa di antara dua rasional berbeda terdapat setidaknya satu rasional lain. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat keliru menyatakan ketaksamaan ketat tanpa asumsi $x\ne y$. Perbaikannya, nyatakan $x<y$ atau $y<x$; jika $x=y$, rata-rata sama dengan keduanya.</p>

  <p><strong>Catatan:</strong> Rata-rata adalah satu contoh bilangan rasional di antara dua rasional berbeda, bukan klaim bahwa hanya ada satu.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa syarat penyebut tak nol di setiap langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menandai setiap penyebut yang muncul dalam pembuktian dan membenarkan bahwa nilainya tidak nol. Pembaca dapat menemukan langkah yang tidak sah apabila syarat tersebut belum tersedia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa penyebut pada representasi awal sebelum pecahan digunakan.</li>
    <li>Membuktikan penyebut baru tak nol dari syarat yang diketahui.</li>
    <li>Membedakan penyebut hasil dari pembilang yang boleh bernilai nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pecahan $u/v$ hanya terdefinisi jika $v\ne0$. Dalam bukti rasionalitas, bentuk akhir $P/Q$ menjadi saksi hanya jika $P,Q\in\mathbb Z$ dan $Q\ne0$. Untuk penyebut hasil kali, $uv\ne0$ mengikuti dari $u\ne0$ dan $v\ne0$. Untuk bentuk $2uv$, syarat tetap terpenuhi karena $2\ne0$. Sebaliknya, pembilang $P$ boleh nol; pecahan $0/Q$ sah apabila $Q\ne0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemeriksaan berurutan berikut. 1. Catat semua penyebut awal dan tulis syaratnya, misalnya $b\ne0$. 2. Saat membentuk penyebut baru, uraikan asalnya: dari $bd$ simpulkan $bd\ne0$ karena $b,d\ne0$. 3. Sebelum membagi dengan suatu bilangan, pastikan bilangan pembagi itu tak nol, bukan sekadar penyebut pecahan yang memuatnya. 4. Pada kesimpulan $P/Q\in\mathbb Q$, verifikasi lagi $P,Q\in\mathbb Z$ dan $Q\ne0$. Pemeriksaan dilakukan pada setiap kemunculan, bukan hanya di akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk $x=a/b$ dan $y=c/d$, periksa bentuk rata-ratanya. Karena $b,d\ne0$, maka $bd\ne0$ dan $2bd\ne0$. Jadi $(ad+bc)/(2bd)$ sah, termasuk ketika $ad+bc=0$.</li>
    <li><strong>Latihan 1:</strong> Apakah $(m+n)/(mn)$ sah jika $m,n$ bilangan bulat tak nol? <strong>Kunci:</strong> Ya. $m\ne0$ dan $n\ne0$ memberi $mn\ne0$; pembilangnya juga bilangan bulat.</li>
    <li><strong>Latihan 2:</strong> Temukan cacat pada klaim bahwa $u/v$ dapat dibalik menjadi $v/u$ hanya karena $v\ne0$. <strong>Kunci:</strong> Belum diketahui $u\ne0$. Jika $u=0$, penyebut pecahan terbalik nol. Perlu syarat tambahan $u\ne0$ sebelum bentuk $v/u$ digunakan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi diri pada pemeriksaan validitas penyebut dalam bukti langsung tentang rasional. Ia tidak menggantikan konvensi umum penulisan bukti Buku 14, tidak mengembangkan pembuktian kontradiksi Buku 16, dan tidak membahas penyangkal, kasus, konstruksi umum, atau induksi Buku 17–19 maupun logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan ini menopang semua hasil bab: ketertutupan memakai hasil kali penyebut, kebalikan memerlukan pembilang awal tak nol, dan rata-rata memakai penyebut $2bd$. Kebiasaan mencatat syarat membuat bukti langsung dapat diaudit langkah demi langkah. Sumber: Rosen, K. H. (2019), Discrete Mathematics, Bab 1.7.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah menyimpulkan $u/v$ terdefinisi tanpa menyebut $v\ne0$; tuliskan syarat itu bersama representasi. Kesalahan kedua ialah menganggap pembilang harus tak nol; yang wajib tak nol adalah penyebut, kecuali pembilang hendak dipakai sebagai penyebut baru.</p>

  <p><strong>Catatan:</strong> Tandai penyebut baru segera setelah bentuknya diperkenalkan, agar syaratnya tidak bergantung pada dugaan pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Gagasan Dasar Pembuktian Kontraposisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca mengubah implikasi menjadi kontraposisinya dan menggunakan bentuk itu untuk menyusun bukti. Fokusnya mencakup ketepatan negasi, penandaan strategi, serta pembedaan kontraposisi dari konvers dan invers.</p>

  <details>
  <summary><h3>A. Membentuk pernyataan kontraposisi $\neg q\to\neg p$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi hipotesis $p$ dan kesimpulan $q$ dalam implikasi $p\to q$, lalu menuliskan kontraposisinya tanpa menukar urutan secara keliru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontraposisi menegasikan kedua bagian implikasi.</li>
    <li>Urutan bagian berubah: kesimpulan asal menjadi hipotesis baru.</li>
    <li>Negasi dapat memerlukan ungkapan yang lebih cermat daripada sekadar menambahkan kata “tidak”.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk implikasi $p\to q$, kontraposisinya adalah $\neg q\to\neg p$. Artinya, jika kesimpulan $q$ tidak terjadi, maka hipotesis $p$ juga tidak terjadi. Bentuk ini bukan $q\to p$: bentuk terakhir menukar posisi tanpa menegasikan bagian-bagiannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membentuk kontraposisi: 1. Tandai hipotesis $p$ dan kesimpulan $q$. 2. Tulis negasi kesimpulan sebagai bagian pertama, $\neg q$. 3. Tulis negasi hipotesis sebagai bagian kedua, $\neg p$. 4. Hubungkan keduanya dengan “jika … maka …”. Periksa bahwa tidak ada bagian yang tertinggal atau dinegasikan dua kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Pernyataan “Jika hasil kali dua bilangan bulat $a$ dan $b$ ganjil, maka $a$ dan $b$ ganjil” memiliki kontraposisi: “Jika $a$ tidak ganjil atau $b$ tidak ganjil, maka hasil kali $ab$ tidak ganjil.” Untuk bilangan bulat, “tidak ganjil” berarti genap. Jadi bentuknya: jika $a$ genap atau $b$ genap, maka $ab$ genap.</li>
    <li><strong>Latihan 1:</strong> Tuliskan kontraposisi “Jika $x>7$, maka $x^2>49$.” <strong>Kunci:</strong> Jika $x^2\le49$, maka $x\le7$. Ini memakai fakta bahwa $x^2\le49$ tidak selalu berarti $x\le7$? Koreksi: kontraposisi tepatnya adalah “Jika $x^2\le49$, maka $x\le7$” hanya jika hipotesis asal dibatasi $x\ge0$. Tanpa batasan itu implikasi asal tetap benar, tetapi kontraposisinya tetap benar: dari $x^2\le49$ memang tidak selalu $x\le7$ (misalnya $x=-8$ tidak memenuhi antecedent; $x=-2$ memenuhi dan hasilnya benar). Untuk $x=-7$, benar. Jadi kunci: Jika $x^2\le49$, maka $x\le7$.</li>
    <li><strong>Latihan 2:</strong> Tuliskan kontraposisi “Jika suatu bilangan bulat habis dibagi 10, maka digit satuannya 0.” <strong>Kunci:</strong> Jika digit satuannya bukan 0, maka bilangan bulat itu tidak habis dibagi 10.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembentukan bentuk kontraposisi, bukan pembuktian umum atau notasi dasar yang menjadi cakupan Buku 14. Negasi logis dibahas hanya seperlunya; teori logika Rumpun 01–02 tidak diulang.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk $\neg q\to\neg p$ menjadi dasar subbab berikutnya tentang kesetaraan logis, lalu dapat dipakai saat memilih strategi bukti kontraposisi. Sumber: Hammack, R. (2018), Book of Proof, Bab 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kerap menulis $q\to p$, yaitu konvers, bukan kontraposisi. Perbaikannya ialah menegasikan kedua bagian sekaligus dan menempatkan negasi kesimpulan asal di depan.</p>

  <p><strong>Catatan:</strong> Makna negasi suatu sifat harus ditentukan dari domain pernyataannya.</p>

  </details>

  <details>
  <summary><h3>B. Alasan kesetaraan logis antara implikasi dan kontraposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa $p\to q$ setara secara logis dengan $\neg q\to\neg p$ serta menggunakan kesetaraan tersebut untuk membenarkan pemilihan metode bukti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan berarti kedua pernyataan memiliki nilai kebenaran yang sama pada semua keadaan.</li>
    <li>Implikasi hanya salah ketika hipotesis benar dan kesimpulan salah.</li>
    <li>Kontraposisi menggambarkan keadaan salah yang sama dengan urutan negasi terbalik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan $A$ dan $B$ setara secara logis jika selalu memiliki nilai kebenaran sama. Untuk implikasi, berlaku $p\to q\equiv\neg q\to\neg p$. Simbol $\equiv$ di sini menyatakan kesetaraan logis, bukan bahwa $p$ dan $q$ merupakan pernyataan yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kesetaraan $p\to q\equiv\neg p\lor q$. Kontraposisinya dapat ditulis $\neg q\to\neg p$, lalu diubah menjadi $\neg(\neg q)\lor\neg p$, yaitu $q\lor\neg p$. Karena disjungsi dapat ditukar urutannya, $q\lor\neg p\equiv\neg p\lor q$. Maka kedua bentuk setara. Secara nilai kebenaran, keduanya hanya gagal pada keadaan $p$ benar dan $q$ salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Misalkan $p$ berarti “lampu menyala” dan $q$ berarti “ruangan terang”. Implikasi $p\to q$ menyatakan bahwa bila lampu menyala, ruangan terang. Kontraposisinya menyatakan bahwa bila ruangan tidak terang, lampu tidak menyala. Keduanya gagal tepat saat lampu menyala tetapi ruangan tidak terang; pada keadaan lain keduanya benar.</li>
    <li><strong>Latihan 1:</strong> Nyatakan keadaan yang membuat $p\to q$ salah. <strong>Kunci:</strong> Tepat ketika $p$ benar dan $q$ salah. Pada keadaan itu $\neg q$ benar dan $\neg p$ salah, sehingga $\neg q\to\neg p$ juga salah.</li>
    <li><strong>Latihan 2:</strong> Tunjukkan kesetaraan untuk “Jika $m$ kelipatan 8, maka $m$ genap.” <strong>Kunci:</strong> Kontraposisinya “Jika $m$ tidak genap, maka $m$ bukan kelipatan 8.” Keduanya salah hanya jika $m$ kelipatan 8 tetapi ganjil; keadaan itu tidak mungkin, sehingga kedua pernyataan benar untuk setiap bilangan bulat $m$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kesetaraan dipakai khusus untuk membenarkan kontraposisi implikasi. Pembahasan kalkulus proposisional yang lebih luas berada di Rumpun 01–02, sedangkan teknik bukti lainnya bukan fokus subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Kesetaraan logis memastikan bahwa membuktikan kontraposisi cukup untuk membuktikan implikasi asal. Subbab C membantu pembaca membentuk negasi yang tepat sebelum kesetaraan itu digunakan. Sumber: Hammack, R. (2018), Book of Proof, Bab 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kesetaraan berarti hipotesis dan kesimpulan dapat ditukar begitu saja adalah keliru. Yang setara dengan implikasi asal ialah negasi kesimpulan menuju negasi hipotesis.</p>

  <p><strong>Catatan:</strong> Argumen nilai kebenaran menjelaskan kesetaraan, tetapi tidak menggantikan rincian bukti matematis pada contoh tertentu.</p>

  </details>

  <details>
  <summary><h3>C. Merumuskan negasi hipotesis dan kesimpulan secara tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan negasi hipotesis dan negasi kesimpulan dengan makna yang tepat, khususnya ketika suatu pernyataan memuat gabungan sifat atau pertidaksamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi harus menyangkal seluruh pernyataan, bukan hanya satu kata di dalamnya.</li>
    <li>Negasi gabungan “dan” menjadi “atau” dengan setiap bagian dinegasikan.</li>
    <li>Negasi pertidaksamaan perlu memperhatikan batas dan kesamaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Negasi $\neg p$ benar tepat ketika $p$ salah. Misalnya, negasi dari $x\ge c$ adalah $x<c$, sedangkan negasi dari $x<c$ adalah $x\ge c$. Untuk dua sifat, negasi “$A$ dan $B$” ialah “bukan $A$ atau bukan $B$”.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis hipotesis dan kesimpulan sebagai kalimat lengkap. 2. Tentukan syarat yang membuat tiap kalimat salah. 3. Perhatikan kata “dan”, “atau”, serta batas pertidaksamaan. 4. Masukkan hasil negasi ke pola $\neg q\to\neg p$. Jangan mengganti negasi suatu sifat dengan lawan yang belum tentu mencakup semua kemungkinan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk klaim “Jika $x\le2$ dan $x\ne0$, maka $x^2>0$”, negasi kesimpulannya adalah $x^2\le0$, bukan $x^2<0$. Negasi hipotesisnya adalah $x>2$ atau $x=0$. Kontraposisinya: jika $x^2\le0$, maka $x>2$ atau $x=0$.</li>
    <li><strong>Latihan 1:</strong> Tuliskan negasi “$t$ berada di antara 1 dan 5, termasuk kedua ujungnya.” <strong>Kunci:</strong> $t<1$ atau $t>5$. “Tidak di antara” tidak berarti hanya berada di luar interval terbuka tanpa mempertimbangkan ujung; karena ujung termasuk dalam pernyataan asal, negasinya mengecualikan keduanya.</li>
    <li><strong>Latihan 2:</strong> Tuliskan negasi dari “$y$ positif dan $y\le6$.” <strong>Kunci:</strong> $y\le0$ atau $y>6$. Kedua kondisi tersebut bersama-sama mencakup tepat keadaan ketika setidaknya satu bagian pernyataan asal gagal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas negasi dalam konteks pembentukan kontraposisi, bukan teori lengkap kuantor atau logika predikat. Dasar notasi umum tetap mengikuti Buku 14 dan cakupan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Ketepatan negasi menentukan apakah kontraposisi yang ditulis benar-benar setara dengan implikasi asal. Keterampilan ini digunakan langsung pada contoh pembuktian bilangan bulat di subbab D. Sumber: Hammack, R. (2018), Book of Proof, Bab 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menegasikan $x\le c$ sebagai $x>c$ tetapi mengabaikan kesamaan pada pernyataan lain. Perbaikannya ialah menguji batas dengan nilai tepat di ujung, lalu memastikan nilai itu masuk ke sisi yang benar.</p>

  <p><strong>Catatan:</strong> Untuk bilangan bulat, kata “bukan ganjil” dapat diganti dengan “genap”, tetapi penggantian itu bergantung pada domain.</p>

  </details>

  <details>
  <summary><h3>D. Contoh sederhana pembuktian kontraposisi bilangan bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah klaim tentang bilangan bulat menjadi kontraposisinya dan menyusun argumen yang menuntaskan bukti dari definisi paritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi “$n$ genap” untuk bilangan bulat adalah “$n$ ganjil”.</li>
    <li>Definisi bilangan ganjil menyatakan bahwa $n=2k+1$ untuk suatu bilangan bulat $k$.</li>
    <li>Substitusi bentuk tersebut dapat menunjukkan paritas kuadrat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $n$ genap jika terdapat $k\in\mathbb Z$ sehingga $n=2k$. Bilangan bulat $n$ ganjil jika terdapat $k\in\mathbb Z$ sehingga $n=2k+1$. Setiap bilangan bulat tepat salah satu dari genap atau ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan “jika $p$ maka $q$” dengan kontraposisi, buktikan “jika bukan $q$ maka bukan $p$”. Di sini, klaimnya: jika $n^2$ genap, maka $n$ genap. Kontraposisinya: jika $n$ ganjil, maka $n^2$ ganjil. Tulis $n=2k+1$, kuadratkan, lalu ubah hasilnya ke bentuk $2r+1$ dengan $r\in\mathbb Z$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $n^2$ genap, maka $n$ genap. Bukti kontraposisi: andaikan $n$ ganjil. Maka $n=2k+1$ untuk suatu $k\in\mathbb Z$. Jadi $n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$. Karena $2k^2+2k\in\mathbb Z$, $n^2$ ganjil. Dengan demikian, kontraposisinya benar, sehingga implikasi asal benar.</li>
    <li><strong>Latihan 1:</strong> Buktikan dengan kontraposisi bahwa jika $n^2$ ganjil, maka $n$ ganjil. <strong>Kunci:</strong> Kontraposisinya: jika $n$ genap, maka $n^2$ genap. Tulis $n=2k$; maka $n^2=4k^2=2(2k^2)$, sehingga genap.</li>
    <li><strong>Latihan 2:</strong> Tuliskan kontraposisi “Jika $n$ ganjil, maka $n+1$ genap.” <strong>Kunci:</strong> “Jika $n+1$ ganjil, maka $n$ genap.” Sebab negasi kesimpulan “$n+1$ tidak genap” berarti $n+1$ ganjil, dan negasi hipotesis berarti $n$ genap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh memakai definisi paritas dan manipulasi aljabar dasar. Pembahasan ini tidak menggunakan induksi dari Buku 18–19, kontradiksi dari Buku 16, atau strategi penyangkal dan kasus dari Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh memperlihatkan bahwa bentuk kontraposisi dapat membuat bukti lebih langsung ketika negasi kesimpulan memiliki definisi yang mudah digunakan. Subbab E membahas cara menyatakan pilihan strategi itu secara terbuka. Sumber: Hammack, R. (2018), Book of Proof, Bab 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $n=2k+1$ tanpa menyatakan $k$ bilangan bulat menghilangkan syarat definisi ganjil. Nyatakan domain $k$ sebelum menyimpulkan bentuk paritas.</p>

  <p><strong>Catatan:</strong> Kesimpulan tentang paritas berlaku karena semua variabel yang dinyatakan sebagai bilangan bulat memang berada di $\mathbb Z$.</p>

  </details>

  <details>
  <summary><h3>E. Menandai secara eksplisit bahwa bukti memakai kontraposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memberi penanda yang jelas saat memulai bukti kontraposisi, menyatakan klaim ekuivalen yang dibuktikan, dan menutup argumen dengan menghubungkannya kembali ke pernyataan asal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan strategi sebelum memulai rangkaian alasan.</li>
    <li>Gunakan hipotesis kontraposisi sebagai titik awal, bukan hipotesis asal.</li>
    <li>Tutup bukti dengan menyebut kesetaraan implikasi dan kontraposisinya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti kontraposisi membuktikan $\neg q\to\neg p$ untuk memperoleh $p\to q$. Penanda seperti “Kita buktikan dengan kontraposisi” membantu pembaca mengenali mengapa argumen dimulai dari $\neg q$, yang berbeda dari pembuktian langsung yang berangkat dari $p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola penulisan: 1. Sebutkan klaim asal $p\to q$. 2. Nyatakan bahwa bukti memakai kontraposisi. 3. Tulis kontraposisi $\neg q\to\neg p$. 4. Andaikan $\neg q$ dan turunkan $\neg p$ dengan definisi atau fakta yang relevan. 5. Akhiri dengan menyatakan bahwa kontraposisi terbukti, sehingga klaim asal terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan: jika $3\mid n^2$, maka $3\mid n$, untuk $n\in\mathbb Z$. Kita buktikan dengan kontraposisi. Kontraposisinya menyatakan: jika $3\nmid n$, maka $3\nmid n^2$. Karena $3\nmid n$, sisa pembagian $n$ oleh 3 adalah 1 atau 2. Jika sisanya 1, sisa $n^2$ adalah 1; jika sisanya 2, sisa $n^2$ adalah 4, yang bersisa 1 saat dibagi 3. Jadi $3\nmid n^2$. Kontraposisi terbukti, sehingga klaim asal terbukti. Di sini $3\ne0$, sesuai konvensi keterbagian.</li>
    <li><strong>Latihan 1:</strong> Lengkapi penanda untuk klaim “Jika $x^2=0$, maka $x=0$.” <strong>Kunci:</strong> “Kita buktikan dengan kontraposisi. Kontraposisinya: jika $x\ne0$, maka $x^2\ne0$.” Untuk bilangan real, hasil kali dua bilangan real tak nol, $x\cdot x$, tak nol.</li>
    <li><strong>Latihan 2:</strong> Apa yang harus menjadi titik awal pada bukti kontraposisi klaim $p\to q$? <strong>Kunci:</strong> Andaikan $\neg q$, lalu buktikan $\neg p$. Memulai dari $p$ berarti memulai pembuktian langsung, kecuali strategi lain dinyatakan dan dibenarkan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penandaan strategi dan susunan argumentasi umum mengikuti kaidah penulisan bukti Buku 14. Subbab ini tidak membahas kontradiksi, pembuktian langsung secara terperinci, atau teknik dari Buku 17–19.</p>

  <h4>Keterkaitan</h4>
  <p>Penanda eksplisit membuat hubungan antara argumen yang ditulis dan klaim yang hendak dibuktikan mudah diperiksa. Keterkaitan ini melengkapi kesetaraan pada subbab B dan contoh bilangan bulat pada subbab D. Sumber: Hammack, R. (2018), Book of Proof, Bab 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah memulai dari negasi kesimpulan tetapi tidak menyebut bahwa yang dibuktikan adalah kontraposisi. Tuliskan strategi dan bentuk kontraposisinya agar pembaca dapat mengikuti arah logika.</p>

  <p><strong>Catatan:</strong> Penanda strategi tidak menggantikan alasan matematis yang diperlukan untuk setiap langkah.</p>

  </details>

  <details>
  <summary><h3>F. Membedakan kontraposisi dari konvers dan invers</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membentuk kontraposisi, konvers, dan invers dari satu implikasi serta menjelaskan bentuk mana yang setara secara logis dengan implikasi asal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvers menukar hipotesis dan kesimpulan tanpa negasi.</li>
    <li>Invers menegasikan kedua bagian tanpa menukar urutannya.</li>
    <li>Kontraposisi menukar urutan sekaligus menegasikan kedua bagian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $p\to q$, konversnya ialah $q\to p$, inversnya $\neg p\to\neg q$, dan kontraposisinya $\neg q\to\neg p$. Implikasi asal setara dengan kontraposisinya. Konvers dan invers saling setara, tetapi tidak selalu setara dengan implikasi asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun empat bentuk dengan tabel ringkas: asal $p\to q$; konvers $q\to p$; invers $\neg p\to\neg q$; kontraposisi $\neg q\to\neg p$. Untuk memeriksa klaim kesetaraan, jangan hanya membandingkan kata-katanya. Periksa apakah bentuk tersebut mempertahankan kondisi yang membuat implikasi salah, yaitu $p$ benar dan $q$ salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Pada bilangan real, ambil $p$: “$x>4$” dan $q$: “$x>2$”. Implikasi asal $p\to q$ benar. Konversnya “Jika $x>2$, maka $x>4$” salah, misalnya $x=3$. Inversnya “Jika $x\le4$, maka $x\le2$” juga salah untuk $x=3$. Kontraposisinya “Jika $x\le2$, maka $x\le4$” benar dan setara dengan implikasi asal.</li>
    <li><strong>Latihan 1:</strong> Tentukan konvers dan kontraposisi “Jika sebuah bilangan bulat habis dibagi 6, maka bilangan itu genap.” <strong>Kunci:</strong> Konvers: jika bilangan itu genap, maka habis dibagi 6. Kontraposisi: jika bilangan itu tidak genap, maka tidak habis dibagi 6. Konvers tidak otomatis benar, misalnya 8 genap tetapi tidak habis dibagi 6.</li>
    <li><strong>Latihan 2:</strong> Apakah invers selalu setara dengan implikasi asal? <strong>Kunci:</strong> Tidak. Invers $\,\neg p\to\neg q\,$ setara dengan konvers $q\to p$, bukan secara umum dengan $p\to q$. Yang selalu setara dengan implikasi asal adalah kontraposisinya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada empat bentuk yang terkait dengan implikasi. Kesimpulan tidak boleh diperluas menjadi teknik kontradiksi Buku 16 atau cakupan logika proposisional lengkap di Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan ini membantu pembaca memeriksa transformasi sebelum memulai bukti. Kontraposisi dapat dipakai sebagai pengganti implikasi asal, sedangkan konvers dan invers memerlukan pembenaran tersendiri. Sumber: Hammack, R. (2018), Book of Proof, Bab 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menyebut konvers sebagai kontraposisi karena keduanya menukar urutan. Perbaikannya ialah memeriksa apakah kedua bagian juga dinegasikan; tanpa negasi, bentuk itu adalah konvers.</p>

  <p><strong>Catatan:</strong> Contoh pembanding menunjukkan bahwa bentuk yang tampak mirip dapat memiliki nilai kebenaran berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Memilih Antara Bukti Langsung dan Kontraposisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca memilih strategi berdasarkan bentuk hipotesis dan kesimpulan, bukan berdasarkan kebiasaan. Fokusnya adalah membandingkan bukti langsung dan kontraposisi tanpa mencampurkannya dengan metode pembuktian lain.</p>

  <details>
  <summary><h3>A. Mendeteksi kesimpulan yang sulit diolah langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kapan kesimpulan berupa keterbagian atau sifat aritmetika sulit diturunkan secara langsung. Pembaca juga dapat memeriksa apakah negasi kesimpulan menghasilkan sasaran yang lebih mudah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan kesulitan mengolah hipotesis dari kesulitan membangun kesimpulan.</li>
    <li>Periksa bentuk negasi kesimpulan sebelum memilih strategi.</li>
    <li>Bandingkan langkah yang tersedia untuk bukti langsung dan kontraposisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk klaim berbentuk “jika $P$, maka $Q$”, bukti langsung berangkat dari $P$ untuk memperoleh $Q$. Kontraposisi membuktikan klaim ekuivalen “jika bukan $Q$, maka bukan $P$”. Simbol $a\mid b$ berarti ada bilangan bulat $k$ sehingga $b=ak$, dengan syarat $a\ne 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis hipotesis $P$ dan kesimpulan $Q$. 2. Tanyakan apakah informasi dalam $P$ langsung menghasilkan bentuk yang dibutuhkan untuk $Q$. 3. Tulis negasi $Q$ dan negasi $P$. 4. Pilih kontraposisi hanya jika dari bukan $Q$ tersedia jalur yang lebih teratur untuk memperoleh bukan $P$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan untuk bilangan bulat $n$, jika $5\mid n^2$, maka $5\mid n$. Kesimpulan keterbagian mungkin tidak tampak dari definisi kuadrat. Gunakan kontraposisi: andaikan $5\nmid n$. Sisa pembagian $n$ oleh $5$ adalah $1,2,3,$ atau $4$, sehingga sisa $n^2$ adalah berturut-turut $1,4,4,$ atau $1$. Jadi $5\nmid n^2$, yang membuktikan kontraposisi.</li>
    <li><strong>Latihan 1:</strong> Untuk bilangan bulat $n$, pilih strategi untuk membuktikan jika $7\mid n^2$, maka $7\mid n$. <strong>Kunci:</strong> Kontraposisi layak dipilih karena negasi kesimpulan memberi $7\nmid n$. Sisa $n$ modulo $7$ adalah $1,2,3,4,5,$ atau $6$; kuadratnya bersisa $1,4,2,2,4,$ atau $1$. Maka $7\nmid n^2$.</li>
    <li><strong>Latihan 2:</strong> Untuk bilangan bulat $n$, jika $n^2=1$, apakah kesimpulan $n=1$ benar? <strong>Kunci:</strong> Tidak, sebab $n=-1$ memenuhi hipotesis. Klaim implikasi itu salah; strategi bukti tidak dapat memperbaiki klaim yang memiliki contoh tandingan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan antara bukti langsung dan kontraposisi, bukan teori bilangan lengkap atau pembuktian dengan kontradiksi. Notasi dan tata cara umum bukti diasumsikan telah dibahas di Buku 14; logika formal dirujuk ke Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan bentuk kesimpulan menjadi langkah awal sebelum menilai hipotesis negatif pada Subbab B. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menyamakan “kesimpulan sulit” dengan “klaim salah”. Uji dahulu klaim dengan definisi atau contoh sederhana; setelah itu, pilih strategi untuk klaim yang memang benar.</p>

  <p><strong>Catatan:</strong> Keterbagian dalam contoh dan latihan selalu menggunakan pembagi tak nol.</p>

  </details>

  <details>
  <summary><h3>B. Mendeteksi hipotesis negatif atau ketidaksamaan $\ne$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali bahwa hipotesis berbentuk “tidak” atau “tidak sama dengan” tidak otomatis menuntut kontraposisi. Pembaca dapat memilih strategi dengan membandingkan informasi yang tersedia dari hipotesis dengan bentuk negasi kesimpulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perlakukan hipotesis negatif sebagai informasi yang dapat langsung digunakan.</li>
    <li>Bedakan kegunaan simbol $\ne$ dari negasi seluruh kesimpulan.</li>
    <li>Uji apakah kontraposisi benar-benar mengurangi pekerjaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan real $x$, pernyataan $x\ne 0$ berarti $x$ bukan nol. Jika klaimnya $P\Rightarrow Q$, hipotesis $P$ yang sudah memuat negasi tidak mengubah bentuk kontraposisi: bentuknya tetap $\neg Q\Rightarrow\neg P$. Negasi suatu pertidaksamaan harus ditulis dengan memperhatikan kesamaan batasnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat tepat apa yang diberikan, termasuk tanda $\ne$. 2. Coba gunakan informasi itu secara langsung. 3. Bentuk kontraposisi dengan menegasikan seluruh kesimpulan dan seluruh hipotesis. 4. Bandingkan jumlah serta kesulitan langkah; jangan memilih hanya karena hipotesis tampak negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk $x\in\mathbb R$, buktikan jika $x\ne0$, maka $x^2>0$. Langsung, $x^2=x\cdot x$. Kuadrat bilangan real tak negatif; jika $x^2=0$, sifat hasil kali nol memberi $x=0$, bertentangan dengan hipotesis. Jadi $x^2>0$. Di sini hipotesis negatif justru mudah dipakai langsung.</li>
    <li><strong>Latihan 1:</strong> Untuk $x\in\mathbb R$, buktikan jika $x\ne 3$, maka $(x-3)^2>0$. <strong>Kunci:</strong> Karena $x\ne3$, diperoleh $x-3\ne0$. Kuadrat bilangan real tak negatif dan hanya bernilai nol bila bilangan itu nol; maka $(x-3)^2>0$. Bukti langsung ringkas.</li>
    <li><strong>Latihan 2:</strong> Untuk $x\in\mathbb R$, buktikan jika $x^2\le 9$, maka $x\le3$. <strong>Kunci:</strong> Kontraposisi menyatakan jika $x>3$, maka $x^2>9$. Dari $x>3$ diperoleh $x>0$ dan $x^2-9=(x-3)(x+3)>0$, sebab kedua faktor positif. Jadi $x^2>9$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menelaah dampak bentuk negatif pada pemilihan dua strategi. Aturan negasi dalam logika formal milik Rumpun 01–02; pembahasan bukti dengan kontradiksi berada di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab A menyoroti bentuk kesimpulan, sedangkan bagian ini menekankan bahwa hipotesis negatif dapat tetap mendukung bukti langsung. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menganggap setiap hipotesis dengan $\ne$ harus dibalik menjadi kontraposisi. Perbaikannya, tulis kedua jalur dan pilih yang menggunakan informasi dengan langkah paling sedikit.</p>

  <p><strong>Catatan:</strong> Tanda $\le$ pada latihan kedua mencakup kesamaan, sehingga negasinya adalah $x>3$.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan satu klaim dengan dua strategi berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan satu implikasi melalui jalur langsung dan kontraposisi. Pembaca dapat membandingkan titik awal, penggunaan definisi, dan beban langkah kedua jalur tanpa menganggap salah satunya selalu unggul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah hipotesis dan kesimpulan menjadi bentuk yang operasional.</li>
    <li>Pastikan kontraposisi benar-benar ekuivalen dengan klaim semula.</li>
    <li>Nilai keringkasan serta kejelasan, bukan sekadar jumlah baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $P$ dan $Q$ adalah pernyataan, klaim $P\Rightarrow Q$ ekuivalen dengan $\neg Q\Rightarrow\neg P$. Bukti langsung dan bukti kontraposisi karena itu membuktikan klaim yang sama, tetapi titik berangkatnya berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis klaim sebagai implikasi. 2. Pada jalur langsung, mulai dari hipotesis dan capai kesimpulan. 3. Pada jalur kontraposisi, mulai dari negasi kesimpulan dan capai negasi hipotesis. 4. Periksa bahwa setiap implikasi antara mengikuti definisi atau fakta yang telah diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk bilangan bulat $n$, buktikan jika $n^2$ genap, maka $n$ genap. <em>Langsung:</em> Andaikan $n$ ganjil. Maka $n=2k+1$ untuk suatu bilangan bulat $k$, sehingga $n^2=4k^2+4k+1=2(2k^2+2k)+1$ ganjil, bertentangan dengan hipotesis. Agar berupa jalur langsung tanpa memakai pertentangan, uraikan bilangan bulat: jika $n$ genap, kesimpulan sudah diperoleh; jika ganjil, perhitungan tadi menunjukkan kuadratnya ganjil, sehingga kasus ganjil tidak sesuai hipotesis. <em>Kontraposisi:</em> Jika $n$ ganjil, tulis $n=2k+1$; perhitungan yang sama memberi $n^2$ ganjil. Jadi kontraposisi terbukti. Jalur kontraposisi lebih langsung mengungkap perhitungan inti.</li>
    <li><strong>Latihan 1:</strong> Untuk bilangan bulat $n$, jika $n^2$ ganjil, maka $n$ ganjil. Buktikan dengan kontraposisi. <strong>Kunci:</strong> Kontraposisinya: jika $n$ genap, maka $n^2$ genap. Tulis $n=2k$; maka $n^2=4k^2=2(2k^2)$, genap.</li>
    <li><strong>Latihan 2:</strong> Untuk bilangan bulat $n$, jika $n$ habis dibagi $6$, maka $n$ genap. Pilih jalur ringkas dan buktikan. <strong>Kunci:</strong> Langsung: ada bilangan bulat $k$ dengan $n=6k$. Maka $n=2(3k)$, dan $3k$ bilangan bulat; jadi $n$ genap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini tidak dimaksudkan sebagai pengantar bukti dengan kasus atau kontradiksi; istilah “bertentangan” pada contoh menjelaskan mengapa kemungkinan ganjil tersingkir, bukan bab khusus metode kontradiksi. Konstruksi dan induksi dibahas di Buku 17–19.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan dua jalur menerapkan pemeriksaan bentuk klaim pada Subbab A dan B. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyebut jalur sebagai bukti langsung hanya karena kalimatnya dimulai dari hipotesis jika langkahnya diam-diam membuktikan kontraposisi. Nyatakan dengan jelas pernyataan yang sedang dibuktikan.</p>

  <p><strong>Catatan:</strong> Contoh memperlihatkan bahwa satu perhitungan dapat dipakai dalam dua susunan argumen yang berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Kapan kontraposisi gagal menyederhanakan masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali ketika kontraposisi hanya memindahkan kesulitan, atau bahkan menambah pekerjaan. Pembaca dapat memilih bukti langsung saat faktorisasi atau manipulasi hipotesis menghasilkan jalur yang lebih transparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan kompleksitas negasi kesimpulan dengan bentuk kesimpulan semula.</li>
    <li>Perhatikan apakah kontraposisi memerlukan analisis tambahan.</li>
    <li>Utamakan jalur yang menjaga setiap langkah mudah diperiksa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraposisi selalu sah sebagai pernyataan ekuivalen, tetapi tidak selalu lebih mudah dibuktikan. Untuk implikasi $P\Rightarrow Q$, kontraposisinya ialah $\neg Q\Rightarrow\neg P$; kesederhanaan bergantung pada bentuk kedua pernyataan tersebut dan fakta yang tersedia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kedua strategi, bukan hanya judulnya. 2. Hitung jenis fakta yang harus dibangun pada tiap jalur. 3. Jika negasi kesimpulan berupa kondisi batas atau gabungan kemungkinan yang rumit, periksa jalur langsung. 4. Pilih jalur dengan sasaran antara yang paling jelas dan hindari transformasi yang tidak menambah informasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk $x\in\mathbb R$, buktikan jika $x>1$, maka $x^2>1$. Langsung, $x^2-1=(x-1)(x+1)$. Dari $x>1$ diperoleh $x-1>0$ dan $x+1>0$, sehingga hasil kali positif dan $x^2>1$. Kontraposisi berbunyi jika $x^2\le1$, maka $x\le1$. Pernyataan ini benar, tetapi membuktikannya memerlukan pemisahan nilai $x$ atau fakta tentang batas kuadrat; faktorisasi langsung lebih rapi.</li>
    <li><strong>Latihan 1:</strong> Untuk $x\in\mathbb R$, jika $x>4$, maka $x^2>16$. Strategi mana yang lebih ringkas? <strong>Kunci:</strong> Langsung. Faktorkan $x^2-16=(x-4)(x+4)$. Kedua faktor positif karena $x>4$, sehingga $x^2-16>0$ dan $x^2>16$.</li>
    <li><strong>Latihan 2:</strong> Untuk $x\in\mathbb R$, jika $x>0$, maka $x+5>5$. Pilih strategi. <strong>Kunci:</strong> Bukti langsung paling ringkas: tambahkan $5$ pada kedua sisi $x>0$ untuk memperoleh $x+5>5$. Kontraposisi $x+5\le5\Rightarrow x\le0$ benar, tetapi tidak memberi penyederhanaan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efisiensi pemilihan strategi, bukan pembuktian ketaksamaan secara umum. Pembahasan tidak mencakup teknik kontradiksi Buku 16, strategi kasus Buku 17, atau aturan logika formal Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian ini melengkapi perbandingan dua jalur di Subbab C dengan menekankan bahwa ekuivalensi tidak menjamin kemudahan yang sama. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat memilih kontraposisi hanya karena pernah melihatnya berhasil. Perbaikannya, tulis bentuk negasinya terlebih dahulu dan nilai apakah bentuk tersebut lebih sederhana daripada kesimpulan semula.</p>

  <p><strong>Catatan:</strong> Strategi yang ringkas tetap harus memperlihatkan alasan setiap tanda pertidaksamaan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat memilih strategi terbaik sebelum menulis bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat keputusan awal yang beralasan sebelum menulis bukti lengkap. Pembaca akan mengklasifikasikan jalur yang paling menjanjikan dan menyebutkan langkah pertama yang perlu diuji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkas implikasi menjadi hipotesis dan kesimpulan yang eksplisit.</li>
    <li>Perkirakan langkah pertama untuk masing-masing strategi.</li>
    <li>Pastikan pilihan tidak didasarkan pada dugaan bahwa satu metode selalu terbaik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>“Strategi terbaik” di sini berarti jalur yang paling langsung menghubungkan informasi yang tersedia dengan sasaran bukti, bukan metode yang paling pendek dalam semua keadaan. Pada klaim $P\Rightarrow Q$, pembaca membandingkan mulai dari $P$ menuju $Q$ dengan mulai dari $\neg Q$ menuju $\neg P$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Salin klaim sebagai $P\Rightarrow Q$. 2. Tulis satu kemungkinan langkah awal langsung. 3. Tulis kontraposisi $\neg Q\Rightarrow\neg P$ dan satu langkah awalnya. 4. Pilih jalur dengan fakta pendukung yang sudah tersedia. 5. Jika keduanya sama-sama sederhana, gunakan jalur yang notasinya paling mudah dikendalikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk bilangan bulat $n$, pilih strategi bagi klaim: jika $n$ ganjil, maka $n+4$ ganjil. Langsung lebih alami. Tulis $n=2k+1$ untuk suatu bilangan bulat $k$. Maka $n+4=2k+5=2(k+2)+1$, sehingga $n+4$ ganjil. Bentuk hipotesis sudah menyediakan representasi yang diperlukan.</li>
    <li><strong>Latihan 1:</strong> Untuk bilangan bulat $n$, jika $n^2$ kelipatan $3$, maka $n$ kelipatan $3$. Pilih strategi dan tulis langkah awal yang mendukungnya. <strong>Kunci:</strong> Kontraposisi lebih menjanjikan. Mulai dari $3\nmid n$; sisa pembagian $n$ oleh $3$ adalah $1$ atau $2$, dan kuadrat kedua sisa itu bersisa $1$. Maka $3\nmid n^2$, sehingga kontraposisi terbukti.</li>
    <li><strong>Latihan 2:</strong> Untuk real $x$, jika $x<2$, maka $x+3<5$. Pilih strategi terbaik dan buktikan. <strong>Kunci:</strong> Langsung. Tambahkan $3$ pada kedua sisi $x<2$; diperoleh $x+3<5$. Kontraposisi benar, tetapi menulisnya sebagai $x+3\ge5\Rightarrow x\ge2$ hanya membalik langkah yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan ini hanya melatih pemilihan bukti langsung atau kontraposisi. Pembaca tidak diminta menggunakan induksi Buku 18–19, konstruksi atau pembuktian dengan kasus Buku 17, maupun metode kontradiksi Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur ini merangkum pemeriksaan kesimpulan, hipotesis negatif, dan efisiensi yang dibahas pada Subbab A–D. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih strategi sebelum menulis bentuk negasi dapat menyebabkan kontraposisi keliru. Tulis lengkap $\neg Q$ dan $\neg P$, lalu periksa bahwa arah implikasinya tetap $\neg Q\Rightarrow\neg P$.</p>

  <p><strong>Catatan:</strong> Pilihan strategi adalah rancangan awal; pembaca tetap harus memeriksa kebenaran setiap langkah bukti.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kontraposisi pada Sifat Bilangan Bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan kontraposisi untuk membuktikan implikasi tentang paritas dan keterbagian bilangan bulat. Setiap bukti dimulai dari negasi kesimpulan dan berakhir dengan negasi hipotesis.</p>

  <details>
  <summary><h3>A. Jika $n^2$ genap maka $n$ genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun bukti kontraposisi bahwa untuk setiap bilangan bulat $n$, jika $n^2$ genap maka $n$ genap. Pembaca juga dapat menjelaskan mengapa bentuk kontraposisinya lebih langsung dibuktikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi dari “$n$ genap” adalah “$n$ ganjil”.</li>
    <li>Bilangan ganjil dapat ditulis sebagai $n=2k+1$ untuk suatu $k\in\mathbb Z$.</li>
    <li>Kuadrat bilangan ganjil tetap ganjil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $m$ genap jika terdapat $k\in\mathbb Z$ sehingga $m=2k$, dan ganjil jika terdapat $k\in\mathbb Z$ sehingga $m=2k+1$. Kontraposisi implikasi “jika $P$ maka $Q$” ialah “jika bukan $Q$ maka bukan $P$”; keduanya setara secara logis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan “jika $n^2$ genap maka $n$ genap”, buktikan kontraposisinya: jika $n$ ganjil, maka $n^2$ ganjil. Ambil $n=2k+1$, dengan $k\in\mathbb Z$. Maka
  $n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$.
  Karena $2k^2+2k\in\mathbb Z$, bentuk terakhir ganjil. Jadi kontraposisi terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $n^2$ genap, maka $n$ genap. Andaikan $n$ ganjil. Tulis $n=2k+1$. Perhitungan di atas menunjukkan $n^2=2(2k^2+2k)+1$, sehingga ganjil. Dengan kontraposisi, klaim asal benar.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa jika $m^2$ genap, maka $m$ genap. <strong>Kunci:</strong> Kontraposisinya: jika $m$ ganjil, tulis $m=2r+1$. Maka $m^2=2(2r^2+2r)+1$ ganjil. Jadi implikasi asal benar.</li>
    <li><strong>Latihan 2:</strong> Tunjukkan bahwa jika $4\mid n^2$, maka $n$ genap. <strong>Kunci:</strong> Kontraposisinya: jika $n$ ganjil, $n=2k+1$, maka $n^2=4k(k+1)+1$. Jadi $n^2$ bersisa $1$ saat dibagi $4$, sehingga $4\nmid n^2$. Karena $4\ne0$, notasi keterbagian sah. Kontraposisi membuktikan klaim.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas satu implikasi paritas dan kontraposisinya, bukan pembuktian dengan kontradiksi (Buku 16), induksi (Buku 18–19), atau pengembangan teori logika (Rumpun 01–02). Notasi dan bentuk umum bukti mengikuti Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi pola bagi subbab B: kuadrat mempertahankan paritas, sedangkan arah pembuktiannya dapat dibalik melalui kontraposisi. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menganggap “$n$ tidak genap” berarti $n$ bukan bilangan bulat; padahal untuk bilangan bulat, artinya ganjil. Pastikan pula suku dalam kurung pada bentuk $2q+1$ adalah bilangan bulat.</p>

  <p><strong>Catatan:</strong> Kuantor implisit dalam klaim ini mencakup semua $n\in\mathbb Z$.</p>

  </details>

  <details>
  <summary><h3>B. Jika $n^2$ ganjil maka $n$ ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan implikasi dari kuadrat ganjil ke bilangan asal ganjil dengan kontraposisi. Pembaca juga dapat membedakan negasi “ganjil” dari “genap” dalam ranah bilangan bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi “$n$ ganjil” adalah “$n$ genap”.</li>
    <li>Kuadrat bilangan genap dapat difaktorkan menjadi kelipatan $2$.</li>
    <li>Kontraposisi yang diperoleh berbunyi: jika $n$ genap, maka $n^2$ genap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan genap berbentuk $2k$ untuk suatu $k\in\mathbb Z$, sedangkan bilangan ganjil berbentuk $2k+1$. Untuk bilangan bulat, setiap bilangan tepat salah satu dari dua jenis tersebut. Maka negasi pernyataan “$n$ ganjil” dapat ditulis “$n$ genap”.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari implikasi yang hendak dibuktikan, “jika $n^2$ ganjil maka $n$ ganjil”. Bentuk kontraposisinya: jika $n$ genap, maka $n^2$ tidak ganjil. Ambil $n=2k$, dengan $k\in\mathbb Z$. Diperoleh $n^2=(2k)^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb Z$, maka $n^2$ genap. Jadi $n^2$ tidak ganjil, dan kontraposisi terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk membuktikan bahwa jika $x^2$ ganjil maka $x$ ganjil, andaikan $x$ genap. Ada $t\in\mathbb Z$ dengan $x=2t$, sehingga $x^2=2(2t^2)$ genap. Ini membuktikan kontraposisi, jadi klaim asal berlaku.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa jika $r^2$ ganjil maka $r$ ganjil. <strong>Kunci:</strong> Andaikan $r$ genap, sehingga $r=2s$ untuk $s\in\mathbb Z$. Maka $r^2=2(2s^2)$ genap, bukan ganjil. Kontraposisi terbukti.</li>
    <li><strong>Latihan 2:</strong> Buktikan bahwa jika $y^2$ ganjil maka $y$ tidak habis dibagi $2$. <strong>Kunci:</strong> Kontraposisinya: jika $2\mid y$, maka $y=2u$ untuk suatu $u\in\mathbb Z$, sehingga $y^2=2(2u^2)$ dan $2\mid y^2$. Jadi $y^2$ tidak ganjil. Di sini $2\ne0$, maka notasi $2\mid y$ sah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya hanya paritas kuadrat bilangan bulat. Subbab ini tidak mengembangkan pembuktian kontradiksi dari Buku 16, metode kasus atau konstruktif Buku 17, maupun induksi Buku 18–19; pembahasan logika formal berada di Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab A dan B menyatakan arah yang saling melengkapi tentang paritas kuadrat. Keduanya memperlihatkan bahwa negasi kesimpulan dapat mengubah pembuktian menjadi perhitungan sederhana. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan langsung bahwa $n$ ganjil hanya dari melihat contoh kuadrat ganjil tertentu. Untuk bukti umum, gunakan $n=2k$ pada kontraposisi dan tunjukkan bahwa hasil kuadrat genap.</p>

  <p><strong>Catatan:</strong> Semua variabel pada subbab ini dipahami sebagai bilangan bulat.</p>

  </details>

  <details>
  <summary><h3>C. Kontraposisi pada keterbagian oleh $3$ dan $5$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan kontraposisi untuk membuktikan bahwa jika kuadrat bilangan bulat habis dibagi $3$ atau $5$, maka bilangannya juga habis dibagi bilangan tersebut. Pembaca dapat menyusun pemeriksaan sisa yang mendukung bukti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontraposisi klaim keterbagian mengubah kesimpulan menjadi tidak habis dibagi.</li>
    <li>Sisa modulo $3$ yang bukan nol adalah $1$ atau $2$.</li>
    <li>Sisa modulo $5$ yang bukan nol adalah $1,2,3,$ atau $4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat $a,b$, notasi $a\mid b$ berarti terdapat $q\in\mathbb Z$ sehingga $b=aq$, dengan syarat $a\ne0$. Notasi $a\nmid b$ berarti tidak ada bilangan bulat $q$ yang memenuhi persamaan itu. Sisa pembagian bilangan bulat oleh bilangan positif $d$ dipilih dari $0,1,\ldots,d-1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap $d\in\{3,5\}$, klaimnya: jika $d\mid n^2$, maka $d\mid n$. Kontraposisinya: jika $d\nmid n$, maka $d\nmid n^2$. Tulis $n=dq+r$, dengan $1\le r\le d-1$. Maka $n^2$ bersisa sama dengan $r^2$ modulo $d$. Untuk $d=3$, sisa kuadratnya $1$; untuk $d=5$, sisa kuadratnya $1$ atau $4$. Semuanya bukan nol, jadi $d\nmid n^2$. Karena $d\ne0$, keterbagian terdefinisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jika $5\mid n^2$, maka $5\mid n$. Andaikan $5\nmid n$. Sisa $n$ saat dibagi $5$ ialah $1,2,3,$ atau $4$. Kuadrat sisa tersebut berturut-turut bersisa $1,4,4,$ atau $1$ modulo $5$. Maka $5\nmid n^2$, sehingga kontraposisi membuktikan klaim.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa jika $3\mid m^2$, maka $3\mid m$. <strong>Kunci:</strong> Andaikan $3\nmid m$. Sisa $m$ adalah $1$ atau $2$; kuadrat keduanya bersisa $1$ modulo $3$. Jadi $3\nmid m^2$. Kontraposisi memberi kesimpulan yang diminta.</li>
    <li><strong>Latihan 2:</strong> Buktikan bahwa jika $5\mid x^2$, maka $5\mid x$. <strong>Kunci:</strong> Andaikan $5\nmid x$. Sisa $x$ adalah $1,2,3,$ atau $4$, sehingga sisa $x^2$ adalah $1,4,4,$ atau $1$. Tak satu pun nol, jadi $5\nmid x^2$. Maka klaim terbukti dengan kontraposisi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada kuadrat dan pembagi $3$ serta $5$. Definisi umum bukti merujuk Buku 14; pembuktian dengan kontradiksi, induksi, dan logika formal tidak dibahas di sini, sesuai batas Buku 16–19 dan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Metode ini memperluas pola paritas pada subbab A–B dengan mengganti sisa genap-ganjil menjadi kelas sisa modulo bilangan tertentu. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap setiap sisa tak nol memiliki kuadrat dengan sisa yang sama; hitung sisa kuadratnya. Selain itu, jangan menulis $d\mid b$ tanpa memastikan $d\ne0$.</p>

  <p><strong>Catatan:</strong> Daftar sisa tak nol tersebut lengkap karena pembagi yang dipakai positif.</p>

  </details>

  <details>
  <summary><h3>D. Kontraposisi pada jumlah atau hasil kali dua bilangan bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan hubungan paritas jumlah dan hasil kali melalui bentuk kontraposisi. Pembaca dapat mengubah klaim agar hipotesisnya menjadi asumsi yang mudah dihitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah dua bilangan berparitas sama adalah genap.</li>
    <li>Jumlah dua bilangan berparitas berbeda adalah ganjil.</li>
    <li>Jika hasil kali dua bilangan ganjil, kedua faktornya ganjil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan genap berbentuk $2r$ dan bilangan ganjil berbentuk $2r+1$, dengan $r\in\mathbb Z$. Sebagai contoh bentuk umum, klaim “jika $a+b$ ganjil, maka tepat satu dari $a,b$ ganjil” memiliki kontraposisi “jika keduanya berparitas sama, maka $a+b$ genap”.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk jumlah, buktikan kontraposisi dengan dua kemungkinan. Jika $a=2r,b=2s$, maka $a+b=2(r+s)$. Jika $a=2r+1,b=2s+1$, maka $a+b=2(r+s+1)$. Keduanya genap. Untuk hasil kali, klaim “jika $ab$ ganjil, maka $a$ dan $b$ ganjil” memiliki kontraposisi: jika salah satu faktor genap, hasil kali genap. Misalnya $a=2r$ memberi $ab=2(rb)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika $ab$ ganjil maka $a,b$ ganjil. Kontraposisinya: jika $a$ genap atau $b$ genap, maka $ab$ genap. Jika $a=2r$, maka $ab=2(rb)$; jika $b=2s$, maka $ab=2(as)$. Dalam kedua kasus, hasil kali genap. Jadi klaim terbukti.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa jika $u+v$ ganjil, paritas $u,v$ berbeda. <strong>Kunci:</strong> Kontraposisinya: jika paritas sama, keduanya genap atau keduanya ganjil. Untuk $u=2r,v=2s$, jumlah $2(r+s)$; untuk $u=2r+1,v=2s+1$, jumlah $2(r+s+1)$. Jadi jumlah genap dan kontraposisi benar.</li>
    <li><strong>Latihan 2:</strong> Buktikan bahwa jika $pq$ ganjil, maka $p$ ganjil. <strong>Kunci:</strong> Kontraposisinya: jika $p$ genap, tulis $p=2t$. Maka $pq=2(tq)$ genap. Jadi tidak mungkin $pq$ ganjil ketika $p$ genap, dan klaim terbukti.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Yang dibahas hanya sifat paritas jumlah dan hasil kali bilangan bulat. Subbab ini tidak mencakup pembuktian dengan pemisahan kasus sebagai metode mandiri Buku 17, kontradiksi Buku 16, induksi Buku 18–19, atau pengantar logika pada Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat jumlah dan hasil kali melengkapi pembahasan kuadrat: kuadrat merupakan hasil kali suatu bilangan dengan dirinya sendiri. Kontraposisi membantu memilih asumsi paritas yang menghasilkan bentuk faktor $2$. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyatakan “jumlah ganjil berarti keduanya ganjil”; justru paritasnya berbeda. Pada klaim hasil kali, periksa kedua kemungkinan faktor genap, bukan hanya salah satunya.</p>

  <p><strong>Catatan:</strong> Semua bentuk aljabar yang diklaim genap memiliki koefisien dalam kurung berupa bilangan bulat.</p>

  </details>

  <details>
  <summary><h3>E. Menutup bukti kontraposisi dengan kalimat kesimpulan asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menutup bukti kontraposisi dengan menyebutkan implikasi asal secara tepat. Pembaca dapat membedakan hasil yang telah dibuktikan dari kalimat kesimpulan yang menghubungkannya kembali ke klaim semula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan bahwa kontraposisi telah terbukti.</li>
    <li>Sebutkan kesetaraan kontraposisi dengan implikasi asal.</li>
    <li>Ulangi hipotesis dan kesimpulan asal tanpa menukar arah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika klaim asal berbentuk “jika $P$, maka $Q$”, kontraposisinya berbentuk “jika bukan $Q$, maka bukan $P$”. Setelah implikasi kedua dibuktikan, kalimat penutup menyatakan bahwa implikasi asal benar karena keduanya ekuivalen. Penutup tidak menambahkan asumsi baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan berikut: (1) tulis klaim asal $P\Rightarrow Q$; (2) bentuk dan buktikan $\neg Q\Rightarrow\neg P$; (3) tutup dengan kalimat, “Karena kontraposisi tersebut terbukti dan ekuivalen dengan pernyataan asal, maka jika $P$, maka $Q$.” Untuk keterbagian, periksa pula bahwa pembagi tidak nol sebelum menggunakan $\mid$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Setelah membuktikan bahwa $n$ ganjil mengakibatkan $n^2$ ganjil, tutup bukti klaim “jika $n^2$ genap, maka $n$ genap” dengan: “Jadi kontraposisinya benar. Karena kontraposisi ekuivalen dengan pernyataan asal, jika $n^2$ genap maka $n$ genap.”</li>
    <li><strong>Latihan 1:</strong> Tuliskan penutup untuk bukti kontraposisi klaim “jika $a+b$ ganjil, paritas $a,b$ berbeda”. <strong>Kunci:</strong> “Kontraposisinya telah terbukti: jika paritas $a,b$ sama, maka $a+b$ genap. Karena kontraposisi ekuivalen dengan klaim asal, jika $a+b$ ganjil maka paritas $a,b$ berbeda.”</li>
    <li><strong>Latihan 2:</strong> Tuliskan penutup untuk bukti kontraposisi klaim “jika $7\mid x^2$, maka $7\mid x$”. <strong>Kunci:</strong> “Kontraposisinya telah terbukti: jika $7\nmid x$, maka $7\nmid x^2$. Karena $7\ne0$, notasi keterbagian sah; oleh kesetaraan kontraposisi, jika $7\mid x^2$ maka $7\mid x$.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalimat penutup untuk bukti kontraposisi, bukan teori penulisan bukti secara umum yang menjadi cakupan Buku 14. Tidak dibahas pula kontradiksi Buku 16, metode penyangkal atau konstruktif Buku 17, induksi Buku 18–19, maupun teori logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup yang eksplisit menjaga agar hasil antara pada subbab A–D terhubung jelas dengan klaim asal. Pembaca dapat memeriksa kembali arah implikasi sebelum menyatakan bukti selesai. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah mengakhiri bukti dengan kontraposisi saja tanpa menyebut klaim asal, atau menukar hipotesis dan kesimpulan. Perbaikannya adalah menuliskan kembali bentuk “jika … maka …” persis seperti pernyataan yang hendak dibuktikan.</p>

  <p><strong>Catatan:</strong> Kalimat penutup sebaiknya singkat, tetapi harus menegaskan hubungan antara kontraposisi dan klaim asal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kontraposisi pada Ketaksamaan dan Aljabar</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca memilih kontraposisi yang tepat untuk pernyataan aljabar dan ketaksamaan. Perhatian khusus diberikan pada negasi, syarat penggunaan operasi, dan arah tanda ketaksamaan.</p>

  <details>
  <summary><h3>A. Menegasikan ketaksamaan linear dan kuadrat secara tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan negasi ketaksamaan linear dan kuadrat dengan tepat, termasuk membedakan batas terbuka dan tertutup. Pembaca dapat memakai negasi itu sebagai konsekuen dalam kontraposisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi dari tanda $&lt;,&gt;,\leq,\geq$.</li>
    <li>Pengaruh domain dan batas kesamaan pada negasi.</li>
    <li>Penggunaan bentuk ekuivalen ketaksamaan sebelum menegasikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Negasi suatu pernyataan adalah pernyataan yang benar tepat ketika pernyataan semula salah. Untuk bilangan real $u,v$, negasi $u&lt;v$ ialah $u\geq v$, negasi $u\leq v$ ialah $u&gt;v$, negasi $u&gt;v$ ialah $u\leq v$, dan negasi $u\geq v$ ialah $u&lt;v$. Kesamaan termasuk dalam negasi tanda ketat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menegasikan klaim, pertahankan ekspresi dan domainnya, lalu ganti tanda ketaksamaan dengan pasangan negasinya. Misalnya, negasi $x^2\leq 9$ adalah $x^2&gt;9$, bukan $x^2\geq 9$. Jika klaim berbentuk implikasi $P\Rightarrow Q$, kontraposisinya ialah $\neg Q\Rightarrow\neg P$: negasikan seluruh konsekuen terlebih dahulu, termasuk batas kesamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Negasikan “jika $t\geq 2$, maka $t^2-4t+3\geq 0$.” Kontraposisinya: jika $t^2-4t+3&lt;0$, maka $t&lt;2$. Karena $t^2-4t+3=(t-1)(t-3)$, ambil $t=\frac32$: ekspresi bernilai $-\frac34$, tetapi $t$ tidak kurang dari $2$. Jadi pernyataan awal tidak benar untuk semua real; negasinya pun tidak boleh dianggap terbukti.</li>
    <li><strong>Latihan 1:</strong> Tuliskan negasi $7-2x&gt;1$. <strong>Kunci:</strong> $7-2x\leq 1$.</li>
    <li><strong>Latihan 2:</strong> Tuliskan negasi $y^2+1\geq 5$. <strong>Kunci:</strong> $y^2+1&lt;5$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas negasi ketaksamaan sebagai perangkat kontraposisi, bukan teori logika formal Rumpun 01–02. Bentuk dan tata bahasa bukti umum mengacu pada Buku 14; pembuktian dengan kontradiksi, kasus, konstruksi, dan induksi berada di Buku 16–19 serta Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Negasi yang tepat menjadi langkah awal untuk subbab B dan E, sedangkan kaidah umum penulisan bukti berada di Buku 14. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah menegasikan $u\leq v$ menjadi $u\geq v$, padahal negasinya $u&gt;v$. Pembaca perlu memeriksa apakah kesamaan termasuk dalam pernyataan asal sebelum memilih tanda baru.</p>

  <p><strong>Catatan:</strong> Semua negasi di sini mengasumsikan variabel bernilai real kecuali dinyatakan lain.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan klaim jika $x^2 &gt; c$ atau $ax+b \ne d$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah klaim bersyarat tentang kuadrat atau ekspresi linear menjadi kontraposisi yang setara. Pembaca dapat membuktikannya dengan manipulasi aljabar yang menjaga arah tanda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontraposisi klaim dengan konsekuen berbentuk ketaksamaan kuadrat.</li>
    <li>Kontraposisi klaim dengan konsekuen berbentuk ketaksamaan linear.</li>
    <li>Penggunaan batas dan syarat koefisien secara eksplisit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk klaim $P(x)\Rightarrow Q(x)$, bentuk kontrapositifnya ialah $\neg Q(x)\Rightarrow\neg P(x)$. Contohnya, negasi $x^2&gt;c$ adalah $x^2\leq c$, sedangkan negasi $ax+b\ne d$ adalah $ax+b=d$. Kontraposisi sah karena kedua implikasi memiliki nilai kebenaran yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tetapkan domain dan syarat koefisien. Kedua, tulis negasi tepat dari konsekuen. Ketiga, dari asumsi negasi itu turunkan negasi anteseden dengan aljabar. Untuk membandingkan kuadrat, jangan mengambil akar tanpa memperhatikan tanda: dari $x^2\leq c$ dengan $c\geq0$ diperoleh $-\sqrt c\leq x\leq\sqrt c$; jika $c&lt;0$, tidak ada real yang memenuhi asumsi tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan: jika $x&gt;4$, maka $x^2&gt;16$. Kontraposisi: jika $x^2\leq16$, maka $x\leq4$. Dari $x^2\leq16$ diperoleh $|x|\leq4$, sehingga khususnya $x\leq4$. Jadi kontraposisi, dan karena itu klaim asal, benar.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $x&lt;0$, maka $x^2&gt;0$. <strong>Kunci:</strong> Kontraposisinya: jika $x^2\leq0$, maka $x\geq0$. Sebab kuadrat real selalu tak negatif, sehingga $x^2\leq0$ memaksa $x^2=0$, yakni $x=0$; maka $x\geq0$.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $3x+5\ne 11$, maka $x\ne2$. <strong>Kunci:</strong> Kontraposisinya: jika $x=2$, maka $3x+5=11$. Substitusi memberi $3(2)+5=11$, benar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh kuadrat di sini memakai sifat dasar real dan bukan pembahasan lengkap fungsi kuadrat. Subbab ini tidak menggunakan kontradiksi (Buku 16), pemisahan kasus sebagai metode utama (Buku 17), atau induksi (Buku 18–19); notasi logika umum dirujuk ke Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan negasi yang diperlukan, sedangkan subbab E mengingatkan bahwa operasi pada ketaksamaan harus sah. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menyimpulkan $x\leq\sqrt c$ dari $x^2\leq c$ tanpa syarat, sehingga mengabaikan nilai negatif. Gunakan batas dua sisi $-\sqrt c\leq x\leq\sqrt c$ ketika $c\geq0$.</p>

  <p><strong>Catatan:</strong> Syarat pada konstanta harus diperiksa sebelum mengambil akar.</p>

  </details>

  <details>
  <summary><h3>C. Kontraposisi pada sifat fungsi monoton naik sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai definisi fungsi monoton tak turun untuk menyimpulkan urutan masukan dari urutan keluaran yang berlawanan. Pembaca dapat membedakan sifat monoton tak turun dari monoton naik ketat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi monoton tak turun pada suatu domain terurut.</li>
    <li>Kontraposisi dari hubungan masukan-keluaran.</li>
    <li>Peran ketatnya perbandingan keluaran dalam kesimpulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f$ monoton tak turun jika untuk setiap $u,v$ dalam domainnya, $u\leq v$ mengakibatkan $f(u)\leq f(v)$. Kontraposisi pernyataan tersebut ialah $f(u)&gt;f(v)$ mengakibatkan $u&gt;v$. Tanda keluaran harus ketat agar negasi dari $f(u)\leq f(v)$ tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari asumsi $f(u)&gt;f(v)$. Jika ingin membuktikan $u&gt;v$, anggap sementara konsekuen kontrapositif gagal, yaitu $u\leq v$. Terapkan definisi monoton tak turun untuk memperoleh $f(u)\leq f(v)$, yang bertentangan dengan asumsi awal. Bentuk ini adalah penerapan langsung kontraposisi; rincian pembuktian formal dapat ditulis mengikuti pedoman Buku 14.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Ambil $f(t)=5t-1$ pada $\mathbb R$. Jika $f(u)&gt;f(v)$, maka $5u-1&gt;5v-1$, sehingga $5u&gt;5v$ dan $u&gt;v$ karena pembagian oleh $5$ positif. Ini menunjukkan kesimpulan kontrapositif untuk fungsi tersebut.</li>
    <li><strong>Latihan 1:</strong> Untuk $g(t)=t^3$, buktikan jika $g(p)&gt;g(q)$, maka $p&gt;q$. <strong>Kunci:</strong> Kontraposisi: jika $p\leq q$, sifat urutan kubik memberi $p^3\leq q^3$. Maka $p^3&gt;q^3$ memaksa $p&gt;q$.</li>
    <li><strong>Latihan 2:</strong> Misalkan $h$ monoton tak turun dan $h(r)&gt;h(s)$. Apa kesimpulan tentang $r,s$? <strong>Kunci:</strong> $r&gt;s$, sebab jika $r\leq s$, definisi memberi $h(r)\leq h(s)$, bertentangan dengan asumsi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya ialah satu konsekuensi urutan dari definisi monoton tak turun, bukan teori fungsi, kontinuitas, atau invers. Pembahasan logika umum berada di Rumpun 01–02 dan teknik bukti dasar di Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan negasi ketaksamaan dari A pada relasi masukan dan keluaran; pemeriksaan tanda saat mengalikan atau membagi dibahas di E. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah menyimpulkan $u&gt;v$ hanya dari $f(u)\geq f(v)$; hal itu tidak mengikuti monoton tak turun. Untuk memakai kontraposisi, diperlukan $f(u)&gt;f(v)$.</p>

  <p><strong>Catatan:</strong> Istilah monoton tak turun dipakai agar tidak rancu dengan monoton naik ketat.</p>

  </details>

  <details>
  <summary><h3>D. Kontraposisi pada bilangan real tak nol dan hasil kali nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa hasil kali dua real tak nol juga tak nol melalui kontraposisi. Pembaca dapat menyatakan dengan benar implikasi ekuivalen tentang hasil kali yang sama dengan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi dari syarat suatu bilangan real tak nol.</li>
    <li>Kontraposisi sifat hasil kali nol.</li>
    <li>Penggunaan invers perkalian untuk menurunkan faktor nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk real $a$, pernyataan $a\ne0$ berarti $a$ bukan elemen nol. Klaim “jika $a\ne0$ dan $b\ne0$, maka $ab\ne0$” memiliki kontraposisi “jika $ab=0$, maka $a=0$ atau $b=0$.” Negasi konjungsi $a\ne0$ dan $b\ne0$ adalah $a=0$ atau $b=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan $ab=0$. Jika $a=0$, kesimpulan disjungtif sudah terpenuhi. Jika $a\ne0$, real $a$ memiliki invers $a^{-1}$; kalikan persamaan $ab=0$ dengan invers itu sehingga $b=0$. Jadi $ab=0\Rightarrow(a=0\text{ atau }b=0)$. Kontraposisi memberi klaim bahwa dua faktor tak nol memiliki hasil kali tak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Tunjukkan bahwa jika $m\ne0$ dan $n\ne0$, maka $mn\ne0$. Andaikan kesimpulan salah, yakni $mn=0$. Dari sifat hasil kali nol, $m=0$ atau $n=0$, bertentangan dengan kedua syarat. Jadi $mn\ne0$.</li>
    <li><strong>Latihan 1:</strong> Jika $uv=0$ dan $u\ne0$, tentukan $v$. <strong>Kunci:</strong> Dari kontraposisi sifat hasil kali nol, $u=0$ atau $v=0$. Karena $u\ne0$, haruslah $v=0$.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $r\ne0$ dan $s\ne0$, maka $(rs)^2\ne0$. <strong>Kunci:</strong> Dari sifat hasil kali tak nol, $rs\ne0$. Karena kuadrat bilangan real tak nol positif, $(rs)^2&gt;0$, sehingga khususnya $(rs)^2\ne0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini terbatas pada real dan sifat invers perkalian. Ini bukan bahasan keterbagian; jika notasi $a\mid b$ muncul di bagian lain, konvensinya selalu mensyaratkan $a\ne0$. Metode kontradiksi umum dibahas di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperlihatkan bagaimana negasi dua syarat tak nol menghasilkan “atau” dalam kontraposisi, selaras dengan materi negasi di A. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan faktor tertentu nol dari $ab=0$ tanpa syarat tambahan; yang benar ialah $a=0$ atau $b=0$. Jika satu faktor sudah diketahui tak nol, barulah faktor lainnya dapat dipastikan nol.</p>

  <p><strong>Catatan:</strong> Sifat ini bergantung pada struktur bilangan real dan tidak otomatis berlaku pada setiap sistem aljabar.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa perubahan arah tanda ketaksamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan kapan operasi aljabar mempertahankan atau membalik tanda ketaksamaan. Pembaca dapat menghindari langkah kontraposisi yang memakai operasi tanpa memeriksa tandanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan bilangan yang sama pada kedua ruas.</li>
    <li>Perkalian atau pembagian dengan bilangan positif dan negatif.</li>
    <li>Operasi dengan faktor yang tandanya belum diketahui.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $u&lt;v$, maka $u+k&lt;v+k$ untuk setiap real $k$. Jika dikalikan atau dibagi dengan bilangan positif, arah tanda tetap; jika dengan bilangan negatif, arah tanda berbalik. Bila tanda faktor tidak diketahui, tidak boleh menetapkan arah hasil tanpa membagi analisis berdasarkan tandanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyederhanakan ketaksamaan, catat operasi pada kedua ruas. Penjumlahan atau pengurangan tidak mengubah arah. Perkalian dengan $r&gt;0$ mempertahankan tanda; perkalian dengan $r&lt;0$ membalikkannya. Pembagian mengikuti aturan yang sama dan hanya boleh dilakukan jika $r\ne0$. Jika tanda $r$ tidak diketahui, berhenti dan tentukan tandanya terlebih dahulu, bukan membagi secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Dari $-4z&gt;12$, bagi kedua ruas dengan $-4$. Karena pembaginya negatif, tanda berbalik: $z&lt;-3$. Mempertahankan tanda akan memberikan kesimpulan yang keliru.</li>
    <li><strong>Latihan 1:</strong> Selesaikan $2-3w\leq11$. <strong>Kunci:</strong> Kurangi $2$: $-3w\leq9$. Bagi dengan $-3$ dan balik tanda, sehingga $w\geq-3$.</li>
    <li><strong>Latihan 2:</strong> Dari $q^2+2q&lt;0$, bolehkah langsung membagi kedua ruas dengan $q$ tanpa syarat? <strong>Kunci:</strong> Tidak. $q$ bisa positif, negatif, atau nol; pembagian dengan nol tidak sah dan pembagian dengan bilangan negatif membalik tanda. Faktorkan menjadi $q(q+2)&lt;0$ lalu analisis tanda secara terpisah; solusinya $-2&lt;q&lt;0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aturan operasi ketaksamaan yang diperlukan dalam bukti langsung atau kontraposisi, bukan metode pembuktian kasus sebagai topik tersendiri. Logika formal dirujuk ke Rumpun 01–02; metode kasus berada di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan tanda melindungi langkah pada subbab B dan C ketika ketaksamaan disederhanakan. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca sering membagi dengan koefisien negatif tetapi mempertahankan tanda, atau membagi dengan variabel yang mungkin nol. Tandai jenis faktor dan syarat tak nol sebelum melakukan operasi.</p>

  <p><strong>Catatan:</strong> Ketaksamaan ketat tetap ketat saat ditambah bilangan yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Latihan kontraposisi aljabar dan verifikasi kunci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membentuk kontraposisi dari klaim aljabar dan memeriksa setiap langkah kunci. Pembaca dapat membedakan pembuktian kontraposisi yang lengkap dari sekadar manipulasi simbol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan anteseden dan konsekuen sebelum menegasikan.</li>
    <li>Memeriksa operasi, domain, dan syarat koefisien.</li>
    <li>Memverifikasi kesimpulan melalui substitusi atau implikasi yang sah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraposisi dari $P\Rightarrow Q$ adalah $\neg Q\Rightarrow\neg P$. Untuk klaim majemuk, negasikan keseluruhan bagian: negasi “$u&gt;1$ dan $v\ne0$” ialah “$u\leq1$ atau $v=0$”. Kunci yang baik menyebut asumsi kontrapositif, alasan aljabar, dan kesimpulan yang diminta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kunci dengan urutan berikut: tulis klaim asal; bentuk negasi konsekuen dan anteseden; pastikan hipotesis tambahan tetap tercantum; jalankan operasi dengan tanda yang benar; simpulkan kontraposisi. Bila suatu langkah membagi dengan ekspresi, pastikan ekspresi itu tak nol. Bila tanda faktor tak diketahui, jangan mempertahankan arah ketaksamaan tanpa alasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Verifikasi klaim: jika $x\ne3$, maka $(x-3)^2&gt;0$. Kontraposisinya: jika $(x-3)^2\leq0$, maka $x=3$. Karena kuadrat real tak negatif, asumsi memaksa $(x-3)^2=0$, sehingga $x-3=0$ dan $x=3$. Kunci benar.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $2p-7&lt;1$, maka $p&lt;4$. <strong>Kunci:</strong> Kontraposisinya: jika $p\geq4$, maka $2p-7\geq1$. Kalikan $p\geq4$ dengan $2&gt;0$ untuk memperoleh $2p\geq8$, lalu kurangi $7$: $2p-7\geq1$. Maka klaim benar.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $k^2&lt;25$, maka $k&lt;6$. <strong>Kunci:</strong> Kontraposisinya: jika $k\geq6$, maka $k^2\geq36&gt;25$, sehingga $k^2$ tidak kurang dari $25$. Untuk langkah pertama, $k\geq6&gt;0$ memberi $k^2\geq36$. Jadi kontraposisi benar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan hanya menguji kontraposisi dan aljabar elementer; tidak mencakup pembuktian dengan kontradiksi, penyangkal, kasus sebagai metode, konstruksi, atau induksi yang dibahas di Buku 16–19 dan Buku 17. Notasi bukti umum mengikuti Buku 14, sedangkan logika umum berada di Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan ini merangkum negasi di A, bentuk klaim di B, serta pemeriksaan tanda di E. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kunci dapat tampak meyakinkan tetapi salah jika negasi batasnya keliru, misalnya mengganti $k^2&lt;25$ dengan negasi $k^2\geq25$ secara terbalik. Pembaca perlu menguji negasi terlebih dahulu, lalu memeriksa setiap operasi.</p>

  <p><strong>Catatan:</strong> Dalam verifikasi, kesimpulan kontraposisi yang benar cukup untuk membuktikan klaim asal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kontraposisi pada Himpunan dan Relasi Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan pembuktian langsung dan kontraposisi pada keanggotaan, inklusi, operasi himpunan, serta hubungan antarhimpunan. Pembaca akan berlatih memilih bentuk implikasi yang lebih mudah dibuktikan tanpa mencampurkannya dengan metode kontradiksi.</p>

  <details>
  <summary><h3>A. Negasi keanggotaan himpunan $x\notin A$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menafsirkan $x\notin A$ sebagai negasi pernyataan keanggotaan dan menggunakannya untuk menyatakan komplemen atau selisih himpunan secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna simbol keanggotaan dan bukan keanggotaan.</li>
    <li>Negasi keanggotaan pada komplemen dan selisih.</li>
    <li>Memeriksa pernyataan himpunan berdasarkan definisi elemen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan $A$ dan objek $x$, $x\in A$ berarti $x$ adalah elemen $A$, sedangkan $x\notin A$ berarti $x$ bukan elemen $A$. Jika semesta pembicaraan $U$ ditetapkan, komplemen $A$ adalah $A^{c}=\{x\in U:x\notin A\}$. Selisih $A\setminus B=\{x:x\in A\text{ dan }x\notin B\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa bukan keanggotaan: 1. Nyatakan kriteria agar $x$ menjadi elemen himpunan. 2. Uji apakah kriteria itu gagal dipenuhi. 3. Simpulkan $x\notin A$ hanya bila kegagalan tersebut mengikuti definisi, bukan sekadar karena belum diketahui bahwa $x\in A$. Secara notasi, $x\in A^c\iff x\notin A$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Misalkan $U=\mathbb{Z}$ dan $A=\{n\in\mathbb{Z}:n\text{ genap}\}$. Karena $7$ ganjil, kriteria genap tidak dipenuhi; maka $7\notin A$ dan $7\in A^c$.</li>
    <li><strong>Latihan 1:</strong> Jika $B=\{n\in\mathbb{Z}:n<4\}$, apakah $5\in B$? <strong>Kunci:</strong> Tidak. Definisi $B$ mensyaratkan $n<4$, sedangkan $5<4$ salah; jadi $5\notin B$.</li>
    <li><strong>Latihan 2:</strong> Tuliskan syarat keanggotaan $x\in C\setminus D$. <strong>Kunci:</strong> Berdasarkan definisi selisih, $x\in C\setminus D$ tepat ketika $x\in C$ dan $x\notin D$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas arti dan penggunaan notasi keanggotaan, bukan pengembangan logika predikat secara umum yang termasuk Rumpun 01–02. Bentuk penyajian bukti umum tetap mengikuti Buku 14; tidak dibahas pembuktian dengan kontradikasi, kasus, konstruksi, atau induksi dari Buku 16–19.</p>

  <h4>Keterkaitan</h4>
  <p>Negasi keanggotaan menjadi bahan untuk menyatakan kontraposisi inklusi pada Subbab B dan memeriksa operasi himpunan pada Subbab C. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan “belum terbukti $x\in A$” dengan $x\notin A$; bukan keanggotaan harus dibenarkan dari definisi. Perhatikan pula bahwa $x\notin A$ bukan berarti $x$ tidak ada, melainkan tidak menjadi elemen $A$.</p>

  <p><strong>Catatan:</strong> Setiap klaim keanggotaan harus merujuk pada himpunan yang sedang dibahas.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan $A\subseteq B$ melalui kontraposisi $x\notin B\to x\notin A$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah klaim inklusi menjadi implikasi keanggotaan dan membuktikan inklusi itu dengan kontraposisi yang ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi inklusi melalui elemen sebarang.</li>
    <li>Bentuk kontraposisi dari implikasi keanggotaan.</li>
    <li>Penggunaan definisi untuk menurunkan bukan keanggotaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$A\subseteq B$ berarti setiap elemen $A$ juga elemen $B$, atau $\forall x\,(x\in A\to x\in B)$. Kontraposisi implikasi $P\to Q$ adalah $\neg Q\to\neg P$. Dengan demikian, klaim inklusi ekuivalen dengan $\forall x\,(x\notin B\to x\notin A)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $A\subseteq B$ lewat kontraposisi: 1. Ambil $x$ sebarang dan anggap $x\notin B$. 2. Gunakan definisi $B$ untuk menunjukkan bahwa $x$ tidak dapat memenuhi syarat keanggotaan $A$. 3. Simpulkan $x\notin A$. 4. Karena argumen berlaku untuk setiap $x$, kontraposisi terbukti, sehingga $A\subseteq B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $\{n\in\mathbb{Z}:n<2\}\subseteq\{n\in\mathbb{Z}:n<5\}$. Ambil $x\notin B$, yakni $x\ge5$. Maka $x\ge5$ mengakibatkan $x\not<2$, sehingga $x\notin A$. Kontraposisi berlaku, jadi $A\subseteq B$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $\{n\in\mathbb{Z}:n\le-3\}\subseteq\{n\in\mathbb{Z}:n<0\}$ dengan kontraposisi. <strong>Kunci:</strong> Jika $x\notin B$, maka $x\ge0$. Akibatnya $x\not\le-3$, jadi $x\notin A$. Maka inklusi terbukti.</li>
    <li><strong>Latihan 2:</strong> Buktikan $\{n\in\mathbb{Z}:n^2=9\}\subseteq\{n\in\mathbb{Z}:n^2\ge0\}$. <strong>Kunci:</strong> Jika $x\notin B$, maka $x^2<0$. Hal ini membuat $x^2=9$ mustahil, sehingga $x\notin A$. Maka $A\subseteq B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus subbab ini adalah inklusi dua himpunan melalui kontraposisi, bukan pembuktian kesamaan himpunan yang memerlukan dua inklusi. Notasi dan kerangka bukti umum merujuk Buku 14; metode kontradiksi Buku 16, penyangkal atau kasus Buku 17, induksi Buku 18–19, serta logika umum Rumpun 01–02 berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan arti $x\notin A$, sedangkan Subbab C menerapkan bentuk kontraposisi pada operasi himpunan. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan membalik implikasi menjadi $x\notin A\to x\notin B$; itu bukan kontraposisi. Pastikan asumsi awalnya $x\notin B$, lalu kesimpulannya $x\notin A$.</p>

  <p><strong>Catatan:</strong> Kontraposisi membuktikan klaim yang sama, tetapi memakai arah penalaran yang berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Kontraposisi pada irisan kosong dan gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan arti irisan kosong dan keanggotaan gabungan, lalu mengenali implikasi yang dapat dibuktikan melalui negasi keanggotaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti $A\cap B=\varnothing$ bagi setiap elemen.</li>
    <li>Arti bukan anggota gabungan.</li>
    <li>Kontraposisi pernyataan tentang elemen irisan atau gabungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan $A\cap B=\{x:x\in A\text{ dan }x\in B\}$, sedangkan gabungan $A\cup B=\{x:x\in A\text{ atau }x\in B\}$. Irisan kosong berarti tidak ada elemen yang menjadi anggota keduanya. Secara ekuivalen, $A\cap B=\varnothing$ tepat ketika setiap $x\in A$ memenuhi $x\notin B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $A\cap B=\varnothing$: ambil $x\in A$ dan tunjukkan $x\notin B$, atau buktikan kontraposisinya, yaitu $x\in B\to x\notin A$. Untuk menunjukkan $x\notin A\cup B$, gunakan definisi gabungan: harus berlaku sekaligus $x\notin A$ dan $x\notin B$. Negasi keanggotaan satu sisi saja belum cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Misalkan $E=\{n\in\mathbb{Z}:n\text{ genap}\}$ dan $O=\{n\in\mathbb{Z}:n\text{ ganjil}\}$. Jika $x\in E$, maka $x$ genap. Kontraposisinya: jika $x\in O$, maka $x\notin E$, sebab bilangan bulat tidak sekaligus genap dan ganjil. Jadi $E\cap O=\varnothing$.</li>
    <li><strong>Latihan 1:</strong> Buktikan $\{x\in\mathbb{R}:x<0\}\cap\{x\in\mathbb{R}:x\ge0\}=\varnothing$. <strong>Kunci:</strong> Jika $x\ge0$, maka tidak benar bahwa $x<0$. Jadi setiap anggota himpunan kedua bukan anggota himpunan pertama; irisannya kosong.</li>
    <li><strong>Latihan 2:</strong> Nyatakan syarat $t\notin\{x\in\mathbb{R}:x\le1\}\cup\{x\in\mathbb{R}:x\ge4\}$. <strong>Kunci:</strong> Berdasarkan definisi gabungan, $t$ bukan anggota gabungan tepat ketika $t\not\le1$ dan $t\not\ge4$, yaitu $1<t<4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini terbatas pada hubungan keanggotaan, irisan kosong, dan gabungan. Hukum logika yang lebih luas dibahas di Rumpun 01–02; teknik kontradiksi, pembuktian per kasus, konstruksi, dan induksi tidak dikembangkan di sini, sesuai pembagian Buku 16–19.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi negasi keanggotaan dari Subbab A menopang penalaran pada irisan dan gabungan. Bentuk implikasinya mengikuti latihan kontraposisi inklusi pada Subbab B. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan irisan kosong hanya karena satu contoh elemen gagal menjadi anggota keduanya; klaim itu harus berlaku untuk semua elemen. Untuk bukan anggota gabungan, jangan cukup menunjukkan bahwa elemen gagal masuk ke salah satu himpunan saja.</p>

  <p><strong>Catatan:</strong> Periksa operator “dan” pada irisan serta “atau” pada gabungan sebelum menulis negasinya.</p>

  </details>

  <details>
  <summary><h3>D. Kontraposisi pada sifat keterhubungan himpunan bagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan inklusi untuk memindahkan sifat tidak beririsan dari satu himpunan ke himpunan bagiannya, dengan menyusun kontraposisi pada elemen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna himpunan bagian dalam argumen berantai.</li>
    <li>Sifat tidak beririsan atau disjoint.</li>
    <li>Penurunan bukan keanggotaan melalui kontraposisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua himpunan $A$ dan $B$ tidak beririsan jika $A\cap B=\varnothing$. Jika $C\subseteq A$, setiap elemen $C$ juga elemen $A$. Maka sifat “tidak memiliki elemen bersama dengan $B$” diwariskan dari $A$ ke $C$: jika $A\cap B=\varnothing$, maka $C\cap B=\varnothing$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $C\cap B=\varnothing$ dari $C\subseteq A$ dan $A\cap B=\varnothing$: 1. Ambil $x\in B$. 2. Karena $A\cap B=\varnothing$, gunakan kontraposisi untuk memperoleh $x\notin A$. 3. Jika $x$ anggota $C$, inklusi $C\subseteq A$ akan memberi $x\in A$, bertentangan dengan hasil tadi. Secara langsung pada implikasi elemen: $x\in C\to x\in A$, dan $x\in A\to x\notin B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Ambil $A=\{2,4,6,8\}$, $B=\{1,3,5,7\}$, dan $C=\{2,6\}$. Jelas $C\subseteq A$ dan $A\cap B=\varnothing$. Jika $x\in C$, maka $x\in A$, sehingga $x\notin B$. Jadi $C\cap B=\varnothing$.</li>
    <li><strong>Latihan 1:</strong> Diketahui $C\subseteq A$ dan $A\cap B=\varnothing$. Buktikan $C\cap B=\varnothing$ dengan mengandaikan $x\in C\cap B$ sebagai bentuk implikasi elemen. <strong>Kunci:</strong> Andaikan $x\in C\cap B$. Maka $x\in C$ dan $x\in B$. Dari $C\subseteq A$, $x\in A$, sehingga $x\in A\cap B$, berlawanan dengan $A\cap B=\varnothing$. Maka tidak ada elemen bersama.</li>
    <li><strong>Latihan 2:</strong> Jika $D\subseteq E$ dan $F\cap E=\varnothing$, buktikan $D\cap F=\varnothing$. <strong>Kunci:</strong> Ambil $x\in D$. Karena $D\subseteq E$, $x\in E$. Ketidakberirisan $E$ dan $F$ memberi $x\notin F$. Jadi setiap elemen $D$ bukan anggota $F$, sehingga $D\cap F=\varnothing$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>“Keterhubungan” di sini merujuk pada hubungan inklusi dan tidak beririsan antarhimpunan, bukan keterhubungan topologis atau graf. Pembahasan hanya menggunakan argumen langsung dan kontraposisi; bahasa bukti umum berada di Buku 14, sedangkan kontradiksi dan teknik lain dibatasi menurut Buku 16–19 serta Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan inklusi dari Subbab B dengan arti irisan kosong dari Subbab C untuk menunjukkan pewarisan sifat pada himpunan bagian. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan membalik inklusi: dari $C\subseteq A$ tidak otomatis berlaku $A\subseteq C$. Selain itu, $A\cap B=\varnothing$ hanya memberi informasi tentang pasangan $A,B$; untuk $C$ diperlukan alasan tambahan bahwa $C\subseteq A$.</p>

  <p><strong>Catatan:</strong> Tuliskan dengan jelas himpunan mana yang menjadi bagian dari himpunan lain.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan bukti langsung dan kontraposisi pada himpunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan dua bentuk pembuktian inklusi, mengenali premis dan kesimpulan masing-masing, lalu memilih bentuk yang paling mudah digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti langsung untuk implikasi keanggotaan.</li>
    <li>Bukti kontraposisi dengan negasi kesimpulan.</li>
    <li>Kriteria praktis memilih jalur pembuktian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan $A\subseteq B$, bentuk langsung dimulai dengan $x\in A$ dan menunjukkan $x\in B$. Bentuk kontraposisi dimulai dengan $x\notin B$ dan menunjukkan $x\notin A$. Keduanya setara karena $P\to Q$ ekuivalen dengan $\neg Q\to\neg P$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bentuknya sebelum memilih: 1. Tulis klaim sebagai $x\in A\to x\in B$. 2. Periksa apakah definisi $A$ mudah menghasilkan syarat $B$; jika ya, gunakan bukti langsung. 3. Jika asumsi $x\notin B$ memberi batasan yang kuat dan menyingkirkan syarat $A$, gunakan kontraposisi. 4. Tutup dengan menyatakan inklusi karena $x$ dipilih sebarang. Kedua cara harus memakai definisi himpunan yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan $\{x\in\mathbb{R}:x>3\}\subseteq\{x\in\mathbb{R}:x>1\}$. Langsung: jika $x>3$, maka $x>1$. Kontraposisi: jika $x\not>1$, maka $x\le1$, sehingga $x\not>3$. Kedua bukti memberi inklusi yang sama; bukti langsung lebih singkat.</li>
    <li><strong>Latihan 1:</strong> Buktikan $\{n\in\mathbb{Z}:n\le-5\}\subseteq\{n\in\mathbb{Z}:n<0\}$ secara langsung. <strong>Kunci:</strong> Ambil $n\le-5$. Karena $-5<0$, diperoleh $n\le-5<0$, sehingga $n<0$. Jadi inklusi berlaku.</li>
    <li><strong>Latihan 2:</strong> Buktikan $\{n\in\mathbb{Z}:n^2<4\}\subseteq\{n\in\mathbb{Z}:n^2<9\}$ dengan kontraposisi. <strong>Kunci:</strong> Jika $n\notin B$, maka $n^2\ge9$, sehingga $n^2\not<4$ dan $n\notin A$. Jadi kontraposisi benar, maka $A\subseteq B$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dibatasi pada bukti langsung dan kontraposisi untuk inklusi atau pernyataan keanggotaan. Tidak dibahas metode kontradiksi Buku 16, penyangkal, kasus, dan konstruktif Buku 17, induksi Buku 18–19, maupun teori logika umum Rumpun 01–02; notasi dan kerangka umum bukti merujuk Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab A–D menyediakan bentuk-bentuk penerapan yang dibandingkan di sini. Pemilihan metode didasarkan pada kemudahan memperoleh kesimpulan dari definisi, bukan pada perubahan nilai kebenaran klaim. Sumber: Hammack, R. (2018), Book of Proof, Bab 8.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyebut bukti yang hanya membalik arah implikasi sebagai kontraposisi. Periksa pasangan tepatnya: langsung $P\to Q$, kontraposisi $\neg Q\to\neg P$; keduanya bukan $Q\to P$.</p>

  <p><strong>Catatan:</strong> Pilih jalur yang membuat definisi himpunan bekerja paling langsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Pembuktian Langsung dan Kontraposisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah cacat penalaran yang kerap muncul saat pembaca menyusun bukti langsung atau kontraposisi. Fokusnya ialah memeriksa arah implikasi, negasi, dan tercapainya bentuk definisi yang diminta.</p>

  <details>
  <summary><h3>A. Menggunakan kesimpulan sebagai asumsi tersembunyi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali asumsi tersembunyi yang mengandaikan kesimpulan dan menggantinya dengan alasan yang berasal dari hipotesis. Pembaca juga dapat memeriksa ketergantungan tiap langkah dalam bukti langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan hipotesis yang diberikan dari kesimpulan yang harus dibuktikan.</li>
    <li>Melacak apakah suatu langkah memakai fakta yang belum dibuktikan.</li>
    <li>Membangun ulang argumen dari definisi dan hipotesis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk implikasi $P\Rightarrow Q$, bukti langsung mengasumsikan $P$ dan menurunkan $Q$ melalui langkah yang beralasan. Penalaran melingkar terjadi jika $Q$ dipakai sebagai alasan untuk memperoleh $Q$, atau jika langkah antara hanya dapat dibenarkan dengan mengandaikan $Q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hipotesis $P$ dan target $Q$ secara terpisah. Untuk setiap baris, tulis alasan dan fakta yang dipakai. Jika alasannya menyebut target, periksa apakah fakta itu sudah diturunkan secara independen; jika belum, ganti langkah tersebut dengan konsekuensi hipotesis atau definisi. Akhiri dengan menyatakan bahwa hasil yang diturunkan memang $Q$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Klaim: jika $x&gt;2$, maka $x^2&gt;4$. Bukti cacat berbunyi, “Karena $x^2&gt;4$, kesimpulan terbukti.” Perbaikan: dari $x&gt;2$ diperoleh $x-2&gt;0$ dan $x+2&gt;0$. Maka $x^2-4=(x-2)(x+2)&gt;0$, sehingga $x^2&gt;4$. Kesimpulan kini diturunkan, bukan diasumsikan.</li>
    <li><strong>Latihan 1:</strong> Perbaiki bukti “Jika $n&gt;5$, maka $n+3&gt;8$” yang hanya menyatakan target sebagai alasan. <strong>Kunci:</strong> Dari $n&gt;5$, tambahkan $3$ pada kedua sisi. Diperoleh $n+3&gt;8$.</li>
    <li><strong>Latihan 2:</strong> Apakah “Andaikan $y&lt;0$; maka $y&lt;0$” membuktikan implikasi $y&gt;1\Rightarrow y&lt;0$? <strong>Kunci:</strong> Tidak. Langkah itu memakai target sebagai asumsi dan tidak memakai hipotesis $y&gt;1$. Bahkan implikasi tersebut salah, misalnya $y=2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memeriksa ketergantungan langkah dalam bukti langsung, bukan teknik pembuktian dengan kontradiksi dari Buku 16. Tata cara umum menulis bukti tetap mengikuti Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan asumsi tersembunyi melengkapi penyusunan bukti langsung pada bab sebelumnya dan membantu pembaca menilai rantai alasan. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menyamarkan asumsi target sebagai “jelas” atau “dari definisi”. Perbaikannya ialah menyebut definisi yang tepat dan menunjukkan bagaimana hipotesis memenuhi definisi itu, baris demi baris.</p>

  <p><strong>Catatan:</strong> Setiap langkah yang tidak memiliki alasan independen perlu ditinjau ulang.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan konvers alih-alih pernyataan asli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan implikasi dari konversnya sebelum mulai membuktikan. Pembaca dapat menguji apakah bukti yang ditulis berangkat dari hipotesis yang benar dan berakhir pada target yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali urutan anteseden dan konsekuen pada pernyataan.</li>
    <li>Membedakan $P\Rightarrow Q$ dari $Q\Rightarrow P$.</li>
    <li>Menggunakan contoh penyangkal untuk menguji klaim konvers.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pernyataan $P\Rightarrow Q$, konversnya adalah $Q\Rightarrow P$. Keduanya merupakan pernyataan berbeda; kebenaran salah satunya tidak otomatis membuktikan yang lain. Bukti langsung untuk pernyataan asli harus memulai dari $P$ dan mencapai $Q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pernyataan sebagai “Jika $P$, maka $Q$”. Tandai apa yang diasumsikan dan apa yang harus disimpulkan. Cocokkan kalimat pertama bukti dengan $P$ dan kalimat akhirnya dengan $Q$. Jika urutannya terbalik, bukti itu membahas konvers. Untuk mengecek konvers, cari keadaan dengan $Q$ benar tetapi $P$ salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Klaim asli: jika bilangan bulat $n$ habis dibagi $4$, maka $n$ genap. Bukti langsung: tulis $n=4k$ untuk suatu bilangan bulat $k$. Maka $n=2(2k)$, dan $2k$ bilangan bulat, sehingga $n$ genap. Argumen ini tidak membuktikan arah sebaliknya.</li>
    <li><strong>Latihan 1:</strong> Untuk klaim “jika $t&gt;3$, maka $t^2&gt;9$”, tentukan arah bukti yang benar dan nilai apakah bukti “anggap $t^2&gt;9$” sesuai. <strong>Kunci:</strong> Mulai dari $t&gt;3$ dan turunkan $t^2&gt;9$. Bukti yang menganggap $t^2&gt;9$ mulai dari konsekuen, jadi bukan bukti langsung klaim asli.</li>
    <li><strong>Latihan 2:</strong> Tunjukkan bahwa konvers “jika $n$ genap, maka $n$ habis dibagi $4$” tidak benar. <strong>Kunci:</strong> Ambil $n=2$. Bilangan ini genap, tetapi tidak habis dibagi $4$, sehingga konvers salah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas arah implikasi dalam bukti langsung dan tidak mengembangkan teori logika proposisional Rumpun 01–02. Teknik pembuktian alternatif di luar kontraposisi tidak menjadi fokus.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan arah membantu pembaca memilih titik awal yang tepat sebelum menerapkan bukti langsung atau kontraposisi. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat menulis bukti yang benar untuk konvers, lalu menganggapnya membuktikan klaim asli. Perbaikannya ialah menyalin hipotesis dan target sebelum menyusun argumen, lalu memeriksa bahwa keduanya tidak tertukar.</p>

  <p><strong>Catatan:</strong> Kesamaan topik tidak membuat dua arah implikasi setara.</p>

  </details>

  <details>
  <summary><h3>C. Salah menegasikan kata 'dan', 'atau', atau kuantor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis negasi yang tepat ketika membentuk kontraposisi suatu implikasi. Pembaca dapat memeriksa cakupan kata “dan”, “atau”, serta kuantor tanpa mengubah maksud pernyataan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menukar “dan” dengan “atau” saat menegasikan gabungan.</li>
    <li>Mengubah “untuk setiap” menjadi “ada” pada negasi.</li>
    <li>Menyusun negasi anteseden dan konsekuen dengan cakupan yang jelas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraposisi $P\Rightarrow Q$ adalah $\neg Q\Rightarrow\neg P$. Negasi dari $A\land B$ ialah $\neg A\lor\neg B$, sedangkan negasi dari $A\lor B$ ialah $\neg A\land\neg B$. Negasi $\forall x\,P(x)$ ialah $\exists x\,\neg P(x)$, dan negasi $\exists x\,P(x)$ ialah $\forall x\,\neg P(x)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membentuk kontraposisi, negasikan seluruh konsekuen sebagai hipotesis baru, lalu negasikan seluruh hipotesis lama sebagai target. Jika bagian itu memuat “dan” atau “atau”, ubah penghubungnya sesuai aturan negasi. Jika memuat kuantor, tukar kuantornya dan negasikan predikat. Periksa kembali bahwa tidak ada syarat atau variabel yang terlewat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Pernyataan: jika bilangan bulat $n$ merupakan kelipatan $6$, maka $n$ genap dan habis dibagi $3$. Kontraposisi: jika $n$ ganjil atau tidak habis dibagi $3$, maka $n$ bukan kelipatan $6$. Negasi “genap dan habis dibagi $3$” memang “ganjil atau tidak habis dibagi $3$”.</li>
    <li><strong>Latihan 1:</strong> Bentuk kontraposisi “Jika $x\geq 0$ dan $y\geq 0$, maka $x+y\geq 0$.” <strong>Kunci:</strong> Jika $x+y&lt;0$, maka $x&lt;0$ atau $y&lt;0$. Ini memakai negasi dari kesimpulan sebagai hipotesis dan negasi konjungsi sebagai target.</li>
    <li><strong>Latihan 2:</strong> Negasikan “Untuk setiap bilangan bulat $m$, $m^2\geq 0$.” <strong>Kunci:</strong> “Ada bilangan bulat $m$ sehingga $m^2&lt;0$.” Kuantor universal menjadi eksistensial dan pertidaksamaan dinegasikan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aturan di sini dipakai secukupnya untuk membentuk kontraposisi, bukan sebagai pengganti materi logika proposisional dan predikat Rumpun 01–02. Subbab ini tidak membahas metode kontradiksi.</p>

  <h4>Keterkaitan</h4>
  <p>Negasi yang tepat diperlukan agar kontraposisi setara dengan implikasi asal; pembaca dapat merujuk pembahasan logika pada Rumpun 01–02 untuk teori lebih luas. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan lazim ialah mempertahankan “dan” ketika menegasikan konjungsi, atau mempertahankan kuantor universal. Perbaikannya ialah memecah pernyataan menjadi bagian-bagian, menegasikan tiap bagian, lalu menukar penghubung atau kuantornya.</p>

  <p><strong>Catatan:</strong> Tulis cakupan negasi dengan tanda kurung bila susunan kalimat berpotensi ambigu.</p>

  </details>

  <details>
  <summary><h3>D. Berhenti sebelum mencapai bentuk definisi target</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kapan suatu bukti baru menghasilkan fakta perantara, belum memenuhi definisi target. Pembaca dapat menambahkan langkah eksplisit yang menghubungkan hasil hitung dengan bentuk definisional yang diminta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurai definisi target menjadi syarat yang harus dipenuhi.</li>
    <li>Membedakan bukti kemiripan numerik dari bukti definisional.</li>
    <li>Menutup argumen dengan menyebut objek dan syarat keberadaannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $r$ disebut kelipatan $5$ jika terdapat bilangan bulat $k$ sehingga $r=5k$. Jadi, untuk membuktikan bahwa $r$ kelipatan $5$, pembaca perlu menunjukkan adanya $k\in\mathbb Z$ yang memenuhi persamaan tersebut, bukan sekadar menyatakan bahwa $r$ “tampak” terkait dengan $5$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis definisi target sebagai daftar syarat. Turunkan bentuk aljabar dari hipotesis, kemudian susun hasil dalam bentuk definisi. Nyatakan pilihan objek bantu, periksa bahwa objek itu berada dalam himpunan yang disyaratkan, dan tunjukkan persamaan akhir. Jangan berhenti pada pernyataan yang masih perlu dibuktikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $n$ kelipatan $5$, maka $n^2$ kelipatan $5$. Tulis $n=5k$ dengan $k\in\mathbb Z$. Maka $n^2=25k^2=5(5k^2)$. Karena $5k^2\in\mathbb Z$, definisi terpenuhi. Berhenti pada $n^2=25k^2$ saja belum menyatakan bentuk $5$ kali bilangan bulat.</li>
    <li><strong>Latihan 1:</strong> Buktikan jumlah dua bilangan genap adalah genap. <strong>Kunci:</strong> Misalkan $a=2p$ dan $b=2q$, dengan $p,q\in\mathbb Z$. Maka $a+b=2p+2q=2(p+q)$. Karena $p+q\in\mathbb Z$, jumlah itu genap.</li>
    <li><strong>Latihan 2:</strong> Buktikan bahwa kuadrat bilangan ganjil berbentuk $8k+1$ untuk suatu bilangan bulat $k$. <strong>Kunci:</strong> Tulis bilangan ganjil sebagai $2m+1$. Kuadratnya $4m^2+4m+1=4m(m+1)+1$. Karena salah satu dari $m,m+1$ genap, $m(m+1)=2k$ untuk suatu $k\in\mathbb Z$. Jadi kuadratnya $8k+1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan definisi elementer untuk memperjelas penutupan bukti langsung. Pembahasan notasi dan definisi secara umum mengikuti Buku 14; keterbagian $a\mid b$ tidak digunakan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Penutupan definisional melengkapi rantai alasan dalam bukti langsung dan mencegah pembaca menganggap bentuk antara sebagai kesimpulan final. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca sering memperoleh bentuk yang hampir sesuai, tetapi tidak menunjukkan bahwa faktor pengalinya bilangan bulat. Perbaikannya ialah menyebut pilihan faktor tersebut dan membuktikan keanggotaannya pada himpunan yang disyaratkan.</p>

  <p><strong>Catatan:</strong> Cocokkan kalimat terakhir bukti dengan definisi target, bukan hanya dengan intuisi.</p>

  </details>

  <details>
  <summary><h3>E. Langkah perbaikan sistematis untuk setiap cacat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai daftar pemeriksaan untuk mendiagnosis dan memperbaiki bukti langsung atau kontraposisi yang cacat. Pembaca dapat memastikan arah, asumsi, negasi, dan bentuk akhir bukti konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengisolasi klaim, hipotesis, dan target sebelum mengubah bukti.</li>
    <li>Memeriksa tiap langkah terhadap alasan yang sah.</li>
    <li>Memilih bukti langsung atau kontraposisi tanpa mencampur arah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti langsung untuk $P\Rightarrow Q$ berangkat dari $P$ dan menurunkan $Q$. Bukti kontraposisi berangkat dari $\neg Q$ dan menurunkan $\neg P$. Cacat bukti ialah ketidakcocokan yang menghalangi rantai alasan mencapai kesimpulan, misalnya asumsi tersembunyi, arah tertukar, negasi keliru, atau bentuk definisi belum tercapai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan pemeriksaan berikut: (1) tulis ulang klaim sebagai $P\Rightarrow Q$; (2) pilih metode dan tetapkan titik awal serta targetnya; (3) tandai setiap asumsi dan alasan tiap langkah; (4) periksa negasi jika memakai kontraposisi, termasuk penghubung dan kuantor; (5) bandingkan hasil akhir dengan definisi $Q$ atau $\neg P$; (6) hapus kalimat yang tidak beralasan dan tambahkan langkah yang hilang. Setelah revisi, baca bukti dari hipotesis ke kesimpulan tanpa melompati inferensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Periksa klaim: jika $x$ bilangan real dan $x^2&lt;1$, maka $x&lt;1$. Kontraposisi yang tepat ialah: jika $x\geq 1$, maka $x^2\geq 1$. Dari $x\geq1$ diperoleh $x^2\geq x\geq1$, sehingga kontraposisi terbukti. Menulis “jika $x&lt;1$, maka $x^2&lt;1$” akan menukar arah dan bahkan salah, misalnya $x=-2$.</li>
    <li><strong>Latihan 1:</strong> Perbaiki argumen untuk “jika $u&gt;0$, maka $u+4&gt;4$”: “Karena $u+4&gt;4$, target benar.” <strong>Kunci:</strong> Mulai dari hipotesis $u&gt;0$. Tambahkan $4$ pada kedua sisi untuk memperoleh $u+4&gt;4$. Argumen revisi tidak mengasumsikan target.</li>
    <li><strong>Latihan 2:</strong> Bentuk dan buktikan kontraposisi “Jika $z^2$ genap, maka $z$ genap” untuk bilangan bulat $z$. <strong>Kunci:</strong> Kontraposisi: jika $z$ ganjil, maka $z^2$ ganjil. Tulis $z=2k+1$, dengan $k\in\mathbb Z$. Maka $z^2=4k^2+4k+1=2(2k^2+2k)+1$, yang ganjil karena $2k^2+2k\in\mathbb Z$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Daftar ini khusus untuk memperbaiki bukti langsung dan kontraposisi. Teknik kontradiksi, penyangkal dan pembuktian kasus, bukti konstruktif, serta induksi dibahas di Buku 16–19; landasan bahasa bukti mengikuti Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar pemeriksaan merangkum cacat yang dibahas pada subbab A–D dan dapat digunakan saat menyunting bukti dalam bab ini. Sumber: Chartrand et al. (2018), Mathematical Proofs, Bab 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Revisi kadang hanya memperhalus kata-kata tanpa memperbaiki arah atau alasan yang hilang. Perbaikannya ialah menguji struktur klaim terlebih dahulu, kemudian memeriksa validitas setiap langkah dan bentuk akhir.</p>

  <p><strong>Catatan:</strong> Jika sebuah bukti tetap tidak tersambung setelah diperiksa, susun ulang dari hipotesis dengan metode yang sesuai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menyusun Bukti Langsung dan Kontraposisi yang Rapi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membantu pembaca menyunting bukti langsung dan kontraposisi agar pilihan strategi, alur variabel, serta alasan setiap langkah terlihat jelas. Contoh dan latihan menekankan penyajian, bukan pengenalan logika atau metode pembuktian lain.</p>

  <details>
  <summary><h3>A. Kalimat pembuka strategi langsung lawan kontraposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis kalimat pembuka yang menyatakan arah bukti dan sasaran yang hendak dicapai. Pembaca juga dapat membedakan pembukaan bukti langsung dari pembukaan kontraposisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan asumsi yang akan digunakan sebelum memulai perhitungan.</li>
    <li>Untuk bukti langsung, sebutkan kesimpulan yang akan diturunkan dari asumsi.</li>
    <li>Untuk kontraposisi, sebutkan negasi kesimpulan sebagai asumsi dan negasi hipotesis sebagai sasaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pernyataan berbentuk “jika $P$, maka $Q$”, bukti langsung mengasumsikan $P$ dan menurunkan $Q$. Bukti kontraposisi mengasumsikan $\neg Q$ dan menurunkan $\neg P$. Kedua susunan ini membuktikan implikasi yang sama, tetapi kalimat pembukanya harus mencerminkan susunan yang benar-benar dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kembali hipotesis dan kesimpulan dalam bentuk “jika $P$, maka $Q$”. 2. Pilih bukti langsung bila asumsi $P$ mudah diolah menuju $Q$. 3. Pilih kontraposisi bila $\neg Q$ memberi informasi yang lebih berguna. 4. Buka bukti langsung dengan “Andaikan $P$” dan kontraposisi dengan “Kita buktikan kontraposisinya; andaikan $\neg Q$”. 5. Tutup dengan menyatakan secara eksplisit bahwa sasaran telah diperoleh.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan: jika $n$ bilangan bulat ganjil, maka $n^2$ ganjil. Pembuka: “Andaikan $n$ bilangan bulat ganjil. Maka $n=2k+1$ untuk suatu bilangan bulat $k$.” Selanjutnya, $n^2=(2k+1)^2=2(2k^2+2k)+1$. Karena $2k^2+2k$ bilangan bulat, $n^2$ ganjil.</li>
    <li><strong>Latihan 1:</strong> Tulis pembuka langsung untuk “Jika $x&gt;5$, maka $x&gt;2$.” <strong>Kunci:</strong> “Andaikan $x&gt;5$. Kita akan menunjukkan bahwa $x&gt;2$.”</li>
    <li><strong>Latihan 2:</strong> Tulis pembuka kontraposisi untuk “Jika $m^2$ genap, maka $m$ genap.” <strong>Kunci:</strong> Kontraposisinya ialah “Jika $m$ ganjil, maka $m^2$ ganjil.” Pembuka yang sesuai: “Kita buktikan kontraposisinya. Andaikan $m$ ganjil, sehingga $m=2k+1$ untuk suatu bilangan bulat $k$.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalimat pembuka dan penanda strategi, bukan dasar bahasa bukti umum yang menjadi cakupan Buku 14. Negasi dan kesetaraan logis dianggap telah dipelajari di Rumpun 01–02; pembuktian dengan kontradiksi berada di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Pembukaan yang tepat menjadi peta bagi alur pada Subbab B dan membantu pembaca memeriksa struktur bukti pada Subbab E. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah menyebut bukti langsung, lalu mulai dengan asumsi $\neg Q$. Perbaikannya: namai metode sesuai asumsi awal. Kesalahan kedua ialah membuka kontraposisi tanpa menyebut sasarannya. Tambahkan bahwa yang hendak diturunkan ialah $\neg P$.</p>

  <p><strong>Catatan:</strong> Gunakan satu strategi secara konsisten dalam satu rangkaian bukti.</p>

  </details>

  <details>
  <summary><h3>B. Menjaga alur substitusi variabel tetap bersih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkenalkan variabel bantu dengan domain yang jelas dan mempertahankan hubungan variabel itu sepanjang bukti. Pembaca dapat menunjukkan kapan suatu bentuk substitusi digunakan dan mengapa hasil akhirnya memenuhi definisi yang dituju.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan domain setiap variabel saat pertama kali diperkenalkan.</li>
    <li>Gunakan variabel bantu yang berbeda untuk asumsi yang berbeda.</li>
    <li>Jelaskan bahwa hasil substitusi tetap berada dalam domain yang diperlukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi ialah penggantian suatu ekspresi dengan ekspresi lain yang nilainya sama berdasarkan definisi atau persamaan yang telah diperoleh. Jika pembaca menulis $x=3t+1$, hubungan ini harus disertai keterangan bahwa $t$ berada dalam domain tertentu; keterangan tersebut menjadi bagian dari alasan langkah berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Salin asumsi tanpa mengubah variabelnya. 2. Nyatakan bentuk representasi yang tersedia beserta domain variabel bantunya. 3. Substitusikan ekspresi tepat pada tempat yang sesuai. 4. Sederhanakan dengan satu identitas atau operasi yang dapat dikenali. 5. Cocokkan hasil akhir dengan definisi sasaran dan sebutkan alasan domainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan bahwa jumlah dua bilangan bulat yang masing-masing berbentuk $5a+2$ dan $5b+3$ habis dibagi 5. Karena $a,b\in\mathbb Z$, jumlahnya ialah $(5a+2)+(5b+3)=5(a+b+1)$. Nilai $a+b+1$ adalah bilangan bulat, sehingga jumlah itu merupakan kelipatan 5.</li>
    <li><strong>Latihan 1:</strong> Jika $u=4r$ dan $v=4s$, dengan $r,s\in\mathbb Z$, tulis jumlah $u+v$ dalam bentuk kelipatan 4. <strong>Kunci:</strong> $u+v=4r+4s=4(r+s)$. Karena $r+s\in\mathbb Z$, jumlah tersebut kelipatan 4.</li>
    <li><strong>Latihan 2:</strong> Jika $p=7c+1$ dan $q=7d+1$, dengan $c,d\in\mathbb Z$, tunjukkan bahwa $p-q$ kelipatan 7. <strong>Kunci:</strong> $p-q=(7c+1)-(7d+1)=7(c-d)$. Karena $c-d\in\mathbb Z$, selisih itu kelipatan 7.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kebersihan substitusi dalam bukti langsung dan kontraposisi, bukan teori umum variabel atau notasi yang dibahas Buku 14. Contoh tidak dimaksudkan sebagai pembahasan lengkap tentang keterbagian; bila notasi $a\mid b$ digunakan, konvensinya mensyaratkan $a\ne0$.</p>

  <h4>Keterkaitan</h4>
  <p>Substitusi yang tertib membuat alasan pada persamaan lebih mudah diperiksa, sebagaimana dibahas pada Subbab C, dan menyediakan bahan untuk latihan penyuntingan pada Subbab F. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menulis “untuk suatu bilangan bulat” tanpa menamai variabel bantu, lalu memakai variabel itu seolah-olah sudah ditetapkan. Perbaikannya: tulis “untuk suatu $r\in\mathbb Z$” sebelum substitusi. Kesalahan lain ialah menyimpulkan hasil berupa kelipatan tanpa memeriksa bahwa faktor pengalinya bilangan bulat.</p>

  <p><strong>Catatan:</strong> Satu keterangan domain yang tepat dapat mendukung beberapa langkah berikutnya.</p>

  </details>

  <details>
  <summary><h3>C. Penataan persamaan tampilan dan keterangan alasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menata rangkaian persamaan agar perubahan pada setiap baris dapat diikuti. Pembaca dapat memasangkan setiap transisi penting dengan alasan yang cukup, tanpa memenuhi halaman dengan penjelasan berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Letakkan tanda sama dengan sejajar pada rangkaian transformasi.</li>
    <li>Hindari menggabungkan beberapa perubahan aljabar yang tidak sejenis dalam satu lompatan.</li>
    <li>Tempatkan alasan di dekat langkah yang diterangkannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian persamaan adalah beberapa ekspresi yang dihubungkan oleh tanda sama dengan karena setiap ekspresi bernilai sama. Keterangan alasan menyebutkan dasar transisi, misalnya substitusi dari definisi, distributivitas, atau pengelompokan suku. Tanda sama dengan tidak boleh dipakai untuk menghubungkan ekspresi yang hanya memiliki hubungan “mengakibatkan”.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ekspresi awal yang berasal dari asumsi. 2. Buat baris baru saat ada perubahan yang pembaca perlu periksa. 3. Sejajarkan tanda sama dengan dan pertahankan urutan suku bila memungkinkan. 4. Beri alasan singkat pada perubahan yang bukan sekadar penyederhanaan langsung. 5. Setelah perhitungan, hubungkan hasil dengan sasaran dalam satu kalimat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk $x=2u-3$, dengan $u\in\mathbb R$, hitung $(x+3)^2$: \[
    \begin{aligned}
    (x+3)^2 &amp;= ((2u-3)+3)^2 &&amp;\text{(substitusi }x=2u-3\text{)}\\
    &amp;= (2u)^2 &&amp;\text{(sederhanakan di dalam kurung)}\\
    &amp;= 4u^2 &&amp;\text{(kuadratkan)}
    \end{aligned}
    \]
    Tampilan ini memisahkan substitusi dari penyederhanaan, sehingga asal tiap baris tampak.</li>
    <li><strong>Latihan 1:</strong> Tata ringkas perhitungan $3(y-2)+6$ hingga bentuk sederhananya dan beri alasan. <strong>Kunci:</strong> \[
    \begin{aligned}
    3(y-2)+6 &amp;= 3y-6+6 &&amp;\text{(distributivitas)}\\
    &amp;= 3y &&amp;\text{(gabungkan suku konstan)}
    \end{aligned}
    \]</li>
    <li><strong>Latihan 2:</strong> Jelaskan mengapa baris $z&gt;4$, lalu $z+1&gt;5$ tidak boleh disambungkan dengan tanda sama dengan. <strong>Kunci:</strong> Kedua pernyataan itu pertidaksamaan, bukan ekspresi yang bernilai sama. Tulis sebagai dua baris dengan kata “maka”; alasannya, menambah 1 pada kedua ruas mempertahankan arah pertidaksamaan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus subbab ini adalah tata letak aljabar dan keterangan alasan dalam bukti langsung atau kontraposisi. Aturan dasar simbol dan gaya notasi umum tetap merujuk Buku 14; subbab ini tidak membahas teori logika dari Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Susunan yang terbaca membantu pembaca membedakan perhitungan yang sah dari lompatan, lalu dapat diuji dengan daftar periksa pada Subbab E. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah memakai tanda sama dengan untuk menyatakan “maka”; gantilah dengan kata penghubung yang tepat. Kesalahan kedua ialah memberi alasan umum seperti “jelas” pada beberapa baris sekaligus. Sebutkan operasi atau definisi yang benar-benar membenarkan transisi.</p>

  <p><strong>Catatan:</strong> Keterangan alasan sebaiknya singkat, tetapi cukup spesifik untuk diperiksa.</p>

  </details>

  <details>
  <summary><h3>D. Contoh perbandingan draf kasar dan versi siap cetak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali bagian draf yang membuat alur bukti kabur dan menyuntingnya menjadi susunan yang dapat diperiksa. Pembaca dapat mempertahankan isi matematis sambil memperbaiki penanda strategi, domain, dan penutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan asumsi, transformasi, dan kesimpulan.</li>
    <li>Tambahkan keterangan yang hilang tanpa mengubah klaim.</li>
    <li>Pastikan kalimat penutup menjawab tepat sasaran awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Draf kasar adalah catatan kerja yang mungkin menghilangkan penghubung atau alasan karena penulis masih mengingat maksudnya. Versi siap cetak menyatakan asumsi, langkah yang diperlukan, dan kesimpulan secara cukup lengkap agar pembaca lain dapat memeriksa argumennya tanpa menebak maksud penulis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai klaim yang hendak dibuktikan. 2. Lingkari asumsi yang benar-benar tersedia. 3. Periksa tiap lompatan dan tambahkan alasan atau baris antara. 4. Periksa semua variabel bantu dan domainnya. 5. Baca kalimat akhir bersama klaim awal untuk memastikan keduanya cocok.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Klaim: jika $t&gt;0$, maka $t^2+2t&gt;0$. Draf kasar: “$t&gt;0$, kuadrat positif, tambah positif, jadi positif.” Versi siap cetak: “Andaikan $t&gt;0$. Karena $t&gt;0$, perkalian dua bilangan positif memberi $t^2&gt;0$. Selain itu, $2t&gt;0$. Maka penjumlahan kedua pertidaksamaan tersebut menghasilkan $t^2+2t&gt;0$, sesuai sasaran.” Penyuntingan menjelaskan asal tiap ketaksamaan dan operasi yang mempertahankannya.</li>
    <li><strong>Latihan 1:</strong> Sunting draf: “$r&lt;0$, maka $-r&gt;0$, selesai,” untuk membuktikan jika $r&lt;0$ maka $-r&gt;0$. <strong>Kunci:</strong> “Andaikan $r&lt;0$. Mengalikan kedua ruas dengan $-1$ membalik arah pertidaksamaan, sehingga $-r&gt;0$. Ini adalah kesimpulan yang hendak dibuktikan.”</li>
    <li><strong>Latihan 2:</strong> Sunting draf kontraposisi: “Kalau $w^2&lt;1$, maka bukan $w\ge1$.” Klaim asal: jika $w\ge1$, maka $w^2\ge1$. <strong>Kunci:</strong> Draf tersebut belum membuktikan kontraposisi yang tepat. Kontraposisinya ialah: jika $w^2&lt;1$, maka $w&lt;1$. Tidak cukup menyimpulkan “bukan $w\ge1$” tanpa menyatakan relasi itu setara dengan $w&lt;1$ pada bilangan real. Versi rapi: “Andaikan $w^2&lt;1$. Maka $|w|&lt;1$, sehingga $w&lt;1$. Jadi kontraposisi terbukti.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini menyunting bukti langsung dan kontraposisi saja. Pembahasan kesalahan nalar umum berada di Buku 14 atau Rumpun 01–02, sedangkan metode kontradiksi, penyangkal, kasus, konstruktif, dan induksi berada di buku lain yang telah ditentukan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan kalimat pembuka pada Subbab A, disiplin variabel pada Subbab B, dan tata letak pada Subbab C. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah memperbaiki gaya dengan menambahkan asumsi baru yang tidak diberikan. Periksa setiap klaim tambahan. Kesalahan kedua ialah mengakhiri bukti dengan “selesai” tanpa menyebut hasil; tulis kembali kesimpulan secara tepat.</p>

  <p><strong>Catatan:</strong> Penyuntingan yang baik mempertahankan argumen sah dan membuat ketergantungannya terlihat.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa keterbacaan bagi pembaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai daftar periksa untuk menilai kelengkapan bukti langsung atau kontraposisi sebelum menyerahkannya kepada pembaca lain. Pembaca dapat menunjukkan bagian yang perlu diperjelas dengan merujuk pada unsur tertentu, bukan sekadar menyebut bukti “kurang rapi”.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa kesesuaian antara klaim, asumsi awal, dan strategi.</li>
    <li>Periksa pengenalan variabel, domain, serta alasan transisi.</li>
    <li>Periksa bahwa kalimat akhir benar-benar mencapai sasaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa keterbacaan ialah rangkaian pertanyaan penyuntingan yang diterapkan setelah argumen selesai ditulis. Daftar ini tidak menggantikan pembuktian: semua klaim tetap perlu benar dan setiap langkah harus memiliki dasar yang sah. Pembaca menggunakannya untuk menemukan bagian yang tak dinyatakan atau sulit dilacak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan kalimat pertama dengan metode yang dipilih. 2. Tandai setiap variabel baru dan pastikan domainnya dinyatakan. 3. Telusuri setiap tanda sama dengan atau pertidaksamaan untuk memeriksa alasannya. 4. Pastikan kata “maka” menghubungkan pernyataan yang memang mengikuti. 5. Bandingkan kesimpulan terakhir dengan sasaran bukti. 6. Hapus pengulangan yang tidak menambah alasan atau kejelasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Tinjau bukti: “Andaikan $q$ bilangan rasional. Tulis $q=a/b$ dengan $a,b\in\mathbb Z$ dan $b\ne0$. Maka $3q=3a/b$ rasional, sebab $3a\in\mathbb Z$ dan penyebutnya tetap bukan nol.” Daftar periksa menemukan pembukaan langsung yang jelas, representasi yang sah, dan alasan penutup yang tepat. Tidak perlu menambahkan definisi umum rasional di tengah bukti.</li>
    <li><strong>Latihan 1:</strong> Periksa bukti “Andaikan $s$ genap. $s=2j$. Jadi $s+4$ genap.” Sebutkan satu perbaikan. <strong>Kunci:</strong> Nyatakan $j\in\mathbb Z$, lalu tunjukkan $s+4=2j+4=2(j+2)$ dan $j+2\in\mathbb Z$. Dengan demikian bentuk definisi bilangan genap terlihat.</li>
    <li><strong>Latihan 2:</strong> Nilai apakah pembukaan “Kita buktikan kontraposisinya: andaikan $x\ge0$; akan ditunjukkan $x^2\ge0$” sesuai dengan klaim asal “jika $x^2&lt;0$, maka $x&lt;0$.” <strong>Kunci:</strong> Tidak sesuai. Jika $P$ ialah $x^2&lt;0$ dan $Q$ ialah $x&lt;0$, kontraposisinya ialah “jika $x\ge0$, maka $x^2\ge0$.” Pembukaan tepat, tetapi sasaran yang ditulis harus menjadi kesimpulan kontraposisi klaim, bukan sekadar sasaran yang disebut tanpa menautkannya. Bukti dilengkapi dengan $x\ge0$ mengakibatkan $x^2\ge0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Daftar ini menilai keterbacaan susunan langsung dan kontraposisi, bukan kebenaran seluruh teori yang mendasari suatu soal. Notasi umum mengikuti Buku 14; logika formal Rumpun 01–02 dan metode lain dalam Buku 16–19 tetap di luar fokus.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar periksa merangkum keterampilan pada Subbab A–D dan dapat diterapkan pada hasil latihan penyuntingan Subbab F. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah menganggap bukti benar hanya karena kalimatnya lancar. Periksa validitas tiap transisi. Kesalahan kedua ialah menuntut setiap operasi sederhana dijelaskan panjang lebar. Berikan alasan secukupnya untuk menghilangkan ambiguitas, bukan mengulang materi yang sudah jelas.</p>

  <p><strong>Catatan:</strong> Pembaca yang berbeda dapat memakai daftar yang sama untuk memberi umpan balik yang terarah.</p>

  </details>

  <details>
  <summary><h3>F. Latihan penyuntingan paragraf bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyunting paragraf bukti langsung dan kontraposisi dengan memperbaiki urutan, keterangan variabel, dan penutup. Pembaca dapat mempertahankan klaim yang dimaksud tanpa menyisipkan langkah yang tidak sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Temukan asumsi dan sasaran sebelum mengubah kalimat.</li>
    <li>Ganti frasa kabur dengan representasi atau alasan yang dapat diperiksa.</li>
    <li>Pastikan penyuntingan tidak mengubah makna klaim.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyuntingan matematis ialah perbaikan susunan dan keterjelasan paragraf tanpa mengubah syarat atau kesimpulan yang dibuktikan. Jika draf tidak memuat alasan yang cukup untuk mendukung klaim, pembaca harus menandai kekurangan tersebut, bukan menutupinya dengan kalimat yang terdengar meyakinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Garisbawahi hipotesis dan sasaran. 2. Tentukan apakah draf memakai bukti langsung atau kontraposisi. 3. Periksa domain dan definisi yang dipakai. 4. Susun ulang hanya bila urutan penalaran menjadi lebih jelas. 5. Baca hasil suntingan untuk memastikan setiap kalimat mengikuti kalimat sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Sunting paragraf: “Kalau $v$ bilangan real, $v&gt;2$, jadi $v^2&gt;4$ karena dikuadratkan.” Versi rapi: “Andaikan $v\in\mathbb R$ dan $v&gt;2$. Karena $v&gt;2&gt;0$, kedua ruas positif. Mengalikan pertidaksamaan $v&gt;2$ dengan $v&gt;0$ menghasilkan $v^2&gt;2v$, tetapi ini belum langsung memberi $v^2&gt;4$. Cara yang lebih tepat: dari $v&gt;2$ dan $v&gt;0$, perkalian kedua pertidaksamaan positif memberi $v^2&gt;4$.” Penyuntingan memperjelas syarat positif yang membenarkan perkalian.</li>
    <li><strong>Latihan 1:</strong> Sunting draf untuk klaim “Jika $a&gt;1$, maka $a+3&gt;4$”: “$a$ besar, tambah tiga, jelas.” <strong>Kunci:</strong> “Andaikan $a&gt;1$. Menambahkan 3 pada kedua ruas mempertahankan arah pertidaksamaan, sehingga $a+3&gt;1+3=4$. Jadi $a+3&gt;4$.”</li>
    <li><strong>Latihan 2:</strong> Sunting draf kontraposisi klaim “Jika $h$ bilangan bulat dan $h^2$ ganjil, maka $h$ ganjil”: “Kalau $h$ genap, kuadratnya genap, selesai.” <strong>Kunci:</strong> Kontraposisinya ialah “Jika $h$ genap, maka $h^2$ genap.” Versi rapi: “Kita buktikan kontraposisinya. Andaikan $h$ genap, sehingga $h=2k$ untuk suatu $k\in\mathbb Z$. Maka $h^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb Z$, $h^2$ genap. Jadi kontraposisi terbukti.”</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan hanya meminta penyuntingan argumen langsung atau kontraposisi. Jika pembaca menemukan celah, pembaca harus menyatakan celah itu secara terbuka, bukan menggantinya dengan kontradiksi, induksi, pembuktian kasus, atau konstruksi yang berada di luar batas bab.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan ini menyatukan pembukaan strategi, substitusi variabel, tata persamaan, dan daftar periksa pada subbab sebelumnya. Sumber: Krantz, S. G. (2015), A Primer of Mathematical Writing, Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah menyunting kata-kata tanpa memeriksa apakah alasan matematisnya sah. Uji setiap perubahan, khususnya operasi pada pertidaksamaan. Kesalahan kedua ialah membiarkan penutup “selesai” berdiri sendiri; sebutkan kesimpulan yang telah dicapai.</p>

  <p><strong>Catatan:</strong> Paragraf yang siap dibaca tetap harus mempertahankan ketelitian matematis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Pembuktian Langsung</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca menyusun pembuktian langsung dari definisi untuk soal paritas, keterbagian, rasional, ketaksamaan, dan himpunan bagian. Setiap latihan menekankan arah implikasi yang harus dibuktikan serta pemeriksaan agar aljabar tetap setia pada asumsi.</p>

  <details>
  <summary><h3>A. Kumpulan soal paritas dan ekspresi kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan pernyataan tentang bilangan genap, ganjil, dan ekspresi kuadrat dengan menuliskan bentuk definisionalnya. Pembaca juga dapat memeriksa bahwa hasil aljabar memenuhi kesimpulan yang diminta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah asumsi genap atau ganjil menjadi bentuk $2k$ atau $2k+1$.</li>
    <li>Mengembangkan kuadrat tanpa menghilangkan suku silang.</li>
    <li>Mengenali kapan suatu ekspresi dapat ditulis sebagai $2t$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n\in\mathbb Z$, $n$ genap berarti $n=2k$ untuk suatu $k\in\mathbb Z$, sedangkan $n$ ganjil berarti $n=2k+1$ untuk suatu $k\in\mathbb Z$. Pembuktian langsung dimulai dari asumsi pada anteseden, lalu mengolahnya menuju bentuk pada kesimpulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan bilangan memakai definisinya. 2. Substitusikan ke ekspresi yang diuji. 3. Faktorkan atau kelompokkan suku agar bentuk genap atau ganjil tampak. 4. Sebutkan bilangan bulat yang menjadi parameter hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $n$ ganjil, maka $n^2$ ganjil. Tulis $n=2k+1$. Maka $n^2=4k^2+4k+1=2(2k^2+2k)+1$. Karena $2k^2+2k\in\mathbb Z$, kuadrat itu ganjil.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa jika $a$ genap dan $b$ ganjil, maka $a+b$ ganjil. <strong>Kunci:</strong> Tulis $a=2r$ dan $b=2s+1$, dengan $r,s\in\mathbb Z$. Maka $a+b=2(r+s)+1$. Karena $r+s\in\mathbb Z$, jumlah itu ganjil.</li>
    <li><strong>Latihan 2:</strong> Buktikan bahwa jika $n$ ganjil, maka $n^2+2n$ ganjil. <strong>Kunci:</strong> Tulis $n=2k+1$. Diperoleh $n^2+2n=4k^2+8k+3=2(2k^2+4k+1)+1$. Faktor di dalam kurung bilangan bulat, sehingga ekspresi tersebut ganjil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini hanya memakai definisi paritas dan manipulasi aljabar elementer. Pembaca tidak diminta memakai kontradiksi dari Buku 16, pembuktian kasus atau konstruktif dari Buku 17, maupun induksi dari Buku 18–19. Notasi dan bahasa bukti umum mengikuti Buku 14; logika formal berada di Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan ini menjadi pijakan untuk soal keterbagian, sebab bentuk $2k$ menyatakan keterbagian oleh $2$. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–5.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menyebut $4k^2+4k+1$ ganjil tanpa menunjukkan bentuk $2t+1$. Perbaikannya adalah menetapkan $t=2k^2+2k$ dan memastikan $t\in\mathbb Z$.</p>

  <p><strong>Catatan:</strong> Periksa bahwa setiap parameter yang diperkenalkan tetap bilangan bulat.</p>

  </details>

  <details>
  <summary><h3>B. Kumpulan soal keterbagian dan bilangan rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan definisi keterbagian dan rasional untuk membuktikan kesimpulan secara langsung. Pembaca juga dapat menyatakan syarat tak nol dengan tepat ketika memakai notasi pembagian atau pecahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengartikan $a\mid b$ melalui persamaan $b=ak$.</li>
    <li>Menjaga syarat $a\ne0$ dalam setiap penggunaan simbol keterbagian.</li>
    <li>Menyusun representasi pecahan dengan penyebut tak nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat $a,b$, pernyataan $a\mid b$ berarti terdapat $k\in\mathbb Z$ sehingga $b=ak$, dan konvensi bab ini mensyaratkan $a\ne0$. Bilangan rasional adalah bilangan yang dapat ditulis $m/n$ dengan $m,n\in\mathbb Z$ dan $n\ne0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buka asumsi $a\mid b$ sebagai $b=ak$. 2. Substitusikan representasi itu ke ekspresi tujuan. 3. Kumpulkan faktor yang sesuai. 4. Pastikan faktor pembagi tak nol dan pengali hasil bilangan bulat. Untuk rasional, bangun satu pecahan dengan penyebut tak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $5\mid x$, maka $5\mid 3x$. Karena $5\mid x$, ada $k\in\mathbb Z$ dengan $x=5k$. Jadi $3x=5(3k)$, dengan $3k\in\mathbb Z$ dan $5\ne0$; maka $5\mid3x$.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa jumlah dua bilangan rasional adalah rasional. <strong>Kunci:</strong> Misalkan $x=a/b$ dan $y=c/d$, dengan $a,b,c,d\in\mathbb Z$, $b\ne0$, dan $d\ne0$. Maka $x+y=(ad+bc)/(bd)$. Pembilang dan penyebutnya bilangan bulat, sementara $bd\ne0$, sehingga $x+y$ rasional.</li>
    <li><strong>Latihan 2:</strong> Jika $6\mid u$ dan $6\mid v$, buktikan $6\mid(u-v)$. <strong>Kunci:</strong> Ada $r,s\in\mathbb Z$ sehingga $u=6r$ dan $v=6s$. Maka $u-v=6(r-s)$; karena $r-s\in\mathbb Z$ dan $6\ne0$, definisi memberi $6\mid(u-v)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya ialah penerapan definisi keterbagian dan rasional, bukan teori faktorisasi atau algoritma pembagian. Bagian ini tidak memakai kontradiksi, induksi, ataupun argumen kasus. Notasi bukti umum dirujuk ke Buku 14, sedangkan logika formal ke Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi definisional di sini melengkapi latihan paritas pada Subbab A dan menyiapkan pembaca untuk menerjemahkan asumsi aljabar menjadi bentuk yang dapat dihitung. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–5.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyatakan $a\mid b$ hanya karena $b=ak$ jika $a=0$; menurut konvensi, syarat $a\ne0$ juga wajib. Pada pecahan, jangan menganggap penyebut hasil otomatis tak nol tanpa menurunkannya dari $b\ne0$ dan $d\ne0$.</p>

  <p><strong>Catatan:</strong> Tuliskan syarat tak nol tepat saat definisi digunakan, bukan hanya di akhir bukti.</p>

  </details>

  <details>
  <summary><h3>C. Kumpulan soal ketaksamaan dan himpunan bagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaksamaan dengan operasi yang mempertahankan urutan dan dapat membuktikan inklusi himpunan dengan mengambil elemen sembarang. Setiap kesimpulan harus mengikuti asumsi yang benar-benar diberikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambah bilangan yang sama pada kedua sisi ketaksamaan.</li>
    <li>Menggunakan perkalian dengan faktor positif tanpa membalik arah.</li>
    <li>Membuktikan inklusi melalui keanggotaan elemen sembarang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$A\subseteq B$ berarti setiap $x\in A$ juga memenuhi $x\in B$. Untuk bilangan real, jika $x<y$ dan $c>0$, maka $cx<cy$; jika faktor negatif, arah ketaksamaan berbalik. Sifat urutan ini menjadi dasar langkah aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk ketaksamaan, catat tanda faktor sebelum mengalikan. 2. Lakukan operasi yang sama pada kedua sisi. 3. Untuk inklusi, pilih $x\in A$ secara sembarang, gunakan definisi $A$, lalu tunjukkan $x\in B$. 4. Akhiri dengan kuantor inklusi yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $x<y$ dan $c>0$, maka $x+c<y+c$. Menambahkan $c$ pada kedua sisi mempertahankan urutan, sehingga klaim terbukti langsung.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa jika $0<a<b$, maka $a^2<b^2$. <strong>Kunci:</strong> Dari $a<b$ dan $a>0$, perkalian oleh $a$ memberi $a^2<ab$. Dari $a<b$ dan $b>0$, perkalian oleh $b$ memberi $ab<b^2$. Transitifitas menghasilkan $a^2<b^2$.</li>
    <li><strong>Latihan 2:</strong> Buktikan $A\cap B\subseteq A$. <strong>Kunci:</strong> Ambil $x\in A\cap B$. Definisi irisan memberi $x\in A$ dan $x\in B$, khususnya $x\in A$. Karena setiap elemen sembarang dari $A\cap B$ berada di $A$, maka $A\cap B\subseteq A$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini membatasi diri pada sifat urutan dasar dan definisi inklusi; tidak membahas pembuktian melalui pembagian kasus atau konstruksi objek baru. Konvensi bahasa bukti mengikuti Buku 14, tanpa memakai kontradiksi Buku 16, induksi Buku 18–19, atau materi logika Rumpun 01–02 sebagai pokok bahasan.</p>

  <h4>Keterkaitan</h4>
  <p>Ketaksamaan menuntut perhatian pada tanda faktor, sedangkan inklusi menuntut perhatian pada arah keanggotaan. Keduanya melatih pembaca menjaga asumsi dan kesimpulan tetap searah. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–5.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah mengalikan ketaksamaan dengan faktor yang tandanya belum diketahui. Tentukan dahulu bahwa faktor positif, atau ubah arah jika faktor negatif; untuk inklusi, jangan membuktikan arah sebaliknya.</p>

  <p><strong>Catatan:</strong> Pada bukti himpunan, elemen yang dipilih harus dinyatakan sembarang.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan bernotasi lengkap langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengurai bukti langsung menjadi asumsi, representasi definisional, transformasi, dan kesimpulan. Pembaca juga dapat memberi alasan singkat pada setiap perubahan aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan variabel dan domainnya sebelum memulai.</li>
    <li>Menghubungkan setiap baris dengan definisi atau sifat yang digunakan.</li>
    <li>Mengakhiri bukti dengan menegaskan klaim, bukan mengulang perhitungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $x\in\mathbb R$, nilai mutlak didefinisikan dengan $|x|=x$ jika $x\ge0$ dan $|x|=-x$ jika $x<0$. Identitas $|x|^2=x^2$ berlaku pada kedua kemungkinan itu. Bukti langsung memakai asumsi yang diberikan untuk mencapai kesimpulan tanpa mengganti arah pernyataan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh pembahasan lengkap: buktikan untuk $x\in\mathbb R$ bahwa $|x|^2=x^2$. Langkah 1: tetapkan $x\in\mathbb R$. Langkah 2: jika $x\ge0$, definisi memberi $|x|=x$, sehingga $|x|^2=x^2$. Langkah 3: jika $x<0$, definisi memberi $|x|=-x$, sehingga $|x|^2=(-x)^2=x^2$. Kedua kondisi definisi mencakup setiap real $x$, jadi identitas berlaku untuk semua $x\in\mathbb R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Pembuktian di atas memperlihatkan bahwa pemakaian definisi nilai mutlak menghasilkan kesimpulan dalam setiap kondisi yang tercantum dalam definisi. Tidak ada kesimpulan yang diasumsikan di awal.</li>
    <li><strong>Latihan 1:</strong> Buktikan bahwa untuk $x\in\mathbb R$, $|x|\ge0$. <strong>Kunci:</strong> Jika $x\ge0$, maka $|x|=x\ge0$. Jika $x<0$, maka $|x|=-x>0$. Jadi pada semua kemungkinan, $|x|\ge0$.</li>
    <li><strong>Latihan 2:</strong> Buktikan bahwa untuk $x\in\mathbb R$, $|{-x}|=|x|$. <strong>Kunci:</strong> Jika $x\ge0$, maka $|x|=x$ dan $-x\le0$, sehingga $|{-x}|=-(-x)=x=|x|$. Jika $x<0$, maka $|x|=-x$ dan $-x>0$, sehingga $|{-x}|=-x=|x|$. Maka kesetaraan berlaku untuk setiap real $x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penguraian kondisi di sini hanya menerapkan definisi nilai mutlak, bukan latihan strategi pembuktian kasus sebagai pokok bahasan. Bab ini tidak mengembangkan kontradiksi, induksi, atau logika formal. Untuk konvensi penulisan bukti umum, pembaca merujuk Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Notasi langkah demi langkah melengkapi latihan A–C: definisi dipilih sesuai objek, lalu alasan tiap transformasi dicatat agar dapat diperiksa. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–5.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menulis $|x|=x$ untuk semua real $x$; hal itu hanya benar saat $x\ge0$. Gunakan definisi lengkap dan pastikan nilai batas $x=0$ tercakup.</p>

  <p><strong>Catatan:</strong> Alasan matematis dapat ringkas, tetapi setiap langkah harus dapat ditelusuri.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi mandiri ketepatan arah implikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan asumsi dari target dan menilai apakah rangkaian langkah membuktikan implikasi yang diminta. Pembaca juga dapat memperbaiki bukti yang memulai dari kesimpulan alih-alih dari anteseden.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menandai anteseden sebagai asumsi dan konsekuen sebagai target.</li>
    <li>Memastikan setiap transformasi berangkat dari informasi yang tersedia.</li>
    <li>Menguji apakah bukti yang ditulis menjawab arah pernyataan semula.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan “jika $P$, maka $Q$” meminta pembaca membuktikan bahwa asumsi $P$ cukup untuk memperoleh $Q$. Pernyataan kebalikannya, “jika $Q$, maka $P$”, memiliki arah berbeda dan tidak otomatis mengikuti. Dalam evaluasi, garis panah $P\Rightarrow Q$ membantu menandai urutan tujuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis $P$ sebagai asumsi dan $Q$ sebagai target. 2. Mulai dengan “Andaikan $P$”. 3. Turunkan pernyataan antara yang beralasan hingga memperoleh $Q$. 4. Periksa apakah ada langkah yang diam-diam mengasumsikan $Q$. 5. Pastikan penutup menyatakan $P\Rightarrow Q$, bukan arah sebaliknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Klaim: jika $x>2$, maka $x+3>5$. Andaikan $x>2$. Menambahkan $3$ pada kedua sisi memberi $x+3>5$. Jadi arah yang dibuktikan tepat dari $x>2$ menuju $x+3>5$.</li>
    <li><strong>Latihan 1:</strong> Evaluasi klaim “jika $n$ kelipatan $4$, maka $n$ genap” dengan bukti langsung. <strong>Kunci:</strong> Andaikan $n$ kelipatan $4$. Maka ada $k\in\mathbb Z$ sehingga $n=4k=2(2k)$. Karena $2k\in\mathbb Z$, definisi genap memberi bahwa $n$ genap. Bukti bergerak dari asumsi ke target.</li>
    <li><strong>Latihan 2:</strong> Nilai apakah langkah “Andaikan $x+1>4$, maka $x>3$” membuktikan klaim jika $x>3$, maka $x+1>4$. <strong>Kunci:</strong> Tidak. Langkah itu dimulai dari konsekuen $x+1>4$ dan memperoleh anteseden $x>3$, jadi arahnya terbalik. Bukti yang tepat mengandaikan $x>3$, lalu menambahkan $1$ pada kedua sisi untuk memperoleh $x+1>4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi ini memusatkan perhatian pada arah pembuktian langsung, bukan pembuktian kontraposisi atau kontradiksi. Tidak ada materi induksi, penyangkal, maupun logika formal yang dikembangkan; notasi umum mengikuti Buku 14 dan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian ini merangkum kebiasaan yang dipakai pada seluruh subbab: tetapkan asumsi, gunakan definisi, lalu capai target yang tepat. Sumber: Hammack, R. (2018), Book of Proof, Bab 4–5.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat membuktikan pernyataan yang tampak serupa tetapi arahnya terbalik. Tandai anteseden dan konsekuen sebelum menulis, lalu pastikan kalimat pertama bukti mengandaikan anteseden.</p>

  <p><strong>Catatan:</strong> Saat mengoreksi bukti, periksa arah sebelum memeriksa kerapian aljabar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Terpadu Pembuktian Kontraposisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca memilih dan menyusun pembuktian kontraposisi pada bilangan, ketaksamaan, dan himpunan. Setiap latihan menekankan negasi kesimpulan yang tepat, penggunaan hipotesis yang sah, dan pemeriksaan langkah akhir.</p>

  <details>
  <summary><h3>A. Kumpulan soal kontraposisi bilangan bulat dan pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah implikasi tentang bilangan bulat menjadi kontraposisinya dan membuktikan sedikitnya dua klaim tentang keterbagian atau paritas dengan definisi yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi kesimpulan berbentuk “tidak genap” adalah “ganjil” untuk bilangan bulat.</li>
    <li>Kuadrat dan pangkat genap dapat dianalisis dengan memisahkan kasus paritas.</li>
    <li>Untuk keterbagian, gunakan definisi sebagai kelipatan bilangan bulat tak nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat $a,b$, notasi $a\mid b$ berarti $a\ne0$ dan terdapat $k\in\mathbb Z$ sehingga $b=ak$. Bilangan bulat $n$ genap jika $n=2k$ untuk suatu $k\in\mathbb Z$, dan ganjil jika $n=2k+1$. Kontraposisi dari “jika $P$, maka $Q$” ialah “jika bukan $Q$, maka bukan $P$”; keduanya setara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis hipotesis $P$ dan kesimpulan $Q$. 2. Bentuk negasi $Q$ secara tepat. 3. Anggap negasi $Q$ berlaku dan turunkan negasi $P$. 4. Gunakan definisi paritas atau keterbagian, bukan pola contoh numerik. 5. Akhiri dengan menyatakan bahwa kontraposisi terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan: jika $n^2$ ganjil, maka $n$ ganjil. Kontraposisi: jika $n$ genap, maka $n^2$ genap. Ambil $n=2k$. Maka $n^2=4k^2=2(2k^2)$, sehingga $n^2$ genap. Jadi kontraposisi, dan karenanya pernyataan, benar.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $3\mid n^2$, maka $3\mid n$. <strong>Kunci:</strong> Kontraposisinya: jika $3\nmid n$, maka $3\nmid n^2$. Sisa pembagian $n$ oleh 3 adalah 1 atau 2. Kuadrat kedua sisa itu bersisa 1 modulo 3, sehingga $n^2$ tidak habis dibagi 3. Maka kontraposisi terbukti.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $n^4$ ganjil, maka $n$ ganjil. <strong>Kunci:</strong> Kontraposisinya: jika $n$ genap, maka $n^4$ genap. Tulis $n=2k$. Maka $n^4=16k^4=2(8k^4)$, jadi genap. Kontraposisi membuktikan klaim.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini membahas kontraposisi, bukan induksi dari Buku 18–19, kontradiksi dari Buku 16, atau teknik konstruktif dan pembagian kasus dari Buku 17. Konvensi simbol dan penulisan bukti umum mengikuti Buku 14; logika dasar mengikuti Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan ini menyiapkan pembaca menggunakan definisi bilangan bulat dalam bukti implikasi dan menjadi dasar perbandingan strategi pada subbab E. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah menganggap “tidak genap” dapat mencakup bilangan bukan bulat; domain di sini adalah bilangan bulat. Kesalahan kedua ialah menyimpulkan $3\mid n$ hanya dari beberapa uji nilai; gunakan sisa pembagian atau definisi keterbagian.</p>

  <p><strong>Catatan:</strong> Periksa bahwa setiap bilangan pembagi yang digunakan memenuhi syarat tidak nol.</p>

  </details>

  <details>
  <summary><h3>B. Kumpulan soal kontraposisi ketaksamaan aljabar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menegasikan kesimpulan berupa ketaksamaan dan membangun kontraposisi dengan aturan urutan bilangan real. Pembaca juga dapat membedakan negasi ketaksamaan ketat dan tidak ketat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi dari $x>c$ ialah $x\le c$, bukan $x<c$.</li>
    <li>Ketaksamaan dapat dijumlahkan jika arah dan syaratnya terjaga.</li>
    <li>Nilai mutlak mengubah batas pada hasil kali menjadi batas pada faktor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $x\in\mathbb R$, $|x|$ adalah jarak $x$ dari nol. Kontraposisi klaim $P\Rightarrow Q$ ialah $\neg Q\Rightarrow\neg P$. Pada bilangan real, $\neg(x>c)$ setara dengan $x\le c$, sedangkan $\neg(x\ge c)$ setara dengan $x<c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan ketaksamaan yang menjadi kesimpulan. 2. Ganti dengan negasinya, termasuk tanda sama dengan bila diperlukan. 3. Anggap negasi hipotesis yang hendak dibuktikan dan gunakan operasi yang mempertahankan urutan. 4. Tunjukkan bahwa asumsi tersebut memaksa negasi kesimpulan. 5. Hindari membagi dengan besaran yang tandanya belum diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika $x+y>2$, maka $x>1$ atau $y>1$. Kontraposisinya: jika $x\le1$ dan $y\le1$, maka $x+y\le2$. Menjumlahkan dua ketaksamaan tersebut memberi hasil itu, sehingga kontraposisi terbukti.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $|xy|\ge2$, maka $|x|\ge1$ atau $|y|\ge2$. <strong>Kunci:</strong> Kontraposisinya: jika $|x|<1$ dan $|y|<2$, maka $|xy|=|x||y|<1\cdot2=2$. Ini meniadakan kemungkinan $|xy|\ge2$, sehingga klaim terbukti.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $x^2+y^2\ge8$, maka $|x|\ge2$ atau $|y|\ge2$. <strong>Kunci:</strong> Kontraposisinya menyatakan bahwa jika $|x|<2$ dan $|y|<2$, maka $x^2<4$ dan $y^2<4$. Jadi $x^2+y^2<8$, sebagaimana diperlukan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus bagian ini adalah kontraposisi ketaksamaan real, bukan pembuktian dengan kontradiksi dari Buku 16 atau pembagian kasus sebagai teknik utama dari Buku 17. Notasi bukti umum mengikuti Buku 14, sedangkan negasi simbolis dasar berada di Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Ketelitian menegasikan tanda ketaksamaan diperlukan pula saat membaca bukti langsung pada subbab E. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah menulis negasi $x>1$ sebagai $x<1$, sehingga kasus $x=1$ hilang. Kesalahan lain ialah menganggap $|xy|=|x||y|$ tanpa menerapkannya pada kedua faktor; gunakan identitas tersebut sebelum membandingkan hasil kali.</p>

  <p><strong>Catatan:</strong> Perhatikan ketat atau tidaknya tanda pada setiap tahap.</p>

  </details>

  <details>
  <summary><h3>C. Kumpulan soal kontraposisi himpunan dan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengungkap negasi pernyataan inklusi melalui unsur saksi dan membuktikan implikasi campuran dengan kontraposisi. Pembaca dapat menulis dengan jelas letak unsur yang memenuhi atau gagal memenuhi keanggotaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$A\subseteq B$ berarti setiap unsur $A$ juga unsur $B$.</li>
    <li>Negasi $A\subseteq B$ menyatakan adanya unsur di $A$ yang tidak berada di $B$.</li>
    <li>Negasi inklusi dapat dipakai untuk membentuk kontraposisi tanpa mengubah arah implikasi secara keliru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan $A,B$, pernyataan $A\subseteq B$ berarti $\forall x\,(x\in A\Rightarrow x\in B)$. Negasinya ialah $\exists x\,(x\in A\land x\notin B)$. Selisih $A\setminus B$ adalah himpunan unsur yang berada di $A$ tetapi tidak di $B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terjemahkan inklusi sebagai pernyataan tentang unsur sembarang. 2. Negasikan kesimpulan dengan mencari unsur yang melanggar inklusi. 3. Gunakan negasi hipotesis sebagai asumsi. 4. Tunjukkan unsur pelanggar itu memaksa kegagalan hipotesis. 5. Nyatakan bahwa kontraposisi selesai dibuktikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Buktikan jika $A\setminus B\subseteq C$, maka $A\subseteq B\cup C$. Kontraposisinya: jika $A\nsubseteq B\cup C$, ada $x\in A$ dengan $x\notin B\cup C$. Maka $x\notin B$ dan $x\notin C$, sehingga $x\in A\setminus B$ tetapi $x\notin C$. Jadi $A\setminus B\nsubseteq C$, membuktikan kontraposisi.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $A\subseteq B$ dan $B\cap C=\varnothing$, maka $A\cap C=\varnothing$. <strong>Kunci:</strong> Kontraposisinya: jika $A\cap C\ne\varnothing$, pilih $x\in A\cap C$. Karena $A\subseteq B$, diperoleh $x\in B$, sedangkan $x\in C$. Jadi $B\cap C\ne\varnothing$, sehingga kontraposisi terbukti.</li>
    <li><strong>Latihan 2:</strong> Untuk fungsi $f:X\to Y$ dan $A\subseteq X$, buktikan jika $f(A)\subseteq C$, maka $A\subseteq f^{-1}(C)$. <strong>Kunci:</strong> Ambil $x\in A$. Karena $f(A)\subseteq C$, maka $f(x)\in C$. Menurut definisi prapeta, $x\in f^{-1}(C)$. Jadi $A\subseteq f^{-1}(C)$. Bukti langsung ini cukup singkat; latihan ini menguji pengenalan struktur sebelum memilih kontraposisi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini memakai definisi keanggotaan dan inklusi, bukan pengembangan logika predikat secara terpisah dari Rumpun 02. Strategi pembuktian tetap kontraposisi; konstruksi himpunan atau pembuktian kasus yang lebih luas berada di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Gagasan unsur yang melanggar inklusi menjadi penghubung antara bahasa himpunan dan negasi implikasi. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap $A\nsubseteq B$ berarti semua unsur $A$ tidak berada di $B$; yang diperlukan hanya satu unsur saksi. Periksa pula bahwa unsur tersebut memenuhi kedua syarat pada selisih himpunan.</p>

  <p><strong>Catatan:</strong> Tulis unsur saksi secara eksplisit ketika menegasikan inklusi.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan bernotasi lengkap langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memberi label pada hipotesis, kesimpulan, dan kontraposisi sebelum menulis bukti. Pembaca dapat menyusun satu bukti lengkap dengan setiap transformasi aljabar dijelaskan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $P\Rightarrow Q$ membantu mengisolasi bentuk yang sedang dibuktikan.</li>
    <li>Negasi kesimpulan harus tepat sebelum digunakan sebagai asumsi.</li>
    <li>Kesimpulan kontraposisi harus diterjemahkan kembali ke klaim semula.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proposisi $P$ dan $Q$, kontraposisi $P\Rightarrow Q$ adalah $\neg Q\Rightarrow\neg P$. Kesetaraan logisnya memungkinkan pembaca membuktikan pernyataan semula melalui bentuk tersebut. Dalam bukti, setiap variabel harus tetap berada pada domain yang dinyatakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis klaim sebagai $P\Rightarrow Q$. 2. Catat kontraposisi $\neg Q\Rightarrow\neg P$. 3. Mulai bukti dengan “Andaikan $\neg Q$”. 4. Turunkan $\neg P$ menggunakan definisi dan aljabar. 5. Tutup dengan menyatakan kontraposisi terbukti, maka implikasi semula benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Untuk $n\in\mathbb Z$, buktikan jika $4\nmid(n^2-1)$, maka $n$ genap. Tetapkan $P$ sebagai $4\nmid(n^2-1)$ dan $Q$ sebagai “$n$ genap”. Kontraposisinya: jika $n$ ganjil, maka $4\mid(n^2-1)$. Andaikan $n$ ganjil. Ada $k\in\mathbb Z$ sehingga $n=2k+1$. Maka $n^2-1=(2k+1)^2-1=4k^2+4k=4k(k+1)$. Karena $k(k+1)\in\mathbb Z$, definisi keterbagian memberi $4\mid(n^2-1)$. Kontraposisi terbukti; jadi klaim awal benar.</li>
    <li><strong>Latihan 1:</strong> Buktikan jika $n^2$ tidak habis dibagi 4, maka $n$ ganjil. <strong>Kunci:</strong> Kontraposisinya: jika $n$ genap, maka $4\mid n^2$. Tulis $n=2k$; maka $n^2=4k^2$, sehingga $4\mid n^2$. Ini membuktikan kontraposisi.</li>
    <li><strong>Latihan 2:</strong> Buktikan jika $A\cap B=\varnothing$, maka $A\subseteq B^c$, dengan komplemen relatif terhadap semesta $U$. <strong>Kunci:</strong> Kontraposisinya: jika $A\nsubseteq B^c$, ada $x\in A$ dengan $x\notin B^c$. Karena $x\in U$, diperoleh $x\in B$. Maka $x\in A\cap B$, sehingga irisan tidak kosong. Kontraposisi terbukti.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini mengulas notasi dan alur bukti kontraposisi saja. Teori bahasa bukti umum dirujuk ke Buku 14, kontradiksi ke Buku 16, dan induksi ke Buku 18–19; tidak ada pembuktian induktif di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah bernomor menjadi pola yang dapat diterapkan pada soal bilangan, aljabar, dan himpunan di subbab sebelumnya. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyebut negasi kesimpulan sebagai negasi hipotesis; urutan kontraposisi ialah $\neg Q\Rightarrow\neg P$. Jangan pula berhenti setelah memperoleh hasil antara: tunjukkan secara eksplisit bahwa hasil itu adalah $\neg P$.</p>

  <p><strong>Catatan:</strong> Pemakaian $4\mid b$ pada contoh memenuhi konvensi karena pembaginya tidak nol.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan efisiensi langsung lawan kontraposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan panjang dan kejelasan bukti langsung dengan kontraposisi untuk klaim yang sama. Pembaca dapat memilih strategi berdasarkan bentuk hipotesis, kesimpulan, dan definisi yang tersedia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti langsung biasanya efisien jika hipotesis segera memberi bentuk yang dapat disubstitusikan.</li>
    <li>Kontraposisi sering membantu bila negasi kesimpulan memberi asumsi yang lebih mudah diolah.</li>
    <li>Efisiensi dinilai dari kejelasan alasan, bukan sekadar jumlah baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti langsung untuk $P\Rightarrow Q$ berangkat dari $P$ dan menurunkan $Q$. Bukti kontraposisi berangkat dari $\neg Q$ dan menurunkan $\neg P$. Kedua strategi membuktikan implikasi yang sama, tetapi dapat berbeda dalam kemudahan penggunaan definisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan klaim $P\Rightarrow Q$. 2. Buat kerangka bukti langsung dan kontraposisi. 3. Catat definisi yang langsung dapat dipakai pada masing-masing kerangka. 4. Pilih jalur dengan langkah paling transparan. 5. Pastikan kesimpulan akhir kembali tepat pada klaim awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Bandingkan bukti klaim: untuk $n\in\mathbb Z$, jika $n^2+1$ genap, maka $n$ ganjil. Langsung: karena $n^2+1$ genap, $n^2=(n^2+1)-1$ ganjil. Jika $n$ genap, kuadratnya genap; jadi dari $n^2$ ganjil diperoleh $n$ tidak genap, yakni ganjil. Kontraposisi: jika $n$ genap, tulis $n=2k$. Maka $n^2+1=4k^2+1$ ganjil. Kedua bukti benar; jalur langsung lebih ringkas karena paritas $n^2$ segera terbaca.</li>
    <li><strong>Latihan 1:</strong> Untuk $x,y\in\mathbb R$, bandingkan bukti “jika $x<0$ dan $y<0$, maka $xy>0$”. <strong>Kunci:</strong> Langsung: hasil kali dua bilangan negatif positif. Kontraposisi: jika $xy\le0$, maka tidak mungkin sekaligus $x<0$ dan $y<0$, sebab hasil kali keduanya akan positif. Keduanya sah; bukti langsung lebih efisien karena aturan tanda langsung memberi kesimpulan.</li>
    <li><strong>Latihan 2:</strong> Bandingkan strategi untuk “jika $n$ ganjil, maka $n^2+2n$ ganjil”, dengan $n\in\mathbb Z$. <strong>Kunci:</strong> Langsung: $n^2$ ganjil dan $2n$ genap, sehingga jumlahnya ganjil. Kontraposisi: jika $n^2+2n$ genap, karena $2n$ genap maka $n^2$ genap, sehingga $n$ genap. Kedua jalur benar; langsung biasanya lebih singkat karena paritas setiap suku langsung tersedia.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan terbatas pada bukti langsung dan kontraposisi, sesuai fokus bab. Metode kontradiksi dari Buku 16 dan pembuktian induksi dari Buku 18–19 tidak dipakai sebagai pilihan ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Penilaian strategi merangkum latihan terdahulu: pembaca memilih bentuk yang paling mudah mengaktifkan definisi tanpa mengubah klaim. Sumber: Velleman, D. J. (2019), How to Prove It, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah menganggap kontraposisi selalu lebih singkat; periksa kedua arah sebelum memilih. Kesalahan kedua ialah membandingkan bukti yang menyimpulkan pernyataan berbeda; pastikan keduanya berawal dari implikasi yang sama.</p>

  <p><strong>Catatan:</strong> Pilihan strategi dapat berubah ketika bentuk hipotesis atau kesimpulannya berubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Soal Cerita Pernyataan Bersyarat</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca mengubah aturan dalam cerita menjadi pernyataan bersyarat dan membuktikannya melalui deduksi langsung atau kontraposisi. Setiap kesimpulan harus sesuai dengan premis, domain, satuan, dan kebutuhan tindakan dalam konteksnya.</p>

  <details>
  <summary><h3>A. Menerjemahkan aturan cerita ke bentuk jika $p$ maka $q$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi syarat dan akibat suatu aturan cerita, lalu menuliskannya sebagai “jika $p$, maka $q$”. Pembaca juga dapat membedakan aturan itu dari kebalikannya yang belum tentu berlaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan kondisi yang harus dipenuhi sebelum akibat dijanjikan.</li>
    <li>Merumuskan $p$ dan $q$ sebagai pernyataan yang jelas.</li>
    <li>Menghindari pertukaran syarat dan akibat saat menerjemahkan aturan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan bersyarat “jika $p$, maka $q$” menyatakan bahwa setiap keadaan yang memenuhi syarat $p$ juga memenuhi akibat $q$. Dalam cerita, $p$ adalah kondisi pemicu aturan dan $q$ adalah hasil atau kewajiban yang disebutkan. Misalnya, aturan “pesanan yang tiba setelah pukul 18.00 dikenai biaya tambahan” dapat ditulis: jika sebuah pesanan tiba setelah pukul 18.00, maka pesanan itu dikenai biaya tambahan. Aturan tersebut tidak dengan sendirinya menyatakan bahwa semua pesanan berbiaya tambahan tiba setelah pukul 18.00.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai bagian cerita yang menyebut kondisi. 2. Tandai akibat yang dinyatakan mengikuti kondisi itu. 3. Definisikan $p$ dan $q$ tanpa mengubah maknanya. 4. Tulis “jika $p$, maka $q$” dan periksa kembali urutan kedua bagian. Bila cerita memakai kata “hanya jika”, perhatikan bahwa frasa itu menunjuk syarat yang diperlukan, bukan otomatis kondisi pemicu yang cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Aturan klinik menyatakan bahwa jika berkas pendaftaran lengkap, loket dapat menerbitkan nomor antrean. Tetapkan $p$: “berkas pendaftaran lengkap” dan $q$: “loket dapat menerbitkan nomor antrean”. Bentuknya ialah jika $p$, maka $q$. Ini tidak memastikan nomor antrean hanya dapat diterbitkan melalui kondisi tersebut, kecuali aturan tambahan menyatakannya.</li>
    <li><strong>Latihan 1:</strong> “Jika suhu penyimpanan melebihi batas, alarm berbunyi.” Tuliskan $p$ dan $q$. <strong>Kunci:</strong> $p$: suhu penyimpanan melebihi batas; $q$: alarm berbunyi. Aturannya: jika suhu penyimpanan melebihi batas, maka alarm berbunyi.</li>
    <li><strong>Latihan 2:</strong> “Jika formulir ditandatangani, permohonan masuk tahap pemeriksaan.” Nyatakan aturan dan jelaskan apakah tanda tangan pasti satu-satunya jalan ke tahap itu. <strong>Kunci:</strong> Jika formulir ditandatangani, maka permohonan masuk tahap pemeriksaan. Aturan itu tidak menyatakan bahwa tanda tangan adalah satu-satunya jalan ke tahap pemeriksaan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas penerjemahan aturan bersyarat dalam cerita. Notasi dan bahasa umum pembuktian mengacu pada Buku 14; pembahasan logika proposisional dan predikat berada dalam Rumpun 01–02. Pembuktian kontradiksi, penyangkal, kasus, konstruktif, dan induksi tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Rumusan $p$ dan $q$ menjadi titik awal strategi pada subbab B dan susunan deduksi pada subbab C. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang menukar kondisi dan akibat, atau menganggap akibat membuktikan kondisi. Perbaikannya ialah menandai dahulu pemicu aturan dan tidak menyimpulkan kebalikannya tanpa premis tambahan.</p>

  <p><strong>Catatan:</strong> Pertahankan kata pembatas dalam cerita, seperti “dapat”, “selalu”, atau “paling lambat”, ketika menulis $p$ dan $q$.</p>

  </details>

  <details>
  <summary><h3>B. Memilih strategi langsung atau kontraposisi pada masalah nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih bukti langsung ketika kondisi cerita mudah digunakan untuk memperoleh akibat. Pembaca dapat memilih kontraposisi ketika informasi yang tersedia lebih mudah menunjukkan bahwa akibat tidak terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencocokkan bentuk premis yang tersedia dengan tujuan pembuktian.</li>
    <li>Menyusun rantai deduksi langsung dari syarat menuju akibat.</li>
    <li>Menggunakan negasi akibat sebagai titik awal kontraposisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan aturan “jika $p$, maka $q$”, bukti langsung berangkat dari asumsi $p$ dan menurunkan $q$. Kontraposisi membuktikan pernyataan “jika bukan $q$, maka bukan $p$”. Kedua bentuk itu setara sebagai cara membuktikan aturan yang sama. Dalam masalah nyata, pilihan strategi bergantung pada data yang tersedia dan hubungan yang dapat dipakai, bukan pada panjang cerita.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis dengan tepat syarat $p$ dan akibat $q$. 2. Periksa informasi yang diberikan: apakah informasi itu menggambarkan $p$, atau justru ketiadaan $q$? 3. Jika asumsi $p$ memberi langkah-langkah yang jelas menuju $q$, pilih bukti langsung. 4. Jika lebih mudah menunjukkan bahwa bukan $q$ memaksa bukan $p$, buktikan kontraposisi. 5. Nyatakan kesimpulan kembali dalam bentuk aturan semula.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Kebijakan menyatakan bahwa jika dokumen memiliki cap resmi, dokumen dapat diproses. Catatan pemeriksaan menyebut sebuah dokumen tidak dapat diproses karena tidak memiliki nomor registrasi, dan kebijakan tambahan menyatakan bahwa setiap dokumen bercap resmi memiliki nomor registrasi. Untuk membuktikan dokumen itu tidak bercap resmi, gunakan kontraposisi dari aturan tambahan: jika dokumen tidak memiliki nomor registrasi, maka dokumen tidak memiliki cap resmi. Kesimpulan mengikuti kondisi catatan.</li>
    <li><strong>Latihan 1:</strong> Setiap kotak berlabel “mudah pecah” dibungkus lapisan pelindung. Kotak A berlabel demikian. Pilih strategi untuk menyimpulkan keadaan bungkus. <strong>Kunci:</strong> Bukti langsung: Kotak A berlabel “mudah pecah”; setiap kotak dengan label itu dibungkus lapisan pelindung; jadi Kotak A dibungkus lapisan pelindung.</li>
    <li><strong>Latihan 2:</strong> Jika mesin lolos pemeriksaan, mesin boleh dioperasikan. Sebuah mesin tidak boleh dioperasikan. Apa yang dapat disimpulkan? <strong>Kunci:</strong> Dengan kontraposisi, jika mesin tidak boleh dioperasikan, maka mesin tidak lolos pemeriksaan. Maka mesin tersebut tidak lolos pemeriksaan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Strategi dibatasi pada pembuktian langsung dan kontraposisi untuk aturan cerita. Bentuk umum penulisan bukti berada dalam Buku 14. Subbab ini tidak memakai kontradiksi dari Buku 16, strategi penyangkal, kasus, atau konstruktif dari Buku 17, maupun induksi dari Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan strategi bergantung pada terjemahan aturan di subbab A, sementara hasilnya perlu ditulis runtut seperti pada subbab C. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menganggap “jika $p$, maka $q$” sama dengan “jika bukan $q$, maka bukan $p$” tanpa memahami bahwa bentuk kedua adalah kontraposisi, bukan kebalikan. Periksa bahwa negasi dikenakan pada kedua bagian dan urutannya bertukar.</p>

  <p><strong>Catatan:</strong> Tulis alasan pemilihan strategi agar pembaca dapat melihat hubungan antara data cerita dan langkah bukti.</p>

  </details>

  <details>
  <summary><h3>C. Menulis langkah deduksi terstruktur dari premis cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menata premis cerita sebagai urutan langkah yang masing-masing memiliki alasan. Pembaca dapat mencapai kesimpulan yang diminta tanpa menyisipkan anggapan yang tidak diberikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan fakta kasus dari aturan umum dalam cerita.</li>
    <li>Menghubungkan fakta dengan aturan melalui deduksi langsung.</li>
    <li>Menyebutkan alasan untuk setiap kesimpulan antara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premis adalah pernyataan yang diberikan atau aturan yang sah digunakan dalam masalah. Deduksi terstruktur ialah rangkaian langkah yang tiap kesimpulannya mengikuti premis sebelumnya atau aturan yang dinyatakan. Bentuk dasarnya: jika $p$ maka $q$; fakta menunjukkan $p$; maka $q$. Untuk cerita dengan beberapa aturan, hasil satu langkah dapat menjadi syarat pada langkah berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat aturan bersyarat dan fakta kasus secara terpisah. 2. Cocokkan fakta dengan syarat suatu aturan. 3. Tulis akibat aturan sebagai kesimpulan antara. 4. Gunakan kesimpulan antara hanya jika cocok dengan syarat aturan berikutnya. 5. Akhiri dengan jawaban yang diminta dan sebutkan rantai alasan secara ringkas. Jangan menghilangkan syarat tambahan dalam aturan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Perpustakaan menetapkan: jika buku dikembalikan lebih dari tujuh hari setelah tanggal jatuh tempo, maka akun peminjam ditahan sementara. Jika akun ditahan sementara, peminjaman baru tidak dapat dilakukan. Catatan menunjukkan buku R dikembalikan sepuluh hari setelah jatuh tempo. Karena sepuluh hari lebih dari tujuh hari, aturan pertama memberi kesimpulan bahwa akun peminjam R ditahan sementara. Aturan kedua lalu memberi kesimpulan bahwa peminjaman baru oleh R tidak dapat dilakukan.</li>
    <li><strong>Latihan 1:</strong> Jika paket lolos pemindaian, paket diberi label hijau. Paket K lolos pemindaian. Simpulkan hasilnya dengan alasan. <strong>Kunci:</strong> Paket K lolos pemindaian. Menurut aturan, setiap paket yang lolos pemindaian diberi label hijau. Jadi Paket K diberi label hijau.</li>
    <li><strong>Latihan 2:</strong> Jika laporan disetujui, laporan dikirim. Jika laporan dikirim, penerima mendapat salinan. Laporan N disetujui. Apa kesimpulannya? <strong>Kunci:</strong> Laporan N disetujui, maka menurut aturan pertama laporan N dikirim. Karena laporan N dikirim, menurut aturan kedua penerima mendapat salinan laporan N.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas urutan deduksi dari premis cerita, bukan teori umum tentang bahasa bukti yang menjadi cakupan Buku 14. Tidak digunakan pembuktian kontradiksi, kasus, penyangkal, konstruktif, atau induksi. Analisis logika formal yang lebih luas berada dalam Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Deduksi terstruktur menerapkan bentuk bersyarat dari subbab A dan strategi langsung yang dibahas pada subbab B. Pemastian konteks dan penyajian hasil dilanjutkan pada subbab D dan E. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat melompat dari fakta ke kesimpulan akhir tanpa menjelaskan aturan perantara. Tuliskan setiap kesimpulan antara beserta aturan yang membenarkannya, dan jangan menyimpulkan akibat dari syarat yang belum diketahui.</p>

  <p><strong>Catatan:</strong> Rangkaian yang singkat tetap terstruktur jika setiap perpindahan dari premis ke kesimpulan dapat dilacak.</p>

  </details>

  <details>
  <summary><h3>D. Memverifikasi batasan domain dan satuan dalam konteks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa apakah objek yang dibicarakan termasuk domain aturan dan apakah besaran dalam premis memakai satuan yang sesuai. Pembaca dapat mencegah deduksi yang bentuknya tampak benar tetapi tidak cocok dengan konteks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan jenis objek dan batas domain yang dinyatakan.</li>
    <li>Memastikan satuan pada fakta cocok dengan satuan pada syarat.</li>
    <li>Memeriksa nilai batas, ketaksamaan, dan konversi satuan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain adalah kumpulan objek yang menjadi cakupan suatu aturan. Aturan tentang kendaraan tertentu tidak otomatis berlaku bagi setiap objek yang kebetulan disebut dalam cerita. Satuan menyatakan cara mengukur besaran, seperti menit atau meter. Jika aturan memakai ambang $t&gt;30$ menit, fakta harus dibandingkan dalam satuan menit dan dengan tanda ketaksamaan yang sama maknanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi objek pada fakta dan objek yang dicakup aturan. 2. Pastikan keduanya sejenis dan memenuhi batas domain. 3. Samakan satuan sebelum membandingkan nilai. 4. Periksa apakah kondisi memakai $&gt;$, $&gt;=$, $&lt;$, atau $&lt;=$; nilai tepat pada batas tidak boleh diperlakukan sembarangan. 5. Baru gunakan aturan untuk menarik akibat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Aturan pusat kebugaran menyatakan bahwa jika anggota berusia sekurang-kurangnya 16 tahun, ia boleh memakai ruang latihan beban. Anggota yang dibahas berusia 15 tahun 8 bulan. Karena usia itu kurang dari 16 tahun, syarat aturan belum terpenuhi. Aturan tersebut tidak memberikan dasar untuk menyimpulkan bahwa anggota itu boleh memakai ruang tersebut; aturan itu juga tidak menyatakan larangan bagi yang belum memenuhi syarat.</li>
    <li><strong>Latihan 1:</strong> Jika durasi layanan melebihi 2 jam, biaya tambahan dikenakan. Layanan berlangsung 130 menit. Apakah aturan terpicu? <strong>Kunci:</strong> $130$ menit sama dengan $2$ jam $10$ menit, yaitu lebih dari $2$ jam. Syarat terpenuhi, sehingga biaya tambahan dikenakan.</li>
    <li><strong>Latihan 2:</strong> Jika panjang papan sekurang-kurangnya 1,5 meter, papan masuk kategori panjang. Sebuah papan panjangnya 145 cm. Apakah aturan memberi kategori panjang? <strong>Kunci:</strong> $145$ cm sama dengan $1,45$ meter, kurang dari $1,5$ meter. Syarat tidak terpenuhi, sehingga aturan tidak memberi kesimpulan bahwa papan masuk kategori panjang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus subbab ini ialah pemeriksaan konteks sebelum memakai bukti langsung atau kontraposisi. Pembahasan tidak mencakup teori pengukuran secara luas, notasi bukti umum Buku 14, kontradiksi Buku 16, strategi Buku 17, induksi Buku 18–19, atau logika formal Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan domain dan satuan memastikan premis yang digunakan dalam deduksi subbab C benar-benar berlaku. Hasil yang sudah terverifikasi dapat disampaikan secara operasional pada subbab E. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah membandingkan angka dengan satuan berbeda atau mengabaikan kata “sekurang-kurangnya”. Samakan satuan dan baca batas sebagai bagian dari kondisi, termasuk apakah nilai batas itu sendiri memenuhi syarat.</p>

  <p><strong>Catatan:</strong> Bila cerita tidak menjelaskan cakupan aturan, nyatakan keterbatasan itu alih-alih memperluas domain dengan dugaan.</p>

  </details>

  <details>
  <summary><h3>E. Menarik kesimpulan operasional yang mudah dipahami pembaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah hasil pembuktian menjadi kesimpulan yang menyebut pihak, tindakan, atau keadaan yang relevan. Pembaca juga dapat membedakan apa yang dipastikan oleh aturan dari hal yang masih belum diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan kesimpulan logis dengan objek yang dibicarakan.</li>
    <li>Menyatakan tindakan atau akibat tanpa menambah klaim.</li>
    <li>Menggunakan bahasa yang sesuai bagi pembaca nonteknis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan operasional ialah pernyataan akhir yang menerangkan arti hasil deduksi bagi keputusan atau tindakan dalam cerita. Jika bukti menetapkan $q$ untuk objek tertentu, kesimpulan sebaiknya menyebut objek itu dan akibat $q$ secara langsung. Kesimpulan operasional tidak boleh lebih kuat daripada premis: dari aturan “dapat mengajukan ulang” tidak dapat disimpulkan “pasti disetujui”.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kesimpulan matematis atau logis sudah diturunkan dari premis. 2. Ganti simbol dengan nama objek dan istilah cerita yang jelas. 3. Sebutkan tindakan yang memang diizinkan atau diwajibkan oleh akibat aturan. 4. Tambahkan batasan bila kesimpulan hanya berlaku pada kondisi tertentu. 5. Hindari kata seperti “pasti berhasil” jika premis hanya menjanjikan kesempatan atau kelayakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Aturan beasiswa menyatakan bahwa jika pemohon mengirim formulir koreksi sebelum tenggat, permohonannya dapat ditinjau kembali. Berkas Nia menunjukkan formulir koreksi diterima sehari sebelum tenggat. Dengan asumsi catatan itu merujuk pada formulir yang dimaksud, syarat terpenuhi dan permohonan Nia dapat ditinjau kembali. Kesimpulan operasionalnya: petugas dapat memasukkan permohonan Nia ke proses peninjauan ulang; bukti ini tidak menyatakan bahwa beasiswa pasti diberikan.</li>
    <li><strong>Latihan 1:</strong> Jika tiket masih berlaku, pemegangnya dapat memasuki pameran. Tiket Raka masih berlaku. Tulis kesimpulan operasional yang tepat. <strong>Kunci:</strong> Karena tiket Raka masih berlaku, Raka dapat memasuki pameran. Kesimpulan ini tidak menyatakan bahwa ia pasti sudah masuk.</li>
    <li><strong>Latihan 2:</strong> Jika berkas memenuhi format, sistem menerima unggahan. Berkas Sari tidak memenuhi format. Apa kesimpulan yang dapat dipastikan dari aturan itu? <strong>Kunci:</strong> Tidak ada kesimpulan pasti tentang apakah sistem menerima atau menolak unggahan Sari. Aturan hanya menyatakan akibat ketika berkas memenuhi format, sedangkan kondisi yang disebutkan adalah kebalikannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyajian hasil pembuktian bersyarat dalam bahasa konteks, bukan penilaian kebijakan atau rekomendasi di luar premis. Bahasa dan notasi bukti umum berada dalam Buku 14; cakupan ini tidak menggantikan Buku 16–19 atau materi logika Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Kesimpulan operasional merangkum deduksi pada subbab C dan harus mempertahankan batas konteks yang diperiksa pada subbab D. Strategi pembuktiannya tetap mengikuti subbab B. Sumber: Solow, D. (2014), How to Read and Do Proofs, Bab 2–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca dapat mengubah “dapat” menjadi “pasti”, atau menganggap tidak terpenuhinya syarat sebagai bukti bahwa akibat tidak terjadi. Pertahankan kekuatan kata dalam aturan dan nyatakan “belum dapat disimpulkan” ketika premis tidak menentukan hasil.</p>

  <p><strong>Catatan:</strong> Kesimpulan yang mudah dipahami tetap harus setia pada apa yang benar-benar dibuktikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Kajian Kasus Menyeluruh: Klaim Rata-Rata Nilai</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan rata-rata nilai sebagai jumlah nilai dibagi banyaknya komponen, lalu mengkaji klaim tentang batas bawah dan batas atasnya. Pembaca akan menyusun bukti langsung, menggunakan kontraposisi, memeriksa keadaan kesamaan, dan merangkum hasil dalam laporan evaluasi.</p>

  <details>
  <summary><h3>A. Memodelkan klaim rata-rata nilai secara matematis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan rata-rata sekumpulan nilai dengan notasi yang konsisten dan mengubah klaim verbal menjadi pertidaksamaan. Pembaca juga dapat mengidentifikasi syarat pada banyaknya nilai dan rentang nilai agar modelnya bermakna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mewakili nilai sebagai variabel dan banyaknya komponen sebagai bilangan bulat positif.</li>
    <li>Membedakan jumlah nilai dari rata-rata nilai.</li>
    <li>Mengubah klaim tentang rata-rata menjadi klaim tentang jumlah melalui perkalian dengan bilangan positif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan terdapat $n$ nilai riil $x_1,x_2,\ldots,x_n$, dengan $n\ge 1$. Rata-ratanya adalah $\bar{x}=(x_1+\cdots+x_n)/n$. Karena $n>0$, pernyataan $\bar{x}\ge t$ setara dengan $x_1+\cdots+x_n\ge nt$. Jika nilai berasal dari skala dengan batas $0$ dan $100$, model dapat memuat syarat $0\le x_i\le100$ untuk setiap $i$; syarat ini tidak otomatis mengikuti definisi rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan arti setiap $x_i$ dan tentukan $n$. 2. Tulis $\bar{x}=\sum_{i=1}^{n}x_i/n$. 3. Terjemahkan ambang $t$ sebagai $\bar{x}\ge t$ atau $\bar{x}\le t$. 4. Kalikan kedua sisi dengan $n$ yang positif sehingga arah pertidaksamaan tetap. 5. Catat asumsi rentang nilai secara terpisah agar tidak tercampur dengan definisi rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Empat komponen nilai adalah $72, 81, 66, 91$. Model rata-ratanya $\bar{x}=(72+81+66+91)/4=310/4=77{,}5$. Klaim rata-rata setidaknya $75$ setara dengan jumlah setidaknya $4\cdot75=300$; jumlah $310$ memenuhi klaim.</li>
    <li><strong>Latihan 1:</strong> Tulis model rata-rata untuk enam nilai $y_1,\ldots,y_6$ dan ubah klaim rata-rata paling banyak $68$ menjadi klaim jumlah. <strong>Kunci:</strong> $\bar{y}=(\sum_{i=1}^{6}y_i)/6$. Karena $6>0$, $\bar{y}\le68$ setara dengan $\sum_{i=1}^{6}y_i\le408$.</li>
    <li><strong>Latihan 2:</strong> Tiga nilai memiliki rata-rata $84$. Berapa jumlah ketiganya? <strong>Kunci:</strong> Dengan $\bar{z}=(z_1+z_2+z_3)/3=84$, diperoleh $z_1+z_2+z_3=252$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menetapkan model kuantitatif dan kesetaraan aljabar dasar. Pembaca tidak diminta membangun teori notasi bukti, logika predikat, kasus, kontradiksi, ataupun induksi; hal-hal tersebut berada dalam Buku 14, 16–19, dan Rumpun 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Model pada subbab ini menjadi bahasa bersama bagi bukti langsung pada B dan kontraposisi pada C. Pemisahan definisi, asumsi, dan klaim juga membantu pembaca menyajikan argumen dengan jelas. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah membagi jumlah dengan banyaknya nilai yang keliru; pembaca perlu menghitung komponen yang benar-benar masuk ke rata-rata. Kesalahan kedua ialah mengalikan pertidaksamaan tanpa memeriksa tanda pengali; di sini arah tetap karena $n$ positif.</p>

  <p><strong>Catatan:</strong> Gunakan simbol yang sama untuk nilai yang sama sepanjang satu argumen.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan klaim syarat nilai minimum melalui bukti langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan secara langsung bahwa jika setiap nilai memenuhi batas minimum yang sama, rata-ratanya juga memenuhi batas tersebut. Pembaca juga dapat menunjuk tepat pada asumsi yang digunakan di setiap langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah batas tiap komponen menjadi batas jumlah seluruh komponen.</li>
    <li>Menggunakan fakta bahwa penjumlahan mempertahankan pertidaksamaan.</li>
    <li>Membagi dengan banyaknya nilai yang positif untuk memperoleh batas rata-rata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n\ge1$, misalkan $x_1,\ldots,x_n$ adalah nilai riil dan $m$ batas minimum. Klaim yang dibuktikan ialah: jika $x_i\ge m$ untuk setiap indeks $i=1,\ldots,n$, maka $\bar{x}\ge m$, dengan $\bar{x}=(\sum_{i=1}^{n}x_i)/n$. Ini adalah implikasi; syaratnya berlaku pada setiap nilai, bukan hanya pada nilai rata-rata atau sebagian komponennya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis asumsi $x_i\ge m$ untuk setiap $i$. 2. Jumlahkan seluruh pertidaksamaan itu: $\sum_{i=1}^{n}x_i\ge\sum_{i=1}^{n}m=nm$. 3. Karena $n>0$, bagi kedua sisi dengan $n$: $(\sum_{i=1}^{n}x_i)/n\ge m$. 4. Kenali ruas kiri sebagai $\bar{x}$, sehingga kesimpulannya $\bar{x}\ge m$. Langkah ini membuktikan klaim langsung dari asumsi, tanpa menyisipkan syarat yang tidak diberikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Lima tugas masing-masing bernilai sekurang-kurangnya $60$. Misalkan nilainya $x_1,\ldots,x_5$ dan setiap $x_i\ge60$. Maka $\sum_{i=1}^{5}x_i\ge5\cdot60=300$. Dengan membagi $5$, diperoleh $\bar{x}\ge60$. Jadi rata-rata lima nilai itu tidak mungkin kurang dari $60$.</li>
    <li><strong>Latihan 1:</strong> Untuk delapan nilai, setiap nilai sekurang-kurangnya $12$. Buktikan rata-ratanya sekurang-kurangnya $12$. <strong>Kunci:</strong> Dari $x_i\ge12$ untuk semua $i$, diperoleh $\sum_{i=1}^{8}x_i\ge8\cdot12=96$. Maka $\bar{x}=(\sum x_i)/8\ge96/8=12$.</li>
    <li><strong>Latihan 2:</strong> Empat nilai masing-masing paling sedikit $7{,}5$. Tentukan batas bawah rata-ratanya. <strong>Kunci:</strong> Jika $y_i\ge7{,}5$ untuk $i=1,\ldots,4$, maka $\sum y_i\ge4(7{,}5)=30$. Jadi $\bar{y}=\sum y_i/4\ge30/4=7{,}5$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan satu rantai pertidaksamaan sebagai bukti langsung. Pembaca tidak sedang membuktikan klaim dengan kontradiksi, memeriksa seluruh kemungkinan kasus, atau membahas konstruksi nilai; ruang lingkup tersebut tidak dikembangkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Model rata-rata dari A menyediakan notasi dan rumus yang diperlukan. Hasil batas bawah ini dapat dipasangkan dengan hasil batas atas pada C untuk menilai nilai rata-rata di antara dua ambang. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan jumlah sekurang-kurangnya $m$, padahal jumlahnya sekurang-kurangnya $nm$. Perbaikannya: jumlahkan batas $m$ sebanyak $n$ kali, baru bagi hasilnya dengan $n$.</p>

  <p><strong>Catatan:</strong> Frasa “setiap nilai” harus diterjemahkan sebagai syarat untuk seluruh indeks.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan klaim batas atas melalui kontraposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kontraposisi dari klaim tentang rata-rata dan membuktikannya melalui batas pada setiap komponen. Pembaca juga dapat membedakan kesimpulan bahwa ada satu nilai yang melampaui ambang dari kesimpulan yang lebih kuat dan tidak didukung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan klaim “rata-rata melampaui ambang berarti ada nilai yang melampaui ambang”.</li>
    <li>Menggunakan negasi “tidak ada nilai yang melampaui” sebagai batas untuk semua nilai.</li>
    <li>Menyimpulkan batas rata-rata dari batas jumlah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan riil $x_1,\ldots,x_n$ dengan $n\ge1$ dan ambang $U$, klaimnya ialah $\bar{x}>U\Rightarrow$ terdapat indeks $j$ dengan $x_j>U$. Kontraposisinya adalah: jika tidak ada indeks dengan $x_j>U$, maka $\bar{x}\le U$. Karena setiap nilai riil memenuhi tepat satu dari $x_j\le U$ atau $x_j>U$, “tidak ada yang lebih besar” berarti $x_i\le U$ untuk semua $i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari kontraposisi: andaikan $x_i\le U$ untuk setiap $i$. 2. Jumlahkan batas tersebut, sehingga $\sum_{i=1}^{n}x_i\le nU$. 3. Bagi dengan $n>0$ dan dapatkan $\bar{x}\le U$. 4. Dengan demikian, implikasi awal terbukti melalui kontraposisinya: jika rata-rata lebih besar dari $U$, setidaknya satu nilai harus lebih besar dari $U$. Bukti ini tidak menyatakan bahwa semua nilai melampaui ambang.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Jika rata-rata empat kuis lebih dari $80$, maka setidaknya satu nilai kuis lebih dari $80$. Buktikan dengan kontraposisi. Andaikan keempat nilai paling banyak $80$. Jumlahnya paling banyak $4\cdot80=320$, sehingga rata-ratanya paling banyak $320/4=80$. Jadi rata-rata tidak mungkin lebih dari $80$ dalam keadaan itu, dan implikasi yang diminta terbukti.</li>
    <li><strong>Latihan 1:</strong> Buktikan: jika rata-rata enam nilai lebih dari $25$, ada nilai yang lebih dari $25$. <strong>Kunci:</strong> Kontraposisinya: jika semua $x_i\le25$, jumlahnya $\le6\cdot25=150$. Maka $\bar{x}\le150/6=25$. Jadi jika rata-rata $>25$, tidak mungkin semua nilai $\le25$; ada setidaknya satu nilai $>25$.</li>
    <li><strong>Latihan 2:</strong> Buktikan: jika rata-rata dua nilai lebih dari $9$, salah satunya lebih dari $9$. <strong>Kunci:</strong> Jika keduanya $\le9$, jumlahnya $\le18$ dan rata-ratanya $\le18/2=9$. Kontraposisinya benar, sehingga klaim awal benar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus subbab ini ialah kontraposisi untuk klaim rata-rata, bukan pembuktian dengan kontradiksi ataupun daftar kasus. Pembaca tidak perlu membahas logika predikat umum; yang diperlukan hanya bentuk implikasi dan negasi klaim yang dinyatakan pada model ini.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan rumus rata-rata, sedangkan B memperlihatkan arah dari batas tiap nilai menuju batas rata-rata. Di sini arah penalaran dibalik: batas semua nilai membatasi rata-rata, lalu kontraposisi menghasilkan klaim tentang adanya nilai yang melampaui ambang. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan pertama ialah menukar “ada satu nilai lebih besar” menjadi “semua nilai lebih besar”. Kesalahan kedua ialah memakai batas jumlah $nU$ sebagai batas rata-rata tanpa membagi dengan $n$.</p>

  <p><strong>Catatan:</strong> Pilih kontraposisi yang lebih mudah dibuktikan, lalu tuliskan hubungan logisnya dengan klaim asal.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kasus batas ketika semua nilai sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung rata-rata ketika semua komponen bernilai sama dan menguji kapan kesamaan pada batas minimum memaksa semua komponen sama dengan batas itu. Pembaca juga dapat membedakan hasil yang selalu berlaku dari syarat tambahan untuk mencapai kesamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengevaluasi rata-rata untuk nilai yang seragam.</li>
    <li>Menguraikan jumlah selisih nonnegatif dari batas minimum.</li>
    <li>Menentukan syarat tepat agar batas bawah rata-rata tercapai dengan kesamaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $x_i=c$ untuk setiap $i=1,\ldots,n$, dengan $n\ge1$, maka $\bar{x}=(nc)/n=c$. Lebih umum, jika setiap $x_i\ge m$, maka $\bar{x}=m$ tepat ketika semua $x_i=m$. Untuk arah yang penting, tulis $d_i=x_i-m\ge0$. Jika $\bar{x}=m$, maka $\sum x_i=nm$, sehingga $\sum d_i=0$. Jumlah bilangan nonnegatif hanya dapat nol bila setiap suku nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk kasus seragam, substitusikan setiap komponen dengan $c$: $\sum x_i=nc$, lalu bagi dengan $n$. 2. Untuk kasus batas bawah, mulai dari $x_i\ge m$ dan definisikan $d_i=x_i-m\ge0$. 3. Jika $\bar{x}=m$, gunakan $\sum x_i=nm$ untuk memperoleh $\sum d_i=0$. 4. Karena semua $d_i$ nonnegatif, setiap $d_i=0$, sehingga setiap $x_i=m$. Sebaliknya, jika semua $x_i=m$, rata-ratanya langsung sama dengan $m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Tujuh komponen masing-masing bernilai $14$. Jumlahnya $7\cdot14=98$, sehingga rata-ratanya $98/7=14$. Jika ketujuh komponen diwajibkan minimal $14$ dan rata-ratanya tepat $14$, maka semuanya harus bernilai $14$: setiap selisih $x_i-14$ nonnegatif dan jumlah seluruh selisihnya nol.</li>
    <li><strong>Latihan 1:</strong> Semua sembilan nilai sama dengan $3{,}2$. Tentukan rata-ratanya. <strong>Kunci:</strong> Jumlahnya $9(3{,}2)=28{,}8$, maka rata-ratanya $28{,}8/9=3{,}2$.</li>
    <li><strong>Latihan 2:</strong> Tiga nilai masing-masing sekurang-kurangnya $5$, dan rata-ratanya $5$. Apa yang dapat disimpulkan? <strong>Kunci:</strong> Jumlahnya $3\cdot5=15$. Selisih tiap nilai dari $5$ nonnegatif dan jumlah ketiga selisihnya $15-15=0$. Maka tiap selisih nol; semua nilai sama dengan $5$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus yang dibahas terbatas pada nilai seragam serta kesamaan dalam klaim batas bawah. Subbab ini tidak menyusun pembuktian dengan pemisahan berbagai kategori kasus; pembahasan kasus dalam arti tersebut berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini memperjelas batas bawah yang dibuktikan secara langsung pada B: rata-rata dapat mencapai batas minimum, dan kesamaan itu mempunyai syarat yang dapat diperiksa. Pemeriksaan ini juga membantu pembaca menilai apakah sebuah laporan hanya memberi batas atau benar-benar mengidentifikasi kesamaan. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap rata-rata sama dengan $m$ jika hanya satu nilai sama dengan $m$. Perbaikannya: gunakan semua syarat $x_i\ge m$ dan periksa jumlah seluruh selisih, bukan satu komponen saja.</p>

  <p><strong>Catatan:</strong> Kesamaan rata-rata dengan nilai seragam mengikuti definisi, sedangkan kesamaan pada batas minimum memerlukan asumsi setiap nilai tidak kurang dari batas itu.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan evaluasi dan kesimpulan akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyajikan data, asumsi, perhitungan rata-rata, dan bukti yang sesuai dalam laporan singkat. Pembaca dapat menutup laporan dengan kesimpulan yang tidak melampaui hal-hal yang telah dibuktikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan jumlah komponen, ambang, dan satuan secara jelas.</li>
    <li>Memilih bukti langsung atau kontraposisi sesuai bentuk klaim.</li>
    <li>Membedakan hasil pasti, kesamaan, dan informasi yang tidak dapat disimpulkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan evaluasi adalah ringkasan terstruktur yang memuat data yang dianalisis, model rata-rata, klaim yang diuji, alasan matematis, dan kesimpulan. Misalkan $x_1,\ldots,x_n$ adalah data dan $\bar{x}=\sum x_i/n$. Klaim $\bar{x}\ge m$ dapat diperiksa langsung bila tersedia syarat $x_i\ge m$ untuk semua $i$; klaim $\bar{x}>U\Rightarrow$ ada $x_i>U$ dapat diperiksa melalui kontraposisi seperti pada C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan sumber dan banyaknya nilai yang dihitung. 2. Tulis rumus rata-rata serta satuannya. 3. Nyatakan klaim dan asumsi secara terpisah. 4. Pilih rantai pertidaksamaan langsung untuk batas bawah atau kontraposisi untuk klaim batas atas. 5. Tampilkan perhitungan antara, termasuk pembagian dengan $n$. 6. Akhiri dengan kalimat yang menjawab klaim secara tepat dan sebutkan keterbatasan data bila relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li><strong>Contoh:</strong> Laporan memuat tiga komponen evaluasi bernilai $76, 88, 82$ dan menguji apakah rata-ratanya sekurang-kurangnya $80$. Jumlahnya $246$, sehingga $\bar{x}=246/3=82$. Kesimpulan: untuk tiga komponen yang dicatat, rata-ratanya $82$ dan memenuhi ambang $80$. Perhitungan ini tidak membuktikan bahwa setiap komponennya sekurang-kurangnya $80$.</li>
    <li><strong>Latihan 1:</strong> Buat kesimpulan untuk empat nilai $90, 86, 78, 86$ terhadap ambang rata-rata $85$. <strong>Kunci:</strong> Jumlahnya $340$ dan rata-ratanya $340/4=85$. Jadi rata-rata tepat mencapai ambang, bukan lebih besar darinya.</li>
    <li><strong>Latihan 2:</strong> Dalam laporan, enam komponen masing-masing minimal $11$. Berikan kesimpulan yang sah tentang rata-rata. <strong>Kunci:</strong> Karena setiap komponen $\ge11$, jumlahnya $\ge6\cdot11=66$. Maka rata-rata $\ge66/6=11$. Tidak dapat disimpulkan bahwa rata-ratanya tepat $11$ tanpa informasi tambahan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Laporan dalam subbab ini merangkum model rata-rata dan bukti langsung atau kontraposisi saja. Kaidah umum penyusunan bukti berada di Buku 14; kontradiksi, penyangkal, kasus, konstruksi, induksi, serta teori logika Rumpun 01–02 tidak dikembangkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan pemodelan pada A, bukti langsung pada B, kontraposisi pada C, dan pemeriksaan kesamaan pada D. Pembaca dapat menggunakan urutan tersebut untuk membuat kesimpulan evaluasi yang ringkas, terukur, dan dapat ditelusuri. Sumber: Houston, K. (2009), How to Think Like a Mathematician, Bab 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan sifat setiap komponen dari rata-rata saja, atau mengabaikan jumlah data yang dihitung. Perbaikannya: batasi kesimpulan pada klaim yang dibuktikan dan sebutkan $n$ serta data yang digunakan.</p>

  <p><strong>Catatan:</strong> Kesimpulan yang baik menjawab ambang secara eksplisit, bukan sekadar mengulang angka rata-rata.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (3rd ed.). Virginia Commonwealth University.</li>
  <li>Velleman, D. J. (2019). <em>How to Prove It: A Structured Approach</em> (3rd ed.). Cambridge University Press.</li>
  <li>Chartrand, G., Polimeni, A. D., &amp; Zhang, P. (2018). <em>Mathematical Proofs: A Transition to Advanced Mathematics</em> (4th ed.). Pearson.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education.</li>
  <li>Solow, D. (2014). <em>How to Read and Do Proofs: An Introduction to Mathematical Thought Processes</em> (6th ed.). Wiley.</li>
  <li>Houston, K. (2009). <em>How to Think Like a Mathematician</em>. Cambridge University Press.</li>
  <li>Krantz, S. G. (2015). <em>A Primer of Mathematical Writing</em> (2nd ed.). American Mathematical Society.</li>
</ul>
