<h1>Perumusan Persamaan Rekursi dari Masalah</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 06. Matematika Diskrit | Rumpun 03. Rekursi dan Fungsi Pembangkit | Blueprint Buku 12 | 20 Bab | 113 Subbab</p>
<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan pembahasan pada pemodelan dan perumusan masalah diskret menjadi relasi rekursi beserta kondisi awal, rentang keberlakuan, klasifikasi struktural, audit kesalahan, dan verifikasi suku kecil. Metode penyelesaian substitusi dan penjumlahan menjadi milik Buku 13, solusi rekursi homogen berkoefisien konstan (akar karakteristik) menjadi milik Buku 14, solusi rekursi tak-homogen menjadi milik Buku 15, fungsi pembangkit menjadi milik Buku 16, dan teori limit barisan menjadi milik cabang Calculus Buku 29.</p>
<p><strong>Sasaran Pembaca &amp; Prasyarat:</strong> Mahasiswa tingkat awal matematika, ilmu komputer, dan teknik, serta pembelajar mandiri yang telah memahami aljabar dasar, notasi himpunan, fungsi, dan prinsip pencacahan dasar (aturan penjumlahan dan perkalian pada rumpun 01 Matematika Diskrit).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>Brualdi, R. A. (2010).</strong> <em>Introductory Combinatorics</em> (ed. ke-5). Upper Saddle River, NJ: Pearson Prentice Hall. ISBN 978-0-13-602040-0. (Bab 2.5, 6.3, 7.1–7.3, 13.3).</li>
  <li><strong>Bousch, T. (2014).</strong> Sebagaimana dikutip dalam <em>A New Lower Bound for the Towers of Hanoi Problem</em>, <em>The Electronic Journal of Combinatorics</em>, Vol. 23, Issue 1, Paper #P1.22 (2016) — bukti optimalitas algoritma Frame–Stewart untuk 4 tiang.</li>
  <li><strong>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022).</strong> <em>Introduction to Algorithms</em> (ed. ke-4). Cambridge, MA: MIT Press. ISBN 978-0-262-36750-9. (Bab 2.3, 4.1–4.2, 7.2, 12.1, 15.2).</li>
  <li><strong>Epp, S. S. (2020).</strong> <em>Discrete Mathematics with Applications</em> (ed. ke-5). Boston: Cengage Learning. ISBN 978-1-337-69419-3. (Bab 5.6 &amp; 5.8).</li>
  <li><strong>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994).</strong> <em>Concrete Mathematics: A Foundation for Computer Science</em> (ed. ke-2). Reading, MA: Addison-Wesley. ISBN 978-0-201-55802-9. (Bab 1.1–1.3, 2.1, 7.1).</li>
  <li><strong>OEIS Foundation Inc.</strong> <em>The On-Line Encyclopedia of Integer Sequences</em>: A000041 (partisi bilangan bulat), A000108 (bilangan Catalan), A000110 (bilangan Bell), A000127 (daerah lingkaran oleh tali), A000225 (Menara Hanoi 3 tiang), A007664 (Reve's puzzle / Menara Hanoi 4 tiang), dan A008277 (bilangan Stirling jenis kedua).</li>
  <li><strong>Rosen, K. H. (2019).</strong> <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). New York: McGraw-Hill Education. ISBN 978-1-259-67651-2. (Bab 2.4, 5.4, 8.1–8.2, 8.5, 10.2, 11.1).</li>
  <li><strong>Stanley, R. P. (2012).</strong> <em>Enumerative Combinatorics, Volume 1</em> (ed. ke-2). Cambridge: Cambridge University Press. ISBN 978-1-107-01542-5; DOI: 10.1017/CBO9781139058520. (Bab 1.1–1.2, 1.5, 1.7, 1.9, 2.2, 4.7).</li>
</ul>

<h2>Daftar Bab Buku 12</h2>

<details>
<summary><h2>Bab 1: Gagasan Dasar Relasi Rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan deskripsi barisan secara rekursif dari bentuk tertutup, memperkenalkan reduksi masalah ke submasalah berukuran lebih kecil, dan menguji kewajaran model lewat suku awal serta batas kasus kosong.</p>

  <details>
  <summary><h3>A. Ketergantungan masalah pada versi lebih kecil</h3></summary>
  <p><strong>Catatan:</strong> Menelaah prinsip dekomposisi masalah berukuran n menjadi satu atau lebih submasalah sejenis berukuran lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bagaimana solusi ukuran n dibangun dari solusi ukuran k &lt; n serta mengidentifikasi syarat penghentian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi parameter ukuran n pada masalah diskret</li>
    <li>Sifat swa-serupa (self-similarity) struktur penghitungan</li>
    <li>Pembedaan reduksi independen dari dependensi melingkar</li>
    <li>Syarat penghentian agar proses pemanggilan berakhir berhingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan bilangan bulat (a_n) dengan indeks n ∈ N_0 atau n ∈ Z^+; submasalah berukuran k dengan k &lt; n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka reduksi: (1) tetapkan ukuran n; (2) isolasi keputusan terakhir atau unsur ke-n; (3) nyatakan sisa konfigurasi sebagai submasalah berindeks k kurang dari n; (4) verifikasi himpunan kasus tidak saling bertumpuk. Sumber: Rosen (2019, Bab 8.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memanjat tangga n anak tangga dengan langkah 1 atau 2. Langkah terakhir bisa 1 anak tangga (sisa n-1) atau 2 anak tangga (sisa n-2), menghasilkan a_n = a_{n-1} + a_{n-2}. Latihan: rumuskan relasi untuk langkah 1, 2, atau 3 anak tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merumuskan pola dependensi kualitatif dan persamaan rekursinya; pencarian solusi eksplisit diserahkan ke Buku 13–15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan fondasi untuk seluruh bab perumusan rekursi berikutnya, terutama Bab 2 tentang prosedur sistematis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaitkan a_n kembali ke a_n sendiri tanpa menurunkan indeks sehingga tercipta siklus tak hingga.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi persamaan rekursi dan contoh Menara Hanoi</h3></summary>
  <p><strong>Catatan:</strong> Membedah struktur formal relasi rekursi menggunakan teka-teki Menara Hanoi tiga tiang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan bagian persamaan utama, kondisi awal, dan domain indeks pada model Menara Hanoi H_n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga aturan pemindahan cakram pada tiang asal, bantu, dan tujuan</li>
    <li>Pemisahan pemindahan n-1 cakram teratas dan cakram terbesar</li>
    <li>Verifikasi nilai H_1 = 1, H_2 = 3, H_3 = 7, H_4 = 15</li>
    <li>Makna masing-masing komponen dalam H_n = 2H_{n-1} + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H_n = jumlah minimum langkah memindahkan n cakram antar tiang dengan aturan cakram besar tak boleh di atas cakram kecil; domain n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dekomposisi: pindahkan n-1 cakram teratas ke tiang bantu (H_{n-1} langkah), pindahkan cakram ke-n ke tiang tujuan (1 langkah), pindahkan n-1 cakram dari bantu ke tujuan (H_{n-1} langkah). Diperoleh H_n = 2H_{n-1} + 1 dengan H_1 = 1. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 3 cakram, H_3 = 2H_2 + 1 = 2(3) + 1 = 7 langkah. Latihan: lacak urutan lengkap pemindahan untuk n = 2 dan buktikan H_0 = 0 konsisten dengan H_1 = 2H_0 + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada tiga tiang klasik; varian empat tiang (Frame–Stewart) dibahas penuh di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prototipe rekursi linear tak-homogen orde satu yang dipakai ulang dalam Bab 12 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung langkah cakram terbesar sebagai 2 alih-alih 1 atau lupa bahwa n-1 cakram harus dipindahkan dua kali.</p>
  </details>

  <details>
  <summary><h3>C. Membedakan relasi rekursi dari rumus tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mengontraskan definisi rekursif (implisit) dengan bentuk tertutup (eksplisit) dari sisi komputasi dan pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan apakah suatu ekspresi merupakan relasi rekursi, rumus tertutup, atau persamaan campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik rumus tertutup f(n) yang langsung dihitung dari n</li>
    <li>Karakteristik relasi rekursi yang membutuhkan suku sebelumnya</li>
    <li>Contoh pasangan setara: H_n = 2H_{n-1}+1 vs H_n = 2^n - 1</li>
    <li>Kelebihan rekursi saat merancang model dari masalah nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk tertutup: a_n = g(n) tanpa memuat a_k untuk k &lt; n. Relasi rekursi: a_n = F(n, a_{n-1}, ..., a_{n-r}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji klasifikasi: periksa apakah ruas kanan masih memuat simbol barisan yang sama. Jika ya dan indeksnya lebih kecil dari n, ekspresi tersebut relasi rekursi; jika hanya fungsi dari n dan konstanta, ia rumus tertutup. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan a_n = n·a_{n-1} (a_0 = 1) dengan a_n = n!. Hitung a_4 lewat keduanya untuk memastikan nilai 24. Latihan: klasifikasikan lima ekspresi barisan termasuk jumlah kuadrat S_n = S_{n-1} + n^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan cara mengonversi relasi rekursi ke rumus tertutup karena itu domain Buku 13–15.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada sifat notasi indeks di Bab 14 dan memberi konteks batas buku terhadap Buku 13–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bentuk tertutup selalu lebih baik untuk pemodelan padahal banyak masalah lebih transparan dalam bentuk rekursif.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi suku kecil dan tabel periksa</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel verifikasi nilai kecil secara manual untuk mendeteksi kesalahan perumusan sejak dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel evaluasi suku awal dan mencocokkannya dengan pencacahan langsung (brute force).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan nilai uji n = 0, 1, 2, 3, 4 sesuai domain masalah</li>
    <li>Pencacahan eksplisit semua konfigurasi yang sah pada n kecil</li>
    <li>Perbandingan baris per baris antara hasil pencacahan dan rumus rekursi</li>
    <li>Dokumentasi selisih bila terjadi ketidaksesuaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a_n^{(uji)} = hasil pencacahan manual; a_n^{(rek)} = hasil evaluasi persamaan rekursi pada indeks yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit cepat: (1) daftar semua objek valid untuk n minimal hingga tiga indeks berurutan; (2) hitung a_n^{(rek)} dari kondisi awal; (3) periksa a_n^{(uji)} = a_n^{(rek)} untuk seluruh titik uji; (4) jika berbeda, periksa duplikasi atau kasus hilang. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pembagian bidang oleh n garis dalam posisi umum, pencacahan manual memberi L_0=1, L_1=2, L_2=4, L_3=7 yang cocok dengan L_n = L_{n-1} + n. Latihan: verifikasi barisan Fibonacci untuk jumlah pasangan kelinci hingga bulan ke-5.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji suku kecil bersifat perlu tetapi tidak cukup sebagai bukti formal untuk semua n; pembuktian induksi dirujuk ke cabang Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi Bab 17 (verifikasi suku awal dan dugaan pola).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menguji di n = 1 saja sehingga kesalahan pada koefisien atau suku kedua terlewat.</p>
  </details>

  <details>
  <summary><h3>E. Rekursi dari pola bilangan vs rekursi dari konteks</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perumusan berbasis aturan struktural masalah dari sekadar menebak pola angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan struktural di balik suatu relasi rekursi tanpa bergantung pada ekstrapolasi numerik buta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko overfitting pada tebakan barisan angka semata</li>
    <li>Pentingnya argumen kombinatorial atau mekanisme proses</li>
    <li>Contoh kegagalan ekstrapolasi: jumlah maksimum daerah lingkaran oleh n tali (1, 2, 4, 8, 16, 31)</li>
    <li>Kriteria kelayakan alasan matematis suatu model rekursi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan Moser: M(n) = C(n,4) + C(n,2) + 1; lima suku pertama 1, 2, 4, 8, 16 tetapi suku keenam adalah 31, bukan 32.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji struktural: ajukan pertanyaan 'mengapa suku ke-n bertambah tepat sebesar selisih tersebut?'. Tunjukkan pemetaan bijektif antara kasus ukuran n dan himpunan kasus berukuran lebih kecil. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan barisan daerah piringan pizza (1, 2, 4, 8, 16, 31) yang gagal ditebak sebagai 2^{n-1} dengan daerah garis lurus di bidang. Latihan: berikan argumen struktural mengapa setiap garis ke-n menambah tepat n daerah baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema polinomial interpolasi Lagrange untuk mencocokkan barisan sembarang.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 1D dan menjadi peringatan awal sebelum Bab 17B tentang menebak pola.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci rumus hanya karena cocok pada tiga atau empat angka pertama tanpa dasar mekanisme.</p>
  </details>

  <details>
  <summary><h3>F. Interpretasi kasus batas n = 0 dan himpunan kosong</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah n = 0 memiliki makna kombinatorial yang sah dan bagaimana nilainya ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan nilai a_0 secara konsisten menggunakan konsep konfigurasi kosong atau langkah nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan domain mulai n = 0 dan mulai n = 1</li>
    <li>Prinsip konfigurasi kosong: tepat 1 cara tidak memilih apa pun</li>
    <li>Uji mundur dari persamaan rekursi untuk memvalidasi a_0</li>
    <li>Kapan a_0 tidak terdefinisi dalam konteks fisik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a_0 ∈ Z_{≥0}; jika persamaan orde-1 berlaku untuk n ≥ 1, maka a_0 ditentukan dari a_1 = F(1, a_0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penetapan: periksa apakah ada tepat satu objek berukur nol (string kosong ε, jalur panjang nol, himpunan kosong ∅). Kemudian uji apakah memasukkan nilai a_0 ke rumus n = 1 menghasilkan nilai a_1 yang sudah terbukti. (Stanley, 2012, Bab 1.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk jumlah string biner panjang n, a_0 = 1 (string kosong ε), cocok dengan a_1 = 2a_0 = 2. Sebaliknya, pada masalah pembagian koin positif dengan batas minimal tertentu, uji n = 0 harus hati-hati. Latihan: tentukan nilai H_0 dan L_0 beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsistensi model diskret; tidak membahas konvensi fungsi Gamma atau perluasan analitik ke bilangan riil negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung bagi Bab 3 tentang kondisi awal dan Bab 14 tentang rentang indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan a_0 = 0 secara refleks untuk semua soal penghitungan padahal objek kosong sering bernilai 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Langkah Sistematis Merumuskan Rekursi dari Soal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan protokol lima tahap untuk menerjemahkan narasi masalah ke dalam relasi rekursi yang terstruktur, mulai dari definisi keadaan, pemecahan kasus saling lepas, hingga audit akhir.</p>

  <details>
  <summary><h3>A. Mendefinisikan variabel keadaan dan parameter ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kalimat soal menjadi definisi kuantitas a_n yang presisi beserta satuannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis kalimat definisi variabel a_n yang bebas ambiguitas untuk beragam soal cerita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih objek yang dihitung dan parameter ukuran tunggal n</li>
    <li>Menentukan kapan diperlukan lebih dari satu parameter (a_{n,k})</li>
    <li>Menyertakan semua kendala soal di dalam definisi a_n</li>
    <li>Memeriksa apakah satuan atau dimensi konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi standar: 'Misalkan a_n menyatakan banyaknya ... berukuran n yang memenuhi ...'. Untuk dua dimensi: a_{n,k}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol penamaan: (1) garis bawahi kata benda yang dihitung; (2) identifikasi besaran yang membesar; (3) cantumkan syarat larangan langsung di kalimat definisi; (4) cek apakah definisi cukup untuk membangun kasus n dari n-1. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alih-alih 'misalkan a_n adalah string', tulis 'misalkan a_n adalah banyaknya string biner panjang n tanpa dua angka 0 berurutan'. Latihan: ubah tiga soal cerita (anak tangga, amplop, investasi bulanan) menjadi definisi a_n yang presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada perumusan definisi; manipulasi aljabar dan penyelesaian sistem dua variabel berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah wajib sebelum Bab 2B (dekomposisi kasus) dan Bab 13 (rekursi bersyarat).</p>
  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan a_n terlalu kabur sehingga syarat penting seperti 'tanpa pengulangan berurutan' hilang saat menyusun rumus.</p>
  </details>

  <details>
  <summary><h3>B. Memilih titik potong: keputusan pertama vs terakhir</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah lebih mudah mempartisi konfigurasi ukuran n berdasarkan elemen pertama, elemen terakhir, atau blok ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan strategi dekomposisi ujung kiri dan ujung kanan lalu memilih yang menghasilkan kasus saling lepas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi memotong elemen ke-n (ujung kanan) pada barisan dan string</li>
    <li>Strategi memotong elemen ke-1 (ujung kiri) pada pohon dan rekursi waktu</li>
    <li>Strategi pemotongan di tengah untuk struktur simetris atau divide-and-conquer</li>
    <li>Kriteria kesederhanaan sisa submasalah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika S_n adalah himpunan semua objek valid berukuran n, kita mempartisi S_n = ⋃_{i=1}^m C_i dengan C_i ∩ C_j = ∅ untuk i ≠ j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji partisi: pastikan setiap objek valid berukuran n jatuh tepat pada satu kasus C_i. Untuk setiap C_i, buktikan ada korespondensi satu-ke-satu dengan objek valid berukuran k_i kurang dari n (plus kemungkinan pilihan elemen ujung). Sumber: Brualdi (2010, Bab 7.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyusun papan 2×n dengan ubin 2×1 dan 1×2. Memotong dari ujung kanan memberi 2 kasus: satu ubin vertikal (sisa 2×(n-1)) atau dua ubin horizontal bertumpuk (sisa 2×(n-2)). Latihan: bandingkan pemotongan kiri vs kanan untuk kata ternari tanpa '00'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pembangkit untuk menangani banyak titik potong sekaligus (milik Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti kerja bagi Bab 5 (susunan), Bab 6 (pengubinan), dan Bab 10 (pohon).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dua kasus yang sama-sama mencakup konfigurasi tertentu sehingga terjadi penghitungan ganda.</p>
  </details>

  <details>
  <summary><h3>C. Menerjemahkan kasus menjadi suku penjumlahan dan koefisien</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi masing-masing kasus partisi menggunakan aturan penjumlahan dan perkalian kombinatorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan suku rekursi lengkap dengan koefisien pengali yang tepat dan suku non-homogen bila ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penjumlahan untuk menggabungkan kasus saling lepas</li>
    <li>Aturan perkalian untuk pilihan independen pada elemen ujung</li>
    <li>Munculnya suku konstan atau fungsi f(n) di luar variabel rekursi</li>
    <li>Memastikan koefisien tidak bergantung secara keliru pada ukuran n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a_n = ∑_{i=1}^m c_i · a_{n - d_i} + g(n), di mana c_i adalah banyaknya pilihan untuk blok ujung kasus ke-i dan g(n) adalah kontribusi non-rekursif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perakitan: (1) hitung banyaknya cara mengisi elemen ujung untuk tiap kasus i; (2) kalikan dengan ukuran sisa submasalah a_{n-d_i}; (3) jumlahkan seluruh kasus yang saling lepas; (4) tambahkan objek khusus yang tidak berasal dari submasalah lebih kecil. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: string ternari (0,1,2) tanpa dua angka 0 berurutan: akhir '1' atau '2' memberi 2·a_{n-1}; akhir '0' memaksa karakter ke-(n-1) berupa '1' atau '2', memberi 2·a_{n-2}. Total: a_n = 2a_{n-1} + 2a_{n-2}. Latihan: ubah aturan ke alfabet 4 huruf tanpa '00'.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbatas pada perumusan persamaan; penentuan solusi homogen/non-homogen dibahas pada Buku 14 dan Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip pencacahan dasar (rumpun 01 cabang ini) dengan persamaan rekursi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan koefisien dan suku rekursi secara terbalik atau lupa mengalikan dengan jumlah pilihan huruf ujung.</p>
  </details>

  <details>
  <summary><h3>D. Menetapkan rentang indeks keberlakuan persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan secara eksplisit nilai n terkecil saat persamaan rekursi mulai sah secara logika maupun matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas bawah domain n agar seluruh indeks di ruas kanan tetap berada dalam domain yang terdefinisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung selisih indeks maksimum d_max = max(d_i)</li>
    <li>Syarat agar n - d_max ≥ n_0 (indeks awal terkecil)</li>
    <li>Kasus khusus ketika argumen rekursi tidak boleh bernilai 0 atau negatif</li>
    <li>Penulisan rentang 'untuk n ≥ k' atau 'untuk setiap n &gt; k'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika indeks awal yang valid adalah n_0 dan persamaan memuat a_{n-d_1}, ..., a_{n-d_r}, maka batas bawah formal adalah n ≥ n_0 + max(d_1, ..., d_r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengecekan domain: substitusi kandidat n terkecil ke setiap suku di ruas kanan. Pastikan tidak ada suku berindeks negatif atau mengacu pada keadaan fisik yang tidak bermakna. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = a_{n-1} + a_{n-2} dengan n_0 = 0, persamaan baru berlaku untuk n ≥ 2; nilai a_0 dan a_1 harus ditetapkan terpisah sebagai kondisi awal. Latihan: tentukan rentang berlaku untuk b_n = 3b_{n-1} - b_{n-3} bila b_1, b_2, b_3 adalah kondisi awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pergeseran indeks untuk tujuan transformasi aljabar penyelesaian (dipelajari pada Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 3B (banyaknya kondisi awal) dan Bab 14B (notasi rentang).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis persamaan orde-2 untuk 'n ≥ 1' padahal suku a_{-1} tidak didefinisikan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit mandiri sebelum mengunci rumusan</h3></summary>
  <p><strong>Catatan:</strong> Menguji kembali seluruh bagian model rekursi dengan empat kriteria: kelengkapan kasus, ketidaktumpangan, domain, dan uji nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit rumusan rekursi miliknya sendiri menggunakan protokol empat poin sebelum beralih ke tahap penyelesaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kelengkapan (exhaustive): adakah konfigurasi valid yang terlewat?</li>
    <li>Uji saling lepas (disjoint): adakah konfigurasi valid yang terhitung dua kali?</li>
    <li>Uji domain &amp; kondisi awal: cukupkah nilai awal untuk memulai evaluasi?</li>
    <li>Uji dua langkah evaluasi manual ke depan dan pembandingan brute force</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa C = {Lengkap, Saling Lepas, Domain Sah, Uji Suku Cocok}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan empat uji berurutan pada setiap model baru. Jika satu uji gagal, catat jenis kegagalan (kurang hitung, lebih hitung, domain bocor, atau salah nilai awal) dan kembali ke langkah 2B atau 2C. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.1–1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengaudit rumusan salah untuk string biner tanpa '00': jika seseorang menulis a_n = a_{n-1} + a_{n-1}, uji suku n=2 menghasilkan 4 padahal pencacahan manual hanya {01,10,11} = 3 (gagal uji saling lepas). Latihan: audit tiga rumusan rekursi dari soal teman/latihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit berfokus pada kebenaran formulasi, bukan optimasi waktu komputasi atau reduksi orde.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang penutup Bab 2 sekaligus kerangka evaluasi bagi Bab 15 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap rumus benar hanya karena terlihat simetris atau mirip dengan contoh klasik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Penetapan dan Kecukupan Kondisi Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas peran kondisi awal dalam menentukan keunikan barisan rekursif, hubungan antara orde persamaan dan jumlah nilai awal yang dibutuhkan, serta cara menurunkannya dari konteks soal.</p>

  <details>
  <summary><h3>A. Mengapa relasi rekursi saja tidak menentukan barisan unik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu relasi rekursi yang sama mendefinisikan tak hingga banyak barisan berbeda jika kondisi awal tidak dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan minimal dua barisan berbeda yang mematuhi relasi rekursi identik tetapi memiliki kondisi awal berlainan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan rekursi sebagai aturan transisi, bukan daftar angka</li>
    <li>Contoh klasik: Fibonacci vs bilangan Lucas</li>
    <li>Pergeseran barisan akibat perubahan a_0 atau a_1</li>
    <li>Makna ketunggalan solusi (uniqueness) secara induktif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua barisan (a_n) dan (b_n) memenuhi F_n = F_{n-1} + F_{n-2}; Fibonacci: F_0=0, F_1=1; Lucas: L_0=2, L_1=1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan perbedaan secara langsung dengan menghitung lima suku pertama untuk dua pasang kondisi awal berbeda pada relasi yang sama. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: relasi x_n = 2x_{n-1} menghasilkan 1, 2, 4, 8 bila x_0 = 1, tetapi 3, 6, 12, 24 bila x_0 = 3. Latihan: evaluasi x_n = x_{n-1} + x_{n-2} hingga n = 6 dengan (x_0, x_1) = (1, 1) dan (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketunggalan nilai suku per suku; tidak membuktikan keberadaan solusi umum ruang vektor (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1F dan mengarah ke Bab 3B tentang jumlah minimum kondisi awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi awal dalam jawaban akhir sehingga rumusan tidak dapat dipakai menghitung suku tertentu.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan jumlah minimum kondisi awal dari orde rekursi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan orde r dari relasi rekursi dengan jumlah nilai awal wajib yang dibutuhkan agar evaluasi dapat dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan secara tepat berapa banyak kondisi awal yang diperlukan untuk relasi rekursi linier maupun non-linier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jarak mundur terjauh (order/orde) r</li>
    <li>Aturan dasar: rekursi orde-r dengan rentang n ≥ n_0 + r butuh r nilai awal</li>
    <li>Kasus jeda tidak berurutan seperti a_n = a_{n-1} + a_{n-3}</li>
    <li>Pengecualian pada rekursi pembagian indeks seperti a_n = a_{⌊n/2⌋} + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a_n = F(n, a_{n-1}, ..., a_{n-r}) pada n ≥ n_0 + r, dibutuhkan himpunan awal {a_{n_0}, a_{n_0+1}, ..., a_{n_0+r-1}}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan: identifikasi suku dengan indeks terkecil yang muncul di ruas kanan (misal a_{n-r}). Maka indeks dari n_0 sampai n_0 + r - 1 tidak bisa dihitung oleh persamaan utama sehingga wajib disediakan sebagai kondisi awal. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = a_{n-1} + a_{n-3} untuk n ≥ 3 membutuhkan 3 nilai awal (a_0, a_1, a_2) meskipun suku a_{n-2} tidak tampil. Latihan: tentukan jumlah dan indeks kondisi awal untuk a_n = a_{n-2} + a_{n-4} bila n ≥ 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus syarat batas tidak berurutan (boundary value problem) yang diselesaikan di buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat untuk Bab 9 (derajat/orde rekursi) dan Bab 12 (klasifikasi formal).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah kondisi awal sama dengan banyaknya suku di ruas kanan, bukan indeks mundur terjauh.</p>
  </details>

  <details>
  <summary><h3>C. Studi dua kondisi awal berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan memvalidasi dua nilai awal pada masalah kombinatorial orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan dua kondisi awal secara akurat dari pencacahan langsung untuk soal pengubinan dan kata bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan a_0 dan a_1 biasanya lebih mudah daripada a_1 dan a_2</li>
    <li>Memverifikasi apakah nilai a_2 dari rumus cocok dengan pencacahan langsung</li>
    <li>Contoh pada tangga 1-2 dan string tanpa '11'</li>
    <li>Pengaruh penggeseran indeks pada pasangan nilai awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (a_0, a_1) atau (a_1, a_2) tergantung batas bawah domain yang paling alami bagi pembaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung a_1 dan a_2 secara langsung dengan mendaftar semua objeknya; (2) bila domain mengizinkan n = 0, tetapkan a_0 dan uji a_2 = c_1 a_1 + c_2 a_0; (3) pilih pasangan indeks terkecil yang jelas secara makna. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengubinan papan 2×n dengan domino: a_1 = 1 (satu ubin vertikal), a_2 = 2 (dua vertikal atau dua horizontal). Dengan a_0 = 1, a_2 = a_1 + a_0 = 2 cocok! Latihan: cari pasangan kondisi awal untuk domino pada papan 2×n yang melarang tiga ubin vertikal berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas dua kondisi awal saja; sistem orde tiga ke atas diulas di Bab 12 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun ketelitian sebelum masuk ke Bab 14 (masalah khusus latihan kondisi awal).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuliskan a_0 = 0, a_1 = 1 untuk setiap soal mirip Fibonacci padahal banyak soal berawal dari (1, 1) atau (1, 2).</p>
  </details>

  <details>
  <summary><h3>D. Menurunkan kondisi awal implisit dari kalimat soal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kalimat tersirat dalam soal cerita yang menyembunyikan nilai awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak kondisi awal yang tidak tertulis secara eksplisit sebagai 'a_0 = ...'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frasa pemicu: 'pada mulanya', 'saldo awal', 'tanpa langkah', 'sebuah garis'</li>
    <li>Penerjemahan 'satu buah' pada kasus n = 1</li>
    <li>Deteksi kasus di mana soal lupa menyebutkan nilai awal</li>
    <li>Cara memverifikasi kewajaran nilai tersirat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan bahasa alami → persamaan batas, misalnya 'investasi awal Rp5.000.000' → S_0 = 5.000.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua kalimat yang menyatakan kondisi waktu t = 0 atau ukuran terkecil dalam soal. Ubah ke notasi simbolik menggunakan definisi a_n yang sudah dibuat di Bab 2A. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sebuah bakteri membelah tiap jam; mula-mula ada 10 sel' memberi P_0 = 10, bukan P_1 = 10. Latihan: identifikasi kondisi awal tersirat dari soal pemotongan kue, pinjaman bulanan, dan menara koin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode estimasi statistik untuk data awal yang tidak diketahui (ranah Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terpakai di Bab 4 (pertumbuhan) dan Bab 16 (tabungan/keuangan).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara waktu mulai t = 0 (mula-mula) dan akhir periode pertama t = 1.</p>
  </details>

  <details>
  <summary><h3>E. Konsistensi antara kondisi awal berlebih (overdetermined)</h3></summary>
  <p><strong>Catatan:</strong> Menguji situasi ketika soal mencantumkan lebih banyak nilai awal daripada orde relasi rekursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi apakah kondisi awal tambahan konsisten atau justru menandakan batas berlaku persamaan harus digeser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kondisi awal berlebih yang konsisten vs kontradiktif</li>
    <li>Fenomena transien pada suku kecil (misal n = 1 berbeda pola)</li>
    <li>Strategi menggeser batas bawah domain ke n ≥ k</li>
    <li>Mendokumentasikan nilai khusus sebagai pengecualian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila orde r tetapi nilai diberikan hingga a_m dengan m ≥ n_0 + r, periksa apakah a_j = F(j, ...) untuk seluruh j ∈ [n_0+r, m].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi persamaan rekursi untuk seluruh indeks tumpang tindih. Jika ada satu ketidakcocokan, persempit domain berlaku persamaan utama ke setelah indeks tersebut dan catat nilai sebelumnya sebagai kondisi awal eksplisit. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal aturan biaya parkir menetapkan tarif flat 1 jam pertama berbeda dari pola per jam berikutnya; maka rekursi baru berlaku untuk n ≥ 2. Latihan: periksa apakah himpunan awal a_0 = 1, a_1 = 2, a_2 = 5 cocok dengan a_n = 2a_{n-1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbatas pada deteksi dan pencatatan rentang; tidak membahas pemodelan regresi untuk menyamakan data tidak konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke Bab 13 (rekursi bersyarat) dan Bab 15A (audit kondisi awal).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang salah satu nilai awal yang bertentangan tanpa mengecek apakah persamaan utamanya memang baru berlaku setelah transien.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Perumusan Rekursi pada Model Pertumbuhan dan Populasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan proses pertumbuhan diskret—bakteri, populasi bertingkat usia, penyebaran informasi, dan keterbatasan kapasitas—menjadi relasi rekursi linear maupun tak-linear.</p>

  <details>
  <summary><h3>A. Pertumbuhan proporsional per periode waktu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan model pertumbuhan diskret di mana perubahan populasi sebanding dengan ukuran periode sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun relasi rekursi pertumbuhan dengan laju konstan r serta membedakan laju bersih dari faktor pengali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan P_n - P_{n-1} = r·P_{n-1} dengan P_n = (1+r)·P_{n-1}</li>
    <li>Penambahan tetap (imigrasi/migrasi) sebagai suku konstan</li>
    <li>Konversi satuan waktu (jam ke hari, bulan ke tahun)</li>
    <li>Interpretasi kasus r &lt; 0 (peluruhan atau penyusutan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_n = (1 + r)P_{n-1} + c, di mana r = laju pertumbuhan per periode (rasio tak berdimensi) dan c = perubahan tetap per periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) tetapkan panjang satu langkah waktu Δt; (2) catat populasi awal P_0; (3) tulis neraca populasi: P_n = P_{n-1} + kelahiran - kematian + migrasi; (4) sederhanakan koefisien. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kultur bakteri bertambah 15% per jam dan setiap akhir jam diambil 200 sel untuk sampel. Model: P_n = 1,15·P_{n-1} - 200. Latihan: rumuskan model populasi ikan di kolam yang berbiak 10% per bulan dengan panen tetap 50 ekor.</p>
  <h4>Batas Cakupan</h4>
  <p>Model diskret waktu tetap; model persamaan diferensial kontinu dP/dt = rP dibahas di cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar konseptual bagi Bab 16 tentang tabungan dan bunga majemuk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis P_n = r·P_{n-1} alih-alih (1+r)·P_{n-1} ketika r menyatakan persentase pertambahan.</p>
  </details>

  <details>
  <summary><h3>B. Model populasi dengan jeda kematangan (model Fibonacci)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pertumbuhan populasi yang membutuhkan jeda waktu sebelum individu baru dapat bereproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi rekursi orde dua atau lebih ketika individu baru belum langsung subur pada periode pertamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan jeda kematangan 1 periode pada pasangan kelinci Fibonacci</li>
    <li>Pemisahan populasi menjadi kelompok muda dan dewasa</li>
    <li>Generalisasi ke jeda k periode: P_n = P_{n-1} + P_{n-k}</li>
    <li>Keterbatasan asumsi biologis (tanpa kematian, sumber daya tak terbatas)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_n = total pasangan di akhir bulan n; P_n = P_{n-1} + B_n, dengan B_n = kelahiran baru = jumlah dewasa = P_{n-2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan identitas neraca: semua pasangan bulan lalu masih hidup (P_{n-1}) ditambah pasangan yang berumur minimal dua bulan (P_{n-2}) melahirkan masing-masing satu pasangan baru. Sehingga P_n = P_{n-1} + P_{n-2}. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mulai 1 pasangan baru lahir di bulan 1 (P_1 = 1, P_2 = 1), maka P_3 = 2, P_4 = 3, P_5 = 5. Latihan: rumuskan jika setiap pasangan dewasa melahirkan 2 pasangan baru sekaligus setiap bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Murni model idealisasi diskret tanpa pemodelan kematian usia atau stokastik demografi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3C (dua kondisi awal) dengan sistem terkopel di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kelahiran baru sebagai P_{n-1} (termasuk bayi yang baru lahir bulan lalu) sehingga memperoleh pertumbuhan 2^n.</p>
  </details>

  <details>
  <summary><h3>C. Penyebaran informasi dan model pertumbuhan terbatas (logistik)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan situasi ketika laju pertumbuhan melambat karena keterbatasan kapasitas atau jumlah individu rentan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan relasi rekursi tak-linear logistik diskret untuk kapasitas lingkungan M.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pertumbuhan eksponensial gagal pada populasi tertutup</li>
    <li>Faktor penghambat proporsional terhadap (M - P_{n-1})</li>
    <li>Struktur kuadratik P_n = P_{n-1} + k·P_{n-1}(M - P_{n-1})</li>
    <li>Perbedaan kasus populasi jenuh dan osilasi sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M = kapasitas maksimum (daya dukung); k &gt; 0 parameter laju kontak/pertumbuhan; P_n ∈ [0, M].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perumusan: (1) nyatakan perubahan ΔP_n = P_n - P_{n-1} sebanding dengan jumlah yang sudah tahu/terisi (P_{n-1}) dan yang belum (M - P_{n-1}); (2) substitusi ke P_n = P_{n-1} + ΔP_n; (3) periksa titik tetap P = 0 dan P = M. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: desa dengan 1.000 penduduk mengalami penyebaran rumor. ΔP_n = 0,0002·P_{n-1}(1000 - P_{n-1}) dengan P_0 = 10. Hitung P_1 = 10 + 1,98 ≈ 12. Latihan: rumuskan versi normalisasi untuk fraksi x_n = P_n / M.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merumuskan model diskretnya; analisis bifurkasi, chaos, dan kestabilan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras linear vs non-linear yang dirangkum kembali di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah hasil P_n dapat melampaui M jika parameter k terlalu besar.</p>
  </details>

  <details>
  <summary><h3>D. Model pertumbuhan multi-tahap dengan tabel transisi</h3></summary>
  <p><strong>Catatan:</strong> Merangkai beberapa kelompok usia atau status menjadi sistem persamaan rekursi yang terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem rekursi dua hingga tiga variabel dari diagram transisi tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah populasi menjadi larva, remaja, dan dewasa</li>
    <li>Tingkat kelangsungan hidup s_i dan fekunditas b_i</li>
    <li>Menulis persamaan terpisah per kelas tanpa menggabungkan satuan</li>
    <li>Kondisi awal sebagai vektor keadaan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_n = jumlah individu kelas A pada tahap n; B_n = kelas B; transisi A_{n-1} → B_n dengan peluang/rasio s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan panah alur antar tahap untuk satu langkah waktu. Jumlahkan seluruh panah masuk ke setiap simpul untuk mendapatkan persamaan rekursi simpul tersebut. (Stanley, 2012, Bab 1.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanaman dua tahunan: benih (B_n) berasal dari tanaman dewasa (D_{n-1}) sebanyak 4·D_{n-1}; dewasa (D_n) adalah 50% benih tahun lalu yang bertahan, yaitu 0,5·B_{n-1}. Latihan: ubah ke tiga tahap dengan tingkat bertahan hidup berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyusun sistem persamaannya; diagonalisasi matriks Leslie dipelajari dalam Aljabar Linear.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk Bab 13D (sistem rekursi terkopel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kelangsungan hidup dari tahap n alih-alih tahap n-1.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kewajaran model pertumbuhan terhadap data terbatas</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah relasi rekursi pertumbuhan menghasilkan nilai positif, monoton, atau batas atas yang sesuai akal sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi tiga sifat kualitatif dasar (tanda, arah perubahan, skala) pada model pertumbuhan diskret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji non-negativitas P_n ≥ 0 untuk kondisi awal yang masuk akal</li>
    <li>Uji titik keseimbangan (fixed point) P* dengan substitusi P_n = P_{n-1} = P*</li>
    <li>Identifikasi kapan panen konstan menghabiskan populasi</li>
    <li>Membandingkan suku awal hasil model dengan realitas soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan P* memenuhi P* = F(P*). Jika P_n = (1+r)P_{n-1} - c, maka P* = c/r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi P_n = P_{n-1} = P* untuk mencari nilai konstan. Bandingkan P_0 dengan P* untuk memprediksi apakah barisan meningkat, tetap, atau menuju nol tanpa perlu menyelesaikan rumus tertutup. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P_n = 1,15·P_{n-1} - 200, titik keseimbangan P* = 200/0,15 ≈ 1.333,3. Jika P_0 = 1.000 &lt; P*, populasi akan terus menyusut! Latihan: cari ambang panen maksimum agar kolam ikan tidak punah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kestabilan Lyapunov atau teori sistem dinamik formal.</p>
  <h4>Keterkaitan</h4>
  <p>Membekali pengecekan kualitas sebelum masuk ke studi kasus keuangan di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap laju pertumbuhan positif otomatis menjamin populasi tidak punah meski ada pengurangan tetap besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Perumusan Rekursi pada String, Kode Biner, dan Susunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan inti kombinatorika diskret untuk membangun relasi rekursi pada barisan simbol (biner, ternari, alfabet) dengan berbagai larangan pola dan syarat paritas.</p>

  <details>
  <summary><h3>A. String biner tanpa dua bit 0 berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan relasi rekursi klasik untuk string biner yang melarang substring '00'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi string biner sah berdasarkan akhiran dan menurunkan relasi Fibonacci tergeser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi a_n = banyak string biner panjang n tanpa '00'</li>
    <li>Kasus akhiran '1': bebas diikuti dari a_{n-1}</li>
    <li>Kasus akhiran '0': wajib didahului '1', memberi a_{n-2}</li>
    <li>Verifikasi eksplisit untuk n = 1, 2, 3, 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alfabet Σ = {0, 1}; larangan pola w = 00; a_0 = 1 (string kosong ε), a_1 = 2, a_2 = 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Partisi S_n = {string berakhir 1} ∪ {string berakhir 10}. Karena kedua himpunan saling lepas, a_n = a_{n-1} + a_{n-2} untuk n ≥ 2. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 3, lima string sah adalah 010, 011, 101, 110, 111; cocok dengan a_3 = a_2 + a_1 = 3 + 2 = 5. Latihan: turunkan relasi yang sama untuk larangan '111' (tiga angka 1 berurutan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencari bentuk tertutup dengan rasio emas (dibahas pada Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi bagi seluruh varian string bersyarat di Bab 5B–5G.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kasus akhir '0' sebagai a_{n-1} tanpa memastikan karakter sebelumnya pasti '1'.</p>
  </details>

  <details>
  <summary><h3>B. String biner yang memuat pola terlarang panjang k</h3></summary>
  <p><strong>Catatan:</strong> Memperluas strategi akhiran ke pola umum seperti '000' atau '111' dengan orde rekursi k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun relasi rekursi orde-k untuk larangan blok simbol identik sepanjang k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi berdasarkan panjang blok ujung: 1, 10, 100, ..., 10^{k-1}</li>
    <li>Hubungan antara panjang pola terlarang k dan orde rekursi</li>
    <li>Evaluasi nilai awal untuk n &lt; k (semua 2^n string valid)</li>
    <li>Kasus tepat pada batas n = k (satu string terlarang: 2^k - 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>b_n = banyak string biner panjang n tanpa k angka 0 berurutan; b_n = ∑_{j=1}^{k} b_{n-j} untuk n ≥ k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap string sah berakhir dengan tepat satu dari sufiks {1, 10, 100, ..., 10^{k-1}}. Sisa awalan berukuran n-1 hingga n-k adalah string sah sembarang. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk k = 3 (tanpa '000'), b_0=1, b_1=2, b_2=4, dan b_3 = 4+2+1 = 7 (hanya '000' yang dilarang). Latihan: hitung b_4 dan b_5 lalu cocokkan b_4 = 16 - 3 = 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Pola non-konstan seperti '010' membutuhkan pelacakan transisi khusus yang diulas pada Bab 5E.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa orde rekursi dapat mencapai 3 atau lebih (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua sufiks awal bebas tanpa memeriksa apakah pola terlarang dapat muncul saat menempelkan sufiks.</p>
  </details>

  <details>
  <summary><h3>C. String pada alfabet ternari dan k-ari dengan larangan blok</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi metode pemotongan ujung pada alfabet berukuran m ≥ 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien pengali yang benar ketika tersedia m simbol berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alfabet Σ dengan |Σ| = m simbol</li>
    <li>Larangan dua simbol 0 berurutan pada alfabet m simbol</li>
    <li>Kontribusi akhiran bukan-0 sebanyak (m-1) pilihan</li>
    <li>Pengaruh pada kasus akhir '0' yang harus didahului bukan-0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c_n = banyak string panjang n di atas Σ_m tanpa '00'; c_n = (m-1)c_{n-1} + (m-1)c_{n-2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan string sah menjadi berakhir simbol ≠ 0 ((m-1) pilihan, sisa panjang n-1) dan berakhir (simbol ≠ 0) diikuti '0' ((m-1) pilihan, sisa panjang n-2). (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk m = 3 ({0,1,2}), c_0=1, c_1=3, c_2 = 2(3)+2(1) = 8 (semua 9 kecuali '00'). Latihan: rumuskan untuk string kuaternari ({0,1,2,3}) tanpa dua simbol kembar berurutan apa pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas larangan pola tunggal; larangan beberapa substring berbeda ditangani via sistem terkopel.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip perkalian di Bab 2C dengan struktur alfabet besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan suku c_{n-2} dengan (m-1) sehingga menganggap simbol sebelum '0' hanya punya 1 pilihan.</p>
  </details>

  <details>
  <summary><h3>D. String biner yang wajib memuat pola tertentu</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan komplemen terhadap ruang sampel 2^n untuk merumuskan relasi bagi string yang memuat minimal satu pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi komplemen atau dekomposisi langsung untuk syarat 'memuat sedikitnya satu'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan komplemen: w_n = 2^n - b_n</li>
    <li>Pendekatan langsung: titik kemunculan pertama pola</li>
    <li>Contoh pola '00' dan perbandingannya dengan Bab 5A</li>
    <li>Menguji konsistensi kedua perumusan pada n = 1, 2, 3, 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>w_n = banyak string biner panjang n yang memuat '00'; total string = 2^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi langsung: potong pada kemunculan pertama '00'. Kasus mulai '1' (w_{n-1}), mulai '01' (w_{n-2}), atau mulai '00' (diikuti 2^{n-2} string bebas). Sehingga w_n = w_{n-1} + w_{n-2} + 2^{n-2}. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: w_0=0, w_1=0, w_2 = 0+0+1 = 1 ('00'), w_3 = 1+0+2 = 3 ('000','001','100'). Cek dengan 2^3 - a_3 = 8 - 5 = 3. Latihan: rumuskan langsung untuk string yang memuat minimal satu '11'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengonversi rekursi non-homogen ke bentuk tertutup (milik Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan suku non-homogen 2^{n-2} yang berbeda dari Bab 5A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kasus mulai '00' sebagai w_{n-2} padahal sisa n-2 bit sudah bebas memuat pola apa pun.</p>
  </details>

  <details>
  <summary><h3>E. String dengan larangan pola tidak seragam ('01' atau '101')</h3></summary>
  <p><strong>Catatan:</strong> Menangani pola yang tumpang tindih dengan dirinya sendiri (overlap) saat dipotong di ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan relasi rekursi menggunakan partisi status akhiran atau pemisahan variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pola '010' tidak bisa langsung menggunakan metode blok identik</li>
    <li>Analisis awalan/sufiks yang dapat memicu pola baru</li>
    <li>Contoh larangan '01': mudah karena semua 1 harus sebelum 0</li>
    <li>Contoh larangan '101' menggunakan dua variabel bantu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal x_n = string sah berakhir '0', y_n = berakhir '10', z_n = berakhir '11' atau definisi status serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan graf status sederhana (finite automaton) untuk sufiks terpanjang yang cocok dengan awalan pola terlarang. Tulis persamaan transisi untuk tiap status tanpa melompati transisi terlarang. (Stanley, 2012, Bab 4.7, adaptasi dasar)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: string biner tanpa '01'. Karena '0' tak boleh diikuti '1', setelah '0' pertama seluruh bit wajib '0'. Jadi a_n = a_{n-1} + 1 (n ≥ 1) dengan a_0 = 1. Latihan: buat sistem dua variabel untuk string biner tanpa '10' atau tanpa '010'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merumuskan sistem status kecil (≤ 3 status); teori umum otomata dan metode transfer-matrix dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai jembatan ke Bab 13 (sistem rekursi terkopel).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan overlap pola: misalnya mengira dua salinan '101' dalam '10101' selalu terpisah.</p>
  </details>

  <details>
  <summary><h3>F. String biner dengan syarat jumlah bit 1 genap</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan relasi rekursi untuk masalah paritas simbol menggunakan dua himpunan komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan fakta bahwa g_n + o_n = 2^n untuk mereduksi sistem dua variabel menjadi satu persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi g_n (genap buah '1') dan o_n (ganjil buah '1')</li>
    <li>Penambahan '0' menjaga paritas, penambahan '1' membalik paritas</li>
    <li>Eliminasi o_{n-1} = 2^{n-1} - g_{n-1}</li>
    <li>Contoh analog pada string ternari dengan jumlah angka 0 genap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>g_n = banyak string biner panjang n dengan jumlah digit 1 genap; o_n = ganjil; g_n + o_n = 2^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena akhiran '0' mempertahankan paritas dan akhiran '1' membalik paritas: g_n = g_{n-1} + o_{n-1}. Substitusi o_{n-1} = 2^{n-1} - g_{n-1} menghasilkan g_n = 2^{n-1} (yang sekaligus terverifikasi!). (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada alfabet ternari {0,1,2}, g_n = 2g_{n-1} + (3^{n-1} - g_{n-1}) = g_{n-1} + 3^{n-1} dengan g_0 = 1. Latihan: verifikasi g_1 = 2 dan g_2 = 5 untuk alfabet ternari.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada paritas tunggal; kongruensi modulo m ≥ 3 dibahas secara terpisah bila diperlukan sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan reduksi variabel ke Bab 13 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira g_0 = 0 padahal string kosong mengandung nol buah digit 1, yang termasuk bilangan genap.</p>
  </details>

  <details>
  <summary><h3>G. Kode kata dan susunan objek melingkar (derangement)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan relasi rekursi bagi permutasi tanpa titik tetap (derangement D_n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi orde dua D_n = (n-1)(D_{n-1} + D_{n-2}) dari pelacakan posisi elemen ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi derangement: permutasi σ dengan σ(i) ≠ i untuk semua i</li>
    <li>Melacak elemen 1 yang ditempatkan di posisi k (n-1 pilihan)</li>
    <li>Cabang 1: elemen k kembali ke posisi 1 (sisa D_{n-2})</li>
    <li>Cabang 2: elemen k dilarang ke posisi 1 (ekuivalen D_{n-1})</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D_n = banyaknya derangement dari himpunan {1, 2, ..., n}; D_0 = 1, D_1 = 0, D_2 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan posisi elemen 1 pada salah satu dari (n-1) posisi k ≠ 1. Jika k ditempatkan di 1, sisa n-2 elemen membentuk derangement (D_{n-2}). Jika k tidak boleh di 1, label ulang 1 sebagai posisi terlarang bagi k, sehingga sisa n-1 elemen membentuk derangement (D_{n-1}). Jadi D_n = (n-1)(D_{n-1} + D_{n-2}). (Brualdi, 2010, Bab 6.3 &amp; 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D_3 = 2(D_2 + D_1) = 2(1 + 0) = 2 ({231, 312}); D_4 = 3(2 + 1) = 9. Latihan: hitung D_5 dengan rumus dan bandingkan dengan 5! = 120.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian bentuk tertutup derangement melalui inklusi-eksklusi telah dibahas pada rumpun 02 (Identitas dan Penghitungan Lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan derangement ke Bab 12 (rekursi berkoefisien tak-konstan) dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan kasus k bertukar tempat dengan 1 sehingga melewatkan suku D_{n-2}.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Perumusan Rekursi pada Pengubinan dan Komposisi Bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan pengisian papan berbentuk strip 1×n atau 2×n menggunakan ubin beragam ukuran, serta mengaitkannya langsung dengan komposisi bilangan bulat positif.</p>

  <details>
  <summary><h3>A. Pengubinan strip 1×n dengan ubin berukuran tetap</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pengisian papan satu dimensi 1×n menggunakan potongan berukuran 1 dan 2 (dan variasinya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan relasi pengubinan 1×n dengan mempertimbangkan warna atau label ubin yang berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Papan 1×n dengan ubin 1×1 dan 1×2</li>
    <li>Varian ubin berwarna (misal ubin 1×1 merah/biru, ubin 1×2 kuning)</li>
    <li>Konversi antara pengubinan 1×n dan komposisi terurut bilangan n</li>
    <li>Nilai awal t_0 = 1 dan t_1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_n = banyaknya cara mengubin papan 1×n; setiap ubin ukuran d menyumbang koefisien c_d pada suku t_{n-d}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat ubin paling kanan pada papan 1×n. Jika panjangnya d dengan c_d pilihan warna/jenis, sisa papan 1×(n-d) dapat diisi dalam t_{n-d} cara. Jumlahkan untuk semua d yang tersedia. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan 1×n diisi ubin 1×1 (2 warna) dan 1×2 (3 warna) memberi t_n = 2t_{n-1} + 3t_{n-2} dengan t_0=1, t_1=2, t_2 = 2(2)+3(1)=7. Latihan: tambahkan ubin 1×3 berwarna tunggal dan perbarui kondisi awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbatas pada strip 1×n; papan lebar m ≥ 3 dengan banyak konfigurasi profil memerlukan matriks transfer.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 2C dan komposisi bilangan pada Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua ubin 1×1 bersebelahan identik dengan satu ubin 1×2 padahal keduanya berbeda jenis.</p>
  </details>

  <details>
  <summary><h3>B. Pengubinan papan 2×n dengan domino</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis orientasi horizontal dan vertikal domino 1×2 pada papan dua baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi pengubinan 2×n dan menjelaskan mengapa satu domino horizontal memaksa pasangan domino di bawahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi vertikal tunggal pada kolom ke-n</li>
    <li>Pasangan dua domino horizontal yang mengunci kolom n-1 dan n</li>
    <li>Mengapa satu domino horizontal tidak bisa berdiri sendiri di ujung</li>
    <li>Verifikasi untuk n = 1, 2, 3, 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_n = banyaknya pengubinan papan 2×n dengan domino 2×1 tanpa celah atau tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kolom paling kanan: jika tertutup satu domino vertikal, sisa papan adalah 2×(n-1) (T_{n-1}). Jika sel kanan atas tertutup domino horizontal, sel kanan bawah juga wajib tertutup domino horizontal yang sejajar, meninggalkan 2×(n-2) (T_{n-2}). Diperoleh T_n = T_{n-1} + T_{n-2}. (Graham, Knuth, &amp; Patashnik, 1994, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T_0=1, T_1=1, T_2=2, T_3=3, T_4=5. Latihan: tambahkan ubin persegi 2×2 dan rumuskan T_n yang baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengubinan papan 3×n yang membutuhkan fungsi bantu papan bercelah.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi geometri bagi Bab 6C (papan 2×n dengan ubin L).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kasus dua domino horizontal bertumpuk sebagai 2 pilihan terpisah padahal tidak dapat ditukar posisinya.</p>
  </details>

  <details>
  <summary><h3>C. Pengubinan papan 2×n dengan tromino berbentuk L</h3></summary>
  <p><strong>Catatan:</strong> Menghadapi kasus papan yang ujungnya tidak rata (bercak/notch) menggunakan variabel bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan variabel bantu bagi papan 2×n yang kehilangan satu sel sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan variabel bantu B_n untuk papan 2×n minus 1 sel sudut</li>
    <li>Dekomposisi A_n (utuh) dengan monomino 1×1 dan tromino L</li>
    <li>Persamaan balik untuk B_n</li>
    <li>Eliminasi B_n atau penyajian sebagai sistem dua persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_n = pengubinan papan 2×n utuh; B_n = pengubinan papan 2×n minus satu sel sudut di ujung kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan monomino 1×1 dan tromino L (3 sel): ujung kanan A_n dapat diisi 2 monomino (A_{n-1}) atau 2 orientasi tromino L yang menyisakan bentuk B_{n-1} (total 2B_{n-1}). Pada B_n, sel ujung diisi monomino menyisakan A_{n-1} atau tromino L menyisakan papan 2×(n-2) utuh (A_{n-2}). Jadi A_n = A_{n-1} + 2B_{n-1} dan B_n = A_{n-1} + A_{n-2}. (Graham, Knuth, &amp; Patashnik, 1994, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n=1, A_1=1, B_1=1; untuk n=2, A_2 = 1+2(1) = 3 (empat monomino, atau 2 orientasi L+monomino). Latihan: periksa A_3 dan verifikasi dengan gambar manual seluruh pengubinan 2×3.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perumusan sistem; solusi fungsi pembangkit sistem dilakukan di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi nyata sistem terkopel sebelum Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah luas total ubin kompatibel dengan paritas luas papan bercelah.</p>
  </details>

  <details>
  <summary><h3>D. Komposisi bilangan bulat positif dengan suku terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan cara menulis n sebagai jumlahan terurut dengan relasi rekursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan komposisi (urutan diperhatikan) dari partisi (urutan diabaikan) dalam merumuskan rekursi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi n hanya dari suku ganjil (1, 3, 5, ...)</li>
    <li>Komposisi n dari suku ≥ 2</li>
    <li>Hubungan langsung dengan pengubinan strip 1×n</li>
    <li>Uji nilai kecil n = 1..5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K_n = banyak komposisi terurut bilangan n dengan suku di himpunan A ⊆ Z^+.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika A terbatas (misal {1, 2, 4}), K_n = ∑_{d ∈ A} K_{n-d}. Untuk himpunan tak terbatas seperti semua bilangan ganjil, pisahkan suku terakhir: sama dengan 1 (K_{n-1}) atau ≥ 3 (kurangi 2 dari suku terakhir sehingga berkorespondensi dengan K_{n-2}). Jadi K_n = K_{n-1} + K_{n-2}. (Stanley, 2012, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komposisi n dari bilangan ganjil: n=1 → (1); n=2 → (1+1); n=3 → (1+1+1, 3); n=4 → (1+1+1+1, 1+3, 3+1); yaitu 1, 1, 2, 3 (Fibonacci). Latihan: rumuskan komposisi n dengan semua suku ≥ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Partisi tak terurut diulas terpisah pada Bab 7 karena tidak bisa diselesaikan lewat satu pemotongan ujung sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas transisi dari Bab 6A ke Bab 7A–7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus rekursi komposisi untuk soal partisi yang tidak membedakan urutan 1+2 dan 2+1.</p>
  </details>

  <details>
  <summary><h3>E. Komposisi dengan batas jumlah suku tetap k</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi dua indeks K(n, k) untuk komposisi n menjadi tepat k bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun persamaan rekursi dua variabel yang bergantung pada nilai n dan banyak bagian k sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi K(n, k) = komposisi n menjadi tepat k bilangan bulat positif</li>
    <li>Pemisahan suku terakhir = 1 vs suku terakhir ≥ 2</li>
    <li>Kondisi batas K(n, 1) = 1 dan K(n, k) = 0 jika k &gt; n</li>
    <li>Perbandingan dengan segitiga Pascal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K(n, k) = K(n-1, k-1) + K(n-1, k) untuk n ≥ 2 dan 1 ≤ k ≤ n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika suku ke-k bernilai 1, sisa k-1 suku berjumlah n-1 → K(n-1, k-1). Jika suku ke-k bernilai ≥ 2, kurangi suku ke-k sebesar 1 sehingga tetap k suku positif berjumlah n-1 → K(n-1, k). Menghasilkan identitas Pascal C(n-1, k-1). (Stanley, 2012, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K(4, 2) = K(3, 1) + K(3, 2) = 1 + 2 = 3, yaitu {(1,3), (2,2), (3,1)}. Latihan: verifikasi K(5, 3) = C(4, 2) = 6 dengan mendaftar seluruh komposisinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang rumus stars and bars dari rumpun 02 secara panjang; hanya menunjukkan versi rekursifnya.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan rekursi dua parameter yang dipakai ulang di Bab 7 (Stirling dan partisi).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar dengan aturan partisi di mana 1 dikurangi dari seluruh k suku (yang menghasilkan p(n-k, k)).</p>
  </details>

  <details>
  <summary><h3>F. Ubin dengan larangan dua ubin sejenis berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi pengubinan yang menggabungkan kendala panjang dan kendala transisi antar ubin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan aturan larangan bersebelahan dengan melacak jenis ubin paling kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: strip 1×n dari ubin 1×1 dan 1×2 tanpa dua ubin 1×2 berturut-turut</li>
    <li>Pendekatan status: berakhir 1×1 (u_n) vs berakhir 1×2 (v_n)</li>
    <li>Eliminasi variabel bantu ke satu relasi orde 3</li>
    <li>Uji suku n = 1..5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u_n = pengubinan 1×n berakhir ubin 1×1; v_n = berakhir ubin 1×2; total T_n = u_n + v_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis u_n = u_{n-1} + v_{n-1} = T_{n-1} (bebas menempel 1×1 di kanan) dan v_n = u_{n-2} (1×2 hanya boleh menempel di belakang 1×1). Substitusi u_{n-2} = T_{n-3} memberi T_n = T_{n-1} + T_{n-3} untuk n ≥ 3. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n=0..4: T_0=1, T_1=1, T_2=2, T_3=2+1=3, T_4 = 3+1=4 (hanya [2,2] yang gugur dari 5). Latihan: rumuskan jika dua ubin 1×1 tidak boleh berdampingan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada larangan panjang dua ubin; pola larangan berjarak lebih jauh disarankan ditangani lewat sistem terkopel.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik Bab 5E dengan geometri strip Bab 6A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis T_n = T_{n-1} + T_{n-2} seperti biasa tanpa menyadari kasus akhir 1×2 tidak bisa diikuti 1×2 lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Perumusan Rekursi pada Pembagian Objek, Partisi, dan Penukaran Koin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan pembagian objek berbeda vs identik serta wadah berbeda vs identik untuk merumuskan relasi Stirling jenis kedua, bilangan Bell, partisi bilangan bulat, dan penukaran koin.</p>

  <details>
  <summary><h3>A. Partisi himpunan dan bilangan Stirling jenis kedua</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan relasi rekursi dua indeks S(n, k) untuk mempartisi n objek berbeda ke k kotak identik tak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan S(n, k) = S(n-1, k-1) + k·S(n-1, k) dari nasib objek ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti objek berbeda dan kelompok identik tak kosong</li>
    <li>Kasus 1: objek ke-n membentuk blok sendirian → S(n-1, k-1)</li>
    <li>Kasus 2: objek ke-n bergabung ke satu dari k blok lama → k·S(n-1, k)</li>
    <li>Kondisi batas S(n, 1) = 1, S(n, n) = 1, S(0, 0) = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S(n, k) = bilangan Stirling jenis kedua (OEIS A008277).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isolasi elemen ke-n dari {1, ..., n}. Jika ia sendirian dalam satu himpunan bagian, sisa n-1 elemen harus dibagi ke k-1 bagian tak kosong (S(n-1, k-1)). Jika tidak, sisa n-1 elemen sudah mengisi k bagian tak kosong, lalu elemen ke-n memilih salah satu dari k bagian itu (k·S(n-1, k)). (Stanley, 2012, Bab 1.9)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S(4, 2) = S(3, 1) + 2·S(3, 2) = 1 + 2(3) = 7. Latihan: susun segitiga Stirling untuk n = 1 sampai n = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan rekursif; rumus eksplisit penjumlahan inklusi-eksklusi milik rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi bilangan Bell di Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor k di depan S(n-1, k) atau mencampurkan kotak berbeda (yang dikalikan k!).</p>
  </details>

  <details>
  <summary><h3>B. Bilangan Bell untuk total partisi himpunan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan relasi rekursi bilangan Bell B_n yang menghitung seluruh partisi suatu himpunan beranggotakan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan B_{n+1} = ∑_{k=0}^{n} C(n, k) B_k dengan memilih rekan sekelompok bagi elemen tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi B_n = ∑_{k=0}^n S(n, k)</li>
    <li>Pendekatan langsung: pilih j elemen lain untuk menemani elemen ke-(n+1)</li>
    <li>Konversi indeks k = n - j agar rumus menjadi rapi</li>
    <li>Nilai awal B_0 = 1, B_1 = 1, B_2 = 2, B_3 = 5, B_4 = 15</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B_n = total partisi himpunan n elemen (OEIS A000110); B_0 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada himpunan {1, ..., n+1}, misalkan blok yang memuat elemen (n+1) berisi tepat j elemen lain dari {1, ..., n} (C(n, j) cara). Sisa n-j elemen dipartisi bebas dalam B_{n-j} cara. Jumlahkan j = 0..n (atau substitusi k = n-j). (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: B_4 = C(3,0)B_0 + C(3,1)B_1 + C(3,2)B_2 + C(3,3)B_3 = 1(1) + 3(1) + 3(2) + 1(5) = 15. Latihan: hitung B_5 menggunakan relasi Bell.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pembangkit eksponensial exp(e^x - 1) yang menjadi bahasan Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan koefisien binomial dengan penjumlahan rekursif penuh (orde tidak tetap).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung B_0 = 0 sehingga salah mengevaluasi suku k = 0 pada B_{n+1}.</p>
  </details>

  <details>
  <summary><h3>C. Partisi bilangan bulat p(n, k) tanpa memperhatikan urutan</h3></summary>
  <p><strong>Catatan:</strong> Membangun relasi rekursi untuk membagi n objek identik ke dalam k bagian identik tak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan p(n, k) = p(n-1, k-1) + p(n-k, k) dan membedakannya dari komposisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan objek identik vs berbeda</li>
    <li>Kasus 1: terdapat bagian bernilai tepat 1 → hapus bagian itu → p(n-1, k-1)</li>
    <li>Kasus 2: semua bagian ≥ 2 → kurangi setiap bagian sebesar 1 → p(n-k, k)</li>
    <li>Kondisi batas: p(n, k) = 0 jika k &gt; n atau k ≤ 0 (kecuali p(0,0)=1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p(n, k) = banyaknya partisi bilangan bulat positif n menjadi tepat k suku bulat positif (OEIS A000041 untuk total p(n)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan bagian secara tak naik λ_1 ≥ λ_2 ≥ ... ≥ λ_k ≥ 1. Jika λ_k = 1, buang λ_k → partisi (n-1) jadi k-1 bagian. Jika λ_k ≥ 2, kurangkan 1 dari seluruh k bagian → partisi (n-k) jadi k bagian. (Stanley, 2012, Bab 1.7)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p(6, 3) = p(5, 2) + p(3, 3) = 2 + 1 = 3, yakni (4+1+1), (3+2+1), dan (2+2+2). Latihan: hitung p(7, 3) dan p(7, 4) serta daftar semua partisinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema pentagonal Euler untuk total p(n) (karena melibatkan pembuktian deret formal).</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan langsung dengan Bab 6E (komposisi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan 1 dari satu suku saja, yang keliru karena tidak menjaga korespondensi bijektif pada kasus urutan terabaikan.</p>
  </details>

  <details>
  <summary><h3>D. Masalah penukaran koin tak terbatas (urutan tidak penting)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi dua parameter C(n, m) untuk banyak kombinasi koin bernilai total n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penghitungan ganda seperti 1+5 dan 5+1 dalam masalah penukaran koin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi C(n, m) = banyak cara membentuk nilai n memakai koin {d_1, ..., d_m}</li>
    <li>Keputusan biner: jangan pakai koin d_m sama sekali vs pakai minimal satu koin d_m</li>
    <li>Perbandingan dengan versi permutasi (urutan diperhatikan)</li>
    <li>Kondisi batas: C(0, m) = 1, C(n, m) = 0 jika n &lt; 0 atau m = 0 (n &gt; 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D = [d_1, d_2, ..., d_m] daftar nilai denominasi koin berbeda; C(n, m) = banyak multiset koin bernilai n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: C(n, m) = C(n, m-1) + C(n - d_m, m). Suku pertama menutup kemungkinan tidak memakai koin ke-m; suku kedua memakai satu koin d_m dan tetap mengizinkan koin d_m dipakai kembali pada sisa nilai n - d_m. (Cormen dkk., 2022, adaptasi pemrograman dinamis)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koin {1, 5, 10}, target n = 10: C(10,3) = C(10,2) + C(0,3) = 3 + 1 = 4 cara ({10}, {5,5}, {5,1^5}, {1^{10}}). Latihan: hitung C(12, 3) untuk koin {1, 5, 10}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengoptimasi tabel pemrograman dinamis secara pemrograman kode; fokus pada perumusan matematis relasinya.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung rekursi dua dimensi yang sangat dekat dengan Bab 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis C(n) = ∑ C(n - d_i) yang sebenarnya menghitung urutan berbeda seperti (1,5) dan (5,1) dua kali.</p>
  </details>

  <details>
  <summary><h3>E. Pembagian objek dengan batas kapasitas dan kotak berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memperluas pemodelan pembagian ke kasus kotak berlabel dan kendala kapasitas maksimum tiap kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan rekursi jumlah cara membagi n objek identik ke k kotak berbeda dengan batas atas c per kotak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kasus kotak berlabel dengan kotak identik</li>
    <li>Menetapkan isi kotak terakhir j ∈ {0, 1, ..., min(n, c)}</li>
    <li>Penjumlahan terbatas ∑_{j=0}^{min(n,c)} A(n-j, k-1)</li>
    <li>Pemeriksaan batas atas n &gt; k·c ⇒ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A(n, k) = banyak solusi x_1 + ... + x_k = n dengan 0 ≤ x_i ≤ c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fiksasi nilai x_k = j untuk setiap nilai yang sah 0 ≤ j ≤ min(n, c). Sisa n-j objek harus mengisi k-1 kotak pertama sehingga A(n, k) = ∑_{j=0}^{min(n, c)} A(n-j, k-1). (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melempar 3 dadu (c=6, mulai dari 1) berjumlah n = 7. Ubah y_i = x_i - 1 ∈ [0,5], target 4: A(4,3) = 15. Latihan: rumuskan untuk batas kapasitas berbeda tiap kotak c_1, c_2, ..., c_k.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode cepat menggunakan inklusi-eksklusi atau fungsi pembangkit dirujuk ke rumpun 02 dan Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan rekursi konvolusi/penjumlahan terbatas sebagai variasi Bab 7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas bawah A(0, k) = 0 padahal tepat ada 1 cara mengisi seluruh kotak dengan nol objek.</p>
  </details>

  <details>
  <summary><h3>F. Memilih metode: rekursi langsung vs tabel dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria kapan masalah pembagian cukup memakai satu indeks n dan kapan wajib memakai dua indeks (n, k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan struktur kendala soal ke dimensi variabel rekursi terkecil yang tetap valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan parameter kedua bisa disembunyikan atau dieliminasi</li>
    <li>Tanda-tanda masalah mutlak memerlukan dua indeks (kunci: batas dinamis)</li>
    <li>Perbandingan ruang keadaan dan kemudahan verifikasi</li>
    <li>Matriks ringkas empat tipe pembagian objek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi rekursi d = banyaknya besaran yang berubah saat melakukan langkah reduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan uji reduksi: saat mengisolasi keputusan pada objek terakhir, besaran mana saja yang berubah? Setiap besaran yang berubah dan memengaruhi keabsahan sisa submasalah wajib menjadi indeks fungsi. (Stanley, 2012, Bab 1.9)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada penukaran koin, himpunan denominasi yang boleh dipakai berubah jika urutan diabaikan → perlu indeks m. Pada komposisi koin (urutan penting), himpunan koin tetap → cukup satu indeks n. Latihan: tentukan dimensi rekursi untuk lima soal pembagian baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas memoization atau optimasi memori algoritma komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tema pembagian objek sebelum beralih ke masalah geometri di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai satu indeks pada masalah non-urutan sehingga syarat tanpa duplikasi menjadi mustahil dijaga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Perumusan Rekursi pada Geometri Bidang dan Pembagian Ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan konstruksi geometris diskret—garis di bidang, zig-zag, bidang di ruang, dan segitiga/lingkaran—menjadi relasi rekursi berdasarkan penambahan satu unsur baru.</p>

  <details>
  <summary><h3>A. Pembagian bidang oleh n garis dalam posisi umum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan relasi maksimum banyak daerah L_n yang dibentuk n garis lurus di bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti 'posisi umum' dan menghitung tambahan daerah maksimum saat garis ke-n ditambahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat posisi umum: tidak ada dua garis sejajar dan tidak ada tiga berpotongan di satu titik</li>
    <li>Garis ke-n memotong tepat n-1 garis sebelumnya</li>
    <li>Titik potong membagi garis ke-n menjadi tepat n segmen/sinar</li>
    <li>Setiap segmen membelah tepat 1 daerah lama menjadi 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L_n = jumlah maksimum daerah pada R^2 oleh n garis; L_0 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan garis ke-n pada bidang yang sudah memuat n-1 garis dalam posisi umum. Garis baru memotong n-1 garis pada n-1 titik berbeda, sehingga terbagi menjadi n bagian yang masing-masing menambah 1 daerah baru: L_n = L_{n-1} + n. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L_0=1, L_1=2, L_2=4, L_3=7, L_4=11. Latihan: tentukan berapa daerah yang berkurang jika garis ke-4 sengaja dibuat sejajar garis ke-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merumuskan kasus maksimum; tidak memplot koordinat atau membahas geometri proyektif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi model acuan bagi Bab 8B (garis tertekuk) dan Bab 8D (ruang tiga dimensi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tambahan daerah sebagai n-1 (sama dengan jumlah titik potong) alih-alih n (jumlah segmen/sinar).</p>
  </details>

  <details>
  <summary><h3>B. Pembagian bidang oleh n garis tertekuk (bent lines / zig-zag)</h3></summary>
  <p><strong>Catatan:</strong> Menangani objek geometris baru yang merupakan gabungan dua sinar yang bertemu di satu titik sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah maksimum perpotongan antara satu garis tertekuk dengan objek sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi satu bent line (bentuk huruf V tak hingga)</li>
    <li>Dua lengan garis baru dapat memotong setiap garis lama di dua titik</li>
    <li>Selisih terhadap dua garis penuh: kehilangan 2 daerah</li>
    <li>Penurunan relasi Z_n = Z_{n-1} + 4n - 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_n = jumlah maksimum daerah oleh n bent lines; Z_0 = 1, Z_1 = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bent line ke-n punya dua sinar yang masing-masing memotong (n-1) bent lines sebelumnya (= 2(n-1) titik potong per sinar = 4(n-1) titik potong total). Ini membagi bent line menjadi 4(n-1)+1 = 4n-3 bagian, sehingga Z_n = Z_{n-1} + 4n - 3. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z_1=2, Z_2 = 2+5 = 7, Z_3 = 7+9 = 16. Cek kesetaraan dengan L_{2n} - 2n: untuk n=2, L_4 - 4 = 11 - 4 = 7. Latihan: rumuskan daerah untuk n garis berbentuk huruf Z (tiga segmen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi tertutupnya (dijadikan latihan verifikasi di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan cara memakai argumen hubungan dengan L_{2n} untuk audit ganda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua lengan bent line tidak bisa memotong kedua lengan bent line lama sekaligus.</p>
  </details>

  <details>
  <summary><h3>C. Pembagian bidang oleh n lingkaran yang saling berpotongan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan batas jumlah daerah maksimum saat kurva tertutup ditambahkan satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tambahan daerah akibat kurva tertutup (tanpa ujung) dari garis lurus tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lingkaran berbeda paling banyak berpotongan di 2 titik</li>
    <li>n-1 lingkaran sebelumnya memberi maksimum 2(n-1) titik potong pada lingkaran ke-n</li>
    <li>2(n-1) titik pada kurva tertutup membagi kurva menjadi tepat 2(n-1) busur (bukan +1)</li>
    <li>Kondisi awal C_0 = 1, C_1 = 2, C_2 = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_n = jumlah maksimum daerah bidang oleh n lingkaran; C_1 = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan lingkaran ke-n dalam posisi umum. Ia memotong masing-masing dari n-1 lingkaran sebelumnya di 2 titik berbeda, membentuk 2(n-1) busur tertutup. Tiap busur membelah 1 daerah lama, sehingga C_n = C_{n-1} + 2(n-1) untuk n ≥ 2. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_1=2, C_2=2+2=4, C_3=4+4=8, C_4=8+6=14. Latihan: rumuskan untuk n elips yang dua di antaranya dapat berpotongan di maksimum 4 titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi topologi kurva Jordan pada permukaan genus tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan perbedaan krusial antara pembagian garis terbuka (+1 segmen) dan kurva tertutup (+0 busur ekstra).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan +1 sehingga menulis C_n = C_{n-1} + 2n - 1 yang langsung gagal di uji n = 2 (C_2 ≠ 5).</p>
  </details>

  <details>
  <summary><h3>D. Pembagian ruang tiga dimensi oleh n bidang datar</h3></summary>
  <p><strong>Catatan:</strong> Memperluas argumen bidang 2D ke ruang 3D dengan memanfaatkan hasil L_{n-1} sebagai submasalah lintas dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan P_n = P_{n-1} + L_{n-1} dengan memandang irisan pada bidang ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi umum bidang di R^3 (tidak ada 2 sejajar, tidak ada 3 berpotongan di satu garis, tidak ada 4 di satu titik)</li>
    <li>Irisan bidang ke-n dengan n-1 bidang sebelumnya membentuk n-1 garis dalam posisi umum</li>
    <li>Banyaknya daerah irisan 2D pada bidang ke-n sama dengan L_{n-1}</li>
    <li>Setiap daerah 2D membelah 1 ruang 3D menjadi 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_n = jumlah maksimum ruang di R^3 oleh n bidang; P_0 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat bidang ke-n yang baru ditambahkan. Jejak potong dari n-1 bidang lama pada bidang baru tepat membentuk konfigurasi n-1 garis di bidang datar, yang membagi bidang baru menjadi L_{n-1} keping. Maka P_n = P_{n-1} + L_{n-1}. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.2 &amp; Latihan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai L_0=1, L_1=2, L_2=4, L_3=7: diperoleh P_0=1, P_1=2, P_2=4, P_3=8, P_4=15. Latihan: prediksi rumus rekursi hiper-ruang 4 dimensi H_n oleh n hiperbidang.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merumuskan sampai R^3 dengan sketsa ekstensi R^4; tidak membahas bukti geometri aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh unggulan rekursi yang suku non-homogennya merupakan barisan rekursif lain (L_{n-1}).</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak P_4 = 16 karena pola 1, 2, 4, 8 tanpa memeriksa irisan bidang ke-4 yang hanya memberi 7 keping.</p>
  </details>

  <details>
  <summary><h3>E. Jumlah garis diagonal dan triangulasi segi-n konveks</h3></summary>
  <p><strong>Catatan:</strong> Memulai intuisi dekomposisi poligon konveks menggunakan satu diagonal pemotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi untuk jumlah cara memotong segi-n konveks menjadi segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan sisi dasar (1, n) pada poligon berlabel 1..n</li>
    <li>Titik puncak ketiga k ∈ {2, ..., n-1} membentuk satu segitiga</li>
    <li>Sisa poligon terpecah menjadi dua poligon lebih kecil</li>
    <li>Syarat indeks: T_2 = 1 untuk segi-dua terdegenerasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_n = banyak triangulasi poligon konveks n-sisi dengan diagonal tidak saling berpotongan (n ≥ 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fiksasi sisi (1, n). Sisi ini wajib termasuk pada tepat satu segitiga (1, k, n) dengan 2 ≤ k ≤ n-1. Segitiga tersebut membagi sisa poligon menjadi subpoligon ber-k sisi dan subpoligon ber-(n-k+1) sisi. Sehingga T_n = ∑_{k=2}^{n-1} T_k · T_{n-k+1}. (Stanley, 2012, Bab 1.5; OEIS A000108)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T_3=1, T_4 = T_2·T_3 + T_3·T_2 = 2, T_5 = T_2·T_4 + T_3·T_3 + T_4·T_2 = 2+1+2 = 5. Latihan: hitung T_6 = 14 dengan menguji seluruh k = 2..5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengidentifikasian T_n sebagai bilangan Catalan C_{n-2} dirangkum mendalam di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan geometri langsung menuju Bab 10 (pohon dan bilangan Catalan).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan nilai terdegenerasi T_2 = 1 sehingga kehilangan suku ujung saat k = 2 atau k = n-1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Perumusan Rekursi pada Lintasan Kisi, Jalan Acak, dan Graf</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan cacah jalur pada kisi koordinat, jalan acak terbatas, dan graf berarah maupun tak berarah dengan melacak langkah terakhir atau derajat simpul.</p>

  <details>
  <summary><h3>A. Lintasan terpendek pada kisi dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan relasi dua indeks P(m, n) untuk jalan dari (0,0) ke (m,n) dengan langkah kanan dan atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan kisi dasar beserta kondisi batas pada kedua sumbu koordinat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah yang diizinkan: R=(+1,0) dan U=(0,+1)</li>
    <li>Langkah masuk terakhir ke (m,n) hanya bisa dari (m-1,n) atau (m,n-1)</li>
    <li>Batas sumbu: P(m, 0) = 1 dan P(0, n) = 1</li>
    <li>Variasi penambahan langkah diagonal D=(+1,+1) (bilangan Delannoy)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P(m, n) = banyak lintasan kisi dari (0, 0) ke (m, n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena tidak boleh mundur, tepat sebelum tiba di (m, n), lintasan berada di (m-1, n) atau (m, n-1). Kedua himpunan saling lepas sehingga P(m, n) = P(m-1, n) + P(m, n-1) untuk m, n ≥ 1. (Brualdi, 2010, Bab 2.5 &amp; 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P(2, 2) = P(1, 2) + P(2, 1) = 3 + 3 = 6. Dengan tambahan langkah diagonal (+1,+1), D(2,2) = D(1,2)+D(2,1)+D(1,1) = 5+5+3 = 13. Latihan: hitung P(3, 4) menggunakan tabel rekursif.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas versi rekursif; tidak mengulas teori probabilitas jalan acak kontinu (gerak Brown).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi kisi berhalangan (Bab 9B) dan lintasan Dyck (Bab 10A).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ada jalan diagonal saat soal hanya menyebut kanan dan atas.</p>
  </details>

  <details>
  <summary><h3>B. Lintasan kisi dengan titik halangan atau jalur tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memodifikasi relasi rekursi kisi untuk menangani persimpangan yang ditutup atau dilarang dilalui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisipkan syarat nol pada titik terlarang tanpa merusak evaluasi titik lainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan P(x, y) = 0 pada setiap simpul terlarang (x, y) ∈ B</li>
    <li>Penutupan ruas jalan (sisi) dibanding penutupan persimpangan (simpul)</li>
    <li>Perbedaan pengaruh halangan di batas sumbu vs di bagian dalam</li>
    <li>Audit manual lewat tabel kisi kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B = himpunan simpul terlarang; P(x, y) = 0 jika (x, y) ∈ B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetap gunakan relasi P(m, n) = P(m-1, n) + P(m, n-1) untuk semua titik bukan halangan, dan paksa P(m, n) = 0 bila (m, n) ∈ B. Untuk sisi tertutup, cukup hilangkan suku dari arah sisi yang ditutup. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari (0,0) ke (3,3) dengan (1,1) ditutup: P(1,1)=0, sehingga P(2,1)=P(2,0)=1, P(1,2)=P(0,2)=1, P(2,2)=2, P(3,2)=4, P(2,3)=4, dan P(3,3)=8 (turun dari total 20 karena ada 12 lintasan yang melewati (1,1)). Latihan: tutup titik (2,0) di sumbu bawah dan periksa nilai P(3,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pencarian jalur terpendek berbobot (Dijkstra/A*).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas perumusan rekursif dibanding rumus binomial langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa titik setelah halangan di sumbu bawah (3,0) ikut menjadi 0, bukan tetap 1.</p>
  </details>

  <details>
  <summary><h3>C. Jalan satu dimensi dengan penghalang penyerap (absorpsi)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi linier untuk peluang menang atau banyak jalan yang berakhir sebelum menyentuh batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat batas penyerap (k = 0 atau k = N) pada masalah Gambler's Ruin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang keadaan k ∈ {0, 1, ..., N}</li>
    <li>Peluang langkah ke kanan p dan ke kiri q = 1-p</li>
    <li>Persamaan P_k = p·P_{k+1} + q·P_{k-1}</li>
    <li>Syarat batas P_0 = 0 dan P_N = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_k = peluang mencapai N sebelum jatuh ke 0 bila mulai di posisi k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisikan pada hasil langkah pertama dari posisi k: peluang p menuju k+1 (peluang akhir P_{k+1}) dan peluang q menuju k-1 (peluang akhir P_{k-1}). Jadi P_k = p·P_{k+1} + q·P_{k-1} untuk 1 ≤ k ≤ N-1. (Epp, 2020, adaptasi probabilitas diskret)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = q = 1/2 dan N = 4, sistem 2P_1=P_2, 2P_2=P_1+P_3, 2P_3=P_2+1. Latihan: tuliskan sistem rekursi serupa jika di posisi 0 pemain bisa memantul ke 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan persamaan beda batas; penyelesaian sistem linearnya menjadi domain Buku 14 dan Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan rekursi dua arah (memuat k-1 sekaligus k+1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar nilai batas P_0 = 1 dan P_N = 0 sehingga membalik makna peristiwa yang dihitung.</p>
  </details>

  <details>
  <summary><h3>D. Banyaknya jalan (walk) panjang n pada graf sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem relasi rekursi berdasarkan ketetanggaan simpul pada graf kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis relasi jumlah jalan panjang n yang berakhir di setiap simpul graf.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi walk (simpul dan sisi boleh berulang) vs path (simpul tak berulang)</li>
    <li>w_n(v) = ∑_{u ∈ N(v)} w_{n-1}(u)</li>
    <li>Pemanfaatan simetri graf untuk menggabungkan simpul ekuivalen</li>
    <li>Kondisi awal w_0(s) = 1 dan w_0(v) = 0 untuk v ≠ s</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>G = (V, E); N(v) = himpunan tetangga simpul v; w_n(v) = banyak walk panjang n dari simpul asal s ke v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah walk panjang n yang berakhir di v diperoleh dari walk panjang n-1 yang berakhir di salah satu tetangga u ∈ N(v), ditambah sisi (u, v). Jumlahkan atas semua u ∈ N(v). (Stanley, 2012, Bab 4.7, konsep dasar)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf siklus C_4 dengan simpul 0–1–2–3–0 dan asal s=0. Karena simetri, w_n(1) = w_n(3). Sistem menjadi w_n(0)=2w_{n-1}(1), w_n(1)=w_{n-1}(0)+w_{n-1}(2), w_n(2)=2w_{n-1}(1). Latihan: hitung walk panjang 4 dari 0 kembali ke 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi nilai eigen matriks ketetanggaan A^n.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung sistem rekursi terkopel pada struktur diskret graf.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus ini untuk lintasan sederhana (simple path) padahal walk mengizinkan pengulangan simpul.</p>
  </details>

  <details>
  <summary><h3>E. Jumlah sisi pada graf lengkap dan struktur berulang</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat struktural graf seperti banyak sisi K_n dan banyak sisi graf roda W_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi rekursi E(K_n) = E(K_{n-1}) + (n-1) dari penambahan satu simpul baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan simpul ke-n pada graf lengkap K_{n-1}</li>
    <li>Banyak sisi baru sama dengan jumlah simpul lama (n-1)</li>
    <li>Rekursi graf bintang dan graf roda W_n</li>
    <li>Perbandingan E(K_n) rekursif vs C(n,2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_n = |E(K_n)| jumlah sisi graf lengkap n simpul; E_1 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus satu simpul v beserta seluruh sisi insidennya dari K_n: sisa graf adalah K_{n-1}. Karena v terhubung ke seluruh n-1 simpul lain, E_n = E_{n-1} + (n-1). (Rosen, 2019, Bab 10.2 &amp; 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: E_1=0, E_2=1, E_3=3, E_4=6, E_5=10. Pada graf roda W_n (n+1 simpul): E(W_n) = E(W_{n-1}) + 2. Latihan: rumuskan relasi banyak sisi graf bipartit lengkap K_{n,n}.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori pohon rentang umum (teorema Kirchhoff matriks-pohon) diulas di cabang Teori Graf Dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri titik-garis Bab 8A dengan objek graf abstrak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap K_1 memiliki 1 sisi (padahal graf sederhana tanpa loop memiliki E_1 = 0).</p>
  </details>

  <details>
  <summary><h3>F. Mencacah pewarnaan lintasan P_n dan siklus C_n dengan k warna</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan relasi kromatik sederhana untuk mewarnai simpul lintasan dan siklus dengan k warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi rekursi pewarnaan siklus C_n dari kasus lintasan P_n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan P_n: simpul pertama k pilihan, tiap simpul berikutnya (k-1) pilihan</li>
    <li>Siklus C_n: warna simpul n harus berbeda dari simpul n-1 DAN simpul 1</li>
    <li>Pemisahan kasus warna simpul n-1 sama dengan simpul 1 vs berbeda</li>
    <li>Verifikasi untuk k = 3 dan n = 3, 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c_n = banyak pewarnaan sejati siklus C_n menggunakan paling banyak k warna (n ≥ 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada C_n, hapus sisi antara simpul 1 dan n sehingga menjadi lintasan P_n (ada k(k-1)^{n-1} pewarnaan). Kurangi pewarnaan di mana simpul 1 dan simpul n berwarna sama—yang ekuivalen dengan menyatukan simpul 1 dan n menjadi siklus C_{n-1}. Jadi c_n = k(k-1)^{n-1} - c_{n-1}. (Brualdi, 2010, Bab 13.3 &amp; 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk k = 3 warna, c_3 = 3·2·1 = 6. Maka c_4 = 3(2^3) - 6 = 24 - 6 = 18. Latihan: uji rumus untuk k = 2 warna pada C_3 dan C_4.</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial kromatik graf umum di luar cakupan buku perumusan rekursi ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penggunaan pengurangan berpola (kontraksi) dalam perumusan rekursi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung c_n = k(k-1)^{n-2}(k-2) secara tergesa-gesa tanpa menyadari saat warna simpul n-1 sama dengan simpul 1 ada (k-1) pilihan untuk simpul n.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Perumusan Rekursi pada Struktur Pohon dan Pengurungan (Catalan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan relasi rekursi kuadratik (konvolusi) yang menghasilkan bilangan Catalan pada lintasan Dyck, pengurungan sah, dan pohon biner penuh.</p>

  <details>
  <summary><h3>A. Lintasan Dyck dan titik kembali pertama ke sumbu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi konvolusi Catalan dari lintasan kisi yang tak pernah turun di bawah sumbu horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah lintasan Dyck berdasarkan titik sentuh pertama kembali ke sumbu horizontal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah naik U=(+1,+1) dan turun D=(+1,-1) dari (0,0) ke (2n,0)</li>
    <li>Syarat y ≥ 0 sepanjang perjalanan</li>
    <li>Dekomposisi pada langkah 2k+2 saat menyentuh y = 0 pertama kali</li>
    <li>Bukti struktur C_n = ∑_{k=0}^{n-1} C_k · C_{n-1-k}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_n = banyak lintasan Dyck panjang 2n (OEIS A000108); C_0 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil langkah kembali pertama ke sumbu x di titik (2k+2, 0) dengan 0 ≤ k ≤ n-1. Bagian antara (1,1) dan (2k+1,1) tidak pernah turun di bawah y=1 sehingga berupa lintasan Dyck ukuran k (C_k). Sisa setelah (2k+2,0) hingga (2n,0) berupa lintasan Dyck ukuran n-1-k (C_{n-1-k}). Jumlahkan k = 0..n-1. (Stanley, 2012, Bab 1.5)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_0=1, C_1=1, C_2 = C_0C_1 + C_1C_0 = 2, C_3 = C_0C_2 + C_1C_1 + C_2C_0 = 5. Latihan: gambar semua 5 lintasan Dyck untuk n = 3 dan tandai titik kembali pertamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup C_n = C(2n,n)/(n+1) tidak dibuktikan di sini karena menjadi materi fungsi pembangkit (Buku 16) dan refleksi.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan triangulasi poligon Bab 8E dan pohon biner Bab 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong lintasan di titik sentuh sembarang (bukan pertama), yang menimbulkan penghitungan ganda.</p>
  </details>

  <details>
  <summary><h3>B. Rangkaian kurung seimbang dan urutan stack</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan aturan pencocokan tanda kurung '(' dan ')' ke dalam relasi rekursi Catalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tanda kurung ke langkah naik/turun lalu menurunkan rekursinya secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat seimbang: jumlah ')' tak pernah melampaui '(' dan total sama</li>
    <li>Pemisahan menurut pasangan kurung penutup dari '(' pertama</li>
    <li>Bentuk rekursif (A)B dengan panjang pasangan total n-1</li>
    <li>Analogi dengan urutan push/pop pada struktur data tumpukan (stack)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_n = banyak string kurung seimbang dari n pasang kurung; P_0 = 1 (string kosong).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap string kurung seimbang non-kosong dapat ditulis unik sebagai (A)B, dengan A memuat k pasang dan B memuat n-1-k pasang (0 ≤ k ≤ n-1). Maka P_n = ∑_{k=0}^{n-1} P_k · P_{n-1-k}. (Cormen dkk., 2022, adaptasi Catalan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 3, pasangan unik (A)B meliputi ()()(), ()(()), (())(), (()()), ((())). Latihan: tuliskan dekomposisi (A)B untuk masing-masing dari 5 string tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bahasa bebas konteks umum (hirarki Chomsky).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan sintaks pemrograman dengan struktur rekursi Bab 10A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua pasang kurung berurutan ()() dan (()) dapat diperlakukan sama tanpa memisahkan A dan B.</p>
  </details>

  <details>
  <summary><h3>C. Pohon biner penuh berakar (full binary trees)</h3></summary>
  <p><strong>Catatan:</strong> Mencacah banyaknya pohon biner berakar yang setiap simpul internalnya memiliki tepat dua anak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi rekursi untuk jumlah pohon biner berdasarkan pembagian simpul pada subpohon kiri dan kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pohon biner berurutan (ordered) dengan anak kiri dan anak kanan</li>
    <li>Akar mengambil 1 simpul internal; sisa n-1 simpul dibagi ke kiri (k) dan kanan (n-1-k)</li>
    <li>Perbedaan pohon berurutan (kiri ≠ kanan) vs tak berurutan</li>
    <li>Evaluasi B_0 = 1 (pohon daun tunggal), B_1 = 1, B_2 = 2, B_3 = 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B_n = banyak pohon biner penuh terurut dengan n simpul internal (atau n+1 daun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus akar. Subpohon kiri memuat k simpul internal dan subpohon kanan memuat n-1-k simpul internal. Karena kiri dan kanan dibedakan, jumlah pohonnya B_k · B_{n-1-k}. Jumlahkan k = 0..n-1. (Rosen, 2019, Bab 11.1 &amp; 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 2 simpul internal, (k, n-1-k) = (0,1) atau (1,0), sehingga B_2 = 2 pohon berbeda. Latihan: gambar ke-5 pohon biner penuh untuk n = 3 simpul internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung pohon berurutan; pohon tak terurut (Otter numbers) tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi struktur data pohon bagi Bab 11 (algoritma rekursif pada pohon).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi simpul termasuk akar sehingga jumlah indeks menjadi n bukannya n-1.</p>
  </details>

  <details>
  <summary><h3>D. Perkalian berantai matriks dan pengurungan asosiatif</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan banyak cara memberi tanda kurung pada perkalian m objek tak komutatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan relasi rekursi bagi jumlah cara menghitung hasil kali A_1 A_2 ... A_m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asosiatif tanpa komutatif: posisi tanda kurung memengaruhi urutan operasi</li>
    <li>Pemisahan perkalian terakhir di antara posisi k dan k+1</li>
    <li>Indeks: m matriks memberi m-1 tanda kali (ekuivalen C_{m-1})</li>
    <li>Kaitan dengan kompleksitas waktu perkalian matriks berantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M_m = banyak cara mengurung perkalian m buah matriks A_1 ··· A_m (M_1 = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda kurung terluar membagi rantai menjadi (A_1···A_k)(A_{k+1}···A_m) dengan 1 ≤ k ≤ m-1. Sehingga M_m = ∑_{k=1}^{m-1} M_k · M_{m-k} untuk m ≥ 2. (Cormen dkk., 2022, Bab 15.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk m = 4 matriks, M_4 = M_1M_3 + M_2M_2 + M_3M_1 = 2 + 1 + 2 = 5 cara. Latihan: daftar kelima pengurungan untuk ABCD.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan algoritma optimasi biaya perkalian matriks (dynamic programming minimization), hanya mencacah jumlah pengurungannya.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas konvensi pergeseran indeks M_m = C_{m-1}.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas atas k = m yang memunculkan faktor M_0 tak terdefinisi dalam konteks matriks.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa rekursi Catalan bersifat non-linear (kuadratik)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ciri khas konvolusi Cauchy pada relasi rekursi dan konsekuensinya bagi pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rekursi konvolusi dari rekursi linear orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri suku perkalian dua variabel rekursif a_k · a_{n-1-k}</li>
    <li>Banyaknya suku penjumlahan bertambah seiring membesarnya n (orde tak tetap)</li>
    <li>Mengapa metode akar karakteristik (Buku 14) tidak berlaku di sini</li>
    <li>Kebutuhan fungsi pembangkit untuk penyelesaian tertutup (Buku 16)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvolusi Cauchy: ∑_{k=0}^{n-1} a_k · a_{n-1-k}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa derajat setiap suku terhadap barisan (a_n). Suku linier berderajat 1 (misal c·a_{n-k}), sedangkan suku konvolusi berderajat 2 (hasil kali dua suku barisan). Ini mengonfirmasi ketidaklinearan model. (Stanley, 2012, Bab 1.5)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan a_n = a_{n-1} + a_{n-2} (derajat 1, orde tetap 2) dengan C_n = ∑ C_k C_{n-1-k} (derajat 2, jumlah suku n). Latihan: klasifikasikan persamaan B_{n+1} = ∑ C(n,k) B_k berdasarkan linearitas dan orde.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan fungsi kuadrat fungsi pembangkit (1 - √(1-4x))/(2x) — itu domain Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan klasifikasi formal di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua rekursi yang melibatkan penjumlahan besar bersifat linear.</p>
  </details>

  <details>
  <summary><h3>F. Uji isomorfisme: memastikan dua masalah berrekursi sama</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa dua masalah kombinatorial berbeda benar-benar memiliki relasi rekursi dan nilai awal identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan struktur dekomposisi dan indeks untuk membuktikan dua masalah sama-sama memenuhi barisan Catalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyamakan posisi offset indeks (misal T_{n+2} = C_n = M_{n+1})</li>
    <li>Memetakan dekomposisi: titik potong diagonal ↔ akar pohon ↔ pasangan kurung</li>
    <li>Memverifikasi kecukupan nilai awal yang saling bersesuaian</li>
    <li>Menyusun tabel korespondensi untuk 4 model Catalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bijeksi struktur: memetakan objek tipe X berukuran f(n) ke objek tipe Y berukuran n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyamakan dua rekursi, (1) sejajarkan indeks agar kondisi awal pertama tepat sama; (2) tunjukkan pemetaan satu-ke-satu antara parameter pembagi k di masalah pertama dan parameter pembagi di masalah kedua. (Stanley, 2012, Bab 1.5)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: samakan segitiga triangulasi (T_3=1) dengan pohon biner penuh (B_1=1) lewat geseran T_{n+2} = B_n. Cek untuk n=2: T_4=2 dan B_2=2. Latihan: buat peta korespondensi eksplisit antara satu string kurung '(()())' dan satu pohon biner penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesetaraan rekursif, bukan pembuktian bijeksi formal seluruh ratusan interpretasi Catalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian kombinatorika murni sebelum masuk ke analisis algoritma di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dua barisan hanya karena sama-sama dimulai dengan 1, 2, 5 tanpa mengecek pergeseran indeks.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Perumusan Rekursi pada Analisis Algoritma Rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan pseudocode algoritma—rekursi linier, bagi-dan-taklukkan (divide-and-conquer), dan rekursi bercabang—menjadi persamaan rekursi biaya waktu T(n).</p>

  <details>
  <summary><h3>A. Menghitung operasi dasar dalam algoritma faktorial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan relasi waktu dan jumlah perkalian dari pseudocode faktorial rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kasus dasar dan pemanggilan diri dalam pseudocode langsung ke T(n) dan kondisi awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi ukuran masukan n dan operasi dasar (perkalian atau pembandingan)</li>
    <li>Kasus dasar n = 0 atau n = 1 mengembalikan 1 tanpa perkalian</li>
    <li>Langkah rekursif: 1 perkalian ditambah panggilan faktorial(n-1)</li>
    <li>Perbedaan antara jumlah perkalian M(n) dan total operasi T(n)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M(n) = banyak perkalian pada faktorial(n); T(n) = total langkah waktu abstrak; M(n) = M(n-1) + 1 dengan M(0) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca setiap baris pseudocode. Beri bobot 1 pada operasi dasar yang diamati, lalu tambahkan biaya setiap pemanggilan rekursif dengan argumen barunya. (Cormen dkk., 2022, Bab 2.3 &amp; 4)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 4, faktorial(4) = 4 × faktorial(3) memicu M(4) = M(3)+1 = 4 perkalian (atau 3 bila kasus dasar n=1). Latihan: rumuskan T(n) untuk fungsi pangkat rekursif naif a^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi asimtotik Big-O atau penyelesaian teorema Master (dibahas di cabang Ilmu Komputer dan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode translasi kode ke persamaan untuk Bab 11B–11G.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kondisi dasar n = 0 (0 perkalian) dengan n = 1 (0 perkalian) sehingga hasil M(n) meleset 1.</p>
  </details>

  <details>
  <summary><h3>B. Pencarian biner (binary search) dan reduksi separuh</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi waktu kasus terburuk ketika ruang pencarian dipotong dua tiap langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis relasi pembagian argumen T(n) = T(⌊n/2⌋) + c beserta nilai awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan elemen tengah dengan target pada larik terurut</li>
    <li>Hanya satu cabang (kiri atau kanan) yang dipanggil ulang</li>
    <li>Pembulatan bawah ⌊n/2⌋ dan pembulatan atas ⌈n/2⌉ saat n ganjil</li>
    <li>Kasus terburuk target tidak ditemukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T(n) = jumlah pembandingan kasus terburuk pada larik berukuran n; T(1) = 1 (atau sesuai desain kode).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena tiap panggilan mengecek indeks tengah lalu membuang separuh larik, tersisa paling banyak ⌊n/2⌋ elemen yang perlu diperiksa ulang: T(n) = T(⌊n/2⌋) + 1 untuk n ≥ 2. (Cormen dkk., 2022, Bab 2.3)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 8, T(8) = T(4)+1 = T(2)+2 = T(1)+3 = 4. Latihan: sesuaikan persamaan jika pencarian ternary membagi larik menjadi tiga bagian sama besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan; pembuktian batas Θ(log n) dilakukan di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan bentuk argumen terbagi n/b yang berbeda dari pengurangan n-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 2T(n/2) karena lupa bahwa binary search hanya masuk ke salah satu cabang, bukan keduanya.</p>
  </details>

  <details>
  <summary><h3>C. Merge sort dan pola umum divide-and-conquer</h3></summary>
  <p><strong>Catatan:</strong> Membangun persamaan rekursi T(n) = aT(n/b) + f(n) dari algoritma bagi-dan-taklukkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi parameter a (jumlah submasalah), b (faktor pengecilan), dan f(n) (biaya bagi &amp; gabung).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap divide (pembagian indeks), conquer (dua panggilan rekursif), dan combine (merge)</li>
    <li>Biaya merge dua larik masing-masing n/2 bernilai linear cn</li>
    <li>Penurunan T(n) = 2T(n/2) + cn</li>
    <li>Penerapan ke perkalian matriks Strassen (a=7, b=2, f(n)=cn^2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a ≥ 1 (banyak submasalah rekursif); b &gt; 1 (pembagi ukuran); f(n) = biaya non-rekursif per tingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inspeksi badan fungsi: hitung berapa kali fungsi memanggil dirinya sendiri (a), berapa ukuran argumen tiap panggilan (n/b), dan jumlahkan seluruh pekerjaan di luar panggilan rekursif (f(n)). (Cormen dkk., 2022, Bab 4.1–4.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Strassen memotong matriks n×n menjadi 7 perkalian submatriks (n/2)×(n/2) plus 18 penjumlahan matriks: T(n) = 7T(n/2) + Θ(n^2). Latihan: rumuskan T(n) untuk Karatsuba yang memakai 3 perkalian bilangan setengah panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menerapkan Teorema Master untuk menyelesaikan T(n) — fokus hanya memformulasikannya dengan tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan Bab 11D tentang penyimpangan kasus tak seimbang.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan biaya tahap penggabungan (merge) sehingga hanya menulis T(n) = 2T(n/2).</p>
  </details>

  <details>
  <summary><h3>D. Quicksort dan rekursi pembagian tidak seimbang</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi biaya kasus terburuk dan kasus seimbang pada algoritma partisi pivot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rekursi seimbang T(n) = 2T(n/2) + cn dari kasus terburuk T(n) = T(n-1) + T(0) + cn.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran posisi pivot k dalam membagi larik ukuran n menjadi k-1 dan n-k</li>
    <li>Kasus terburuk: pivot selalu elemen terkecil atau terbesar</li>
    <li>Kasus terbaik: pivot membagi tepat di tengah</li>
    <li>Dampak ketimpangan partisi terhadap bentuk persamaan rekursi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T(n) = T(k) + T(n-1-k) + c·n, dengan k ∈ {0, 1, ..., n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi k = 0 untuk kasus terburuk (pivot ekstrem) menghasilkan T(n) = T(n-1) + cn. Substitusi k = ⌊(n-1)/2⌋ untuk kasus seimbang menghasilkan T(n) ≈ 2T(n/2) + cn. (Cormen dkk., 2022, Bab 7.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk partisi selalu rasio 9:1, persamaan menjadi T(n) = T(9n/10) + T(n/10) + cn. Latihan: tulis relasi waktu untuk quicksort bila pivot selalu menghasilkan dua sublarik berasio 3:1.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ekspektasi kasus rata-rata quicksort memerlukan teori peubah acak indikator (cabang Probabilitas).</p>
  <h4>Keterkaitan</h4>
  <p>Mengontraskan rekursi tetap (merge sort) dengan rekursi bergantung masukan (quicksort).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan rekursi quicksort kasus terburuk dengan merge sort tanpa mengecek risiko pivot ekstrem.</p>
  </details>

  <details>
  <summary><h3>E. Rekursi Fibonacci naif dan ledakan panggilan ganda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyaknya panggilan fungsi pada implementasi rekursif langsung barisan Fibonacci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan C(n) = jumlah total panggilan fungsi fib(n) beserta suku tambahan +1 untuk panggilan saat ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan nilai keluaran fib(n) dari jumlah pemanggilan fungsi C(n)</li>
    <li>Setiap panggilan n ≥ 2 memicu panggilan n-1, panggilan n-2, dan dirinya sendiri (+1)</li>
    <li>Kondisi awal C(0) = 1 dan C(1) = 1</li>
    <li>Perhitungan pohon panggilan untuk n = 3 dan n = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C(n) = banyaknya eksekusi fungsi fib pada masukan n; C(n) = C(n-1) + C(n-2) + 1 untuk n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 1 untuk node akar pohon panggilan fib(n), ditambah jumlah seluruh node subpohon kiri fib(n-1) dan subpohon kanan fib(n-2). (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(0)=1, C(1)=1, C(2)=3, C(3)=5, C(4)=9, C(5)=15. Perhatikan bahwa C(n) = 2F_{n+1} - 1! Latihan: hitung C(6) dan banyak eksekusi kasus dasar fib(0) dan fib(1) secara terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi memoization maupun pemrograman dinamis iteratif.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh bagus relasi non-homogen dengan suku konstanta +1 yang sering salah dianggap homogen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis C(n) = C(n-1) + C(n-2) tanpa menambahkan +1 untuk node panggilan akar.</p>
  </details>

  <details>
  <summary><h3>F. Algoritma perpangkatan cepat (binary exponentiation)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi jumlah perkalian berdasarkan paritas eksponen n (genap vs ganjil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan relasi rekursi bercabang kasus untuk pemangkatan modular atau bilangan bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas a^{2k} = (a^k)^2 dan a^{2k+1} = a·(a^k)^2</li>
    <li>Menghitung hasil pangkat setengah satu kali lalu mengkuadratkannya</li>
    <li>Cabang genap: M(n) = M(n/2) + 1; cabang ganjil: M(n) = M((n-1)/2) + 2</li>
    <li>Kondisi awal M(0) = 0, M(1) = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M(n) = banyak perkalian pada pangkat_cepat(a, n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas n. Jika genap, simpan t = pangkat_cepat(a, n/2) lalu kembalikan t×t (1 perkalian). Jika ganjil, simpan t = pangkat_cepat(a, (n-1)/2) lalu kembalikan a×t×t (2 perkalian). (Rosen, 2019, Bab 5.4)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 10 (genap) → M(5)+1 → (M(2)+2)+1 → (M(1)+1)+3 = 4 perkalian (vs 9 perkalian cara naif). Latihan: hitung M(13) dan bandingkan dengan representasi biner 13 = 1101_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi windowing eksponensiasi untuk kriptografi kunci publik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan rekursi paritas di Bab 13A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil pangkat_cepat(a, n/2) * pangkat_cepat(a, n/2) dua kali sehingga kehilangan penghematan menjadi 2M(n/2)+1.</p>
  </details>

  <details>
  <summary><h3>G. Penelusuran pohon dan biaya tinggi rekursi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan biaya waktu dan jumlah simpul saat melakukan traversal rekursif pada pohon biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis relasi T(n) = T(k) + T(n-k-1) + c untuk traversal preorder/inorder/postorder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemrosesan akar berbiaya konstan c</li>
    <li>Kunjungan subpohon kiri berukuran k dan kanan berukuran n-k-1</li>
    <li>Total ukuran k + (n-k-1) + 1 = n tetap terjaga</li>
    <li>Mengaitkan dengan kasus ekstrem pohon miring (k=0) vs seimbang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T(n) = waktu kunjungan pohon biner berukuran n simpul; T(0) = c_0 (biaya cek pointer null).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap simpul non-kosong, lakukan pekerjaan lokal c lalu panggil traversal pada anak kiri dan anak kanan. Sehingga T(n) = T(k) + T(n-1-k) + c. (Cormen dkk., 2022, Bab 12.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika T(0)=1 dan c=1, uji pada pohon n=3: T(3) = 7 panggilan (termasuk 4 daun kosong null). Latihan: rumuskan relasi banyak maksimum daun pada pohon biner tinggi h.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan jumlah kunjungan; tidak membahas keseimbangan pohon AVL atau Red-Black.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10C (pohon biner) dengan penulisan rekursi algoritma.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan biaya pemanggilan dasar T(0) pada anak kosong sehingga mengira hanya ada n panggilan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Orde, Linearitas, dan Homogenitas Relasi Rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun taksonomi formal relasi rekursi agar perumus dapat mengenali sifat persamaan sejak dini dan menyerahkannya ke metode penyelesaian yang tepat pada Buku 13–16.</p>

  <details>
  <summary><h3>A. Menentukan orde dan jeda indeks maksimum</h3></summary>
  <p><strong>Catatan:</strong> Mengukur jarak indeks terjauh antara suku yang dicari dan suku sebelumnya di ruas kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde dari berbagai relasi rekursi linear maupun bertanda kurung tak standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi orde r = max(i) - min(j) dari seluruh indeks suku rekursif yang muncul</li>
    <li>Orde tetap vs orde tak tetap (misal Catalan dan bilangan Bell)</li>
    <li>Pengaruh pergeseran indeks seperti a_{n+2} = 3a_{n+1} - a_n (orde 2)</li>
    <li>Relasi indeks pembagian (divide-and-conquer) bukan orde konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bentuk c_0 a_n + c_1 a_{n-1} + ... + c_r a_{n-r} = f(n) dengan c_0, c_r ≠ 0, ordenya adalah r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur selisih antara indeks terbesar dan indeks terkecil dari variabel barisan di dalam persamaan. Pastikan koefisien suku berindeks terkecil tidak bernilai nol. (Rosen, 2019, Bab 8.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_{n+1} = 2a_{n-2} memiliki selisih (n+1)-(n-2) = 3, jadi berorde 3 (bukan 2). Latihan: tentukan orde dari 4 relasi termasuk B_{n+1} = ∑ C(n,k) B_k.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengklasifikasikan persamaan; tidak membangun polinomial karakteristik (milik Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 3B tentang jumlah kondisi awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut a_n = a_{n-1} + a_{n-3} sebagai orde 2 karena hanya ada dua suku di ruas kanan.</p>
  </details>

  <details>
  <summary><h3>B. Linearitas dan syarat koefisien konstan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan persamaan linear dari non-linear serta koefisien konstan dari koefisien variabel n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dua syarat: derajat tiap suku variabel barisan = 1, dan tidak ada perkalian antar suku barisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat linearitas: kombinasi linear dari a_{n-1}, ..., a_{n-r}</li>
    <li>Contoh non-linear: a_n = a_{n-1}^2 + 1, a_n = a_{n-1}a_{n-2}, Catalan</li>
    <li>Koefisien konstan vs koefisien bergantung n (misal faktorial n·a_{n-1} dan derangement)</li>
    <li>Mengapa koefisien n tetap tergolong linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Linear: setiap suku mengandung a_k berpangkat tepat 1 tanpa fungsi transenden seperti sin(a_k) atau log(a_k). Koefisien konstan: c_i ∈ R tidak memuat n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan dua uji biner: (1) adakah pangkat ≠ 1, akar, atau perkalian dua suku barisan? Jika ya → non-linear. (2) adakah koefisien yang memuat huruf n? Jika ya → koefisien tak konstan. (Epp, 2020, Bab 5.8)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D_n = (n-1)(D_{n-1} + D_{n-2}) adalah linear, orde 2, tetapi berkoefisien tak konstan. Sebaliknya a_n = 2a_{n-1} + n^3 adalah linear berkoefisien konstan (n^3 ada di suku bebas, bukan koefisien). Latihan: klasifikasikan 6 persamaan rekursi dari Bab 4–10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode penyelesaian untuk koefisien variabel seperti deret pangkat atau persamaan diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan batas buku ini terhadap Buku 14 (linear homogen koefisien konstan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suku bebas yang memuat n (seperti +n^2) membuat persamaan menjadi tak linear atau berkoefisien variabel.</p>
  </details>

  <details>
  <summary><h3>C. Homogenitas dan pengenalan suku pemaksa f(n)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan bagian homogen dari suku non-homogen (forcing term) pada persamaan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ulang relasi rekursi ke bentuk baku agar suku pemaksa f(n) terlihat jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku: semua suku yang memuat a_k di kiri, sisanya di kanan</li>
    <li>Jika ruas kanan = 0 → homogen; jika f(n) ≠ 0 → tak-homogen</li>
    <li>Contoh f(n) konstan (Hanoi +1), polinomial (garis +n), eksponensial (+2^{n-2})</li>
    <li>Dampak suku konstan ≠ 0 pada titik tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c_0 a_n + c_1 a_{n-1} + ... + c_r a_{n-r} = f(n); homogen ⇔ f(n) ≡ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan seluruh suku yang memuat simbol barisan (misal a_n, a_{n-1}) ke ruas kiri. Periksa apakah sisa di ruas kanan identik nol untuk semua n di domain. (Rosen, 2019, Bab 8.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 3a_{n-1} - 2a_{n-2} + 5 ⇒ a_n - 3a_{n-1} + 2a_{n-2} = 5 (tak-homogen, f(n)=5). Latihan: ubah H_n, L_n, dan w_n (Bab 5D) ke bentuk baku dan identifikasi f(n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan solusi partikular (milik Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan klasifikasi langsung bagi pembaca menuju Buku 14 dan Buku 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan T_n = 2T_{n-1} + 1 homogen hanya karena angka 1 terlihat kecil dan sederhana.</p>
  </details>

  <details>
  <summary><h3>D. Menulis peta rute metode penyelesaian untuk Buku 13–16</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil klasifikasi suatu relasi rekursi ke teknik penyelesaian yang tepat di buku-buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekomendasikan buku lanjutan yang tepat (13, 14, 15, atau 16) berdasarkan tipe rekursi hasil perumusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde-1 sederhana atau penjumlahan teleskop → Buku 13 (substitusi/iterasi)</li>
    <li>Linear homogen koefisien konstan → Buku 14 (akar karakteristik)</li>
    <li>Linear tak-homogen dengan f(n) standar → Buku 15 (solusi partikular)</li>
    <li>Konvolusi (Catalan), sistem kompleks, atau multi-indeks → Buku 16 (fungsi pembangkit)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan klasifikasi: (Orde, Linear?, Koefisien konstan?, Homogen?, Konvolusi?).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca hasil uji dari Bab 12A–12C, lalu petakan ke tabel keputusan resmi rumpun 03 Matematika Diskrit agar pemilihan metode di tahap berikutnya efisien. (Brualdi, 2010, Bab 7.1–7.3)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L_n = L_{n-1} + n cocok di Buku 13 (penjumlahan) atau Buku 15 (tak-homogen). C_n = ∑ C_k C_{n-1-k} langsung diarahkan ke Buku 16. Latihan: petakan 8 persamaan dari Bab 1–11 ke buku tujuan yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi murni sebagai panduan transisi tanpa mendemonstrasikan penyelesaiannya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan utama Buku 12 agar tidak melanggar ruang Buku 13–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan rekursi non-linear seperti logistic map memakai persamaan karakteristik Buku 14.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan sifat 8 relasi rekursi klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan menyeluruh dari model-model yang sudah dirumuskan pada bab sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kemiripan dan perbedaan struktural antar delapan relasi klasik secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menara Hanoi, Fibonacci, Derangement, Stirling(2), Bell, Partisi, Garis Bidang, Catalan</li>
    <li>Perbandingan: orde, linearitas, koefisien, homogenitas, jumlah kondisi awal</li>
    <li>Identifikasi sumber data/OEIS untuk pengecekan suku lanjut</li>
    <li>Gaya ringkasan sebagai kartu referensi perumus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks karakteristik: [Nama Model | Persamaan | Orde | Linear | Koefisien | Homogen | Awal].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi setiap kolom berdasarkan prosedur audit Bab 12A–12C dan verifikasi ulang dengan dua suku pertama masing-masing barisan. (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2012)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan Stirling S(n,k) (2 indeks, linear, koefisien k tak konstan terhadap kedua argumen) dengan Fibonacci (1 indeks, linear, koefisien konstan, homogen). Latihan: tambahkan dua model dari Bab 11 ke dalam tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel hanya memuat definisi dan sifat klasifikasi, bukan rumus tertutup atau fungsi pembangkitnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup bagian klasifikasi sebelum memasuki teknik lanjutan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengklasifikasikan rekursi bilangan Bell sebagai orde konstan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Rekursi Bersyarat, Paritas, dan Sistem Rekursi Terkopel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani masalah yang aturan transisinya bergantung pada paritas genap/ganjil, cabang kasus indeks, atau membutuhkan dua atau lebih barisan yang saling bergantung.</p>

  <details>
  <summary><h3>A. Rekursi bercabang menurut paritas (genap dan ganjil)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan aturan yang berbeda ketika n genap dan ketika n ganjil, termasuk masalah Josephus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dua persamaan kasus terpisah (2k dan 2k+1) beserta kondisi awal yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pemecahan kasus n = 2k dan n = 2k+1</li>
    <li>Masalah Josephus J(n): penyisihan setiap orang kedua dalam lingkaran</li>
    <li>Hubungan J(2n) = 2J(n) - 1 dan J(2n+1) = 2J(n) + 1</li>
    <li>Verifikasi untuk n = 1, 2, 3, 4, 5, 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J(n) = posisi pemenang dalam lingkaran n orang dengan penghilangan setiap orang kedua; J(1) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Putaran pertama untuk 2n orang menghapus semua posisi genap dan menyisakan n orang (posisi 1, 3, 5, ..., 2n-1); pemetaan ulang posisi baru j → 2j-1 memberi J(2n) = 2J(n) - 1. Untuk 2n+1 orang, elemen 1 ikut tersingkir setelah putaran pertama, menyisakan 3, 5, ..., 2n+1 sehingga J(2n+1) = 2J(n) + 1. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.3)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: J(1)=1, J(2)=1, J(3)=3, J(4)=1, J(5)=3, J(6)=5. Latihan: rumuskan relasi untuk penghilangan setiap orang ketiga pada kasus n = 3k.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bentuk tertutup biner J(2^m + l) = 2l + 1 (dirujuk ke Buku 13 atau latihan lanjutan).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ide paritas pada Bab 11F (perpangkatan cepat).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa pada kasus ganjil 2n+1, pemain nomor 1 tersingkir sehingga giliran dimulai kembali dari nomor 3.</p>
  </details>

  <details>
  <summary><h3>B. Rekursi dengan kondisi perubahan rezim (piecewise)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan yang berpindah rumus setelah melewati ambang batas nilai n tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan relasi sepotong-sepotong (piecewise) dengan batas transisi yang tidak tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tarif progresif, aturan diskon volume, atau batas kapasitas bertingkat</li>
    <li>Syarat rentang eksklusif misalnya 1 ≤ n ≤ 5 dan n &gt; 5</li>
    <li>Kontinuitas transisi tepat pada titik batas n = 5 dan n = 6</li>
    <li>Dokumentasi semua nilai batas dalam notasi kurung kurawal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a_n = { F_1(n, ...) jika n ∈ R_1; F_2(n, ...) jika n ∈ R_2 }, dengan R_1 ∩ R_2 = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan narasi soal menjadi fase-fase operasi. Tulis persamaan tersendiri untuk setiap fase dan uji evaluasi persis di titik perbatasan antar fase. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya sewa gudang naik 5% per bulan selama 6 bulan pertama lalu bertambah tetap Rp500.000 per bulan setelahnya. Latihan: rumuskan model saldo kuota data yang melambat ke kecepatan dasar setelah pemakaian 100 GB.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan perumusan batas; tidak membahas optimasi titik potong ekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan dengan kasus transien pada Bab 3E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis batas 'n ≤ 5' dan 'n ≥ 5' secara bersamaan sehingga nilai n = 5 menjadi ambigu.</p>
  </details>

  <details>
  <summary><h3>C. Merumuskan dua barisan yang saling bergantung</h3></summary>
  <p><strong>Catatan:</strong> Memecah masalah sulit menjadi beberapa keadaan beralas sederhana dan menyusun sistem persamaan terkopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan himpunan status keadaan yang mempartisi seluruh objek valid berukuran n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi membagi S_n berdasarkan sifat elemen ujung (misal akhir 0, akhir 1, akhir 2)</li>
    <li>Contoh: string ternari tanpa '00' dan tanpa '11'</li>
    <li>Penggunaan simetri untuk memangkas jumlah variabel</li>
    <li>Menuliskan kondisi awal untuk masing-masing variabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor keadaan (x_n, y_n, z_n); total objek a_n = x_n + y_n + z_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar tabel transisi antar status saat menambahkan satu karakter baru. Setiap baris transisi yang legal menyumbang satu suku positif pada persamaan status tujuan. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: string ternari {0,1,2} tanpa '00' dan tanpa '11'. Misal a_n (akhir 0), b_n (akhir 1), c_n (akhir 2). Karena simetri a_n = b_n, sistem menjadi a_n = a_{n-1} + c_{n-1} dan c_n = 2a_{n-1} + c_{n-1} dengan a_1=1, c_1=1. Latihan: hitung total untuk n = 2 dan n = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagonalisasi matriks sistem (domain Aljabar Linear dan Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 5E (pola tumpang tindih) dan Bab 6C (pengubinan bercelah).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa variabel-variabel status memang saling lepas dan mencakup 100% konfigurasi.</p>
  </details>

  <details>
  <summary><h3>D. Menyederhanakan sistem dua variabel menjadi satu persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan substitusi aljabar dasar untuk mengeliminasi variabel bantu agar diperoleh satu rekursi tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi sistem rekursi linear dua variabel berorde satu menjadi satu persamaan orde dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengekspresikan variabel kedua dari persamaan pertama</li>
    <li>Menggeser indeks mundur satu langkah (n → n-1)</li>
    <li>Substitusi balik ke persamaan kedua untuk memperoleh persamaan tunggal</li>
    <li>Mengecek ulang suku awal hasil reduksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari x_n = α x_{n-1} + β y_{n-1} dan y_n = γ x_{n-1} + δ y_{n-1}, eliminasi y_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang persamaan kedua sebagai x_{n+1} - α x_n = β y_n, substitusi y_n, lalu rapikan agar hanya memuat x_{n+1}, x_n, x_{n-1}. Verifikasi nilai x_2 dari sistem asli dan dari persamaan tunggal. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem Bab 13C, a_n = a_{n-1} + c_{n-1} ⇒ c_{n-1} = a_n - a_{n-1}. Substitusi ke c_n = 2a_{n-1} + c_{n-1} memberi a_{n+1} - a_n = 2a_{n-1} + a_n - a_{n-1} ⇒ a_{n+1} = 2a_n + a_{n-1}. Latihan: reduksi sistem total T_n = 2a_n + c_n menjadi satu persamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Reduksi terbatas pada sistem kecil (2–3 variabel); sistem besar sebaiknya tetap ditulis dalam bentuk sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem terkopel kembali ke format orde tinggi Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menggeser indeks saat mengganti c_n dan c_{n-1} secara tidak konsisten.</p>
  </details>

  <details>
  <summary><h3>E. Rekursi terkopel pada permainan giliran dan probabilitas</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan peluang menang dua pemain yang bergiliran melempar koin atau dadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem persamaan peluang dari sudut pandang masing-masing pemain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi p_A (peluang A menang saat giliran A) dan p_B (saat giliran B)</li>
    <li>Sifat tak terhingga siklus permainan tanpa batas putaran</li>
    <li>Pemanfaatan kejadian pertama untuk kembali ke p_A atau p_B</li>
    <li>Kondisi simetri bila dadu/koin sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p_A, p_B ∈ [0, 1]; transisi langkah berulang membentuk persamaan linier terkopel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan pohon peluang satu langkah untuk giliran A dan satu langkah untuk giliran B. Gabungkan cabang berhenti (menang/kalah) dengan cabang kembali ke keadaan awal. (Epp, 2020, adaptasi probabilitas diskret)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A dan B bergiliran melempar koin adil; yang pertama mendapat 'Gambar' menang. p_A = 1/2 + (1/2)p_B; p_B = (1/2)p_A (di mana peluang A menang saat giliran B adalah setengah peluang A menang jika B gagal). Latihan: ubah aturan agar dadu sisi-6 memicu kemenangan jika muncul mata 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rantai Markov umum atau teori matriks stokastik (domain Probabilitas lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 9C (Gambler's Ruin) dengan model dua pemain.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kejadian kembali ke keadaan awal sehingga menghitung peluang hanya dari beberapa putaran pertama.</p>
  </details>

  <details>
  <summary><h3>F. Studi kasus menara dua warna dan kendala perpindahan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rekursi terkopel/bersyarat pada varian Menara Hanoi dengan tiang atau warna terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah tujuan perpindahan menjadi dua jenis posisi target bila aturan perpindahan melarang lompatan langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanoi garis lurus (linear Hanoi): cakram hanya boleh pindah ke tiang bersebelahan</li>
    <li>Kebutuhan memindahkan n-1 cakram bolak-balik antar ujung</li>
    <li>Penurunan L_n = 3L_{n-1} + 2 dengan L_1 = 2</li>
    <li>Perbandingan dengan Hanoi klasik H_n = 2H_{n-1} + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L_n = langkah minimum memindahkan n cakram dari tiang A ke tiang C pada susunan garis A—B—C tanpa lompatan langsung A↔C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan n-1 cakram dari A ke C (L_{n-1}), pindahkan cakram n dari A ke B (1), kembalikan n-1 cakram dari C ke A (L_{n-1}), pindahkan cakram n dari B ke C (1), lalu pindahkan n-1 cakram dari A ke C (L_{n-1}). Total L_n = 3L_{n-1} + 2. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.1 Latihan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L_1=2, L_2=3(2)+2=8, L_3=3(8)+2=26. Latihan: rumuskan sistem jika perpindahan hanya boleh searah jarum jam A→B→C→A (Hanoi siklis).</p>
  <h4>Batas Cakupan</h4>
  <p>Varian 4 tiang Frame–Stewart dibahas tersendiri di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan varian Hanoi sebelum Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira langkah cakram terbesar cukup 1 kali (A→C) padahal wajib melewati B menjadi 2 langkah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Standarisasi Notasi, Indeks, dan Rentang Keberlakuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan konvensi penulisan rekursi yang rapi, bebas ambiguitas, dan konsisten agar naskah matematika siap diaudit dan diteruskan ke tahap penyelesaian.</p>

  <details>
  <summary><h3>A. Konvensi penulisan suku ke-n dan simbol variabel</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan penggunaan subskrip (a_n) dibanding notasi fungsi (T(n)) sesuai disiplin masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih notasi subskrip atau fungsional secara tepat dan menjaganya konsisten sepanjang satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi subskrip a_n untuk barisan kombinatorial dan deret diskret</li>
    <li>Notasi fungsional T(n) untuk analisis algoritma dan rekursi pembagian</li>
    <li>Penggunaan huruf kapital yang bermakna (H_n Hanoi, D_n derangement, P_n populasi)</li>
    <li>Larangan memakai satu huruf untuk dua makna berbeda dalam satu masalah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a_n = suku ke-n barisan; a_{n,k} = dua indeks; T(n) = fungsi biaya waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kamus simbol di awal jawaban. Jika satu masalah punya variabel bantu, gunakan huruf yang mudah dibedakan (misal u_n, v_n, bukan a_n dan a'_n yang rawan salah baca). (Rosen, 2019, Bab 2.4 &amp; 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan penulisan a_{n-1} vs a_n - 1 (sangat sering tertukar pada tulisan tangan). Latihan: rapikan 4 potongan rumusan rekursi buram yang mencampur T(n) dan a_n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur gaya tipografi LaTeX/MathML khusus penerbitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi editorial seluruh bab dan buku dalam seri Matematika Diskrit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'a_n - 1' padahal maksudnya suku sebelumnya 'a_{n-1}'.</p>
  </details>

  <details>
  <summary><h3>B. Menuliskan rentang berlaku dan domain indeks secara formal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap persamaan rekursi selalu disertai kuantor rentang nilai n yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melampirkan batas rentang indeks dan jenis bilangan (bulat, asli, cacah) secara presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format standar: 'a_n = ..., untuk setiap bilangan bulat n ≥ k'</li>
    <li>Menuliskan kondisi awal dalam baris yang sama atau terpisah rapi</li>
    <li>Kesalahan umum menghilangkan 'untuk n ≥ 2'</li>
    <li>Domain khusus untuk rekursi pembagian (misal n = 2^m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantor baku: ∀n ∈ Z, n ≥ k (atau versi Indonesia: 'untuk setiap bilangan bulat n ≥ k').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek setiap suku berindeks di ruas kiri dan kanan; pastikan seluruh nilai n yang memenuhi syarat 'n ≥ k' menghasilkan indeks valid dan tidak tumpang tindih dengan blok kondisi awal. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk lengkap yang rapi: a_n = 2a_{n-1} + 3a_{n-2} untuk n ≥ 2, dengan a_0 = 1 dan a_1 = 2. Latihan: lengkapi rentang berlaku untuk 5 persamaan yang belum mencantumkan domain.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada domain diskret bulat; tidak membahas persamaan fungsi domain kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2D tentang batas bawah indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kondisi awal a_0 = 1 bersama rumus 'n ≥ 0' yang membuat persamaan bertabrakan dengan nilai awal.</p>
  </details>

  <details>
  <summary><h3>C. Menggeser indeks (index shifting) tanpa mengubah makna</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan dari bentuk maju (a_{n+2}) ke bentuk mundur (a_n) secara ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan substitusi indeks n → n - s sekaligus memperbarui batas rentang berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan a_{n+1} = 2a_n (n ≥ 0) dengan a_n = 2a_{n-1} (n ≥ 1)</li>
    <li>Aturan geser wajib: geser seluruh suku DAN batas rentang bersama-sama</li>
    <li>Memeriksa tiga nilai suku pertama sebelum dan sesudah pergeseran</li>
    <li>Manfaat bentuk mundur bagi identifikasi koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi m = n + s ⇒ n = m - s; batas n ≥ k berubah menjadi m ≥ k + s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap kemunculan huruf n dengan (n - s) di dalam tanda kurung terlebih dahulu, lalu sederhanakan indeks dan batas rentang. Uji nilai pertama sesudah geser. (Graham, Knuth, &amp; Patashnik, 1994, Bab 2.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: geser a_{n+2} = 5a_{n+1} - 6a_n (n ≥ 0) ke suku utama a_n: ganti n → n-2 memberi a_n = 5a_{n-1} - 6a_{n-2} (n ≥ 2). Latihan: geser x_{n+1} = x_n + n + 1 (n ≥ 1) ke bentuk x_n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi indeks deret tak hingga (domain Kalkulus dan Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani perbedaan gaya antar buku teks (Rosen vs Epp vs Graham–Knuth–Patashnik).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser indeks suku tetapi lupa menggeser batas bawah domain 'n ≥ 0' maupun suku bebas f(n).</p>
  </details>

  <details>
  <summary><h3>D. Format penyajian lengkap sebuah jawaban perumusan rekursi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun templat standar enam elemen untuk setiap solusi perumusan rekursi yang profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis laporan perumusan rekursi yang utuh dan mudah diverifikasi oleh pembaca lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Definisi variabel a_n dan satuannya</li>
    <li>2. Argumen dekomposisi kasus saling lepas</li>
    <li>3. Persamaan rekursi utama + rentang berlaku</li>
    <li>4. Kondisi awal lengkap + alasan penetapannya</li>
    <li>5. Klasifikasi ringkas (orde, linearitas, homogenitas)</li>
    <li>6. Tabel verifikasi minimal 3 suku awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Templat 6-blok: [Def, Argumen, Persamaan+Rentang, Awal, Tipe, Verifikasi].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa enam blok setiap kali menyelesaikan satu soal perumusan rekursi untuk memastikan tidak ada komponen penting yang tertinggal. (Rosen, 2019, adaptasi pedagogis)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyusun jawaban utuh masalah pengubinan 2×n mengikuti enam blok tersebut dalam setengah halaman. Latihan: ubah jawaban singkat salah satu soal Bab 5 ke format enam blok lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Templat ini khusus tahap perumusan; penyelesaian tertutup ditambahkan di templat Buku 13–15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar penulisan jawaban bagi seluruh bank soal di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuliskan satu baris persamaan tanpa mendefinisikan arti a_n maupun mencantumkan kondisi awal.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi asumsi dan batasan eksplisit dalam pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Mencatat syarat idealisasi yang membuat model rekursi tetap valid agar tidak disalahgunakan di luar konteks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan asumsi pembatas (misal tanpa kematian, posisi umum, tanpa gesekan) secara jujur dan operasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi tersembunyi pada model pertumbuhan (sumber daya tak terbatas)</li>
    <li>Asumsi geometris (tidak ada tiga garis konkuren)</li>
    <li>Asumsi finansial (bunga tetap, tanpa pajak/biaya admin)</li>
    <li>Cara memetakan pelanggaran asumsi ke modifikasi persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar asumsi A = {A_1, A_2, ...} yang melekat pada validitas persamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan 'syarat apa di dunia nyata yang jika dilanggar akan membatalkan rumus ini?'. Catat dua hingga tiga asumsi terpenting tepat di bawah definisi variabel. (Epp, 2020, adaptasi pemodelan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model tabungan bulanan S_n = 1,005·S_{n-1} + 500.000 mengasumsikan bunga 6%/tahun efektif majemuk bulanan tanpa potongan pajak bunga dan setoran tepat di akhir bulan. Latihan: tulis 3 asumsi implisit pada model Menara Hanoi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis sensitivitas statistik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketelitian audit pada Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan model idealisasi seolah-olah selalu akurat pada data nyata tanpa menyebut batas berlakunya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Audit Kesalahan Umum dalam Perumusan Rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis enam jenis kesalahan paling sering dilakukan perumus rekursi—lengkap dengan cara mendeteksi dan memperbaikinya.</p>

  <details>
  <summary><h3>A. Kesalahan kondisi awal kurang atau salah nilai</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kekeliruan saat jumlah nilai awal lebih sedikit dari orde atau nilainya keliru satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi kekurangan kondisi awal dan membedakan a_0 = 0 dari a_0 = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurang kondisi awal pada rekursi orde dua atau tiga</li>
    <li>Tertukar nilai a_0 dengan a_1 akibat salah baca 'mulai dari'</li>
    <li>Menetapkan nilai awal nol untuk kasus objek kosong yang seharusnya 1</li>
    <li>Prosedur uji balik ke indeks terkecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat indeks awal Δn_0 dan galat jumlah kondisi awal Δr.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah nilai awal yang tersedia dengan orde r dari Bab 12A. Hitung langsung suku pertama yang memakai persamaan dan cocokkan dengan pencacahan manual. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk string biner tanpa '00', banyak pelajar menulis a_0=0, a_1=2 lalu a_2=2 (salah, seharusnya 3). Perbaikan: a_0=1 memberi a_2=3. Latihan: diagnosis dan perbaiki tiga contoh kondisi awal yang keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mendiagnosis galat kondisi awal; kesalahan pada koefisien persamaan dibahas di Bab 15B–15C.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbaiki nilai awal secara coba-coba agar cocok di n=3 tanpa memahami arti kombinatorial a_0.</p>
  </details>

  <details>
  <summary><h3>B. Penghitungan ganda akibat partisi yang tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kasus saat dua suku rekursi ternyata menghitung objek yang sama lebih dari satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan satu objek konkret (counterexample) yang terhitung dua kali pada rumus salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala umum: hasil rumus selalu lebih besar daripada pencacahan manual</li>
    <li>Contoh klasik: 'mulai 0 atau berakhir 0' tanpa pengurangan irisan</li>
    <li>Contoh pengubinan yang terpotong di kiri sekaligus di kanan</li>
    <li>Cara memperbaiki dengan prinsip inklusi-eksklusi atau memfiksasi satu ujung saja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika C_1 ∩ C_2 ≠ ∅, maka |C_1 ∪ C_2| = |C_1| + |C_2| - |C_1 ∩ C_2| &lt; |C_1| + |C_2|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil satu n terkecil di mana rumus &gt; hasil manual. Daftarkan objek yang dihasilkan oleh masing-masing kasus C_1 dan C_2, lalu lingkari objek yang muncul di kedua daftar. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengubinan 1×n dengan ubin 1 dan 2: jika memecah 'kiri 1 + sisa' DAN 'kanan 2 + sisa', maka konfigurasi [1, 2] terhitung dua kali. Perbaikan: selalu potong di SATU ujung konsisten. Latihan: cari counterexample pada rumus salah untuk string ternari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus inklusi-eksklusi lengkap lintas banyak himpunan (rumpun 02).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan Bab 2B (titik potong tunggal) dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menutupi overcounting dengan membagi 2 secara sembarangan tanpa bukti simetri.</p>
  </details>

  <details>
  <summary><h3>C. Kehilangan kasus yang sah (under-counting)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi saat satu kategori konfigurasi valid tidak tercakup oleh dekomposisi yang dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi konfigurasi yang hilang saat rumus lebih kecil daripada nilai manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: rumus &lt; pencacahan manual pada n kecil</li>
    <li>Contoh: melupakan pilihan kedua pada simbol sebelum '0'</li>
    <li>Contoh: lupa cabang 'pindahkan kedua kalinya' pada Menara Hanoi</li>
    <li>Membandingkan selisih nilai terhadap daftar lengkap objek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ = a_n^{(uji)} - a_n^{(rumus)} &gt; 0 menandakan ada konfigurasi valid yang hilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh objek valid berukuran n dan tandai mana yang tercakup oleh setiap kasus rumus. Objek yang tidak mendapat tanda menunjukkan cabang kasus yang hilang. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada string biner yang memuat '00', jika menulis w_n = w_{n-1} + w_{n-2} (lupa suku +2^{n-2}), pada n=2 hasilnya 0 padahal '00' ada 1. Latihan: temukan cabang yang hilang pada rumus salah jumlah lintasan kisi dengan langkah diagonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada pengecekan struktur kasus diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi diagnosis Bab 15B (over-counting).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta koreksi tetap agar cocok di satu nilai n tanpa memeriksa apakah kekurangan itu tumbuh terhadap n.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan urutan: mengira kombinasi adalah permutasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan masalah di mana urutan penempatan penting (komposisi/string) dari masalah tanpa urutan (partisi/koin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung mendeteksi salah kaprah urutan melalui uji n kecil (misal 1+2 vs 2+1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji diagnostik: apakah (1, 5) dan (5, 1) dihitung satu kali atau dua kali dalam soal?</li>
    <li>Kesalahan koin C(n) = C(n-1)+C(n-5) untuk koin tak terurut</li>
    <li>Kesalahan partisi menggunakan rumus komposisi</li>
    <li>Solusi: tambahkan indeks jenis/denominasi m seperti Bab 7C–7D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan penting → satu indeks n; urutan diabaikan → butuh pembatasan urutan naik/turun (indeks kedua).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil contoh dua komponen berbeda dalam soal dan tukar urutannya. Jika teks soal menganggap keduanya sama, tolak setiap rumus satu indeks yang memotong dari kedua arah bebas. (Stanley, 2012, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membayar Rp6.000 dengan koin Rp1.000 dan Rp5.000. Rumus C(n)=C(n-1)+C(n-5) memberi C(6)=2 (1+5 dan 5+1), padahal seharusnya hanya 1 kombinasi. Latihan: klasifikasikan 5 soal cerita ke kelompok 'urutan penting' atau 'urutan diabaikan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus multinomial umum (rumpun 01–02).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan audit ulang Bab 6D dan Bab 7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan soal koin/partisi memakai analogi soal anak tangga.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan indeks mundur dan koefisien tak konstan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah hitung saat menyusun faktor pengali berbasis n atau indeks yang salah geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah koefisien pengali harus memakai n atau (n-1) dengan uji substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derangement: apakah (n-1) atau n?</li>
    <li>Garis bidang: apakah L_n = L_{n-1} + n atau + (n-1)?</li>
    <li>Bunga majemuk: apakah setoran awal atau akhir periode?</li>
    <li>Uji dimensi dan kasus terkecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan rumus kandidat c(n) pada n = 1 dan n = 2 terhadap nilai diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat ragu antara f(n) dan f(n-1), evaluasi selisih nyata Δ_n = a_n - a_{n-1} untuk n = 1, 2, 3. Pola selisih langsung mengungkap koefisien yang tepat. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pembagian bidang oleh garis, Δ_1 = L_1-L_0 = 2-1 = 1, Δ_2 = 4-2 = 2, Δ_3 = 7-4 = 3. Jadi jelas +n, bukan +(n-1). Latihan: uji perbedaan D_n = n(D_{n-1}+D_{n-2}) vs (n-1)(D_{n-1}+D_{n-2}) di n = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi kesalahan pembulatan numerik komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 1D (tabel periksa) ke Bab 17 (verifikasi suku).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal angka koefisien tanpa menurunkannya dari jumlah pilihan aktual.</p>
  </details>

  <details>
  <summary><h3>F. Protokol perbaikan terstruktur dan pencatatan alasan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan alur empat langkah (Deteksi → Diagnosis → Koreksi → Verifikasi ulang) pada rumusan bermasalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis catatan perbaikan singkat yang menjelaskan akar kesalahan sebelum menyajikan versi final.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Tunjukkan titik uji n tempat rumus lama gagal</li>
    <li>2. Sebutkan jenis kesalahan (A–E di atas)</li>
    <li>3. Ubah tepat bagian yang bermasalah tanpa merusak bagian benar</li>
    <li>4. Uji ulang minimal 3 suku berurutan dan satu kasus batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format audit: [Gagal di n=...] → [Jenis Galat] → [Revisi] → [Verifikasi Baru].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan langsung menghapus rumus salah; jalankan satu iterasi pencatatan galat agar pola kekeliruan yang sama tidak terulang pada soal berikutnya. (Rosen, 2019, adaptasi evaluatif)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengaudit rumus salah jumlah daerah lingkaran C_n = C_{n-1} + 2n - 1 (gagal di n=2: memberi 5 bukan 4; jenis galat: segmen vs busur tertutup; revisi: +2(n-1); verifikasi C_2=4, C_3=8). Latihan: lakukan audit 4 langkah pada dua rumusan keliru buatan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perbaikan formulasi matematis, bukan debugging sintaks kode komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tema audit kesalahan sebelum studi kasus aplikasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambal rumus yang salah dengan pengecualian kasus-per-kasus padahal akar dekomposisinya yang keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Keuangan: Tabungan, Bunga Majemuk, dan Cicilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kerangka perumusan rekursi diskret pada transaksi keuangan nyata: tabungan berkala, perbedaan setoran awal vs akhir periode, cicilan pinjaman, dan inflasi.</p>

  <details>
  <summary><h3>A. Tabungan bunga majemuk tanpa setoran tambahan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan suku bunga nominal tahunan ke laju periodik i dan menyusun rekursi saldo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bunga tahunan ke bulanan/triwulanan lalu merumuskan S_n = (1+i)S_{n-1}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi saldo S_n di akhir periode ke-n</li>
    <li>Konversi bunga nominal tahunan r dengan m periode majemuk: i = r/m</li>
    <li>Perbedaan laju bunga efektif vs nominal</li>
    <li>Pengaruh biaya administrasi tetap per bulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S_n = saldo akhir periode ke-n (rupiah); i = laju bunga per periode; b = biaya admin tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis neraca kas periode ke-n: saldo lama ditambah bunga atas saldo lama dikurangi biaya admin, yaitu S_n = (1 + i)S_{n-1} - b dengan kondisi awal S_0 = modal awal. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modal Rp10.000.000, bunga nominal 6%/tahun majemuk bulanan (i = 0,06/12 = 0,005), biaya admin Rp10.000/bulan. Model: S_n = 1,005·S_{n-1} - 10.000. Latihan: hitung S_1 dan S_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Model deterministik ideal; belum memperhitungkan pajak penghasilan atas bunga atau bunga mengambang.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung model pertumbuhan proporsional Bab 4A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan laju tahunan 0,06 langsung pada persamaan bulanan tanpa membaginya dengan 12.</p>
  </details>

  <details>
  <summary><h3>B. Setoran rutin di akhir periode vs awal periode</h3></summary>
  <p><strong>Catatan:</strong> Membedakan posisi waktu setoran berkala D terhadap perhitungan bunga periode berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dua persamaan berbeda untuk anuitas biasa (ordinary) dan anuitas jatuh tempo (due).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akhir periode (ordinary annuity): setoran D belum berbunga di bulan ia disetor</li>
    <li>Awal periode (annuity due): setoran D langsung ikut berbunga di bulan tersebut</li>
    <li>Perbandingan S_n = (1+i)S_{n-1} + D vs S_n = (1+i)(S_{n-1} + D)</li>
    <li>Dampak selisih saldo setelah beberapa periode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D = nilai setoran tetap per periode (rupiah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kejadian secara kronologis dalam satu periode: jika bunga dihitung dulu baru setor → (1+i)S_{n-1} + D; jika setor dulu baru bunga dihitung → (1+i)(S_{n-1} + D). (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S_0 = 0, D = Rp1.000.000, i = 1%. Akhir bulan: S_1 = 1.000.000, S_2 = 2.010.000. Awal bulan: S_1 = 1.010.000, S_2 = 2.030.100. Latihan: bandingkan selisih di akhir bulan ke-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan perumusan rekursi; rumus penjumlahan deret geometri anuitas berada di cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas urutan waktu kejadian sebelum masuk ke amortisasi pinjaman Bab 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda kurung sehingga menyetarakan dua mekanisme waktu yang secara finansial berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Model amortisasi pinjaman dan sisa pokok utang</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan saldo sisa utang B_n saat bunga dihitung dari sisa pokok dan cicilan tetap C dibayar tiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis relasi peluruhan utang dan memeriksa syarat minimum agar utang bisa lunas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi B_n = sisa pokok pinjaman setelah pembayaran ke-n</li>
    <li>Bunga bulan ke-n = i·B_{n-1}</li>
    <li>Cicilan C mengurangi bunga dulu, sisanya mengurangi pokok</li>
    <li>Syarat agar utang berkurang: C &gt; i·B_0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B_0 = pokok pinjaman awal; C = cicilan tetap per periode; B_n = (1+i)B_{n-1} - C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun saldo utang: utang lama + bunga berjalan - pembayaran cicilan. Bila B_n ≤ 0, pinjaman dinyatakan lunas dan pembayaran terakhir disesuaikan agar saldo berhenti di 0. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman Rp100.000.000, i = 1%/bulan, cicilan C = Rp2.000.000/bulan. B_1 = 101.000.000 - 2.000.000 = 99.000.000; B_2 = 97.990.000. Latihan: hitung cicilan minimum agar utang tidak membesar terus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas denda keterlambatan, penalti pelunasan dini, atau variasi suku bunga floating.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan tanda negatif pada suku konstan dibanding model tabungan Bab 16B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cicilan tetap selalu langsung mengurangi pokok sebesar C tanpa dikurangi bunga berjalan.</p>
  </details>

  <details>
  <summary><h3>D. Tabungan dengan setoran meningkat (eskalasi aritmetika/geometrika)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan setoran yang naik secara berkala mengikuti kenaikan gaji atau penyesuaian inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun relasi tak-homogen dengan suku pemaksa f(n) berbentuk fungsi linear atau eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan nominal tetap d: D_n = D_1 + (n-1)d</li>
    <li>Kenaikan persentase tetap g: D_n = D_1(1+g)^{n-1}</li>
    <li>Substitusi D_n ke dalam persamaan saldo S_n</li>
    <li>Memeriksa apakah indeks D_n selaras dengan periode n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S_n = (1+i)S_{n-1} + D_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumuskan dulu barisan setoran D_n secara terpisah, verifikasi D_1 dan D_2 terhadap soal, lalu masukkan ke dalam persamaan saldo S_n. (Brualdi, 2010, adaptasi pemodelan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setoran awal Rp500.000 naik Rp50.000 tiap bulan dengan bunga 0,5%/bulan: S_n = 1,005·S_{n-1} + 500.000 + 50.000(n-1). Latihan: ubah menjadi kenaikan setoran 2% tiap bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merumuskan; penyelesaian tak-homogen dengan f(n) eksponensial/polinomial dilakukan di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan contoh nyata suku pemaksa tak-konstan yang telah diklasifikasikan di Bab 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis n alih-alih (n-1) sehingga setoran bulan pertama sudah ikut mendapat kenaikan.</p>
  </details>

  <details>
  <summary><h3>E. Penarikan dana pensiun dan uji daya tahan saldo</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan rekening pensiun yang terus berbunga sambil ditarik rutin setiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kapan saldo bertahan selamanya (titik tetap) dan kapan menyusut menuju nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Neraca S_n = (1+i)S_{n-1} - W</li>
    <li>Nilai penarikan lestari W* = i·S_0 (bunga saja yang ditarik)</li>
    <li>Penyesuaian penarikan terhadap inflasi tahunan</li>
    <li>Verifikasi dua tahun pertama secara manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W = penarikan per periode; S_n = (1+i)S_{n-1} - W; titik keseimbangan S* = W/i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan S_0 terhadap W/i (sebagaimana pada Bab 4E). Jika S_0 lebih dari W/i, saldo tetap tumbuh; jika S_0 = W/i, saldo tetap; jika S_0 kurang dari W/i, saldo akan habis dalam waktu berhingga. Sumber: Rosen (2019, Bab 8.1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dana pensiun Rp1.000.000.000 dengan bunga 0,5%/bulan dan penarikan Rp6.000.000/bulan. Karena W/i = 1,2 miliar &gt; 1 miliar, saldo perlahan menyusut. S_1 = 999.000.000. Latihan: tentukan batas penarikan maksimum agar pokok tak pernah berkurang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan risiko volatilitas pasar saham atau pertimbangan pajak pensiun.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis titik keseimbangan Bab 4E dengan perencanaan keuangan diskret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selama S_1 hanya turun sedikit, saldo akan aman dalam jangka panjang tanpa mengecek perbandingan terhadap W/i.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Verifikasi Suku Awal, Uji Batas, dan Dugaan Pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah keterampilan menaksir perilaku barisan dari beberapa suku awal, mendeteksi pola pertumbuhan, serta menguji kembali apakah dugaan pola tahan terhadap uji kontradiksi.</p>

  <details>
  <summary><h3>A. Menghitung barisan rekursi secara terstruktur (tabel iterasi)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel evaluasi berurutan untuk mengurangi risiko kesalahan aritmetika saat menghitung suku ke-n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel iterasi 4 kolom (n, substitusi, nilai, selisih) yang mudah diaudit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari loncatan hitungan mental pada rekursi orde dua atau tak-homogen</li>
    <li>Menambahkan kolom selisih pertama Δa_n dan selisih kedua Δ^2a_n</li>
    <li>Menambahkan kolom rasio a_n / a_{n-1} untuk mendeteksi pertumbuhan eksponensial</li>
    <li>Uji ulang baris sebelumnya jika selisih tiba-tiba melompat aneh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δa_n = a_n - a_{n-1}; Δ^2a_n = Δa_n - Δa_{n-1}; q_n = a_n / a_{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi baris demi baris hingga minimal n = 6. Hitung selisih pertama/kedua jika laju terlihat polinomial, atau rasio berurutan jika terlihat eksponensial. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L_n = L_{n-1} + n (L_0=1), tabel menunjukkan ΔL_n = 1, 2, 3, 4 dan Δ^2L_n = 1 konstan → indikasi kuat pola kuadratik. Latihan: bangun tabel iterasi beserta kolom rasio untuk H_n hingga n = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan komputasional besar menggunakan program komputer tidak menjadi bahasan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas keterampilan Bab 1D menjadi alat diagnostik pola.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya suku a_n tanpa mencatat substitusi sehingga salah hitung kecil merambat ke seluruh suku berikutnya.</p>
  </details>

  <details>
  <summary><h3>B. Membedakan pola linear, kuadratik, dan eksponensial dari suku awal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selisih berurutan dan rasio untuk merumuskan dugaan bentuk (konjektur) secara disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda pertumbuhan polinomial derajat d dari pertumbuhan eksponensial c^n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih pertama konstan → linear</li>
    <li>Selisih kedua konstan → kuadratik</li>
    <li>Rasio mendekati konstanta r &gt; 1 → eksponensial</li>
    <li>Peringatan: konjektur bukan bukti sebelum diverifikasi dengan rekursinya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Δ^d a_n konstan untuk d tetap, diduga a_n adalah polinomial derajat d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji selisih hingga tingkat 3 terlebih dahulu. Jika tidak kunjung konstan dan nilai membesar cepat, uji rasio a_n/a_{n-1}. Catat dugaan sebagai hipotesis sementara, bukan fakta akhir. (Epp, 2020, Bab 5.6)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 2a_{n-1} + 1 (a_1=1): 1, 3, 7, 15, 31 → rasio mendekati 2, dan a_n + 1 = 2, 4, 8, 16, 32 → dugaan 2^n - 1. Latihan: taksir perilaku pertumbuhan dari 6 suku pertama barisan derangement D_n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal konjektur menggunakan induksi matematika berada di cabang Logika Matematika dan Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil perumusan dengan intuisi estimasi sebelum Buku 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada pola kuadratik hanya dari 3 suku pertama (3 titik selalu bisa dilalui satu parabola).</p>
  </details>

  <details>
  <summary><h3>C. Uji kepekaan terhadap perubahan kondisi awal</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana mengubah nilai awal sebesar 1 unit mengubah nilai suku-suku selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi sifat amplifikasi kesalahan awal pada rekursi eksponensial vs rekursi penjumlahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan Δa_0 = 1 pada a_n = a_{n-1} + c (galat tetap 1)</li>
    <li>Perubahan Δa_0 = 1 pada a_n = 2a_{n-1} (galat meledak jadi 2^n)</li>
    <li>Perubahan Δa_0 = 1 pada a_n = 0,5·a_{n-1} + c (galat meluruh menuju 0)</li>
    <li>Makna stabilitas numerik intuitif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε_n = |a_n' - a_n| sebagai ukuran selisih akibat perubahan kondisi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan dua tabel paralel: kondisi awal asli dan kondisi awal digeser +1. Hitung ε_n di tiap langkah untuk melihat apakah galat tetap, meluruh, atau membesar tajam. (Rosen, 2019, adaptasi analitis)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = 2a_{n-1} + 1, mengubah a_0 dari 0 menjadi 1 menambah nilai a_5 sebesar 32 (2^5). Sebaliknya pada model dengan faktor 0,5, galat menyusut jadi 1/32. Latihan: uji kepekaan pada barisan Fibonacci.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori stabilitas Lyapunov maupun analisis galat titik-ambang IEEE 754.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pentingnya ketelitian Bab 3 (kondisi awal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih satu unit pada a_0 hanya akan selalu menghasilkan selisih satu unit di a_n.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir batas atas dan bawah sederhana tanpa menyelesaikan rumus</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ketaksamaan rekursif untuk memagari nilai suku besar dengan mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat taksiran kasar (misal a_n ≥ 2^{n/2}) langsung dari persamaan rekursi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti suku lebih kecil dengan batas bawah/atasnya</li>
    <li>Contoh batas Fibonacci: F_n ≥ 2F_{n-2} ⇒ pertumbuhan minimal eksponensial</li>
    <li>Pemanfaatan sifat monoton barisan</li>
    <li>Memverifikasi ketaksamaan di kasus dasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal untuk n ≥ 2, F_n = F_{n-1} + F_{n-2} ≥ 2F_{n-2} dan F_n ≤ 2F_{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat F_{n-1} ≥ F_{n-2} (bila barisan tak turun) untuk menyederhanakan dua suku berbeda menjadi satu suku kembar yang mudah dibandingkan dengan pangkat dua. (Cormen dkk., 2022, adaptasi bounding)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Fibonacci (F_0=0, F_1=1), untuk n ≥ 2 berlaku F_n ≤ 2^n dan F_n ≥ 2^{⌊(n-1)/2⌋}. Cek untuk n = 5: 4 ≤ 5 ≤ 32. Latihan: buat batas atas sederhana untuk barisan Tribonacci T_n = T_{n-1}+T_{n-2}+T_{n-3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran tajam menggunakan akar dominan (asimtotik Θ) dibahas pada Buku 14 dan Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perumusan rekursi dengan keterampilan estimasi teknik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai asumsi tak turun (a_{n-1} ≥ a_{n-2}) tanpa mengecek apakah suku rekursinya bisa bernilai negatif atau berosilasi.</p>
  </details>

  <details>
  <summary><h3>E. Pencocokan dengan ensiklopedia barisan bilangan (OEIS)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan konvensi pencarian suku awal untuk mengaudit silang model rekursi terhadap referensi baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan ID OEIS (misal A000108, A000225, A008277) sebagai alat verifikasi silang yang bertanggung jawab.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyiapkan minimal 5–6 suku awal tak terputus yang pasti benar</li>
    <li>Mengenali pergeseran offset indeks di OEIS</li>
    <li>Memeriksa bagian komentar &amp; rumus rekursi di halaman OEIS</li>
    <li>Tetap wajib menulis argumen penurunan sendiri, bukan sekadar menyalin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ID terverifikasi: A000108 (Catalan), A000225 (Hanoi 2^n - 1), A000110 (Bell), A000041 (partisi), A008277 (Stirling2), A007664 (Reve's puzzle / Hanoi 4 tiang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan 5–6 suku berurutan ke indeks OEIS, bandingkan definisi kombinatorialnya (bukan hanya angkanya) dengan soal asli, lalu verifikasi offset indeksnya. Sumber: OEIS Foundation Inc. (2026; A000108, A000225, A000110, A000041, A008277, A007664).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1, 2, 4, 8, 16, 31 bukan A000079 (2^n) melainkan A000127 (lingkaran oleh tali). Latihan: cocokkan 4 suku awal bilangan Bell dan derangement dengan indeks yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>OEIS dipakai sebagai alat audit silang, bukan pengganti bukti atau penurunan matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi tambahan untuk Bab 1E dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin rumus dari entri OEIS pertama yang angkanya mirip tanpa membaca definisinya.</p>
  </details>

  <details>
  <summary><h3>F. Menguji kasus degenerasi dan nilai ekstrem parameter</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perilaku persamaan rekursi saat parameter pendukungnya dibuat nol atau satu (m = 1, k = 1, r = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan model umum ke kasus ekstrem untuk memastikan tidak ada kontradiksi internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyetel k = 1 warna atau m = 1 simbol pada model string</li>
    <li>Menyetel laju bunga r = 0 pada model keuangan (harus jadi aritmetika biasa)</li>
    <li>Menyetel kapasitas c = ∞ pada pembagian terbatas</li>
    <li>Menyetel peluang p = 0 atau p = 1 pada Gambler's Ruin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji limit parameter diskret: evaluasi persamaan saat parameter bantu mengambil nilai batas alaminya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu parameter di luar n (seperti jumlah warna m, bunga i, atau kapasitas c). Masukkan nilai paling sederhana dan periksa apakah persamaan tereduksi menjadi rumus yang sudah diketahui jelas benar. (Rosen, 2019, adaptasi uji model)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada string m-ari tanpa '00', c_n = (m-1)(c_{n-1} + c_{n-2}). Saat m = 1 (hanya huruf '0'), c_n = 0 untuk n ≥ 2 (benar, karena tak ada string ≥ 2 tanpa '00'). Saat m = 2, kembali ke Fibonacci. Latihan: uji kasus p = 1 pada model Gambler's Ruin.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya uji substitusi aljabar elementer; tidak membahas analisis asimtotik parameter kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan teknik validasi sebelum integrasi bab akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan parameter ekstrem yang kerap membuka kesalahan koefisien (seperti m vs m-1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Rekursi dengan Prinsip Pencacahan dan Inklusi-Eksklusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan relasi rekursi dengan metode pencacahan dasar dari rumpun 01 dan 02—memakai komplemen, koefisien binomial, dan inklusi-eksklusi pada langkah reduksi.</p>

  <details>
  <summary><h3>A. Prinsip komplemen dalam merumuskan relasi rekursi</h3></summary>
  <p><strong>Catatan:</strong> Memilih apakah lebih mudah menghitung objek yang dilarang terlebih dahulu lalu mengurangkannya dari ruang total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan relasi bagi objek 'minimal satu' lewat komplemen objek 'tidak ada sama sekali'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas a_n = |U_n| - b_n</li>
    <li>Membandingkan kesederhanaan b_n (tanpa pola) vs a_n (memuat pola)</li>
    <li>Syarat agar ruang semesta |U_n| mudah dihitung langsung</li>
    <li>Contoh pada string tanpa '00' vs memuat '00'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U_n = seluruh objek ukuran n tanpa batasan; b_n = komplemen yang lebih mudah direkursikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |U_n| secara tertutup terlebih dahulu (misal 2^n atau m^n). Bangun relasi rekursi untuk himpunan komplemen b_n, lalu nyatakan hasil akhir sebagai pasangan (b_n, |U_n| - b_n) atau substitusi balik b_n = |U_n| - a_n. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: banyak string biner panjang n yang memuat '00' sulit dihitung langsung tanpa non-homogen, tetapi komplemennya (tanpa '00') homogen sederhana b_n = b_{n-1} + b_{n-2}. Latihan: terapkan metode komplemen untuk string ternari yang memuat minimal dua angka 0 berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan panjang prinsip komplemen dasar dari rumpun 01.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 5D dengan perspektif aljabar substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah komplemen yang diambil benar-benar saling lepas dan menghabiskan seluruh semesta U_n.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun rekursi memakai inklusi-eksklusi satu langkah</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penghitungan ganda ketika dua blok terlarang dapat muncul bersamaan di ujung struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi irisan kasus dengan akurat pada dekomposisi rekursif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan |A ∪ B| = |A| + |B| - |A ∩ B| di dalam langkah reduksi</li>
    <li>Contoh: string biner tidak boleh memuat '00' di posisi tertentu atau susunan kartu</li>
    <li>Menentukan apakah irisan A ∩ B berupa submasalah lebih kecil yang sama</li>
    <li>Audit hasil terhadap pencacahan manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a_n = |C_1| + |C_2| - |C_1 ∩ C_2|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat sebuah pembagian kasus alami ternyata memiliki tumpang tindih terstruktur, hitung ukuran irisannya sebagai suku negatif rekursif dan verifikasi koefisien tanda minusnya di dua nilai n awal. (Rosen, 2019, Bab 8.5 &amp; 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: banyak string m-ari panjang n yang diawali '0' atau diakhiri '0' adalah m^{n-1} + m^{n-1} - m^{n-2}. Pada pewarnaan graf siklus Bab 9F, c_n = k(k-1)^{n-1} - c_{n-1} memakai bentuk pengurangan serupa. Latihan: rumuskan untuk string panjang n yang memuat '0' atau '1' tepat di salah satu ujungnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Inklusi-eksklusi penuh atas k sifat umum dibahas di rumpun 02 (Identitas dan Penghitungan Lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan eksplisit antara rumpun 02 dan rumpun 03 Matematika Diskrit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku irisan atau salah tanda menjadi plus karena terburu-buru.</p>
  </details>

  <details>
  <summary><h3>C. Koefisien binomial di dalam persamaan rekursi</h3></summary>
  <p><strong>Catatan:</strong> Mencacah cara memilih posisi khusus sebelum menerapkan rekursi pada sisa elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan C(n, k) dengan a_{n-k} pada masalah yang melibatkan pengelompokan simultan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh bilangan Bell: B_{n+1} = ∑ C(n,k) B_k</li>
    <li>Contoh memilih sejumlah simpul terisolasi atau elemen tetap (fixed points)</li>
    <li>Mencacah permutasi parsial dengan tepat k titik tetap (rencontres)</li>
    <li>Menghubungkan kembali dengan derangement D_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R(n, k) = C(n, k) · D_{n-k} (permutasi dengan tepat k titik tetap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pilih elemen mana yang menempati peran khusus menggunakan C(n, k); (2) nyatakan banyaknya cara mengatur sisa elemen menggunakan relasi rekursi yang sudah diketahui. (Stanley, 2012, Bab 2.2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 4, banyak permutasi dengan tepat 1 titik tetap adalah C(4,1)·D_3 = 4·2 = 8. Dengan tepat 0 titik tetap: C(4,0)·D_4 = 9. Latihan: rumuskan rekursi jumlah hutan berlabel atau subhimpunan yang tidak saling bertemu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identitas hipergeometrik atau pembuktian deret binomial umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan derangement Bab 5G dan bilangan Bell Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan P(n, k) padahal pemilihan kelompok elemen khusus tidak memperhatikan urutan.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung selisih kecil terlebih dahulu (metode tabel awal)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pencacahan langsung untuk n ≤ 4 dengan perumusan rekursi untuk n ≥ 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah soal kompleks menjadi fase pencacahan kecil dan fase penurunan umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa soal kompleks sering membuat pola n = 1, 2 kabur</li>
    <li>Menggunakan aturan penjumlahan/perkalian untuk mengamankan kondisi awal akurat</li>
    <li>Menemukan pola transisi mulai dari n = 3 ke n = 4</li>
    <li>Mengonfirmasi bahwa langkah induktif bekerja untuk semua n besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fase I (kasus kecil) → menghitung nilai pasti a_1..a_3; Fase II (umum) → merumuskan aturan n → n+1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan langsung memaksa merumuskan persamaan umum di detik pertama. Gunakan pencacahan langsung untuk 3 kasus terkecil guna melatih intuisi mekanisme larangan soal. (Brualdi, 2010, Bab 7.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyusun bendera berwarna tanpa dua warna sama bersebelahan pada tiang melingkar: hitung n=2, 3, 4 secara manual terlebih dahulu sebelum merumuskan c_n = k(k-1)^{n-1} - c_{n-1}. Latihan: lakukan hal serupa untuk banyak cara mewarnai 5 titik melingkar dengan 3 warna.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan; bukan pencarian solusi aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Strategi praktis yang sangat berguna bagi Bank Masalah Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Terlalu cepat mengasumsikan pola dari n = 1 dan n = 2 tanpa memeriksa n = 3 dan n = 4.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan strategi pemilihan alat: langsung, komplemen, atau sistem</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan keputusan cepat sebelum memulai perumusan soal kombinatorika baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi paling ringkas di antara pemotongan tunggal, komplemen, inklusi-eksklusi, dan sistem terkopel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan pemotongan tunggal ujung kanan sudah cukup</li>
    <li>Kapan komplemen jauh lebih pendek</li>
    <li>Kapan pola tumpang tindih memaksa sistem terkopel</li>
    <li>Kapan urutan diabaikan memaksa dua indeks (n, k)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panduan keputusan 4 cabang untuk masalah kombinatorial diskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi sifat kendala soal: (1) satu pola sederhana 'tanpa blok kembar' → potong ujung; (2) 'minimal satu' → komplemen; (3) pola tumpang tindih/lebih dari satu syarat → sistem terkopel; (4) urutan diabaikan → tambah indeks kedua. (Rosen, 2019, Bab 8.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memilih metode terbaik untuk 'string biner panjang n tanpa 00 dan tanpa 11' (langsung/simetri), dibanding 'memuat 00' (komplemen), dibanding 'tanpa 010' (sistem 3 status). Latihan: tentukan strategi terbaik untuk 5 soal baru tanpa menurunkannya dulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Murni panduan pemilihan strategi pemodelan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis seluruh teknik Bab 5–10 dan Bab 13 sebelum studi kasus utama Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sistem 4 variabel yang rumit untuk soal yang sebenarnya selesai dalam satu baris via komplemen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Mendalam: Menara Hanoi Klasik dan Variannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh evolusi perumusan rekursi pada Menara Hanoi—mulai dari bukti optimalitas tiga tiang, variasi larangan pindah dan banyak warna, hingga masalah empat tiang (Frame–Stewart).</p>

  <details>
  <summary><h3>A. Bukti batas bawah optimalitas pada tiga tiang klasik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa H_n = 2H_{n-1} + 1 bukan sekadar strategi yang sah, tetapi benar-benar jumlah langkah minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa cakram terbesar memaksa dua blok perpindahan penuh n-1 cakram.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada saat cakram ke-n pertama kali bergerak, seluruh n-1 cakram kecil wajib menumpuk di satu tiang bantu</li>
    <li>Memerlukan minimal H_{n-1} langkah untuk mencapai posisi itu</li>
    <li>Cakram ke-n perlu minimal 1 langkah untuk berpindah ke tiang tujuan</li>
    <li>Setelah itu, n-1 cakram kecil perlu minimal H_{n-1} langkah lagi untuk tiba di atas cakram n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H_n ≥ 2H_{n-1} + 1 (batas bawah) dan H_n ≤ 2H_{n-1} + 1 (algoritma konstruktif) ⇒ H_n = 2H_{n-1} + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketaksamaan batas bawah dan batas atas secara terpisah. Karena keduanya menghasilkan ekspresi yang sama dengan H_1 = 1, kesamaan terbukti ketat. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.1)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 3, periksa mengapa tak mungkin memindahkan 3 cakram dalam 6 langkah: saat cakram 3 bergerak, cakram 1 dan 2 wajib ada di satu tiang (butuh ≥ 3 langkah), cakram 3 butuh 1, lalu penyatuan akhir butuh ≥ 3 → minimal 7. Latihan: adaptasi argumen batas bawah untuk Hanoi garis lurus.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan batas bawah optimal; tidak membahas kode animasi grafisnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan perkenalan awal di Bab 1B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memberi contoh algoritma lalu langsung mengklaim optimal tanpa argumen batas bawah.</p>
  </details>

  <details>
  <summary><h3>B. Varian cakram ganda (double Hanoi)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rekursi ketika setiap ukuran cakram memiliki dua salinan identik yang boleh atau tidak boleh bertukar urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua aturan: salinan identik (urutan bebas) vs salinan berwarna berbeda (urutan wajib dipertahankan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua cakram berukuran sama per tingkat: total 2n cakram</li>
    <li>Varian A (identik/urutan tidak masalah): cakram besar kedua cukup ditumpuk di atas cakram besar pertama</li>
    <li>Varian B (berlabel/urutan wajib dijaga): memerlukan dua kali perpindahan ekstra</li>
    <li>Verifikasi untuk n = 1 dan n = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D_n = langkah minimum untuk n pasang cakram identik (total 2n cakram); D_1 = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada varian A, pindahkan n-1 pasang teratas ke tiang bantu (D_{n-1}), pindahkan 2 cakram terbesar ke tiang tujuan (2 langkah), pindahkan kembali n-1 pasang dari bantu ke tujuan (D_{n-1}). Jadi D_n = 2D_{n-1} + 2. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.1 Latihan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 1 (dua cakram sama besar): 2 langkah. Untuk n = 2 (4 cakram): D_2 = 2(2)+2 = 6 langkah. Latihan: turunkan relasi untuk varian B di mana urutan warna kedua cakram terbesar harus tetap sama di akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian magnetik atau bi-color Hanoi tiga tiang lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan bagaimana perubahan satu kalimat aturan langsung mengubah suku konstanta (+1 jadi +2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan varian identik dengan Hanoi klasik 2n cakram yang justru memberi 2^{2n}-1 (jauh lebih besar).</p>
  </details>

  <details>
  <summary><h3>C. Varian posisi awal acak dan target konfigurasi khusus</h3></summary>
  <p><strong>Catatan:</strong> Memperluas perumusan ke keadaan saat cakram-cakram sudah tersebar di ketiga tiang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan langkah minimum dari keadaan awal sembarang menuju tiang tujuan C.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi posisi cakram terbesar ke-n: sudah di tujuan C atau belum?</li>
    <li>Jika cakram n sudah di C, abaikan cakram n dan reduksi ke submasalah n-1 cakram</li>
    <li>Jika cakram n di A (atau B), seluruh n-1 cakram kecil harus berkumpul di tiang sisa B (atau A)</li>
    <li>Definisi fungsi f(n, posisi) secara rekursif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>pos[i] ∈ {A, B, C} posisi cakram i; f(n, S → t) = langkah minimum menuju tiang t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa posisi cakram terbesar n. Jika pos[n] = t, maka f = f(n-1, S' → t). Jika pos[n] ≠ t, tetapkan tiang bantu u = {A,B,C} \ {pos[n], t}, lalu f = f(n-1, S' → u) + 1 + H_{n-1}. (Graham, Knuth, &amp; Patashnik, 1994, adaptasi klasik)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 3 dengan cakram 3 di A, cakram 2 di C, cakram 1 di C (tujuan C). Karena cakram 3 belum di C, kumpulkan (1,2) ke bantu B (3 langkah), pindah 3 ke C (1), pindah (1,2) ke C (3) → 7 langkah. Latihan: lacak jika cakram 3 sudah berada di C.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kompleksitas graf keadaan Hanoi (graf Sierpiński) di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penggunaan kasus bersyarat pada fungsi rekursif berbasis konfigurasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa setelah cakram terbesar dipindahkan, sisa n-1 cakram pasti mulai bertumpuk rapi di satu tiang bantu.</p>
  </details>

  <details>
  <summary><h3>D. Masalah Reve's Puzzle: Menara Hanoi 4 tiang (Frame–Stewart)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan persamaan optimasi rekursif Frame–Stewart untuk memindahkan n cakram dengan 4 tiang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan rekursi minimisasi Φ(4, n) = min_{1≤k&lt;n} {2Φ(4, k) + H_{n-k}}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian n cakram menjadi tumpukan atas berukuran k dan tumpukan bawah berukuran n-k</li>
    <li>Pindahkan k cakram atas ke tiang bantu dengan 4 tiang: Φ(4, k)</li>
    <li>Pindahkan n-k cakram bawah ke tiang tujuan dengan 3 tiang tersisa: 2^{n-k} - 1</li>
    <li>Pindahkan kembali k cakram atas ke tujuan dengan 4 tiang: Φ(4, k)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Φ(p, n) = langkah Frame–Stewart untuk p tiang dan n cakram; Φ(4, 1) = 1, Φ(3, m) = 2^m - 1 (OEIS A007664).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minimalkan terhadap seluruh pemotongan k ∈ {1, ..., n-1}: Φ(4, n) = min_{1≤k&lt;n} (2Φ(4, k) + 2^{n-k} - 1). Berdasarkan bukti Thierry Bousch (2014), untuk p = 4 rumus ini terbukti optimal secara global. (Bousch, 2014; EJC 2016, Paper #P1.22)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Φ(4,1)=1, Φ(4,2)=3, Φ(4,3)=min(2(1)+3, 2(3)+1)=5, Φ(4,4)=min(2(1)+7, 2(3)+3, 2(5)+1)=9. Bandingkan dengan 3 tiang H_4 = 15. Latihan: hitung Φ(4, 5) dan tentukan nilai k optimalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk p ≥ 5 tiang, optimalitas umum algoritma Frame–Stewart masih merupakan masalah terbuka dalam matematika diskret (EJC 2016).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh penting rekursi minimisasi (optimasi) yang berbeda dari rekursi penghitungan biasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap k optimal selalu setengah dari n (n/2) padahal pemotongan optimal mengikuti bilangan segitiga.</p>
  </details>

  <details>
  <summary><h3>E. Hanoi siklis satu arah (perputaran searah jarum jam)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sistem rekursi terkopel ketika perpindahan hanya diizinkan A → B → C → A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan biaya pindah 1 langkah searah (A→B) dari 2 langkah berlawanan (A→C).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi f_n = langkah minimum pindah 1 langkah searah (misal A→B)</li>
    <li>Definisi g_n = langkah minimum pindah 2 langkah searah (misal A→C)</li>
    <li>Dekomposisi saling bergantung antara f_n dan g_n</li>
    <li>Verifikasi untuk n = 1 dan n = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_n (A→B), g_n (A→C); kondisi awal f_1 = 1, g_1 = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f_n (A→B): pindahkan n-1 ke C (g_{n-1}), pindah n dari A→B (1), pindah n-1 dari C→B (g_{n-1}), jadi f_n = 2g_{n-1} + 1. Untuk g_n (A→C): pindahkan n-1 ke C (g_{n-1}), pindah n A→B (1), pindah n-1 C→A (f_{n-1}), pindah n B→C (1), pindah n-1 A→C (g_{n-1}), jadi g_n = 2g_{n-1} + f_{n-1} + 2. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1.1 Latihan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_1=1, g_1=2 ⇒ f_2=2(2)+1=5, g_2=2(2)+1+2=7. Latihan: hitung f_3 dan g_3 dan lacak urutan 5 langkah untuk f_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian sistem liniernya secara tertutup (domain Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan varian Hanoi linear yang dikenalkan di Bab 13F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan biaya pindah C→B dengan A→B padahal C→B adalah dua langkah searah (C→A→B).</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan menyeluruh empat varian Menara Hanoi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan pertumbuhan dan tipe persamaan rekursi dari keempat varian yang telah dirumuskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sintesis analitis yang memperlihatkan bagaimana satu perubahan aturan mengubah tipe relasi rekursi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasik (3 tiang): H_n = 2H_{n-1}+1 (linear orde-1, tak-homogen)</li>
    <li>Linear (A—B—C): L_n = 3L_{n-1}+2 (linear orde-1, faktor 3)</li>
    <li>Siklis searah: sistem terkopel (f_n, g_n)</li>
    <li>Empat tiang (Frame–Stewart): rekursi optimasi min</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan nilai untuk n = 1, 2, 3, 4, 5 pada keempat varian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kelima suku awal tiap varian dalam satu tabel berdampingan untuk melihat lonjakan atau penghematan langkah secara konkret. (Graham, Knuth, &amp; Patashnik, 1994; Bousch, 2014)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 4 cakram: 4 tiang = 9 langkah, klasik = 15 langkah, siklis A→B = f_4 = 2g_3+1 = 43 langkah, linear = 80 langkah. Latihan: lengkapi tabel perbandingan hingga n = 5 dan jelaskan mengapa 4 tiang tumbuh jauh lebih lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbatas pada perbandingan model dan nilai kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak studi kasus sebelum Bank Masalah Terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua varian Hanoi hanya berbeda pada satu konstanta tambah tanpa mengecek perubahan koefisien pengali maupun tipe persamaannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Bank Masalah Terpadu: Perumusan Rekursi Lintas Konteks</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menguji seluruh keterampilan dari Bab 1–19 melalui serangkaian masalah terpadu dari kombinatorika, algoritma, geometri, keuangan, dan pemodelan sistem tanpa petunjuk bab asal.</p>

  <details>
  <summary><h3>A. Masalah pemodelan pertumbuhan dan alokasi sumber daya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket soal cerita terbuka bertema biologi, lingkungan, dan keuangan yang harus dirumuskan sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih struktur model pertumbuhan, kapasitas, atau anuitas yang tepat tanpa diberi petunjuk awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal penebangan hutan berkelanjutan dengan penanaman ulang tetap</li>
    <li>Soal tabungan pendidikan dengan eskalasi setoran tahunan</li>
    <li>Soal epidemi sederhana dua kompartemen (rentan dan terinfeksi)</li>
    <li>Audit asumsi dan titik keseimbangan setiap model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan protokol 6-blok dari Bab 14D untuk setiap penyelesaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan secara mandiri: tentukan variabel, definisikan batas waktu, bangun persamaan dan kondisi awal, lalu verifikasi minimal tiga periode awal. (Rosen, 2019, Bab 8.1 Latihan Terpadu)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: sebuah waduk menampung 100.000 m^3 air; tiap bulan 8% menguap lalu dialiri hujan 5.000 m^3 dan diambil 10.000 m^3 untuk irigasi. Rumuskan V_n dan uji apakah waduk bisa mengering. Latihan: selesaikan 3 soal cerita lainnya dengan format 6-blok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut pencarian bentuk tertutup akhir; fokus penuh pada ketepatan perumusan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak bentuk linear tanpa menguji apakah ada faktor kapasitas maksimum.</p>
  </details>

  <details>
  <summary><h3>B. Masalah kombinatorika campuran: string, pengubinan, dan kode</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan soal-soal kombinatorika non-rutin yang menggabungkan larangan pola dan pembatasan warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan menggunakan pemotongan ujung tunggal, komplemen, atau sistem status.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>String empat huruf tanpa substring tertentu yang saling tumpang tindih</li>
    <li>Pengubinan papan 1×n dengan ubin berwarna dan larangan warna bersebelahan</li>
    <li>Komposisi bilangan dengan batas panjang dan bobot suku</li>
    <li>Uji pencacahan manual untuk n = 1..4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catat tipe larangan dan alasan pemilihan metode (lihat Bab 18E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah konfigurasi bisa dipotong unik di satu ujung. Jika timbul ketergantungan pada dua status ujung, buat sistem terkopel lalu uji eliminasinya. (Brualdi, 2010, Bab 7 Latihan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: berapa banyak cara mengisi baris n kursi dengan pria (P) dan wanita (W) jika tidak boleh ada dua W bersebelahan dan kursi pertama dan terakhir tidak boleh sama-sama W? Latihan: rumuskan untuk n kursi melingkar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penyelesaian persamaan karakteristiknya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5, Bab 6, dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat ujung melingkar sehingga hanya memakai rumus baris lurus.</p>
  </details>

  <details>
  <summary><h3>C. Masalah geometri, lintasan kisi, dan graf terapan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan soal konstruksi daerah, jalan kisi berhalangan, dan pewarnaan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan masalah spasial dan jaringan menjadi relasi satu atau dua indeks yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian bidang oleh gabungan garis lurus dan lingkaran</li>
    <li>Lintasan kurir pada peta kisi kota dengan beberapa ruas satu arah tertutup</li>
    <li>Banyak cara memasang router pada graf lintasan atau siklus</li>
    <li>Verifikasi simetri dan kasus degenerasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nyatakan sketsa kasus kecil n = 1, 2, 3 sebelum menulis persamaan umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tambahan objek tepat saat elemen ke-n ditambahkan, atau kondisikan langkah terakhir yang masuk ke simpul tujuan. (Graham, Knuth, &amp; Patashnik, 1994, Bab 1 Latihan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: tentukan maksimum daerah bidang oleh n garis lurus yang semuanya sejajar satu sama lain dibandingkan m lingkaran konsentris dan n garis melalui pusat bersama. Latihan: rumuskan lintasan kisi dari (0,0) ke (m,n) yang tak boleh melewati dua langkah vertikal berturut-turut.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri dimensi ≥ 4 dan teori graf umum di luar batas buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan garis dan lingkaran berada dalam posisi umum padahal soal secara eksplisit menyebut sejajar atau konsentris.</p>
  </details>

  <details>
  <summary><h3>D. Masalah algoritma rekursif dan struktur pohon</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan potongan pseudocode baru untuk diturunkan relasi biaya waktu atau jumlah pemanggilannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca fungsi rekursif berpola tak biasa (termasuk pengurangan ganda atau pembagian tidak rata) dan merumuskan T(n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma pencarian dua-pertiga (ternary search) dan pengurutan rekursif lambat (stooge sort)</li>
    <li>Fungsi rekursif dengan dua cabang tak sama T(n-1) + T(n-2)</li>
    <li>Menghitung tinggi/jumlah daun pada pohon ternary penuh</li>
    <li>Audit kondisi dasar pada pseudocode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T(n) = biaya operasi utama dalam ukuran masukan n; nyatakan dengan jelas kasus dasar yang dipicu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung satu per satu: (1) pekerjaan lokal di luar rekursi; (2) banyaknya panggilan diri beserta argumen masing-masing; (3) batas berhenti. (Cormen dkk., 2022, Bab 4 Latihan)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: pada stooge sort (mengurutkan 2/3 awal, 2/3 akhir, lalu 2/3 awal lagi), tuliskan relasi T(n) = 3T(⌈2n/3⌉) + c untuk n ≥ 3. Latihan: rumuskan T(n) untuk algoritma pencarian nilai maksimum secara divide-and-conquer.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menerapkan Teorema Master untuk menghitung batas akhir O(n^{2.71}).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembulatan atas ⌈2n/3⌉ atau lupa menyertakan cabang panggilan ketiga.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik penilaian mandiri dan kesiapan transisi ke Buku 13</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen evaluasi akhir untuk memastikan pembaca telah menguasai seluruh tujuan Buku 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kualitas berkas jawaban perumusan rekursinya secara objektif sebelum melangkah ke Buku 13–16.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria 1: Ketepatan definisi variabel &amp; asumsi (20%)</li>
    <li>Kriteria 2: Keabsahan dekomposisi saling lepas &amp; lengkap (25%)</li>
    <li>Kriteria 3: Ketepatan persamaan, koefisien, &amp; rentang berlaku (25%)</li>
    <li>Kriteria 4: Kecukupan kondisi awal &amp; bukti uji suku kecil (20%)</li>
    <li>Kriteria 5: Klasifikasi tipe &amp; kerapian notasi (10%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan minimal 85/100 pada 5 soal acak Bab 20A–20D sebelum melanjutkan ke Buku 13.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan rubrik lima kriteria pada lima soal pilihan sendiri. Bila satu kriteria memperoleh nilai di bawah 70%, tinjau ulang bab yang dirujuk (Bab 2–3 untuk definisi/awal, Bab 15 untuk audit kesalahan, Bab 12 untuk klasifikasi). (Epp, 2020; Rosen, 2019)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika jawaban Anda benar pada persamaan tetapi lupa menulis 'untuk n ≥ 2' dan tanpa tabel uji suku, maka Kriteria 3 dan 4 dikurangi masing-masing 10 poin. Latihan: nilai ulang satu jawaban lama dari Bab 1 menggunakan rubrik ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Rubrik bersifat pedagogis mandiri, bukan standar penilaian ujian resmi institusi tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 12 secara tuntas dan mengarahkan pembaca menuju Buku 13 (Penyelesaian Rekursi: Substitusi dan Metode Penjumlahan).</p>
  <h4>Kesalahan umum</h4>
  <p>Berpindah ke teknik penyelesaian Buku 13 padahal perumusan masalahnya sendiri masih sering menyisakan galat kondisi awal atau tumpang tindih.</p>
  </details>

</details>
