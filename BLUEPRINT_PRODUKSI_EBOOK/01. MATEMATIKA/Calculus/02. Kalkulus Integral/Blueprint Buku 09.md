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
