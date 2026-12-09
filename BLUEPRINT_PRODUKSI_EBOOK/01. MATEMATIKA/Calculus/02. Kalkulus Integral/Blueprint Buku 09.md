<h1>Integral Tak Tentu dan Antiturunan: Operasi Balik Turunan, Keluarga Solusi, dan Pemeriksaan Hasil</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun antiturunan sebagai operasi balik turunan pada satu peubah, notasi integral tak tentu, keluarga solusi, dan pemeriksaan hasil. Teknik integrasi tingkat lanjut menjadi milik Buku 11, integral tentu beserta teorema dasarnya menjadi milik Buku 10, integral tak wajar menjadi milik Buku 12, dan seluruh persamaan diferensial termasuk pengantar orde satunya menjadi milik Buku 35. Aplikasi geometri dan fisika tidak dibahas di sini.</p>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Buku “Integral Tak Tentu dan Antiturunan” menguraikan 20 bab berikut: Bab 1 Antiturunan sebagai Operasi Balik Turunan; Bab 2 Notasi Integral Tak Tentu dan Keluarga Solusi; Bab 3 Linearitas: Penjumlahan dan Pengeluaran Konstanta; Bab 4 Aturan Pangkat dan Pengaruh Pangkat Khusus −1; Bab 5 Antiturunan Eksponensial dan Bentuk Akar; Bab 6 Antiturunan Sinus, Kosinus, dan Sekan Kuadrat; Bab 7 Bentuk Trigonometri yang Memerlukan Penulisan Ulang; Bab 8 Antiturunan Tangen, Kotangen, dan Hasil Kali Sekan; Bab 9 Antiturunan Logaritma dan Bentuk arctan Dasar; Bab 10 Pemeriksaan Balik dan Verifikasi Hasil Integral; Bab 11 Peta Bentuk Dasar dan Keterbacaan Notasi; Bab 12 Integran Bernilai Mutlak dan Fungsi Sepotong; Bab 13 Antiturunan Fungsi Periodik dan Sifat Periodenya; Bab 14 Penyederhanaan Aljabar Sebelum Integrasi; Bab 15 Substitusi Linear sebagai Jembatan ke Buku 11; Bab 16 Peran Konstanta Integrasi pada Keluarga Kurva; Bab 17 Nilai Awal dan Penentuan Konstanta dari Satu Titik; Bab 18 Kesalahan Umum Penulisan dan Pemeriksaan Antiturunan; Bab 19 Membaca Tabel Antiturunan dan Batas Keberlakuannya; Bab 20 Studi Kasus: Menyusun Antiturunan Langkah demi Langkah. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 04 pada rumpun 01. Fondasi dan Kalkulus Diferensial memuat prasyarat yang dipakai, yaitu bentuk aljabar, fungsi transenden, dan seluruh aturan diferensiasi.</p>

<details>
<summary><h2>Bab 1: Antiturunan sebagai Operasi Balik Turunan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menetapkan antiturunan sebagai pertanyaan balik: fungsi mana yang turunannya adalah fungsi yang diberikan. Seluruh isi buku bergantung pada pembacaan arah balik ini, sehingga penegasannya diletakkan paling awal.</p>

  <details>
  <summary><h3>A. Membaca pertanyaan balik: dari turunan menuju fungsi asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan ulang sebuah turunan yang diketahui sebagai pertanyaan antiturunan, lalu memeriksa jawabannya dengan menurunkan kembali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju dan arah balik pada operasi turunan</li>
    <li>Urutan pemeriksaan: turunkan jawaban, bandingkan dengan integran</li>
    <li>Contoh f(x) = 3x² yang meminta fungsi dengan turunan 3x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Antiturunan fungsi f adalah fungsi F yang turunannya sama dengan f pada suatu selang. Arah kerjanya terbalik: pada turunan, fungsi diketahui dan hasilnya dicari; pada antiturunan, hasil turunan diketahui dan fungsi asalnya dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan integran yang diketahui, lalu tebak atau susun fungsi yang turunannya sama, kemudian turunkan fungsi itu sebagai pemeriksaan, misalnya 3x² diperiksa dengan menurunkan x³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena turunan x³ adalah 3x², maka x³ adalah antiturunan 3x², dan turunan x³ + 5 juga 3x². Latihan: tentukan antiturunan 2x dan periksa dengan menurunkannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan belum memakai notasi integral dan belum menghasilkan rumus umum; keduanya dibahas pada Bab 2 dan Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan pangkat Buku 04 Bab 2 dan menjadi dasar seluruh bab berikutnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 definisi antiturunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab dengan fungsi yang diturunkan sekali lagi, sehingga arah pertanyaannya terbalik dan hasilnya bukan antiturunan.</p>

  </details>

  <details>
  <summary><h3>B. Antiturunan tidak tunggal: mengapa muncul keluarga fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa dua antiturunan fungsi yang sama hanya berbeda konstanta, lalu menjelaskan akibatnya pada penulisan jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan konstanta sama dengan nol sebagai sumber ketunggalan yang hilang</li>
    <li>Setiap antiturunan berbeda dari yang lain dengan satu konstanta</li>
    <li>Contoh x², x² + 7, dan x² − 11 sebagai antiturunan 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika F adalah antiturunan f pada sebuah selang, maka setiap antiturunan lain berbentuk F + C dengan C konstanta. Sifat ini muncul karena turunan setiap konstanta adalah nol, sehingga penambahan konstanta tidak mengubah turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama temukan satu antiturunan, lalu tambahkan konstanta sembarang, kemudian periksa bahwa turunannya tetap sama, misalnya x² dan x² + 7 keduanya berturunan 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antiturunan 2x adalah x² + C, sehingga x², x² + 7, dan x² − 11 semuanya sah. Latihan: sebutkan tiga antiturunan berbeda dari 6x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada keluarga fungsi; penentuan satu anggota melalui nilai awal dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi alasan keberadaan notasi pada Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.9 keluarga antiturunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hanya satu antiturunan lalu menganggapnya jawaban lengkap, sehingga konstanta hilang dari hasil.</p>

  </details>

  <details>
  <summary><h3>C. Selang keberlakuan: antiturunan selalu pada satu selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang tempat sebuah antiturunan sah, lalu menunjukkan contoh yang gagal ketika selangnya diabaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat selang tanpa titik terputus</li>
    <li>Contoh 1/x yang terpisah menjadi dua selang</li>
    <li>Akibat pada penulisan konstanta: satu konstanta per selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Antiturunan didefinisikan pada selang, bukan pada himpunan titik yang terputus. Bila domain fungsi terbagi menjadi beberapa selang, konstanta pada setiap selang boleh berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan domain integran, lalu bagi menjadi selang yang bersambung, kemudian tuliskan konstanta terpisah untuk setiap selang, misalnya 1/x pada x < 0 dan x > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antiturunan 1/x adalah ln|x| + C, tetapi C pada selang negatif boleh berbeda dari C pada selang positif. Latihan: sebutkan dua selang tempat antiturunan 1/x² sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas antiturunan yang melintasi titik terputus; kasus semacam itu ditangani secara terpisah pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi peringatan bagi Bab 9 dan Bab 19. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 selang antiturunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu konstanta untuk seluruh domain yang terputus, seolah antiturunan dapat melintasi titik nol.</p>

  </details>

  <details>
  <summary><h3>D. Uji antiturunan melalui kemiringan dan grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sebuah antiturunan secara grafis dengan membandingkan kemiringan kurvanya terhadap nilai integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai integran sebagai kemiringan kurva antiturunan</li>
    <li>Tanda integran menentukan arah naik atau turun kurva antiturunan</li>
    <li>Contoh pasangan grafik f(x) = 2x dan F(x) = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan grafis memanfaatkan tafsiran turunan sebagai kemiringan. Bila grafik antiturunan memiliki kemiringan yang sesuai dengan tinggi grafik integran di setiap titik, pasangan itu wajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca kemiringan kurva antiturunan di beberapa titik, lalu bandingkan dengan tinggi integran di titik yang sama, kemudian cari titik yang tidak sesuai, misalnya x² miring negatif di kiri nol dan 2x juga bernilai negatif di sana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = 2x, kurva F(x) = x² menurun di x < 0 dan menaik di x > 0, persis seperti tanda 2x. Latihan: periksa apakah sin x merupakan antiturunan cos x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai pemeriksaan kualitatif; penafsiran luas dan akumulasi belum dipakai karena integral tentu belum didefinisikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsiran kemiringan Buku 04 Bab 1 dan menjadi bekal pemeriksaan Bab 10. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.1 pemeriksaan grafis antiturunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tinggi kedua grafik alih-alih kemiringan, sehingga pasangan yang benar dinyatakan salah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi yang tidak memiliki antiturunan dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran yang antiturunannya tidak dapat ditulis dengan fungsi dasar, lalu memilih tindakan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh e^{−x²} dan sin(x)/x sebagai integran tanpa antiturunan dasar</li>
    <li>Perbedaan antara tidak ada antiturunan dan antiturunan yang sulit dicari</li>
    <li>Pilihan tindakan: bentuk khusus, deret, atau nilai numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi kontinu memiliki antiturunan, tetapi tidak setiap antiturunan dapat ditulis dengan gabungan fungsi dasar. Pengenalan keadaan ini mencegah pembaca menghabiskan waktu pada bentuk yang memang tidak tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah bentuknya termasuk keluarga dasar, lalu periksa apakah teknik yang sudah dikenal berlaku, kemudian pilih jalan lain bila keduanya gagal, misalnya e^{−x²} diserahkan ke deret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{−x²} mempunyai antiturunan, tetapi tidak dapat dinyatakan dengan fungsi dasar, sedangkan sin(x)/x juga demikian. Latihan: tentukan apakah x e^{x²} termasuk bentuk tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret maupun integrasi numerik; keduanya menjadi bahan Buku 10 Bab 17 dan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menandai batas yang dipegang sepanjang buku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 fungsi tanpa antiturunan elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa fungsi tanpa antiturunan dasar tidak memiliki antiturunan sama sekali, sehingga soal ditinggalkan padahal jawabannya dapat dihampiri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Notasi Integral Tak Tentu dan Keluarga Solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan tanda integral, lambang diferensial, dan cara membaca keduanya sebagai satu perintah. Notasi yang dibaca dengan benar mencegah dua kesalahan yang paling sering muncul pada bab berikutnya.</p>

  <details>
  <summary><h3>A. Membaca lambang integral tak tentu dan diferensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca ∫f(x) dx sebagai perintah mencari seluruh antiturunan f, lalu menjelaskan peran setiap bagian lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda integral, integran, dan diferensial dx sebagai satu kesatuan</li>
    <li>Mengapa dx wajib ditulis dan bukan hiasan</li>
    <li>Contoh pembacaan ∫3x² dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi ∫f(x) dx menyatakan himpunan seluruh antiturunan f terhadap x. Tanda ∫ menandai operasi balik, f(x) adalah integran yang dicari antiturunannya, dan dx menyatakan peubah integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai peubah integrasinya, lalu cari antiturunan terhadap peubah itu, kemudian tambahkan konstanta dan tuliskan dalam notasi yang sama, misalnya ∫3x² dx menghasilkan x³ + C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫3x² dx = x³ + C dan diperiksa dengan menurunkan x³. Latihan: tuliskan hasil ∫2x dx beserta pemeriksaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan belum menafsirkan dx sebagai diferensial tersendiri; tafsiran itu baru dipakai pada Buku 11 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab B dan menjadi dasar penulisan seluruh bab berikutnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 notasi integral tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan dx ketika menuliskan soal, sehingga peubah integrasinya tidak jelas dan hasil tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Peubah integrasi dan salah tulis peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan integran yang memuat peubah integrasi dari yang memperlakukannya sebagai konstanta, lalu menuliskan hasil yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah integrasi sebagai penentu hasil</li>
    <li>Perlakuan konstanta terhadap peubah lain</li>
    <li>Contoh ∫t² dt, ∫a² da, dan ∫t² da</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah integrasi menentukan terhadap apa antiturunan dicari. Lambang lain di dalam integran diperlakukan sebagai konstanta, sehingga hasilnya berbeda secara mendasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa huruf setelah d, lalu tentukan mana yang konstanta, kemudian integrasikan, misalnya ∫t² da menghasilkan a t² karena a peubah integrasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫t² dt = t³/3 + C, sedangkan ∫t² da = a t² + C. Latihan: bandingkan ∫x dt dengan ∫x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral lipat dengan lebih dari satu diferensial; bentuk itu menjadi bahan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi peringatan bagi Bab 18 Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 peubah integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua huruf di dalam integran sebagai peubah integrasi, sehingga konstanta ikut diintegrasikan.</p>

  </details>

  <details>
  <summary><h3>C. Keluarga kurva dan arti grafik konstanta integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan keluarga kurva antiturunan sebagai salinan yang bergeser tegak, lalu menjelaskan peran konstanta pada gambar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta integrasi sebagai geseran tegak</li>
    <li>Kurva-kurva keluarga tidak pernah berpotongan</li>
    <li>Contoh keluarga x² + C untuk C = −1, 0, 1, 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga antiturunan tampak sebagai satu kurva yang digeser naik atau turun. Karena geserannya tegak dan jaraknya tetap, anggota keluarga tidak pernah saling memotong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar satu anggota, lalu salin dengan geseran tegak sebesar beberapa nilai C, kemudian periksa bahwa jarak tegak antarkurva tetap, misalnya x² digeser menjadi x² + 1 dan x² − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keluarga x² + C untuk C = −1, 0, 1, 2 menghasilkan empat parabola sejajar yang tidak berpotongan. Latihan: gambar tiga anggota keluarga x³/3 + C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membahas geseran tegak; perubahan bentuk kurva akibat konstanta di dalam fungsi bukan lagi anggota keluarga yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab B dan menjadi bahan Bab 16. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 keluarga kurva antiturunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser kurva ke kiri atau ke kanan saat menggambar konstanta, padahal konstanta integrasi menggeser secara tegak.</p>

  </details>

  <details>
  <summary><h3>D. Membedakan integral tak tentu dari integral tentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bahwa integral tak tentu menghasilkan fungsi sedangkan integral tentu menghasilkan bilangan, lalu menjelaskan akibat salah bacanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berupa fungsi dengan konstanta melawan hasil berupa bilangan</li>
    <li>Batas bawah dan atas sebagai penanda integral tentu</li>
    <li>Contoh ∫2x dx dan ∫₀¹ 2x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu memuat batas dan menghasilkan bilangan, sedangkan integral tak tentu tidak memuat batas dan menghasilkan keluarga fungsi. Keduanya dihitung dengan alat berbeda walaupun lambangnya mirip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ada atau tidaknya batas pada lambang, lalu tentukan jenis hasilnya, kemudian pilih alat yang sesuai, misalnya ∫₀¹ 2x dx menghasilkan 1 tanpa konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫2x dx = x² + C berupa fungsi, sedangkan ∫₀¹ 2x dx = 1 berupa bilangan. Latihan: sebutkan jenis hasil ∫₀² 3x² dx tanpa menghitungnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menegaskan perbedaan hasil; cara menghitung integral tentu dibahas sepenuhnya pada Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi jembatan ke Buku 10 Bab 1. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.3 perbedaan integral tentu dan tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta C pada hasil integral tentu, padahal hasilnya bilangan tunggal yang tidak memuat konstanta.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: notasi yang benar tetapi hasil salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kesalahan notasi dari kesalahan hitung, lalu memilih pemeriksaan yang tepat untuk masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala kesalahan notasi dan gejala kesalahan hitung</li>
    <li>Pemeriksaan melalui penurunan ulang</li>
    <li>Contoh ∫x² dx = x³/2 + C yang notasinya rapi tetapi salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi yang rapi tidak menjamin hasil yang benar. Pemeriksaan yang paling murah adalah menurunkan kembali hasilnya, karena langkah itu menangkap kedua jenis kesalahan sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kelengkapan notasi, lalu turunkan hasilnya, kemudian bandingkan dengan integran, misalnya x³/2 diturunkan menjadi 3x²/2 yang tidak sama dengan x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x² dx = x³/2 + C tampak rapi, tetapi turunannya 3x²/2, bukan x², sehingga hasilnya salah. Latihan: periksa ∫x³ dx = x⁴ + C dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebab kesalahan hitung satu per satu; daftarnya disusun pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menjadi pengantar pemeriksaan Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 pemeriksaan hasil integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil hanya dari kerapian tulisannya, sehingga kesalahan koefisien lolos tanpa terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Linearitas: Penjumlahan dan Pengeluaran Konstanta</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dua sifat yang membuat perhitungan antiturunan menjadi ringan: penjumlahan suku demi suku dan pengeluaran faktor konstan. Keduanya berlaku karena turunan memiliki sifat yang sama.</p>

  <details>
  <summary><h3>A. Antiturunan jumlah sebagai jumlah antiturunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah integran yang berupa jumlah atau selisih menjadi suku-suku, lalu mengintegrasikan setiap suku secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan jumlah dan selisih suku demi suku</li>
    <li>Satu konstanta untuk seluruh hasil, bukan satu konstanta per suku</li>
    <li>Contoh ∫(3x² − 4x + 5) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Antiturunan jumlah dua fungsi sama dengan jumlah antiturunan masing-masing, dan aturan yang sama berlaku untuk selisih. Sifat ini mewarisi linearitas turunan pada Buku 04 Bab 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah integran menjadi suku, lalu integrasikan setiap suku, kemudian gabungkan dan tulis satu konstanta, misalnya 3x² − 4x + 5 menghasilkan x³ − 2x² + 5x + C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(3x² − 4x + 5) dx = x³ − 2x² + 5x + C, dan turunannya kembali 3x² − 4x + 5. Latihan: hitung ∫(6x + 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak berlaku untuk hasil kali dan hasil bagi, karena keduanya tidak dapat dipecah dengan cara yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai linearitas turunan Buku 04 Bab 3 dan menjadi dasar seluruh perhitungan berikutnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 aturan jumlah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan konstanta pada setiap suku lalu menjumlahkannya, sehingga hasil memuat beberapa konstanta yang tidak diperlukan.</p>

  </details>

  <details>
  <summary><h3>B. Mengeluarkan faktor konstanta dari tanda integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeluarkan faktor konstan dari integran, lalu menjelaskan mengapa faktor yang memuat peubah tidak boleh diperlakukan sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta boleh keluar dari tanda integral</li>
    <li>Faktor yang memuat peubah tidak boleh keluar</li>
    <li>Contoh ∫7x³ dx dan pembandingnya ∫x·x² dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor yang tidak bergantung pada peubah integrasi bersifat konstan terhadap integrasi, sehingga boleh dipindahkan ke luar tanda integral. Faktor yang memuat peubah ikut berubah dan tidak boleh keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah faktor memuat peubah integrasi, lalu keluarkan bila konstan, kemudian integrasikan sisanya, misalnya 7x³ menjadi 7 · x⁴/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫7x³ dx = 7x⁴/4 + C, sedangkan ∫x·x² dx tidak boleh ditulis x∫x² dx. Latihan: hitung ∫(2/3)x⁵ dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengeluaran konstanta dari integran yang memuat parameter lain; perlakuan parameter itu sudah dibahas pada Bab 2 Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab B dan menjadi alat utama Bab 4 sampai Bab 9. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 aturan konstanta berganda.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan x dari integral karena bentuknya menyerupai koefisien, sehingga hasilnya salah secara mendasar.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan linearitas dengan penulisan ulang bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ulang integran hasil bagi atau akar menjadi jumlah suku, lalu memakai linearitas untuk mengintegrasikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian suku per suku pada pembilang</li>
    <li>Penulisan akar sebagai pangkat sebelum diintegrasikan</li>
    <li>Contoh ∫(x³ + 2x)/x dx dan ∫(√x + 1) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak integran yang tampak rumit sebenarnya berupa jumlah setelah ditulis ulang. Penulisan ulang itu membuka jalan bagi linearitas tanpa memerlukan teknik khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis ulang integran sebagai jumlah suku, lalu integrasikan suku demi suku, kemudian sederhanakan, misalnya (x³ + 2x)/x menjadi x² + 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(x³ + 2x)/x dx = x³/3 + 2x + C, dan ∫(√x + 1) dx = 2x^{3/2}/3 + x + C. Latihan: hitung ∫(x² − √x)/x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membolehkan pembagian suku per suku pada pembilang; pembagian pada penyebut jumlah tidak sah dan dibahas sebagai kekeliruan pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta penulisan pangkat Bab 4 Subbab C. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.2 penulisan ulang sebelum integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi penyebut jumlah menjadi suku terpisah, misalnya menulis 1/(x + 1) sebagai 1/x + 1, padahal bentuk itu tidak sama.</p>

  </details>

  <details>
  <summary><h3>D. Perlakuan koefisien pecahan dan penulisan hasil akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan integran berkoefisien pecahan tanpa mengubah nilainya, lalu menuliskan hasil dalam bentuk yang paling terbaca.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien pecahan dikeluarkan sebelum integrasi</li>
    <li>Bentuk hasil: pecahan tunggal atau koefisien terpisah</li>
    <li>Contoh ∫(3/4)x² dx dan ∫(2x/5) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pecahan diperlakukan sebagai konstanta biasa. Kesalahan yang sering muncul bukan pada integrasinya, melainkan pada penggabungan pecahan di akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama keluarkan koefisien, lalu integrasikan pangkatnya, kemudian gabungkan pecahan dengan penyebut yang tepat, misalnya (3/4)x² menjadi (3/4)(x³/3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(3/4)x² dx = x³/4 + C, dan ∫(2x/5) dx = x²/5 + C. Latihan: hitung ∫(5/6)x⁴ dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koefisien irasional yang menuntut penulisan ulang; contoh serupa muncul pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi latihan ketelitian bagi Bab 18. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 koefisien pecahan pada antiturunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan penyebut dua kali saat menggabungkan pecahan, sehingga koefisien hasilnya menjadi terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: linearitas yang tidak berlaku pada hasil kali dan hasil bagi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan dengan contoh konkret bahwa antiturunan hasil kali bukan hasil kali antiturunan, lalu menjelaskan akibatnya pada penyusunan langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyangkalan aturan yang keliru: ∫fg tidak sama dengan (∫f)(∫g)</li>
    <li>Pemeriksaan melalui contoh angka sederhana</li>
    <li>Contoh ∫x·x dx yang benar dan yang salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Linearitas hanya menjamin perlakuan terhadap jumlah dan selisih. Pada hasil kali dan hasil bagi, antiturunan harus dicari dengan penulisan ulang atau teknik lain, bukan dengan memecah faktor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk hasil kali atau hasil bagi, lalu pilih penulisan ulang yang mungkin, kemudian periksa hasil dengan penurunan, misalnya x·x ditulis x² lebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x·x dx = x³/3 + C, bukan (x²/2)(x²/2) yang bernilai x⁴/4. Latihan: tunjukkan bahwa ∫(x + 1)² dx tidak sama dengan (x²/2 + x)².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi teknik untuk hasil kali yang rumit; teknik itu baru tersedia pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menandai batas linearitas bagi seluruh buku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 batas aturan linearitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah hasil kali menjadi dua integral terpisah karena bentuknya menyerupai penjumlahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Aturan Pangkat dan Pengaruh Pangkat Khusus −1</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun aturan pangkat terbalik beserta satu pengecualian yang menjadi sumber kesalahan terbanyak: pangkat −1. Pengecualian itu dibahas sebagai akibat pembagian dengan nol, bukan sebagai hafalan terpisah.</p>

  <details>
  <summary><h3>A. Aturan pangkat terbalik untuk pangkat selain −1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan pangkat terbalik pada pangkat bulat dan pecahan, lalu memeriksa hasilnya dengan penurunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan umum: pangkat naik satu, dibagi pangkat baru</li>
    <li>Keberlakuan untuk pangkat negatif dan pecahan</li>
    <li>Contoh ∫x⁴ dx dan ∫x^{−3} dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≠ −1, antiturunan x^n adalah x^{n+1}/(n+1) ditambah konstanta. Aturan ini berlaku untuk pangkat bulat, negatif, maupun pecahan selama x^n terdefinisi pada selang yang dibicarakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tambahkan satu pada pangkat, lalu bagi dengan pangkat baru, kemudian periksa dengan menurunkan hasilnya, misalnya x⁴ menjadi x⁵/5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x⁴ dx = x⁵/5 + C, dan ∫x^{−3} dx = −x^{−2}/2 + C. Latihan: hitung ∫x^{−2} dx dan ∫x^{7} dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat tak rasional yang memerlukan penulisan ulang; bentuk semacam itu muncul pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan pangkat Buku 04 Bab 2 dan menjadi dasar Bab 5 dan Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 aturan pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan pangkat lama alih-alih pangkat baru, sehingga hasilnya terlalu besar dengan faktor (n + 1)/n.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa pangkat −1 ditangani terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kegagalan rumus pangkat pada n = −1 melalui pembagian dengan nol, lalu menyebutkan bentuk penggantinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian dengan nol sebagai sumber kegagalan</li>
    <li>Pangkat baru n + 1 = 0 yang tidak dapat menjadi penyebut</li>
    <li>Bentuk pengganti: logaritma natural nilai mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus pangkat menuntut pembagian dengan n + 1. Pada n = −1, pembagi itu bernilai nol sehingga rumus tidak dapat dipakai, dan antiturunannya berpindah ke keluarga logaritma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa pangkatnya, lalu pilih aturan yang berlaku, kemudian periksa hasil dengan penurunan, misalnya x^{−1} berpindah ke ln|x|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x^{−1} dx tidak dapat ditulis x⁰/0, melainkan ln|x| + C. Latihan: jelaskan mengapa ∫x^{−1,0001} dx masih dapat memakai rumus pangkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bentuk logaritma dari definisi; penurunannya dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Bab 9 Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §1.6 kasus khusus pangkat −1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil x⁰/0 sebagai nol karena pangkatnya nol, padahal bentuk itu tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa antiturunan 1/x melalui penurunan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa turunan ln|x| sama dengan 1/x pada kedua selang, lalu memakai hasil itu sebagai antiturunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan ln x untuk x > 0 dan ln(−x) untuk x < 0</li>
    <li>Peran nilai mutlak dalam menyatukan kedua selang</li>
    <li>Contoh ∫(1/x) dx dan ∫(3/x) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan ln|x| sama dengan 1/x pada setiap selang tempat fungsi itu terdefinisi. Nilai mutlak diperlukan agar hasilnya sah pada x negatif sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa selang tanda x, lalu turunkan ln|x| pada selang itu, kemudian tuliskan hasilnya dengan konstanta, misalnya 3/x menghasilkan 3 ln|x|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫(1/x) dx = ln|x| + C, dan ∫(3/x) dx = 3 ln|x| + C. Latihan: hitung ∫(−2/x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggabungan dua konstanta pada domain terputus; hal itu sudah dibahas pada Bab 1 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi dasar Bab 9. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 antiturunan 1/x.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ln x tanpa nilai mutlak, sehingga hasilnya tidak sah untuk x negatif.</p>

  </details>

  <details>
  <summary><h3>D. Pangkat pecahan dan penulisan akar sebelum integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ulang akar sebagai pangkat pecahan, lalu menerapkan aturan pangkat pada hasil penulisan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan √x sebagai x^{1/2} dan ∛x sebagai x^{1/3}</li>
    <li>Penulisan 1/√x sebagai x^{−1/2}</li>
    <li>Contoh ∫√x dx dan ∫dx/∛x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pangkat hanya berlaku pada bentuk pangkat. Akar yang ditulis sebagai pangkat pecahan dapat diintegrasikan langsung tanpa aturan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah akar menjadi pangkat, lalu terapkan aturan pangkat, kemudian tuliskan kembali sebagai akar bila perlu, misalnya √x menjadi (2/3)x^{3/2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫√x dx = (2/3)x^{3/2} + C, dan ∫dx/∛x = (3/2)x^{2/3} + C. Latihan: hitung ∫dx/√x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar yang berada di dalam akar; penulisan ulang bentuk semacam itu menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bekal Bab 7. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 pangkat pecahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan pangkat baru yang masih berbentuk pecahan tanpa menyederhanakan, sehingga hasilnya ditulis sebagai pecahan bertingkat yang sulit dibaca.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: selang yang memuat nol pada pangkat negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang tempat antiturunan pangkat negatif sah, lalu menunjukkan contoh yang gagal bila nol ikut disertakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakterdefinisian x^n di nol untuk n negatif</li>
    <li>Pemecahan selang di sekitar nol</li>
    <li>Contoh ∫x^{−2} dx pada selang yang memuat nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat negatif tidak terdefinisi di nol, sehingga antiturunannya hanya sah pada selang yang tidak memuat nol. Menyertakan nol membuat hasil tidak bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah nol termasuk selang, lalu pecah selang bila perlu, kemudian tulis konstanta terpisah, misalnya x^{−2} pada (−∞, 0) dan (0, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antiturunan x^{−2} adalah −1/x + C, tetapi C pada dua selang di sekitar nol boleh berbeda. Latihan: tentukan selang sah antiturunan x^{−3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas antiturunan yang mengambil nilai berbeda pada kedua sisi nol; kasus itu termasuk fungsi sepotong pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 selang keberlakuan antiturunan pangkat negatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil −1/x berlaku di seluruh garis bilangan, termasuk di nol yang tidak termasuk domain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Antiturunan Eksponensial dan Bentuk Akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap keluarga eksponensial bersama bentuk akar yang sudah ditulis sebagai pangkat. Keduanya diletakkan berdampingan karena sumber kesalahannya sama: pangkat yang berada di tempat yang salah.</p>

  <details>
  <summary><h3>A. Antiturunan e^x dan sifat tetap dirinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat e^x yang sama dengan turunannya sendiri untuk menuliskan antiturunannya, lalu memeriksa hasil dengan penurunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>e^x sebagai satu-satunya fungsi dasar yang turunannya dirinya sendiri</li>
    <li>Faktor konstanta pada pangkat</li>
    <li>Contoh ∫e^x dx dan ∫3e^x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi e^x memiliki turunan yang sama dengan dirinya sendiri, sehingga antiturunannya juga e^x ditambah konstanta. Sifat ini membuat pemeriksaan hasil sangat cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk e^x tanpa faktor peubah pada pangkat, lalu integrasikan, kemudian periksa dengan menurunkan, misalnya 3e^x menghasilkan 3e^x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫e^x dx = e^x + C, dan ∫3e^x dx = 3e^x + C. Latihan: hitung ∫(e^x/2) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas e^{kx} untuk k ≠ 1; bentuk itu memerlukan penulisan ulang dan dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan eksponensial Buku 04 Bab 6 dan menjadi dasar Subbab B. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 antiturunan eksponensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap antiturunan e^x sama dengan e^x/x karena pangkatnya diperlakukan seperti pangkat biasa.</p>

  </details>

  <details>
  <summary><h3>B. Antiturunan a^x dan peran faktor ln a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk antiturunan a^x melalui penulisan ulang ke basis e, lalu memakai faktor 1/ln a.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan a^x sebagai e^{x ln a}</li>
    <li>Faktor 1/ln a sebagai pembagi tetap</li>
    <li>Contoh ∫2^x dx dan ∫10^x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis selain e memerlukan faktor pembagi ln a karena turunan a^x memuat ln a. Penulisan ulang ke basis e memperlihatkan asal faktor itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan a^x ke basis e, lalu integrasikan, kemudian bagi dengan ln a, misalnya 2^x menghasilkan 2^x/ln 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫2^x dx = 2^x/ln 2 + C, dan ∫10^x dx = 10^x/ln 10 + C. Latihan: hitung ∫5^x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas basis yang berupa parameter; bentuk semacam itu dipakai pada Buku 14 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan a^x pada Buku 04 Bab 6. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.6 antiturunan fungsi eksponensial umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor 1/ln a, sehingga hasil turunannya menjadi ln a kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Akar pangkat tiga dan pangkat rasional lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan akar pangkat tiga dan pangkat rasional lain setelah menuliskannya sebagai pangkat pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ∛(x²) sebagai x^{2/3}</li>
    <li>Penyederhanaan pangkat baru setelah integrasi</li>
    <li>Contoh ∫∛x dx dan ∫∛(x²) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar pangkat tiga dan akar berpangkat lain mengikuti aturan pangkat begitu ditulis sebagai pangkat pecahan. Penyederhanaan di akhir menjaga hasil tetap terbaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah akar menjadi pangkat, lalu integrasikan, kemudian sederhanakan pangkat barunya, misalnya x^{1/3} menjadi (3/4)x^{4/3}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫∛x dx = (3/4)x^{4/3} + C, dan ∫∛(x²) dx = (3/5)x^{5/3} + C. Latihan: hitung ∫x^{2/3} dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar yang berada di penyebut bersama suku lain; bentuk itu memerlukan penulisan ulang pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab D dan menjadi bekal Bab 7. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 akar pangkat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik pembilang dan penyebut pada pangkat baru, sehingga hasilnya menjadi kebalikan dari yang benar.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk yang tampak eksponensial tetapi bukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan x^e dari e^x, lalu memilih aturan yang tepat untuk masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Letak peubah sebagai penentu aturan</li>
    <li>Bentuk e^e dan x^e sebagai pembanding</li>
    <li>Contoh ∫x^e dx dan ∫e^x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang tampak serupa dapat berasal dari keluarga berbeda. Letak peubah menentukan apakah aturan pangkat atau aturan eksponensial yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak peubahnya, lalu pilih aturannya, kemudian periksa hasil dengan penurunan, misalnya x^e memakai aturan pangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫x^e dx = x^{e+1}/(e+1) + C, sedangkan ∫e^x dx = e^x + C. Latihan: tentukan aturan untuk ∫e^{e} dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas x^x yang memerlukan penulisan ulang khusus; bentuk itu menjadi bahan Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta menegaskan kembali Bab 3 Subbab E. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.4 bentuk eksponensial dan pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan eksponensial pada x^e, sehingga hasilnya memuat ln x yang tidak seharusnya muncul.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: integran eksponensial yang tidak elementer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran eksponensial yang antiturunannya tidak tertutup, lalu memilih jalan lain yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh e^{−x²} dan e^{x}/x</li>
    <li>Perbedaan antara tidak tertutup dan tidak ada</li>
    <li>Pilihan: penulisan deret atau nilai numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran eksponensial tidak memiliki antiturunan elementer walaupun fungsinya kontinu. Pengenalan keadaan ini menghindari penelusuran teknik yang tidak akan berhasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah pangkatnya linear, lalu periksa apakah ada faktor pendamping, kemudian pilih jalan lain bila keduanya gagal, misalnya e^{−x²} diserahkan ke deret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{−x²} dan e^{x}/x tidak memiliki antiturunan elementer, sedangkan x e^{x²} memilikinya. Latihan: tentukan mana yang tertutup di antara e^{2x} dan e^{x²}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret pangkat; bentuk itu menjadi bahan Buku 32 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menjadi peringatan bagi Bab 19. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 integran eksponensial tanpa antiturunan elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan aturan eksponensial pada e^{−x²} lalu melaporkan hasil yang salah sebagai antiturunan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Antiturunan Sinus, Kosinus, dan Sekan Kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap tiga bentuk trigonometri yang paling langsung, sekaligus menegaskan peran satuan radian. Bentuk yang lebih rumit ditunda sampai Bab 7 dan Bab 8.</p>

  <details>
  <summary><h3>A. Pasangan sinus dan kosinus beserta tanda negatifnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan antiturunan sin x dan cos x tanpa menukar tandanya, lalu memeriksa hasil dengan penurunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiturunan sin x bernilai negatif kosinus</li>
    <li>Antiturunan cos x bernilai positif sinus</li>
    <li>Contoh ∫sin x dx dan ∫cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Antiturunan diperoleh dengan membalik pasangan turunan. Karena turunan cos x bernilai −sin x, antiturunan sin x memuat tanda negatif, sedangkan antiturunan cos x tidak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ingat pasangan turunan yang bersesuaian, lalu balik arahnya sambil menjaga tanda, kemudian periksa dengan penurunan, misalnya sin x menjadi −cos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin x dx = −cos x + C, dan ∫cos x dx = sin x + C. Latihan: hitung ∫3 sin x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut bersatuan derajat; seluruh bab memakai radian seperti pada Buku 04 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan trigonometri Buku 04 Bab 6 dan menjadi dasar Bab 7. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 antiturunan trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan antiturunan sin x sebagai cos x, sehingga tanda hasilnya terbalik dan pemeriksaan gagal.</p>

  </details>

  <details>
  <summary><h3>B. Radian sebagai satuan wajib pada antiturunan trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa hasil antiturunan trigonometri hanya berlaku dalam radian, lalu menunjukkan akibat pemakaian derajat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal faktor satuan pada turunan trigonometri</li>
    <li>Akibat pemakaian derajat pada hasil</li>
    <li>Contoh ∫sin(2x) dx dalam radian dan pembandingnya dalam derajat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus turunan trigonometri yang dipakai seluruh buku berlaku untuk sudut dalam radian. Pemakaian derajat menyisipkan faktor π/180 yang membuat hasil antiturunan tidak lagi sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan sudut dinyatakan dalam radian, lalu integrasikan dengan rumus baku, kemudian periksa satuannya, misalnya sin(2x) dengan x dalam radian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin(2x) dx = −cos(2x)/2 + C bila x dalam radian. Latihan: jelaskan apa yang berubah bila x dinyatakan dalam derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan faktor konversi derajat ke radian; penurunannya ada pada buku trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi syarat berlakunya Bab 7 sampai Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 satuan radian pada antiturunan trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan sudut, sehingga hasil antiturunan dilaporkan tanpa faktor konversi yang diperlukan.</p>

  </details>

  <details>
  <summary><h3>C. Antiturunan sekan kuadrat dan kosekan kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai pasangan turunan tangen dan kotangen untuk menuliskan antiturunan sekan kuadrat dan kosekan kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan tan x adalah sec²x</li>
    <li>Turunan cot x adalah −csc²x</li>
    <li>Contoh ∫sec²x dx dan ∫csc²x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sekan kuadrat dan kosekan kuadrat muncul sebagai turunan tangen dan kotangen. Arah baliknya memberi antiturunan yang sangat singkat, dengan tanda yang berbeda pada kedua pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk kuadratnya, lalu pilih pasangan turunan yang sesuai, kemudian periksa tandanya, misalnya sec²x kembali ke tan x tanpa tanda tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sec²x dx = tan x + C, dan ∫csc²x dx = −cot x + C. Latihan: hitung ∫2 sec²x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sekan berpangkat lain; bentuk itu memerlukan penulisan ulang pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan tangen Buku 04 Bab 6. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.6 antiturunan sekan dan kosekan kuadrat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan antiturunan csc²x sebagai cot x tanpa tanda negatif, sehingga hasilnya berlawanan tanda.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk linear di dalam argumen trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan sin(kx) dan cos(kx) dengan membagi hasilnya dengan k, lalu memeriksa kembali hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi k berasal dari turunan argumen kx</li>
    <li>Berlaku untuk k positif maupun negatif</li>
    <li>Contoh ∫cos(3x) dx dan ∫sin(x/2) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Argumen linear menyumbang faktor k pada turunan, sehingga antiturunannya dibagi dengan k. Pola ini adalah bentuk paling sederhana dari penggantian peubah yang dibahas pada Bab 15.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai koefisien argumennya, lalu integrasikan fungsi luarnya, kemudian bagi dengan koefisien itu, misalnya cos(3x) menjadi sin(3x)/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫cos(3x) dx = sin(3x)/3 + C, dan ∫sin(x/2) dx = −2 cos(x/2) + C. Latihan: hitung ∫cos(5x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada argumen linear; argumen kuadrat atau hasil kali memerlukan teknik Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pratinjau Bab 15. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.3 argumen linear pada antiturunan trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan k alih-alih membaginya, sehingga hasil turunannya menjadi k² kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: tanda yang berubah pada selang berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil antiturunan trigonometri pada beberapa titik berbeda, lalu menunjukkan bahwa tanda negatif berlaku di seluruh selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda pada dua titik berbeda</li>
    <li>Kesalahan yang hanya muncul pada satu jenis selang</li>
    <li>Contoh antiturunan cos x pada selang (0, π/2) dan (π, 3π/2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda pada antiturunan trigonometri tidak selalu terlihat bila pemeriksaan hanya dilakukan pada satu titik. Pemeriksaan pada dua selang berbeda membuat kesalahan itu tampak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua titik dari selang berbeda, lalu bandingkan hasil turunan dengan integran di kedua titik, kemudian perbaiki tandanya bila ada ketidaksesuaian, misalnya cos x pada (0, π/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫cos x dx = sin x + C benar di semua selang karena turunannya kembali cos x. Latihan: periksa ∫sin x dx = cos x + C pada x = π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas antiturunan yang berbeda bentuk pada selang berbeda; kasus itu muncul pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menjadi latihan bagi pemeriksaan Bab 10. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 pemeriksaan antiturunan trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil hanya pada x = 0, tempat banyak kesalahan tanda tidak terlihat karena nilainya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bentuk Trigonometri yang Memerlukan Penulisan Ulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap integran trigonometri yang tidak dapat diintegrasikan apa adanya, tetapi berubah menjadi bentuk dasar setelah identitas dipakai. Seluruh pekerjaan bertumpu pada pemilihan identitas yang tepat.</p>

  <details>
  <summary><h3>A. Identitas Pythagoras untuk mengubah sin²x dan cos²x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kuadrat sinus atau kosinus menjadi bentuk linear melalui identitas sudut ganda, lalu mengintegrasikannya tanpa teknik lanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin²x = (1 − cos 2x)/2 dan cos²x = (1 + cos 2x)/2</li>
    <li>Perubahan pangkat dua menjadi jumlah bentuk linear</li>
    <li>Contoh ∫sin²x dx dan ∫cos²x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat dua sinus atau kosinus tidak memiliki antiturunan dasar dalam bentuk itu. Identitas sudut ganda menurunkannya menjadi bentuk linear yang dapat diintegrasikan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah kuadratnya dengan identitas, lalu integrasikan setiap suku, kemudian periksa hasilnya dengan penurunan, misalnya sin²x menjadi x/2 − sin 2x/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin²x dx = x/2 − sin(2x)/4 + C, dan ∫₀^π sin²x dx = π/2. Latihan: hitung ∫cos²x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat tiga atau lebih; bentuk itu memerlukan pemisahan faktor dan dibahas pada Buku 11 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab D dan identitas sudut ganda buku trigonometri. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 pangkat genap sinus dan kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas sin²x + cos²x = 1 untuk mengubah kuadrat menjadi satu, sehingga integran hilang seluruhnya.</p>

  </details>

  <details>
  <summary><h3>B. Hasil kali sin mx cos nx dan penjumlahan ke bentuk selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah hasil kali sinus dan kosinus berargumen berbeda menjadi jumlah atau selisih, lalu mengintegrasikannya suku demi suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus hasil kali ke jumlah untuk sin·cos, sin·sin, dan cos·cos</li>
    <li>Argumen baru (m ± n)x sebagai hasil perubahan</li>
    <li>Contoh ∫sin 3x cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali dua fungsi trigonometri berargumen berbeda tidak memiliki antiturunan dasar. Rumus hasil kali ke jumlah mengubahnya menjadi suku-suku yang masing-masing dapat diintegrasikan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih rumus yang sesuai dengan pasangan fungsinya, lalu jabarkan menjadi dua suku, kemudian integrasikan masing-masing, misalnya sin 3x cos x menjadi dua suku berargumen 4x dan 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin 3x cos x dx = −cos(4x)/8 − cos(2x)/4 + C. Latihan: hitung ∫sin 2x sin x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali tiga fungsi atau lebih; bentuk semacam itu diuraikan bertahap dengan rumus yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Bab 8. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 hasil kali ke jumlah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus jumlah ke hasil kali dengan arah terbalik, sehingga integran berubah menjadi hasil kali yang lebih rumit.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk tangen kuadrat melalui identitas 1 + tan²x = sec²x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah tan²x menjadi sec²x dikurangi satu, lalu mengintegrasikannya dengan hasil Bab 6.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas 1 + tan²x = sec²x dan akibatnya</li>
    <li>Pemisahan menjadi dua suku yang mudah</li>
    <li>Contoh ∫tan²x dx dan ∫(tan²x + 1) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangen kuadrat tidak memiliki antiturunan dasar, tetapi dapat ditulis sebagai sekan kuadrat dikurangi satu. Setelah penulisan itu, kedua sukunya termasuk bentuk dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah tan²x dengan identitas, lalu integrasikan kedua suku, kemudian periksa hasil dengan penurunan, misalnya tan²x menjadi tan x − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫tan²x dx = tan x − x + C, dan ∫(tan²x + 1) dx = tan x + C. Latihan: hitung ∫cot²x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pangkat tangen yang lebih tinggi; bentuk itu memerlukan pengurangan pangkat berulang pada Buku 11 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab C dan menjadi bekal Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 tangen kuadrat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas sin²x + cos²x = 1 pada tangen tanpa membagi dengan kosinus, sehingga hasilnya tidak sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk hasil kali dengan satu faktor sebagai turunan faktor lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali hasil kali sin x cos x sebagai turunan sin²x atau cos²x, lalu memilih penulisan yang paling singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua penulisan yang sama-sama sah untuk sin x cos x</li>
    <li>Pemilihan berdasarkan kesederhanaan hasil</li>
    <li>Contoh ∫sin x cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali sin x cos x dapat ditulis sebagai turunan sin²x dibagi dua atau sebagai negatif turunan cos²x dibagi dua. Kedua jalan menghasilkan bentuk yang setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali pasangan fungsi dan turunannya, lalu pilih penulisan yang paling singkat, kemudian periksa hasil dengan penurunan, misalnya sin x cos x menjadi sin²x/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sin x cos x dx = sin²x/2 + C, yang setara dengan −cos²x/2 + C ditambah konstanta. Latihan: hitung ∫sin³x cos x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali yang menuntut penggantian peubah penuh; bentuk itu menjadi bahan Buku 11 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta menjadi pratinjau Bab 15. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 hasil kali sinus kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan dua antiturunan yang berbeda sebagai dua jawaban yang saling bertentangan, padahal keduanya hanya berbeda konstanta.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: identitas yang mengubah domain hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan penulisan ulang yang mengubah domain integran, lalu memutuskan apakah penulisan itu tetap boleh dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh penulisan ulang yang memperluas domain</li>
    <li>Titik yang hilang setelah penulisan ulang</li>
    <li>Keputusan: catat batasnya atau hindari penulisan itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian identitas hanya berlaku pada titik tertentu, sehingga penulisan ulang dapat mengubah domain integran. Perubahan itu harus dicatat agar antiturunan tidak dipakai di luar daerah sahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan domain bentuk asli, lalu tentukan domain bentuk hasil penulisan ulang, kemudian bandingkan keduanya, misalnya pembagian dengan cos x menghilangkan titik cos x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis tan x sebagai sin x/cos x menambah syarat cos x ≠ 0 yang harus dicatat pada antiturunan. Latihan: periksa syarat tambahan pada penulisan sec²x = 1/cos²x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggolongan titik hilang secara rinci; penggolongan itu ada pada Buku 04 Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menjadi peringatan bagi Bab 12 dan Bab 18. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 syarat identitas trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas tanpa mencatat titik yang hilang, sehingga hasilnya dipakai di titik yang tidak termasuk domain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Antiturunan Tangen, Kotangen, dan Hasil Kali Sekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap bentuk trigonometri yang antiturunannya memuat logaritma dan bentuk hasil kali sekan dengan tangen. Keduanya menjadi jembatan menuju keluarga logaritma pada Bab 9.</p>

  <details>
  <summary><h3>A. Antiturunan tan x melalui penulisan sin x/cos x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan antiturunan tangen melalui penulisan sebagai hasil bagi, lalu memeriksa hasilnya dengan penurunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan tan x = sin x/cos x</li>
    <li>Munculnya −ln|cos x| atau ln|sec x|</li>
    <li>Contoh ∫tan x dx dan ∫₀^{π/4} tan x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangen tidak memiliki antiturunan dasar, tetapi bentuk hasil baginya memuat pembilang yang merupakan negatif turunan penyebutnya. Pola itu menghasilkan logaritma nilai mutlak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan tangen sebagai hasil bagi, lalu kenali pola turunan penyebut, kemudian tuliskan hasilnya dalam logaritma, misalnya tan x menjadi −ln|cos x|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫tan x dx = −ln|cos x| + C = ln|sec x| + C, dan ∫₀^{π/4} tan x dx = ½ ln 2 ≈ 0,3466. Latihan: hitung ∫tan(2x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi teknik umum untuk hasil bagi; pola yang dipakai di sini hanya berlaku karena pembilangnya turunan penyebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab A dan menjadi pratinjau Bab 15. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 antiturunan tangen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil sebagai ln|cos x| tanpa tanda negatif, sehingga turunannya menjadi −tan x.</p>

  </details>

  <details>
  <summary><h3>B. Antiturunan cot x dan pasangan tandanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan antiturunan kotangen dengan pola yang sama seperti tangen, lalu membandingkan tanda keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan cot x = cos x/sin x</li>
    <li>Hasil ln|sin x| tanpa tanda negatif di depan</li>
    <li>Contoh ∫cot x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kotangen memiliki pola hasil bagi yang sama, tetapi susunan pembilang dan penyebutnya menghasilkan tanda yang berbeda dari tangen. Perbandingan keduanya memudahkan pemeriksaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan kotangen sebagai hasil bagi, lalu kenali turunan penyebutnya, kemudian tuliskan hasil logaritma dengan tanda yang benar, misalnya cot x menjadi ln|sin x|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫cot x dx = ln|sin x| + C, sedangkan ∫tan x dx = −ln|cos x| + C. Latihan: periksa kedua hasil dengan menurunkannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kotangen berpangkat; bentuk itu memerlukan pengurangan pangkat pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menegaskan pola hasil bagi. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 antiturunan kotangen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda kedua hasil karena menganggap tangen dan kotangen bersifat simetris sepenuhnya.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kali sekan dengan tangen dan kosekan dengan kotangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai pasangan turunan sekan dan kosekan untuk mengintegrasikan hasil kali yang sesuai, lalu memeriksa tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan sec x adalah sec x tan x</li>
    <li>Turunan csc x adalah −csc x cot x</li>
    <li>Contoh ∫sec x tan x dx dan ∫csc x cot x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali sekan dengan tangen adalah turunan sekan, dan hasil kali kosekan dengan kotangen adalah negatif turunan kosekan. Keduanya memberi antiturunan yang sangat singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali pasangan hasil kalinya, lalu pilih pasangan turunan yang sesuai, kemudian periksa tandanya, misalnya sec x tan x kembali ke sec x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sec x tan x dx = sec x + C, dan ∫csc x cot x dx = −csc x + C. Latihan: hitung ∫2 sec x tan x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sekan berpangkat dua atau lebih; bentuk itu dibahas pada Buku 11 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab C dan menjadi bekal Bab 19. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 hasil kali sekan dan tangen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan antiturunan csc x cot x sebagai csc x tanpa tanda negatif.</p>

  </details>

  <details>
  <summary><h3>D. Sekan dan kosekan tunggal: bentuk yang memerlukan penulisan khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bahwa antiturunan sec x dan csc x tidak termasuk bentuk dasar, lalu mengenali bentuk bakunya bila muncul pada tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan sec x dan csc x tidak masuk daftar dasar</li>
    <li>Bentuk baku yang memuat ln|sec x + tan x|</li>
    <li>Contoh ∫sec x dx dan ∫csc x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Antiturunan sekan tunggal memuat logaritma dari gabungan sekan dan tangen, bukan bentuk sederhana. Kekhususan ini membuatnya ditempatkan di luar daftar dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bahwa bentuknya bukan hasil kali, lalu cari bentuk baku pada tabel, kemudian periksa dengan penurunan, misalnya sec x menghasilkan ln|sec x + tan x|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫sec x dx = ln|sec x + tan x| + C, dan ∫csc x dx = ln|csc x − cot x| + C. Latihan: periksa ∫sec x dx dengan menurunkan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bentuk baku itu; penurunannya memerlukan perkalian dengan bentuk sekawan yang dibahas pada Buku 11 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi alasan keberadaan Bab 19. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 antiturunan sekan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ∫sec x dx termasuk bentuk dasar seperti ∫sec²x dx, sehingga hasilnya ditulis tan x.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: antiturunan yang hanya sah pada selang tanda tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang tempat antiturunan tangen dan kotangen sah, lalu menuliskan hasilnya dengan tanda mutlak yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik nol kosinus dan sinus sebagai batas selang</li>
    <li>Fungsi nilai mutlak di dalam logaritma</li>
    <li>Contoh antiturunan tan x pada (0, π/2) dan (π/2, π)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Antiturunan tangen dan kotangen memuat logaritma dari fungsi yang berubah tanda. Nilai mutlak diperlukan agar hasilnya sah pada kedua selang, dan batas selang harus disebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik nol penyebutnya, lalu tentukan selang yang bersambung, kemudian tuliskan hasil dengan nilai mutlak, misalnya tan x pada (0, π/2) dan (π/2, π).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antiturunan tan x adalah −ln|cos x| + C, dan konstanta pada kedua selang boleh berbeda. Latihan: tentukan selang sah antiturunan cot x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi sepotong yang menyatukan dua selang; bentuk itu menjadi bahan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyerahkan pembaca ke keluarga logaritma Bab 9. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 batas selang antiturunan trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ln(cos x) tanpa nilai mutlak, sehingga hasilnya tidak terdefinisi pada separuh domain.</p>

  </details>

</details>
