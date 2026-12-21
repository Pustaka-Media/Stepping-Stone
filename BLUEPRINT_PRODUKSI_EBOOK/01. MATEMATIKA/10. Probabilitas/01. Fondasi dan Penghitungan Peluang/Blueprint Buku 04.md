<h1>Peluang Bersyarat dan Ketergantungan Peristiwa</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas probabilitas bersyarat, aturan perkalian, aturan rantai, peristiwa saling bebas, perbedaan saling lepas dan saling bebas, ketergantungan positif dan negatif, hukum peluang total, pohon peluang, pengambilan tanpa dan dengan pengembalian, serta analisis tabel kontingensi dua arah. Aksioma dasar dan ruang sampel menjadi milik Buku 01; pencacahan permutasi dan kombinasi menjadi milik Buku 02; prinsip inklusi-eksklusi menjadi milik Buku 03; teorema Bayes beserta penalaran sebab-mundur menjadi milik Buku 05; paradoks dan salah-tafsir lanjutan menjadi milik Buku 06; sedangkan peluang bersyarat pada tingkat variabel acak diskrit dan kontinu menjadi milik Buku 09 dan Buku 13.</p>

<p><strong>Prasyarat Pembaca:</strong> Pemahaman dasar operasi himpunan (irisan, gabungan, komplemen), aksioma Kolmogorov, dan teknik pencacahan kombinatorika dasar (Buku 01 dan Buku 02). Seluruh notasi memakai konvensi Bahasa Indonesia baku dan koma sebagai pemisah desimal pada nilai numerik.</p>

<h2>Daftar Bab Buku 04</h2>
<ol>
  <li>Bab 1: Gagasan peluang bersyarat (5 subbab)</li>
  <li>Bab 2: Definisi peluang bersyarat (5 subbab)</li>
  <li>Bab 3: Aturan perkalian (5 subbab)</li>
  <li>Bab 4: Peristiwa saling bebas (5 subbab)</li>
  <li>Bab 5: Membedakan lepas dan bebas (5 subbab)</li>
  <li>Bab 6: Ketergantungan positif dan negatif (5 subbab)</li>
  <li>Bab 7: Hukum peluang total (5 subbab)</li>
  <li>Bab 8: Pohon peluang (5 subbab)</li>
  <li>Bab 9: Pengambilan tanpa pengembalian (5 subbab)</li>
  <li>Bab 10: Pengambilan dengan pengembalian (5 subbab)</li>
  <li>Bab 11: Tabel kontingensi (5 subbab)</li>
  <li>Bab 12: Kesalahan umum peluang bersyarat (5 subbab)</li>
  <li>Bab 13: Latihan bersyarat dasar (5 subbab)</li>
  <li>Bab 14: Latihan hukum total (5 subbab)</li>
  <li>Bab 15: Soal cerita uji mutu dua mesin (5 subbab)</li>
  <li>Bab 16: Menaksir dampak informasi (5 subbab)</li>
  <li>Bab 17: Tabel bersyarat lengkap (5 subbab)</li>
  <li>Bab 18: Kajian kasus peluang lolos seleksi bertahap (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan peluang bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bagaimana ruang sampel menyempit ketika informasi baru diketahui, membedakan peluang awal dan peluang setelah informasi diberikan, serta melatih intuisi penyaringan himpunan hasil.</p>
  <details>
  <summary><h3>A. Penyempitan ruang sampel oleh informasi tambahan</h3></summary>
  <p><strong>Catatan:</strong> Memahami efek pembatasan ruang sampel dari Omega menjadi peristiwa syarat B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan himpunan hasil yang mungkin ketika diketahui peristiwa B telah terjadi.</p>
  <h4>Poin bahasan</h4><p>Pergeseran ruang sampel dari Omega ke himpunan bagian B; penandaan ulang hasil yang gugur; perbandingan bobot relatif hasil di dalam B; konsistensi sifat peluang setelah pembatasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Omega adalah ruang sampel awal, B adalah peristiwa syarat dengan P(B) &gt; 0, dan A irisan B adalah bagian dari A yang masih mungkin terjadi setelah B diketahui [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyempitan: (1) daftar semua hasil dalam Omega; (2) buang seluruh hasil di luar B; (3) periksa hasil di dalam B yang juga termuat dalam A; (4) nyatakan rasio bobot relatif A irisan B terhadap B [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelemparan satu dadu adil, Omega = {1,2,3,4,5,6}. Jika diketahui hasil genap B = {2,4,6}, maka peluang hasil lebih dari 3 berubah dari 3/6 = 1/2 menjadi 2/3 karena {4,6} ada di dalam B. Latihan: tentukan peluang mata dadu prima jika diketahui hasilnya ganjil (jawaban: 2/3 karena {3,5} dari {1,3,5}).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada intuisi ruang sampel diskrit berhingga dan seragam; rumus formal P(A|B) dan kasus tak seragam dibahas di Bab 2. Aksioma dasar Omega dan peristiwa tetap merujuk Buku 01.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep ruang sampel dan peristiwa dari Buku 01 serta menjadi jembatan konseptual menuju definisi formal peluang bersyarat di Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan penyebut lama n(Omega) = 6 meskipun informasi B = {2,4,6} sudah mempersempit ruang sampel menjadi 3 elemen.</p>
  </details>
  <details>
  <summary><h3>B. Peluang awal versus peluang setelah informasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai peluang tanpa syarat dengan nilai peluang setelah peristiwa pengkondisi diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan besaran P(A) sebagai peluang marginal dan P(A|B) sebagai peluang yang telah diperbarui oleh informasi B.</p>
  <h4>Poin bahasan</h4><p>Peran P(A) sebelum informasi tersedia; sifat P(A|B) yang dapat naik, turun, atau tetap sama; interpretasi frekuensi relatif pada subkelompok B; contoh perubahan keputusan akibat informasi baru.</p>
  <h4>Definisi &amp; notasi</h4><p>P(A) disebut peluang tanpa syarat (marginal) dari peristiwa A, sedangkan P(A|B) dibaca sebagai peluang A diberikan B [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan dampak informasi B pada A, hitung selisih delta = P(A|B) - P(A) atau rasio r = P(A|B) / P(A) (jika P(A) &gt; 0). Tanda delta menunjukkan arah pergeseran peluang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 40 kartu bergambar (4 jenis, masing-masing bernomor 1 sampai 10), peluang terambil kartu bernomor 8 adalah 4/40 = 0,10. Jika diketahui kartu berasal dari jenis hitam (20 kartu), peluang terambil angka 8 tetap 2/20 = 0,10 sehingga delta = 0. Latihan: pada dek 52 kartu standar, bandingkan P(As) dengan P(As | kartu hati) (keduanya 1/13).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas ukuran formal ketergantungan positif/negatif (Bab 6) maupun pembalikan arah sebab-akibat dengan rumus Bayes (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menerapkan gagasan penyempitan ruang sampel di Bab 1A dan menjadi dasar perbandingan dampak informasi pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap informasi tambahan pasti mengubah nilai peluang suatu peristiwa, padahal delta bisa bernilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Urutan penulisan syarat dan arah pertanyaan</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan membaca kalimat soal agar tidak menukar peristiwa target A dengan peristiwa syarat B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kalimat berbahasa alami ke notasi P(A|B) secara tepat tanpa tertukar posisi A dan B.</p>
  <h4>Poin bahasan</h4><p>Identifikasi frasa penanda syarat seperti diketahui, jika, di antara, atau pada kelompok; pemisahan klausa kondisi dan klausa target; uji kewajaran dengan membaca ulang himpunan penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam P(A|B), simbol di kiri garis tegak (A) menyatakan peristiwa yang ditanyakan peluangnya, sedangkan simbol di kanan garis tegak (B) menyatakan peristiwa yang sudah pasti terjadi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur translasi: (1) cari kata penanda kondisi; (2) jadikan klausa sesudah kata kondisi sebagai B; (3) jadikan klausa yang dicari peluangnya sebagai A; (4) tulis P(A|B) dan cek apakah B menjadi penyebut yang masuk akal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalimat 'di antara mahasiswa lulus ujian (L), peluang mahasiswa tersebut rajin hadir (R)' ditulis P(R|L), bukan P(L|R). Dalam survei 100 mahasiswa dengan n(L)=60, n(R)=50, dan n(R irisan L)=40, diperoleh P(R|L) = 40/60 = 2/3, berbeda jauh dari P(L|R) = 40/50 = 4/5. Latihan: ubah 'peluang hari hujan jika langit mendung' dan 'peluang langit mendung jika hari hujan' ke notasi bersyarat.</p>
  <h4>Batas Cakupan</h4><p>Hanya melatih translasi notasi dua peristiwa dasar; kesalahan struktural akibat tertukar arah pada perhitungan majemuk dibahas khusus di Bab 12A.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan ketepatan notasi sebelum menggunakan rumus nisbah Bab 2A dan tabel kontingensi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis P(A|B) mengikuti urutan kemunculan kata di kalimat tanpa memeriksa mana yang berfungsi sebagai kelompok acuan.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi frekuentis pada subkelompok data</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan peluang bersyarat dengan proporsi empiris ketika data disaring berdasarkan satu ciri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir peluang bersyarat secara tepat sebagai frekuensi relatif peristiwa A di dalam subkumpulan percobaan yang memenuhi B.</p>
  <h4>Poin bahasan</h4><p>Konsep penyaringan baris pengamatan; penghitungan frekuensi bersama n(A irisan B) dan frekuensi syarat n(B); stabilitas proporsi pada percobaan berulang; kaitan dengan tafsiran frekuentis Buku 01.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika suatu percobaan diulang N kali, frekuensi relatif bersyarat didefinisikan sebagai f(A|B) = n(A irisan B) / n(B) dengan syarat n(B) &gt; 0 [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah empiris: (1) kumpulkan seluruh baris data; (2) saring hanya baris yang memenuhi kondisi B sehingga tersisa n(B) baris; (3) hitung n(A irisan B) dari baris tersaring; (4) bagi n(A irisan B) dengan n(B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 200 hari pengamatan cuaca, terdapat 80 hari berawan (B), dan 32 di antaranya juga hujan (H). Peluang empiris hujan saat berawan adalah f(H|B) = 32/80 = 0,40. Latihan: jika dari 150 pengunjung toko, 90 membawa daftar belanja dan 54 dari mereka membeli lebih dari tiga barang, hitung proporsi bersyaratnya (54/90 = 0,60).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas selang kepercayaan atau uji hipotesis statistika untuk proporsi (cakupan cabang Statistika) maupun tafsiran subjektif lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat jembatan antara tafsiran frekuentis di Buku 01 dan penyusunan tabel kontingensi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membagi n(A irisan B) = 32 dengan total seluruh pengamatan N = 200 sehingga menghasilkan peluang irisan 0,16 alih-alih peluang bersyarat 0,40.</p>
  </details>
  <details>
  <summary><h3>E. Representasi visual irisan bersyarat dengan diagram Venn</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram Venn untuk melihat mengapa penyebut mengecil menjadi luas daerah B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggambarkan daerah B sebagai semesta baru dan membaca P(A|B) sebagai perbandingan ukuran irisan terhadap B.</p>
  <h4>Poin bahasan</h4><p>Pewarnaan dua tahap pada diagram Venn; pengarsiran penuh daerah B sebagai batas acuan; penegasan daerah A irisan B di dalam B; pembandingan luas relatif pada kasus bersinggungan dan saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada diagram Venn, ukuran peluang sebanding dengan luas relatif daerah: B menggantikan persegi panjang Omega sebagai semesta aktif [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur visual: (1) gambar kotak Omega beserta lingkaran A dan B; (2) cantumkan peluang pada ketiga bagian saling lepas: A \ B, A irisan B, dan B \ A; (3) abaikan daerah di luar B; (4) hitung rasio luas A irisan B terhadap jumlah luas B = (A irisan B) + (B \ A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan P(A \ B) = 0,25, P(A irisan B) = 0,15, P(B \ A) = 0,25, dan luar gabungan = 0,35. Luas semesta baru adalah P(B) = 0,15 + 0,25 = 0,40, sehingga P(A|B) = 0,15/0,40 = 0,375. Latihan: bila P(A irisan B) = 0,12 dan P(B \ A) = 0,48, tentukan P(A|B) (0,20).</p>
  <h4>Batas Cakupan</h4><p>Diagram Venn efektif untuk dua atau tiga peristiwa; untuk masalah berurutan multi-tahap digunakan pohon peluang pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan visualisasi himpunan dari Buku 01 dengan pembuktian sifat formal P(A|B) pada Bab 2B dan Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gabungan P(A gabung B) sebagai penyebut saat menghitung P(A|B) dari diagram Venn.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Definisi peluang bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan definisi matematis formal peluang bersyarat, syarat keterdefinisian P(B) &gt; 0, pembuktian bahwa P(.|B) memenuhi ketiga aksioma Kolmogorov, serta aplikasi pada ruang sampel klasik.</p>
  <details>
  <summary><h3>A. Rumus nisbah formal dan syarat P(B) lebih dari nol</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan definisi baku P(A|B) = P(A irisan B) / P(B) dan menjelaskan perlunya syarat P(B) &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan definisi nisbah peluang bersyarat secara tepat dan memeriksa keberadaan penyebut P(B) &gt; 0.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku P(A|B); alasan aljabar dan konseptual mengapa P(B) = 0 tidak terdefinisi; makna batas nilai 0 ≤ P(A|B) ≤ 1; contoh perhitungan dengan pecahan dan desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua peristiwa A dan B pada ruang peluang (Omega, F, P) dengan P(B) &gt; 0, peluang bersyarat A diberikan B didefinisikan sebagai P(A|B) = P(A irisan B) / P(B) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) pastikan P(B) &gt; 0; (2) hitung atau identifikasi P(A irisan B); (3) bagi P(A irisan B) dengan P(B); (4) verifikasi hasil berada pada selang [0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui P(A) = 0,50, P(B) = 0,40, dan P(A irisan B) = 0,20. Karena P(B) &gt; 0, diperoleh P(A|B) = 0,20 / 0,40 = 0,50. Latihan: jika P(A irisan B) = 3/20 dan P(B) = 3/10, hitung P(A|B) (jawaban: 1/2).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk peristiwa B berpeluang positif. Pengkondisian pada peristiwa berpeluang nol dalam konteks kontinu dibahas di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Mengformalkan gagasan penyempitan ruang sampel dari Bab 1 dan menjadi fondasi aturan perkalian di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembagian langsung tanpa memeriksa apakah P(B) bernilai nol atau lebih besar dari P(A irisan B).</p>
  </details>
  <details>
  <summary><h3>B. Bukti bahwa P(.|B) memenuhi aksioma Kolmogorov</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat nonnegatif, normalisasi, dan aditivitas terhitung bagi ukuran peluang bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa fungsi A ke P(A|B) membentuk hukum peluang sah di ruang sampel Omega.</p>
  <h4>Poin bahasan</h4><p>Verifikasi aksioma nonnegatif P(A|B) ≥ 0; aksioma normalisasi P(Omega|B) = 1 dan P(B|B) = 1; aksioma aditivitas untuk barisan peristiwa saling lepas A_1, A_2, ...; konsekuensi turunannya seperti sifat komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan B tetap dan P(B) &gt; 0, pemetaan Q(A) = P(A|B) adalah ukuran peluang baru pada ruang kejadian (Omega, F) [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti tiga langkah: (1) P(A|B) = P(A irisan B)/P(B) ≥ 0 karena pembilang dan penyebut tak negatif; (2) P(Omega|B) = P(Omega irisan B)/P(B) = P(B)/P(B) = 1; (3) jika A_i saling lepas, maka A_i irisan B juga saling lepas sehingga P(gabungan A_i | B) = jumlah P(A_i irisan B)/P(B) = jumlah P(A_i | B) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh konsekuensi komplemen: jika peluang mahasiswa lulus kuis kedua diberikan lulus kuis pertama adalah P(K2|K1) = 0,72, maka P(K2^c | K1) = 1 - 0,72 = 0,28. Latihan: buktikan P(A1 gabung A2 | B) = P(A1|B) + P(A2|B) - P(A1 irisan A2 | B).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian aksioma dasar P tanpa syarat yang telah tuntas di Buku 01.</p>
  <h4>Keterkaitan</h4><p>Memakai aksioma Kolmogorov dari Buku 01 untuk menjamin seluruh identitas peluang berlaku pula saat semua suku dikondisikan pada B yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menulis P(A|B^c) = 1 - P(A|B) sebagai komplemen bersyarat; identitas yang benar adalah P(A^c|B) = 1 - P(A|B).</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan bersyarat pada pelemparan dua dadu adil</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus nisbah pada ruang sampel seragam berukuran 36 dengan syarat jumlah atau perbandingan mata dadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang bersyarat dari dua dadu dengan cara pencacahan elemen yang akurat.</p>
  <h4>Poin bahasan</h4><p>Pendaftaran pasangan terurut (d1, d2) dalam B; irisan A irisan B pada kisi 6x6; penyederhanaan rasio n(A irisan B)/n(B); pemeriksaan bahwa bobot seragam memungkinkan pembatalan 1/36.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang sampel seragam berhingga Omega dengan |Omega| = 36, berlaku P(A|B) = |A irisan B| / |B| selama |B| &gt; 0 [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) tuliskan himpunan B secara eksplisit dalam bentuk pasangan (d1, d2); (2) hitung |B|; (3) saring anggota B yang memenuhi syarat A untuk memperoleh |A irisan B|; (4) hitung rasio dan sederhanakan pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan A = {jumlah dua dadu = 8} dan B = {dadu pertama lebih besar dari dadu kedua}. Diperoleh |B| = 15 pasangan. Anggota A irisan B adalah {(5,3), (6,2)} sehingga |A irisan B| = 2 dan P(A|B) = 2/15. Latihan: hitung P(jumlah ≥ 10 | kedua dadu berbeda) (hasil: 4/30 = 2/15).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan dadu adil diskrit; untuk dadu tak adil wajib menjumlahkan peluang masing-masing pasangan bukan mencacah elemen.</p>
  <h4>Keterkaitan</h4><p>Menerapkan definisi Bab 2A dan pencacahan ruang sampel dasar Buku 02 pada masalah kisi berpasangan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap {(4,4)} termasuk dalam B = {d1 &gt; d2} atau lupa menghitung dua urutan berbeda seperti (5,3) dan (3,5).</p>
  </details>
  <details>
  <summary><h3>D. Sifat monotinisitas, komplemen, dan penjumlahan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memakai identitas turunan peluang pada kondisi tetap B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung P(A^c|B), P(A1 \ A2 | B), serta P(A1 gabung A2 | B) tanpa mengonversi kembali ke peluang awal.</p>
  <h4>Poin bahasan</h4><p>Rumus komplemen bersyarat P(A^c|B) = 1 - P(A|B); selisih bersyarat P(A1 \ A2 | B) = P(A1|B) - P(A1 irisan A2 | B); monotinisitas jika A1 subset A2 maka P(A1|B) ≤ P(A2|B); inklusi-eksklusi dua peristiwa bersyarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh identitas aljabar himpunan peluang tetap berlaku asalkan peristiwa syarat B dipertahankan sama pada setiap suku [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar identitas: (1) P(A^c|B) = 1 - P(A|B); (2) P(A1 gabung A2 | B) = P(A1|B) + P(A2|B) - P(A1 irisan A2 | B); (3) jika A subset B maka P(A|B) = P(A)/P(B) dan P(B|A) = 1 (untuk P(A) &gt; 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sekelompok barang cacat (B), 60% memiliki cacat permukaan (A1), 45% memiliki cacat ukuran (A2), dan 25% memiliki keduanya. Maka P(A1 gabung A2 | B) = 0,60 + 0,45 - 0,25 = 0,80, dan peluang tanpa kedua cacat tersebut adalah 1 - 0,80 = 0,20. Latihan: jika B subset A dan P(B) = 0,20, tentukan P(A|B) (hasil: 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas inklusi-eksklusi umum n peristiwa tanpa syarat (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi kelanjutan langsung dari bukti aksioma di Bab 2B dan berguna pada soal analisis survei di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan P(A|B) + P(A|B^c) lalu menyamakannya dengan 1; kedua suku tersebut berbeda penyebut sehingga tidak wajib berjumlah 1.</p>
  </details>
  <details>
  <summary><h3>E. Kasus khusus peristiwa bersyarat: saling lepas dan saling memuat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis nilai ekstrem P(A|B) = 0 atau 1 ketika hubungan himpunan bersifat lepas atau himpunan bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menentukan P(A|B) dan P(B|A) dari diagram hubungan inklusi atau saling lepas antarperistiwa.</p>
  <h4>Poin bahasan</h4><p>Kasus A irisan B = himpunan kosong; kasus A subset B sehingga A irisan B = A; kasus B subset A sehingga A irisan B = B; perbandingan asimetri P(A|B) dan P(B|A) saat A subset B.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa A dan B disebut saling lepas (disjoint) jika A irisan B = himpunan kosong. A termuat dalam B ditulis A subset B [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat (dengan P(A), P(B) &gt; 0): (1) jika saling lepas, P(A|B) = 0 dan P(B|A) = 0; (2) jika A subset B, P(B|A) = 1 dan P(A|B) = P(A)/P(B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan B = {lulus seleksi berkas} dengan P(B) = 0,40 dan A = {diterima kerja} dengan P(A) = 0,10. Karena setiap yang diterima wajib lulus berkas (A subset B), maka P(B|A) = 1 sedangkan P(A|B) = 0,10/0,40 = 0,25. Latihan: jika A = {kartu As} dan B = {kartu King}, hitung P(A|B) (hasil: 0).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual mendalam antara saling lepas dan saling bebas dibahas terpisah pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman rumus nisbah Bab 2A dan memberi landasan bagi pemisahan lepas vs bebas di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan P(A|B) = 1 padahal yang berlaku adalah B memuat A (A subset B), bukan sebaliknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aturan perkalian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik definisi nisbah menjadi rumus perkalian untuk menghitung peluang irisan dua hingga n peristiwa berurutan, dengan perhatian khusus pada keterurutan syarat dan kasus rantai berpeluang positif.</p>
  <details>
  <summary><h3>A. Aturan perkalian untuk irisan dua peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan P(A irisan B) dalam dua bentuk setara menggunakan P(A|B) atau P(B|A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang irisan dua peristiwa dengan memilih urutan pengkondisian yang paling mudah diketahui.</p>
  <h4>Poin bahasan</h4><p>Bentuk P(A irisan B) = P(B) P(A|B) = P(A) P(B|A); sifat komutatif irisan; penanganan kasus khusus saat P(A) = 0 atau P(B) = 0; pemilihan urutan alami pada proses bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang peristiwa A dan B dengan P(A) &gt; 0 dan P(B) &gt; 0, berlaku kedua bentuk aturan perkalian (multiplication rule) [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P(A irisan B) = P(A) P(B|A) = P(B) P(A|B). Jika salah satu P(A) atau P(B) bernilai 0, maka P(A irisan B) = 0 secara langsung karena A irisan B subset A dan B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang pemasok mengirim bahan baku tepat waktu adalah P(T) = 0,80. Jika tepat waktu, peluang bahan lolos uji mutu adalah P(L|T) = 0,95. Maka P(T irisan L) = 0,80 x 0,95 = 0,76. Latihan: jika P(H) = 0,30 dan P(M|H) = 0,60, hitung P(H irisan M) (hasil: 0,18).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan A dan B saling bebas; kasus khusus P(A irisan B) = P(A)P(B) baru diperkenalkan di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Merupakan penataan ulang aljabar langsung dari definisi peluang bersyarat di Bab 2A dan menjadi dasar cabang pohon pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan P(A) dengan P(B) secara langsung ketika soal secara eksplisit menyediakan P(B|A) yang nilainya berbeda dari P(B).</p>
  </details>
  <details>
  <summary><h3>B. Aturan rantai untuk irisan tiga atau lebih peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan perkalian ke rantai peristiwa A_1, A_2, ..., A_n dengan syarat berjenjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menghitung peluang irisan berurutan n peristiwa menggunakan aturan rantai (chain rule).</p>
  <h4>Poin bahasan</h4><p>Ekspansi rantai tiga peristiwa; bentuk umum n peristiwa; syarat keterdefinisian P(A_1 irisan ... irisan A_{n-1}) &gt; 0; bukti ringkas dengan induksi matematika.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan rantai menyatakan bahwa peluang irisan n peristiwa adalah hasil kali peluang berurutan dengan seluruh peristiwa sebelumnya sebagai syarat [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus umum: P(A_1 irisan A_2 irisan ... irisan A_n) = P(A_1) P(A_2 | A_1) P(A_3 | A_1 irisan A_2) ... P(A_n | A_1 irisan ... irisan A_{n-1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 10 bola (6 merah, 4 biru), diambil 3 bola berturut-turut tanpa pengembalian. Peluang ketiganya merah adalah (6/10) x (5/9) x (4/8) = 120/720 = 1/6. Latihan: hitung peluang urutan merah-biru-merah dari kotak yang sama ((6/10) x (4/9) x (5/8) = 1/6).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyeluruh perbandingan pengambilan tanpa dan dengan pengembalian masing-masing ada di Bab 9 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan perkalian dua peristiwa Bab 3A secara berulang dan menjadi rumus evaluasi lintasan pada pohon peluang Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan semua peristiwa sebelumnya ke dalam syarat, misalnya menulis P(A_3 | A_2) alih-alih P(A_3 | A_1 irisan A_2).</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan urutan pengkondisian yang menyederhanakan hitungan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan arah urutan peristiwa agar perhitungan syarat menjadi paling sederhana dan bebas cabang berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih urutan pengkondisian optimal berdasarkan struktur fisik percobaan atau informasi yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Perbandingan urutan kronologis versus urutan informatif; contoh kotak berurutan dan undian; penyederhanaan dengan memisahkan tahap pertama yang paling jelas; uji kesamaan hasil dua urutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena operasi irisan bersifat komutatif (A irisan B = B irisan A), nilai P(A irisan B) tidak berubah meski urutan faktor pada aturan perkalian ditukar [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: bandingkan informasi yang diketahui: jika soal memberikan P(A) dan P(B|A), gunakan P(A)P(B|A); jika urutan waktu membuat B lebih dulu jelas, kondisikan A terhadap B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang pelamar lolos tes tulis lalu wawancara paling mudah dihitung lewat P(Tulis) x P(Wawancara | Tulis) = 0,40 x 0,55 = 0,22 dibandingkan mencari P(Wawancara) terlebih dahulu. Latihan: dalam kotak 5 baik dan 3 rusak, tunjukkan bahwa P(ambil ke-1 rusak dan ambil ke-2 baik) = (3/8)(5/7) sama nilainya dengan P(ambil ke-2 baik)P(ambil ke-1 rusak | ke-2 baik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus pembalikan arah dari akibat ke sebab (milik teorema Bayes di Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan strategi aljabar yang efisien sebelum memasuki model dua tahap pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa urutan penulisan dalam P(A irisan B) selalu harus mengikuti urutan waktu kejadian agar rumus perkalian sah.</p>
  </details>
  <details>
  <summary><h3>D. Penerapan aturan perkalian pada pengambilan sampel bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang urutan hasil tertentu pada pengambilan berurutan dari populasi terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang lintasan spesifik ketika ukuran populasi dan komposisi berubah pada tiap tahap pengambilan.</p>
  <h4>Poin bahasan</h4><p>Pembaruan pembilang dan penyebut di tiap langkah; pencatatan ukuran populasi sisa; verifikasi peluang urutan terhadap metode kombinatorial Buku 02.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengambilan tanpa pengembalian dari N objek dengan K objek bertipe sukses, peluang sukses pada langkah ke-k bergantung pada jumlah sukses yang sudah terambil sebelumnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) catat total sisa N - (k - 1) dan sisa sukses K - s pada langkah ke-k; (2) kalikan peluang tiap tahap secara berurutan; (3) jika urutan tidak diperhatikan, jumlahkan semua permutasi lintasan yang mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah lot berisi 12 resistor dengan 3 cacat. Diambil 2 resistor tanpa pengembalian. Peluang keduanya baik adalah (9/12) x (8/11) = 72/132 = 6/11. Cek kombinatorial: C(9,2)/C(12,2) = 36/66 = 6/11. Latihan: hitung peluang tepat satu cacat dari 2 pengambilan tersebut (2 x (3/12)(9/11) = 9/22).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk lintasan terbatas; distribusi hipergeometrik umum dibahas di Buku 08 (Rumpun 02 Variabel Acak Diskrit).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan aturan rantai Bab 3B dengan pencacahan kombinatorial Buku 02 sebagai alat uji silang.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor pengali urutan (misalnya angka 2) saat pertanyaan hanya meminta tepat satu objek cacat tanpa menetapkan posisinya.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi konsistensi peluang irisan lewat jumlah lintasan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kebenaran hasil aturan perkalian dengan menjumlahkan peluang seluruh kombinasi hasil yang saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji tidak adanya cabang yang terlewat atau terhitung ganda melalui uji jumlah sama dengan satu.</p>
  <h4>Poin bahasan</h4><p>Pendaftaran semua hasil mungkin pada dua atau tiga tahap; penjumlahan peluang irisan; deteksi selisih pembulatan atau kesalahan syarat; pencatatan pecahan eksak sebelum pembulatan desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika {L_1, L_2, ..., L_m} adalah seluruh lintasan irisan yang saling lepas dan menyeluruh, maka jumlah P(L_i) harus tepat sama dengan 1 [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) hitung setiap P(L_i) menggunakan pecahan; (2) jumlahkan semua pembilang atas penyebut persekutuan; (3) pastikan hasil tepat 1 (atau 1,000 bila desimal dengan toleransi pembulatan ≤ 0,002).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengambilan 2 resistor dari 12 (9 baik B, 3 cacat C): P(BB) = 72/132, P(BC) = 27/132, P(CB) = 27/132, P(CC) = 6/132. Jumlah = (72 + 27 + 27 + 6)/132 = 132/132 = 1. Latihan: susun keempat lintasan untuk kotak 5 merah dan 3 putih lalu verifikasi jumlahnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi aritmatika internal aturan perkalian, belum menggunakan istilah hukum peluang total formal (Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menjadi kebiasaan kendali mutu sebelum mempelajari pohon peluang di Bab 8 dan tabel bersyarat di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan terlalu dini menjadi dua desimal di tiap cabang sehingga jumlah total lintasan melenceng jauh dari 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Peristiwa saling bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan kebebasan dua dan banyak peristiwa, membedakan kebebasan berpasangan dengan kebebasan bersama, serta mengenalkan kebebasan bersyarat yang sangat penting pada pemodelan sistem.</p>
  <details>
  <summary><h3>A. Definisi formal kebebasan dua peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan P(A irisan B) = P(A)P(B) dan kesetaraannya dengan P(A|B) = P(A) ketika P(B) &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan definisi formal saling bebas dan menjelaskan maknanya secara intuitif maupun aljabar.</p>
  <h4>Poin bahasan</h4><p>Definisi perkalian P(A irisan B) = P(A)P(B); keunggulan definisi perkalian dibanding syarat P(A|B)=P(A) karena tetap berlaku untuk peristiwa berpeluang 0 atau 1; sifat simetri kebebasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua peristiwa A dan B dikatakan saling bebas (independent) jika dan hanya jika P(A irisan B) = P(A) P(B) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika P(B) &gt; 0, definisi tersebut setara dengan P(A|B) = P(A). Jika P(A) &gt; 0, setara pula dengan P(B|A) = P(B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelemparan satu dadu adil, A = {mata genap} (P = 1/2) dan B = {mata ≤ 2} (P = 1/3). Karena A irisan B = {2} memiliki P = 1/6 = (1/2)(1/3), maka A dan B saling bebas. Latihan: uji apakah C = {mata ≤ 3} bebas dari A = {genap} (P(A irisan C) = 1/6 ≠ 1/4, jadi tidak bebas).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kebebasan dua peristiwa; perluasan ke tiga atau lebih peristiwa dibahas di Bab 4C.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus khusus terpenting dari aturan perkalian Bab 3A dan pembeda utama terhadap saling lepas di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mendefinisikan kebebasan hanya sebagai P(A|B) = P(A) tanpa mencatat syarat P(B) &gt; 0.</p>
  </details>
  <details>
  <summary><h3>B. Uji kebebasan beserta sifat komplemennya</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dan menggunakan bahwa jika A dan B bebas, maka A bebas dari B^c, A^c bebas dari B, serta A^c bebas dari B^c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan sifat kebebasan pasangan komplemen dan menggunakannya untuk menyederhanakan perhitungan peluang.</p>
  <h4>Poin bahasan</h4><p>Langkah uji numerik P(A irisan B) vs P(A)P(B); bukti P(A irisan B^c) = P(A)P(B^c); bukti untuk A^c irisan B^c; pemanfaatan komplemen untuk menghitung P(A gabung B).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat kebebasan tetap terpelihara di bawah operasi komplemen pada salah satu atau kedua peristiwa [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ringkas: P(A irisan B^c) = P(A) - P(A irisan B) = P(A) - P(A)P(B) = P(A)(1 - P(B)) = P(A)P(B^c). Dengan langkah serupa diperoleh P(A^c irisan B^c) = P(A^c)P(B^c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua sensor independen mendeteksi kebocoran masing-masing dengan peluang 0,90 dan 0,85, peluang keduanya gagal bersamaan adalah (1 - 0,90)(1 - 0,85) = 0,10 x 0,15 = 0,015, sehingga peluang minimal satu mendeteksi adalah 0,985. Latihan: jika P(A) = 0,4, P(B) = 0,7, dan bebas, hitung P(A irisan B^c) (0,12).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik umum inklusi-eksklusi untuk peristiwa tak bebas (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memakai definisi Bab 4A dan hukum De Morgan/komplemen dari Buku 01 untuk perhitungan cepat sistem paralel.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika A dan B tidak saling bebas, maka A dan B^c masih mungkin saling bebas; keduanya selalu berstatus sama.</p>
  </details>
  <details>
  <summary><h3>C. Kebebasan berpasangan versus kebebasan bersama</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat pairwise independence dan mutual independence pada tiga atau lebih peristiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketiga syarat pasangan sekaligus syarat irisan bertiga untuk membuktikan kebebasan bersama.</p>
  <h4>Poin bahasan</h4><p>Empat persamaan wajib untuk tiga peristiwa A, B, C; contoh tandingan klasik dua koin adil yang bebas berpasangan tetapi tidak bebas bersama; definisi umum 2^n - n - 1 persamaan untuk n peristiwa.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa A, B, C saling bebas bersama (mutually independent) bila P(A irisan B)=P(A)P(B), P(A irisan C)=P(A)P(C), P(B irisan C)=P(B)P(C), dan P(A irisan B irisan C)=P(A)P(B)P(C) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji tiga peristiwa: (1) hitung P(A), P(B), P(C); (2) uji ketiga irisan dua peristiwa; (3) uji irisan ketiga peristiwa. Bila salah satu gagal, peristiwa tidak saling bebas bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tandingan: lempar 2 koin adil. A = {koin 1 angka}, B = {koin 2 angka}, C = {tepat satu angka}. Semua berpeluang 1/2 dan semua irisan berpasangan berpeluang 1/4 = (1/2)(1/2) (bebas berpasangan). Namun P(A irisan B irisan C) = 0 ≠ 1/8, sehingga tidak bebas bersama. Latihan: sebutkan syarat ke-4 yang gagal pada contoh ini.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk koleksi peristiwa berhingga; kebebasan barisan tak hingga (Borel-Cantelli) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 4A ke tiga peristiwa dan menjadi prasyarat sistem seri-paralel beranggotakan banyak komponen.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tiga peristiwa saling bebas bersama hanya karena P(A irisan B irisan C) = P(A)P(B)P(C) tanpa memeriksa pasangan-pasangannya.</p>
  </details>
  <details>
  <summary><h3>D. Kebebasan bersyarat diberikan peristiwa ketiga C</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep A dan B yang saling bebas ketika dikondisikan pada C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kebebasan bersyarat P(A irisan B | C) = P(A|C)P(B|C) dan mengenali bahwa kebebasan bersyarat tidak menyiratkan kebebasan marginal.</p>
  <h4>Poin bahasan</h4><p>Definisi kebebasan bersyarat dengan P(C) &gt; 0; bentuk setara P(A | B irisan C) = P(A|C); contoh dua koin dengan probabilitas bias tak diketahui yang bebas bersyarat namun tak bebas marginal; kebalikan kasus juga mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua peristiwa A dan B saling bebas bersyarat diberikan C (dengan P(C) &gt; 0) jika P(A irisan B | C) = P(A|C) P(B|C) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua langkah: (1) hitung P(A|C) dan P(B|C); (2) hitung P(A irisan B | C); (3) bandingkan dengan hasil kali P(A|C)P(B|C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua lampu berasal dari pabrik yang tidak diketahui (C1 = pabrik A dengan p=0,9 baik, C2 = pabrik B dengan p=0,5 baik, masing-masing dipilih dengan peluang 1/2). Diberikan C1, dua lampu bebas dengan P(keduanya baik | C1) = 0,81 = 0,9 x 0,9. Secara marginal, P(baik 1) = 0,70 dan P(baik 1 dan 2) = 0,5(0,81+0,25) = 0,53 ≠ 0,49. Latihan: uji apakah kedua lampu bebas bersyarat diberikan C2.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke rantai Markov atau jaringan Bayesian grafis (cakupan lanjutan Buku 23–25).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hukum peluang bersyarat Bab 2B dengan definisi kebebasan Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa peristiwa yang saling bebas bersyarat terhadap setiap C_i pasti juga saling bebas secara keseluruhan tanpa syarat.</p>
  </details>
  <details>
  <summary><h3>E. Keandalan sistem komponen seri dan paralel independen</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kebebasan bersama untuk menghitung peluang berfungsinya rangkaian komponen sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang keandalan sistem seri, paralel, dan campuran seri-paralel dari komponen saling bebas.</p>
  <h4>Poin bahasan</h4><p>Sistem seri: semua komponen harus hidup; sistem paralel: minimal satu komponen hidup melalui komplemen; sistem kombinasi blok seri-paralel; arti asumsi kegagalan independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen K_i dikatakan independen apabila status hidup/rusak suatu komponen tidak mengubah peluang hidup komponen lainnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus keandalan: seri P(S) = p_1 p_2 ... p_n; paralel P(S) = 1 - (1 - p_1)(1 - p_2)...(1 - p_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem terdiri dari komponen A (0,90) diseri dengan blok paralel B (0,80) dan C (0,80). Peluang blok paralel hidup = 1 - (0,20)(0,20) = 0,96. Keandalan total = 0,90 x 0,96 = 0,864. Latihan: hitung keandalan sistem paralel tiga komponen masing-masing berkeandalan 0,70 (hasil: 1 - 0,3^3 = 0,973).</p>
  <h4>Batas Cakupan</h4><p>Asumsi independensi harus diperiksa; beban berlebih yang memicu kegagalan bersama dibahas di luar model ini.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 4B dan 4C untuk melatih keterampilan menghitung peluang gabungan independen.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus perkalian langsung pada sistem paralel (0,80 x 0,80 = 0,64) alih-alih komplemen kegagalan bersama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Membedakan lepas dan bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membongkar miskonsepsi paling populer dalam probabilitas dasar dengan membandingkan peristiwa saling lepas (mutually exclusive) dan saling bebas (independent) secara teoretis, numerik, dan visual.</p>
  <details>
  <summary><h3>A. Definisi kontras: irisan kosong versus hasil kali peluang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan syarat himpunan A irisan B = himpunan kosong dengan syarat numerik P(A irisan B) = P(A)P(B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sifat himpunan (saling lepas) dari sifat ukuran peluang (saling bebas) secara tegas.</p>
  <h4>Poin bahasan</h4><p>Saling lepas sebagai properti himpunan murni; saling bebas sebagai properti yang bergantung pada ukuran P; tabel perbandingan P(A irisan B), P(A|B), dan P(A gabung B).</p>
  <h4>Definisi &amp; notasi</h4><p>Saling lepas berarti A irisan B = himpunan kosong sehingga P(A irisan B) = 0; saling bebas berarti P(A irisan B) = P(A)P(B) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel uji cepat (P(A), P(B) &gt; 0): saling lepas -&gt; P(A irisan B)=0, P(A|B)=0; saling bebas -&gt; P(A irisan B)=P(A)P(B), P(A|B)=P(A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lempar satu koin. A = {angka} dan B = {gambar} saling lepas (A irisan B = kosong), namun P(A)P(B) = 0,25 ≠ 0 sehingga keduanya sangat tidak bebas (jika A terjadi, B mustahil terjadi). Latihan: periksa apakah P(A gabung B) pada kasus bebas boleh dihitung cukup dengan P(A) + P(B) (tidak boleh, wajib kurangi P(A)P(B)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penjelasan dasar himpunan dari Buku 01.</p>
  <h4>Keterkaitan</h4><p>Menyatukan definisi saling lepas dari Bab 2E dengan saling bebas dari Bab 4A dalam satu kerangka kontras.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata 'terpisah' atau 'tidak berhubungan' dengan 'saling lepas' dalam soal cerita.</p>
  </details>
  <details>
  <summary><h3>B. Teorema ketidakmungkinan lepas sekaligus bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua peristiwa berpeluang positif tidak mungkin sekaligus saling lepas dan saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan secara aljabar bahwa status lepas dan bebas hanya dapat bertemu jika minimal satu peristiwa berpeluang nol.</p>
  <h4>Poin bahasan</h4><p>Bukti kontradiksi dari P(A)P(B) = 0; interpretasi ketika P(A) = 0 atau P(B) = 0; makna fisis bahwa terjadi A langsung mematikan peluang B bila saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P(A) &gt; 0 dan P(B) &gt; 0, maka A dan B tidak mungkin sekaligus saling lepas dan saling bebas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: andaikan keduanya berlaku. Dari lepas diperoleh P(A irisan B) = 0. Dari bebas diperoleh P(A irisan B) = P(A)P(B). Akibatnya P(A)P(B) = 0, kontradiksi dengan asumsi P(A) &gt; 0 dan P(B) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus batas: lempar dadu adil. A = {mata 7} (P = 0) dan B = {mata genap} (P = 0,5). Irisannya kosong (lepas) dan P(A irisan B) = 0 = 0 x 0,5 (bebas). Latihan: berikan contoh dua peristiwa di kelas yang berpeluang positif dan jelaskan mengapa saling lepas berarti sangat bergantung.</p>
  <h4>Batas Cakupan</h4><p>Kasus P = 0 pada peristiwa kontinu tidak dibahas di tingkat ini (milik Buku 13).</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 5A dan menuntaskan alasan mengapa 'lepas' justru merupakan bentuk ketergantungan negatif paling ekstrem.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim tidak ada dua peristiwa mana pun yang dapat lepas sekaligus bebas tanpa mengecualikan kasus peluang nol.</p>
  </details>
  <details>
  <summary><h3>C. Empat pasangan contoh pembanding pada dadu dan kartu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis seluruh kombinasi status: lepas-tidak bebas, tidak lepas-bebas, tidak lepas-tidak bebas, dan kasus degenerat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan setiap pasangan peristiwa ke salah satu dari empat kategori status tersebut beserta buktinya.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi 2x2 status lepas dan bebas; pengujian eksplisit pada satu dadu adil dan satu dek 52 kartu; penghitungan P(A), P(B), P(A irisan B), dan P(A)P(B).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks klasifikasi memetakan apakah A irisan B kosong dan apakah P(A irisan B) sama dengan P(A)P(B) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) periksa apakah ada elemen bersama; (2) hitung P(A), P(B), dan P(A irisan B); (3) bandingkan P(A irisan B) dengan P(A)P(B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada dadu adil: (1) {genap} &amp; {ganjil}: lepas, tak bebas; (2) {genap} &amp; {≤2}: tak lepas, bebas (1/6 = 1/2 x 1/3); (3) {genap} &amp; {≤3}: tak lepas, tak bebas (1/6 ≠ 1/2 x 1/2); (4) {mata 7} &amp; {genap}: lepas, bebas (degenerat). Latihan: klasifikasikan pasangan {kartu As} &amp; {kartu merah} pada dek 52 kartu (tak lepas, bebas).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan ruang sampel seragam agar verifikasi cepat; kasus bobot tak seragam dibahas di Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Memberi bukti konkret atas matriks teori Bab 5A–5B dan menyiapkan Bab 6 tentang arah ketergantungan.</p>
  <h4>Kesalahan umum</h4><p>Mengecek irisan kosong saja lalu langsung menebak status bebas tanpa menghitung perkalian peluang.</p>
  </details>
  <details>
  <summary><h3>D. Kepekaan status kebebasan terhadap perubahan bobot peluang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dua peristiwa yang bebas pada ukuran peluang P dapat menjadi tak bebas pada ukuran peluang Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa kebebasan bergantung pada hukum peluang yang ditetapkan, bukan semata bentuk himpunannya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dadu adil versus dadu berat; ketetapan status saling lepas saat bobot berubah; contoh perubahan P menjadi Q yang memutus kebebasan; implikasi pada pemodelan dunia nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat saling lepas adalah invarian terhadap perubahan ukuran peluang, sedangkan sifat saling bebas tidak invarian [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: gunakan himpunan A dan B yang sama, hitung ulang P(A), P(B), dan P(A irisan B) di bawah bobot peluang baru Q, lalu uji apakah Q(A irisan B) = Q(A)Q(B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dadu adil, A = {genap} dan B = {≤2} bebas. Jika dadu diberatkan sehingga P(1)=0,1; P(2)=0,3; P(3)=P(4)=P(5)=P(6)=0,15, maka Q(A)=0,60, Q(B)=0,40, Q(A)Q(B)=0,24, tetapi Q(A irisan B)=Q(2)=0,30 ≠ 0,24 (tidak lagi bebas). Latihan: periksa apakah {genap} dan {ganjil} tetap saling lepas pada dadu berat tersebut (ya, tetap lepas).</p>
  <h4>Batas Cakupan</h4><p>Belum memasuki uji statistik independensi chi-kuadrat berbasis sampel (cakupan cabang Statistika).</p>
  <h4>Keterkaitan</h4><p>Menekankan perbedaan mendasar Bab 5A dan memberi peringatan kritis saat menerapkan asumsi bebas pada data empiris.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan kesimpulan 'bebas' dari model simetri adil ke data lapangan tanpa menguji ulang distribusi bobotnya.</p>
  </details>
  <details>
  <summary><h3>E. Diagram keputusan cepat mengklasifikasi pasangan peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja terstruktur untuk menghindari tertukar rumus penjumlahan dan perkalian pada soal campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih rumus P(A irisan B) dan P(A gabung B) yang benar dengan mengikuti diagram keputusan empat pertanyaan.</p>
  <h4>Poin bahasan</h4><p>Uji irisan kosong; uji kebebasan numerik; pemilihan rumus gabungan dan irisan sesuai status; contoh penerapan pada soal cerita singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram keputusan menyatukan syarat lepas (A irisan B = kosong) dan syarat bebas (P(A irisan B) = P(A)P(B)) dalam satu alur kerja [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: (1) apakah A irisan B = kosong? Jika ya, P(irisan)=0 dan P(gabung)=P(A)+P(B). (2) Jika tidak, apakah P(A irisan B)=P(A)P(B)? Jika ya, pakai rumus bebas. (3) Jika tidak, wajib gunakan P(A)P(B|A) untuk irisan dan kurangkan irisan pada gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang lulus matematika 0,70, peluang lulus fisika 0,60, dan peluang lulus keduanya 0,48. Irisan 0,48 ≠ 0 (tak lepas) dan 0,48 ≠ 0,42 (tak bebas). Maka P(gabung) = 0,70 + 0,60 - 0,48 = 0,82 dan P(fisika | matematika) = 0,48/0,70 = 24/35. Latihan: gunakan alur yang sama jika P(A)=0,5, P(B)=0,4, P(irisan)=0,20.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji independensi tiga peristiwa atau lebih yang sudah diselesaikan di Bab 4C.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sekaligus menjadi panduan pemilihan rumus pada latihan Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus P(A gabung B) = P(A) + P(B) - P(A)P(B) tanpa memeriksa apakah kedua peristiwa benar-benar saling bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ketergantungan positif dan negatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mengukur arah dan kekuatan keterkaitan dua peristiwa melalui selisih kovarians indikator serta membandingkan korelasi positif dan negatif antarperistiwa.</p>
  <details>
  <summary><h3>A. Definisi ketergantungan positif dan negatif antarperistiwa</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria aljabar P(A|B) &gt; P(A) untuk positif dan P(A|B) &lt; P(A) untuk negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah ketergantungan dua peristiwa menggunakan perbandingan peluang bersyarat maupun peluang irisan.</p>
  <h4>Poin bahasan</h4><p>Syarat ekuivalen P(A irisan B) &gt; P(A)P(B) dan P(A|B) &gt; P(A) saat P(B) &gt; 0; syarat negatif dengan tanda &lt;; simetri tanda antara A dan B; contoh kontekstual sehari-hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa A dan B berkorelasi positif (positively correlated) jika P(A irisan B) &gt; P(A)P(B), dan berkorelasi negatif jika P(A irisan B) &lt; P(A)P(B) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisi selisih D(A,B) = P(A irisan B) - P(A)P(B) [S1]. Jika D positif maka berkorelasi positif; D nol maka bebas; D negatif maka berkorelasi negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 100 pelari, 50 berlatih rutin (B), 40 cedera ringan (C), dan 15 memenuhi keduanya. Karena P(C)P(B) = 0,40 x 0,50 = 0,20 sedangkan P(C irisan B) = 0,15, diperoleh D = -0,05 &lt; 0 (ketergantungan negatif). Latihan: jika P(A)=0,3, P(B)=0,5, P(A|B)=0,4, tentukan nilai D (0,20 - 0,15 = +0,05, positif).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua peristiwa biner; korelasi Pearson untuk variabel acak kontinu umum dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Memperhalus kategori 'tidak bebas' dari Bab 4 dan Bab 5 menjadi arah positif atau negatif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika A berkorelasi positif dengan B, maka B dapat berkorelasi negatif dengan A; tanda D(A,B) selalu simetris.</p>
  </details>
  <details>
  <summary><h3>B. Bukti simetri tanda dan efek operasi komplemen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa D(A, B) = D(B, A) serta D(A, B^c) = -D(A, B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bagaimana arah ketergantungan berubah tanda saat salah satu atau kedua peristiwa diganti komplemennya.</p>
  <h4>Poin bahasan</h4><p>Bukti simetri dari komutatif irisan; bukti D(A, B^c) = -D(A, B); bukti D(A^c, B^c) = D(A, B); akibat bahwa P(A|B) &gt; P(A) setara dengan P(A|B^c) &lt; P(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Besaran D(A,B) = P(A irisan B) - P(A)P(B) merupakan kovarians dari dua peubah indikator I_A dan I_B [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: D(A,B^c) = P(A irisan B^c) - P(A)P(B^c) = [P(A) - P(A irisan B)] - P(A)[1 - P(B)] = -[P(A irisan B) - P(A)P(B)] = -D(A,B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan data Bab 6A (D(C,B) = -0,05), tanpa menghitung ulang tabel kita langsung tahu D(C, B^c) = +0,05 (pelari yang tidak berlatih rutin berkorelasi positif dengan cedera) dan D(C^c, B^c) = -0,05. Latihan: jika P(A|B) &gt; P(A), buktikan P(B^c|A^c) &gt; P(B^c).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi parsial atau rantai tiga peristiwa.</p>
  <h4>Keterkaitan</h4><p>Meneruskan sifat komplemen Bab 4B ke kasus ketergantungan umum.</p>
  <h4>Kesalahan umum</h4><p>Menulis D(A^c, B^c) = -D(A, B); pembalikan ganda justru mengembalikan tanda semula.</p>
  </details>
  <details>
  <summary><h3>C. Ukuran kekuatan asosiasi: rasio peluang dan selisih risiko</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rasio risiko RR = P(A|B)/P(A|B^c) dan selisih risiko RD = P(A|B) - P(A|B^c).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan memaknai selisih risiko serta rasio risiko sederhana dari dua peristiwa.</p>
  <h4>Poin bahasan</h4><p>Definisi RD dan rentangnya [-1, 1]; definisi RR dan nilai netral RR = 1; perbandingan sensitivitas RD vs RR pada peluang dasar kecil; keterkaitan dengan tanda D(A,B).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk P(B) dan P(B^c) positif, selisih risiko (risk difference) adalah RD = P(A|B) - P(A|B^c) dan rasio risiko (relative risk) adalah RR = P(A|B) / P(A|B^c) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan dengan D: RD = D(A,B) / [P(B)P(B^c)]. Karena penyebut selalu positif, tanda RD selalu sama dengan tanda D(A,B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam uji coba 200 unit produk, 100 memakai pelapis baru (B) dengan 4 cacat (A), dan 100 tanpa pelapis (B^c) dengan 12 cacat. Maka P(A|B) = 0,04, P(A|B^c) = 0,12, sehingga RD = -0,08 dan RR = 0,04/0,12 = 1/3. Latihan: hitung nilai D(A,B) dari data tersebut (-0,08 x 0,5 x 0,5 = -0,02).</p>
  <h4>Batas Cakupan</h4><p>Analisis epidemiologis lanjutan seperti odds ratio dan interval kepercayaan dibahas di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi ukuran praktis yang memperkuat analisis dampak informasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membaca RR = 2 sebagai peluang absolut naik 200%, padahal itu hanya berarti peluang menjadi dua kali lipat dari nilai dasarnya.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan tanpa sebab-akibat dan variabel pengganggu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kritis mengapa ketergantungan statistik antarperistiwa tidak membuktikan hubungan sebab-akibat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan korelasi probabilistik dari kausalitas serta mengenali peran faktor ketiga (confounder).</p>
  <h4>Poin bahasan</h4><p>Skema faktor perancu C yang memengaruhi A dan B sekaligus; contoh klasik penjualan es krim dan kasus tenggelam; ketidakmampuan P(A|B) membedakan arah kausal A ke B versus B ke A; pengantar singkat intuisi pemisahan subkelompok.</p>
  <h4>Definisi &amp; notasi</h4><p>Asosiasi statistik berarti P(A|B) ≠ P(A), sedangkan kausalitas menanyakan dampak intervensi langsung pada B terhadap peluang A [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran perancu: cari peristiwa ketiga C sehingga A dan B saling bebas bersyarat diberikan C, yaitu P(A irisan B | C) = P(A|C)P(B|C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data harian sebuah kota, hari dengan penjualan es krim tinggi (B) memiliki peluang kebakaran hutan kecil (A) lebih besar. Setelah data dipisah menurut musim panas (C) dan musim hujan (C^c), ketergantungan menghilang karena musim panaslah yang memicu keduanya. Latihan: berikan satu contoh pasangan peristiwa sehari-hari yang berkorelasi positif akibat variabel cuaca.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam paradoks Simpson dan pembalikan arah korelasi oleh agregasi merupakan fokus Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kebebasan bersyarat Bab 4D dengan kehati-hatian interpretasi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan bahwa meningkatkan peristiwa B akan menaikkan kejadian A hanya karena D(A,B) &gt; 0.</p>
  </details>
  <details>
  <summary><h3>E. Batas maksimum dan minimum ketergantungan (batas Frechet)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang nilai paling kecil dan paling besar yang mungkin bagi P(A irisan B) jika hanya P(A) dan P(B) diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas bawah dan batas atas peluang irisan serta menentukan rentang nilai D(A,B).</p>
  <h4>Poin bahasan</h4><p>Penurunan batas Frechet max(0, P(A)+P(B)-1) ≤ P(A irisan B) ≤ min(P(A), P(B)); batas untuk selisih D(A,B); kondisi tercapainya batas bawah dan atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Frechet menetapkan rentang ketat bagi peluang irisan dua peristiwa ketika hubungan ketergantungannya tidak diketahui [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: max(0, P(A) + P(B) - 1) ≤ P(A irisan B) ≤ min(P(A), P(B)). Kurangkan P(A)P(B) pada ketiga ruas untuk batas D(A,B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui P(A) = 0,60 dan P(B) = 0,70. Maka 0,30 ≤ P(A irisan B) ≤ 0,60. Karena P(A)P(B) = 0,42, rentang D(A,B) adalah [-0,12, +0,18]. Latihan: tentukan rentang P(A irisan B) jika P(A) = 0,25 dan P(B) = 0,40 (hasil: [0, 0,25]).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua peristiwa; ketimpangan Boole dan Bonferroni umum untuk n peristiwa sudah dibahas di Buku 01.</p>
  <h4>Keterkaitan</h4><p>Menguji kewajaran setiap nilai P(A irisan B) dan P(A|B) yang muncul pada perhitungan Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas bawah P(A irisan B) selalu 0 meskipun P(A) + P(B) melebihi 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Hukum peluang total</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun hukum peluang total (law of total probability) dari partisi ruang sampel, menerapkannya pada kasus dua jalur hingga banyak cabang, serta menyiapkan struktur untuk pohon peluang di Bab 8.</p>
  <details>
  <summary><h3>A. Konsep partisi ruang sampel dan syarat kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Memahami definisi partisi {B_1, ..., B_k} sebagai pemecahan Omega yang saling lepas dan menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah sekumpulan peristiwa membentuk partisi yang sah bagi ruang sampel Omega.</p>
  <h4>Poin bahasan</h4><p>Syarat saling lepas berpasangan (B_i irisan B_j = kosong untuk i ≠ j); syarat kelengkapan (gabungan B_i = Omega); syarat P(B_i) &gt; 0; akibat jumlah P(B_i) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi {B_1, B_2, ..., B_k} disebut partisi dari Omega jika anggotanya saling lepas berpasangan dan gabungannya tepat sama dengan Omega [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa partisi: (1) pastikan tidak ada tumpang tindih antar B_i; (2) pastikan seluruh kemungkinan tercakup; (3) periksa jumlah P(B_1) + ... + P(B_k) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sebuah universitas, mahasiswa dibagi menjadi tahun pertama (B1, 30%), tahun kedua (B2, 25%), tahun ketiga (B3, 25%), dan tahun keempat (B4, 20%). Keempat kelompok membentuk partisi sah (total 100%). Latihan: apakah {kartu hati, kartu hitam, kartu bergambar} membentuk partisi dek 52 kartu? (tidak, tumpang tindih dan kartu wajik angka hilang).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas partisi berhingga dan terhitung; disintegrasi ruang kontinu dibahas di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menggunakan aksioma penjumlahan dari Buku 01 untuk membangun landasan teorema peluang total pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kategori survei yang memperbolehkan jawaban ganda (tumpang tindih) sebagai partisi ruang sampel.</p>
  </details>
  <details>
  <summary><h3>B. Rumus dan bukti hukum peluang total</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan P(A) = jumlah P(B_i)P(A|B_i) dari dekomposisi himpunan A dan aturan perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan dan menerapkan hukum peluang total sebagai rata-rata berbobot dari peluang bersyarat.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi A = gabungan (A irisan B_i); penerapan aditivitas karena saling lepas; substitusi aturan perkalian P(A irisan B_i) = P(B_i)P(A|B_i); interpretasi bobot P(B_i).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk partisi {B_1, ..., B_k} dengan P(B_i) &gt; 0, hukum peluang total menyatakan P(A) = jumlah_{i=1}^k P(A|B_i) P(B_i) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan {B_i} partisi; (2) tulis bobot P(B_i) dan peluang bersyarat P(A|B_i); (3) kalikan tiap pasangan; (4) jumlahkan seluruh hasil kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pabrik memasok chip. Pabrik 1 (60% pasokan) memiliki tingkat cacat 2%, pabrik 2 (40% pasokan) memiliki tingkat cacat 5%. Peluang cacat keseluruhan: P(C) = 0,60(0,02) + 0,40(0,05) = 0,012 + 0,020 = 0,032 (3,2%). Latihan: jika muncul pabrik 3 (20%, cacat 4%) sementara porsi pabrik 1 turun jadi 40%, hitung P(C) (0,036).</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung peluang total ke depan P(A); pembalikan menjadi P(B_i|A) merupakan milik teorema Bayes di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan aturan perkalian Bab 3A dengan partisi Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata sederhana (0,02 + 0,05)/2 = 0,035 tanpa membobot dengan porsi pasokan pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Hukum peluang total versi bersyarat pada peristiwa D</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan hukum peluang total di dalam subruang yang sudah diketahui memenuhi peristiwa D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan P(A|D) = jumlah P(A | B_i irisan D) P(B_i | D) untuk masalah multi-lapisan.</p>
  <h4>Poin bahasan</h4><p>Prinsip bahwa semua hukum berlaku saat dikondisikan pada D yang sama; pembatasan partisi ke dalam D; manfaatnya pada eksperimen dua tahap yang diawali syarat D.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan P(D) &gt; 0 dan {B_i} partisi dari Omega dengan P(B_i irisan D) &gt; 0, peluang bersyarat P(A|D) dapat dipecah menurut {B_i} [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P(A|D) = jumlah_{i=1}^k P(A | B_i irisan D) P(B_i | D). Pastikan jumlah P(B_i | D) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari siswa yang lulus seleksi tahap 1 (D), 70% berasal dari jalur reguler (R) dan 30% dari jalur prestasi (P). Peluang lulus tahap 2 (A) diberikan R irisan D adalah 0,60, sedangkan diberikan P irisan D adalah 0,80. Maka P(A|D) = 0,70(0,60) + 0,30(0,80) = 0,42 + 0,24 = 0,66. Latihan: jika porsi berubah menjadi 50%-50%, hitung P(A|D) (0,70).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi nilai ekspektasi bersyarat (law of total expectation ada di Buku 09).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan teorema Bab 2B dengan hukum peluang total Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bobot marginal P(B_i) alih-alih bobot bersyarat P(B_i | D) ketika menghitung P(A|D).</p>
  </details>
  <details>
  <summary><h3>D. Kasus partisi tiga atau lebih jalur produksi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian masalah partisi beranggota banyak dengan penataan tabel bobot dan kontribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengorganisasi perhitungan hukum peluang total untuk 3 hingga 5 kategori secara rapi dan bebas selip aritmatika.</p>
  <h4>Poin bahasan</h4><p>Penyusunan kolom kategori, bobot P(B_i), syarat P(A|B_i), kontribusi P(B_i)P(A|B_i), dan persen sumbangan; uji rentang nilai hasil di antara min dan maks P(A|B_i).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai P(A) selalu berada di antara nilai minimum dan maksimum dari himpunan {P(A|B_1), ..., P(A|B_k)} karena merupakan kombinasi konveks [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tabel: buat baris untuk setiap B_i, baris jumlah di bawah untuk memeriksa jumlah P(B_i) = 1, dan jumlahkan kolom kontribusi untuk memperoleh P(A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah platform menerima pesanan dari aplikasi (50%, keterlambatan 3%), web (30%, keterlambatan 5%), telepon (15%, keterlambatan 8%), dan mitra (5%, keterlambatan 10%). Kontribusi: 0,015 + 0,015 + 0,012 + 0,005 = 0,047 (4,7%). Uji batas: 0,03 ≤ 0,047 ≤ 0,10. Latihan: cek persentase kontribusi kanal telepon terhadap total keterlambatan (0,012/0,047 ≈ 25,5%).</p>
  <h4>Batas Cakupan</h4><p>Persentase kontribusi di sini hanya deskriptif untuk memahami bobot; interpretasi inferensial posterior penuh dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi persiapan tabel kerja sebelum menyusun tabel bersyarat lengkap di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memperoleh nilai P(A) yang lebih besar daripada P(A|B_i) tertinggi atau lebih kecil dari yang terendah akibat salah jumlah desimal.</p>
  </details>
  <details>
  <summary><h3>E. Strategi memilih partisi alami dalam pemecahan masalah</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan menentukan peristiwa pemecah {B_i} yang membuat perhitungan bersyarat paling sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih partisi yang tepat pada soal tanpa label partisi eksplisit.</p>
  <h4>Poin bahasan</h4><p>Ciri partisi yang baik: langkah pertama proses, hasil yang tidak teramati langsung, atau pengelompokan simetris; pembandingan dua kandidat partisi pada satu soal; uji kelengkapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut strategi conditioning on what you wish you knew, pilih partisi {B_i} yang bila diketahui membuat peluang A menjadi mudah dihitung [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah heuristik: tanyakan 'informasi apa yang jika saya ketahui akan membuat soal ini langsung selesai?'. Jadikan jawaban tersebut sebagai partisi {B_1, ..., B_k}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua dadu adil dilempar; berapa peluang dadu kedua lebih besar dari dadu pertama? Pilih partisi menurut nilai dadu pertama B_i = {d1 = i}, i=1..6 (masing-masing 1/6). Diperoleh P(d2 &gt; d1) = (1/6)(5/6 + 4/6 + 3/6 + 2/6 + 1/6 + 0) = 15/36 = 5/12. Latihan: gunakan partisi menurut warna bola pertama untuk membuktikan P(bola ke-2 merah) = P(bola ke-1 merah) pada kotak 6 merah 4 biru.</p>
  <h4>Batas Cakupan</h4><p>Untuk rekurensi peluang total berlangkah tak hingga (masalah gambler ruin) hanya disentuh ringan; pembahasan penuh ada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi Bab 7B dengan soal cerita dua kotak dan uji mutu di Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Memilih partisi yang terlalu halus sehingga justru memperpanjang hitungan padahal ada partisi simetris dua atau tiga kasus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pohon peluang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan aturan perkalian dan hukum peluang total ke dalam diagram pohon berarah sehingga alur percobaan bertahap mudah diikuti dan diaudit.</p>
  <details>
  <summary><h3>A. Anatomi simpul, cabang, dan aturan pelabelan pohon</h3></summary>
  <p><strong>Catatan:</strong> Memahami kaidah standar menggambar pohon peluang dari akar hingga daun beserta label bobot tiap cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun diagram pohon peluang yang sah dengan label bobot yang benar pada setiap cabang.</p>
  <h4>Poin bahasan</h4><p>Akar sebagai awal percobaan; simpul cabang sebagai tahap antara; daun sebagai hasil akhir lengkap; aturan jumlah peluang cabang keluar dari setiap simpul sama dengan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon peluang (probability tree) adalah graf berarah tak bersiklus di mana cabang tingkat pertama diberi label P(B_i) dan cabang tingkat kedua diberi label P(A_j | B_i) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan gambar: (1) pastikan cabang keluar dari satu simpul membentuk partisi lokal sehingga jumlah labelnya tepat 1; (2) tuliskan nama peristiwa singkat di ujung tiap cabang; (3) cantumkan peluang lintasan di sebelah kanan daun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: koin adil (A 1/2, G 1/2) dilanjutkan dadu (prima 1/2, bukan prima 1/2) jika A, atau (genap 1/2, ganjil 1/2) jika G. Total 4 daun masing-masing berpeluang 1/4. Latihan: gambar struktur pohon untuk 2 cabang cuaca (cerah 0,7, hujan 0,3) dan 2 cabang keterlambatan (tepat, terlambat).</p>
  <h4>Batas Cakupan</h4><p>Pohon dibatasi pada maksimal 3 tahap dan 3 cabang per simpul agar tetap terbaca; masalah besar lebih tepat memakai matriks atau tabel.</p>
  <h4>Keterkaitan</h4><p>Visualisasi langsung dari aturan rantai Bab 3B dan partisi Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan peluang tanpa syarat P(A) pada cabang tingkat kedua alih-alih peluang bersyarat P(A|B_i).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung peluang lintasan dan menjumlahkan daun target</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip kali sepanjang cabang dan jumlah antar daun pada pohon dua atau tiga tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang satu urutan hasil tertentu sekaligus peluang peristiwa gabungan dari beberapa daun.</p>
  <h4>Poin bahasan</h4><p>Perkalian bobot dari akar ke daun sebagai penerapan aturan rantai; identifikasi semua daun yang memuat peristiwa target A; penjumlahan peluang daun target sebagai penerapan hukum peluang total.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang sebuah daun adalah peluang irisan seluruh peristiwa sepanjang lintasan dari akar menuju daun tersebut [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) kalikan angka pada cabang sepanjang setiap lintasan; (2) tandai daun yang memenuhi A; (3) jumlahkan peluang daun bertanda; (4) periksa jumlah seluruh daun tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jalur transportasi ke kantor memakai kereta (0,60; peluang terlambat 0,10) atau bus (0,40; peluang terlambat 0,25). Daun terlambat: kereta-terlambat = 0,06 dan bus-terlambat = 0,10. Total P(terlambat) = 0,06 + 0,10 = 0,16. Total 4 daun = 0,54 + 0,06 + 0,30 + 0,10 = 1,00. Latihan: hitung peluang tiba tepat waktu lewat dua cara (jumlah daun dan komplemen).</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan untuk menghitung probabilitas balik P(jalur | terlambat) secara formal (dibahas di Buku 05 Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menyatukan aturan perkalian Bab 3 dan hukum peluang total Bab 7 dalam satu alat kerja grafis.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan peluang sepanjang cabang alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>C. Pohon peluang tidak simetris dan percobaan berhenti dini</h3></summary>
  <p><strong>Catatan:</strong> Menangani pohon yang memiliki cabang berhenti lebih awal (stopping rule) seperti pertandingan terbaik dari tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan menghitung peluang pada pohon tak simetris di mana tidak semua lintasan memiliki panjang sama.</p>
  <h4>Poin bahasan</h4><p>Konsep simpul terminal lebih awal; aturan penghentian pada seri best-of-three atau undian berhenti saat menang; verifikasi jumlah daun terminal tetap sama dengan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon tak simetris terjadi ketika beberapa lintasan mencapai kondisi selesai pada tahap ke-k sementara lintasan lain masih berlanjut ke tahap ke-(k+1) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa kondisi berhenti di setiap simpul; (2) hentikan percabangan begitu syarat tercapai; (3) kalikan bobot sampai daun masing-masing; (4) jumlahkan peluang seluruh daun terminal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua tim bertanding best-of-three; tim A menang tiap gim dengan p = 0,60 (independen). Lintasan A menang: AA (0,36), ABA (0,144), BAA (0,144). Total P(A menang seri) = 0,36 + 0,288 = 0,648. Latihan: verifikasi peluang tim B menang (BB = 0,16; ABB = 0,096; BAB = 0,096; total = 0,352; jumlah = 1,000).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seri best-of-n umum berbasis binomial negatif (milik Buku 08).</p>
  <h4>Keterkaitan</h4><p>Memperluas pohon beraturan Bab 8A ke skenario kompetisi dan pengujian berurutan nyata.</p>
  <h4>Kesalahan umum</h4><p>Tetap bercabang setelah kondisi menang dua kali tercapai sehingga menghitung ganda lintasan yang seharusnya tidak terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Audit numerik pohon peluang tiga tahap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist pemeriksaan kesalahan pada pohon bercabang banyak sebelum hasil dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan dan mengoreksi kesalahan cabang, bobot yang tidak berjumlah 1, atau salah pengalian pada pohon 3 tahap.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan jumlah lokal di setiap simpul induk; pemeriksaan jumlah global di kolom daun; penggunaan pecahan rasional untuk mencegah kesalahan pembulatan berantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi pohon peluang menuntut jumlah lokal = 1 pada setiap simpul non-daun dan jumlah global = 1 pada seluruh himpunan daun [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist 3 titik: (1) setiap garpu berjumlah 1; (2) setiap daun = produk cabang induknya; (3) jumlah semua daun = 1 tanpa selisih selain pembulatan akhir ≤ 0,001.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pohon 3 tahap memiliki 8 daun dengan pecahan berpenyebut 120. Jika ditemukan jumlah pembilang 118, berarti ada cabang yang salah tulis (misalnya 3/5 tertulis 2/5 pada satu garpu bernilai total 4/5). Latihan: uji pohon dengan dua cabang tahap 1 (0,4 dan 0,7) lalu temukan galat jumlah lokalnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengaudit struktur dan aritmatika pohon, bukan validitas estimasi empiris parameter masukan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin verifikasi dari Bab 3E ke bentuk diagram pohon penuh.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya jumlah daun akhir tanpa memeriksa jumlah lokal di tiap simpul (galat saling meniadakan dapat lolos).</p>
  </details>
  <details>
  <summary><h3>E. Kapan menggunakan pohon peluang versus tabel kontingensi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keunggulan representasi pohon dan tabel untuk memilih alat yang paling jernih bagi tiap soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara tepat antara diagram pohon dan tabel kontingensi berdasarkan format data yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Keunggulan pohon pada proses berurutan dan peluang bersyarat; keunggulan tabel pada data silang frekuensi atau dua peubah kategorik; konversi satu arah dari pohon ke tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon mengutamakan alur syarat P(B_i) lalu P(A|B_i), sedangkan tabel mengutamakan peluang bersama P(A irisan B_i) dan total baris/kolom [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan: gunakan pohon jika soal memberikan peluang tahap demi tahap; gunakan tabel jika soal memberikan cacah/persentase populasi gabungan untuk dua ciri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data Bab 8B (kereta 0,60, terlambat 0,10; bus 0,40, terlambat 0,25) mudah dikonversi ke tabel 2x2 berpeluang bersama: (0,06, 0,54) di baris kereta dan (0,10, 0,30) di baris bus, dengan total kolom terlambat 0,16 dan tepat 0,84. Latihan: tentukan alat terbaik untuk masalah 3 tahap pengambilan bola tanpa pengembalian (pohon).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi dan pembacaan penuh tabel kontingensi dibahas tersendiri di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan transisi dari representasi grafis Bab 8 ke representasi tabular Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menggambar pohon 4x4 ketika data soal berupa tabel silang frekuensi sehingga memakan waktu dan rawan salah salin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengambilan tanpa pengembalian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji proses pencuplikan tanpa pengembalian dari populasi berhingga, menyoroti ketergantungan antarpenarikan, kesimetrian peluang posisi, dan perbandingannya dengan pendekatan pencacahan.</p>
  <details>
  <summary><h3>A. Pemodelan pengambilan dua bola tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang bersyarat dan irisan pada pengambilan dua objek dari satu wadah tanpa dikembalikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung peluang warna bola kedua diberikan warna bola pertama pada populasi kecil.</p>
  <h4>Poin bahasan</h4><p>Perubahan komposisi wadah setelah penarikan pertama; penulisan keempat lintasan bersyarat; bukti bahwa kedua penarikan saling bergantung negatif untuk warna sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam wadah berisi M bola merah dan B bola biru (N = M + B), pengambilan tanpa pengembalian menurunkan total bola menjadi N - 1 pada tahap kedua [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P(M2|M1) = (M-1)/(N-1), P(M2|B1) = M/(N-1), P(B2|M1) = B/(N-1), P(B2|B1) = (B-1)/(N-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: wadah berisi 7 merah dan 3 biru (N=10). P(M1)=7/10; P(M2|M1)=6/9=2/3; P(M1 irisan M2)=42/90=7/15. Karena 6/9 &lt; 7/10, kejadian M1 dan M2 berkorelasi negatif. Latihan: hitung P(B1 irisan B2) untuk wadah yang sama (6/90 = 1/15).</p>
  <h4>Batas Cakupan</h4><p>Untuk tiga atau lebih objek menggunakan aturan rantai umum di Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Aplikasi utama aturan perkalian Bab 3D dan konsep ketergantungan negatif Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Tetap menggunakan penyebut N = 10 pada penarikan kedua seolah bola dikembalikan.</p>
  </details>
  <details>
  <summary><h3>B. Tiga atau lebih penarikan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang lintasan panjang pada pengambilan berurutan tanpa pengembalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang urutan spesifik maupun jumlah warna tertentu pada pengambilan 3 atau 4 objek.</p>
  <h4>Poin bahasan</h4><p>Penurunan bertahap pembilang dan penyebut; penjumlahan lintasan yang memiliki komposisi warna sama; verifikasi terhadap rumus kombinatorial.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang urutan berpanjang k dari N objek dengan M sukses dan r sukses pada urutan tertentu adalah hasil kali pembilang turun (M)_r (N-M)_{k-r} dibagi (N)_k [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tuliskan rasio tiap tahap; (2) kalikan semua rasio untuk satu urutan spesifik; (3) bila urutan bebas, kalikan dengan C(k, r) karena setiap urutan memiliki nilai produk sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 12 bola (5 merah, 7 putih), diambil 3 tanpa pengembalian. Peluang tepat 2 merah: setiap urutan (MMP, MPM, PMM) berpeluang (5 x 4 x 7)/(12 x 11 x 10) = 140/1320 = 7/66. Karena ada 3 urutan, total = 21/66 = 7/22. Latihan: cek dengan C(5,2)C(7,1)/C(12,3) (70/220 = 7/22).</p>
  <h4>Batas Cakupan</h4><p>Distribusi hipergeometrik formal sebagai variabel acak diskrit berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 9A dan membuktikan konsistensi dengan pencacahan kombinasi Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa urutan MPM memiliki peluang berbeda dari MMP pada pengambilan tanpa pengembalian.</p>
  </details>
  <details>
  <summary><h3>C. Teorema kesimetrian peluang marginal tiap posisi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tanpa melihat hasil sebelumnya, peluang sukses pada penarikan ke-k sama dengan penarikan ke-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan memanfaatkan fakta bahwa P(M_k) = M/N untuk setiap k = 1, ..., N.</p>
  <h4>Poin bahasan</h4><p>Pembuktian aljabar lewat hukum peluang total untuk k = 2; intuisi simetri permutasi (exchangeability); manfaat praktis menjawab soal posisi tertentu tanpa menggambar pohon besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengambilan tanpa pengembalian yang adil, urutan hasil bersifat dapat ditukar (exchangeable): peluang marginal di posisi mana pun identik dengan posisi pertama [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti untuk k = 2: P(M2) = P(M1)P(M2|M1) + P(B1)P(M2|B1) = (M/N)((M-1)/(N-1)) + (B/N)(M/(N-1)) = M(M-1+B)/(N(N-1)) = M(N-1)/(N(N-1)) = M/N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 52 kartu standar, diambil 5 kartu berturut-turut tanpa pengembalian. Tanpa melihat 4 kartu pertama, peluang kartu ke-5 adalah As tepat 4/52 = 1/13. Latihan: buktikan P(B2) = B/N untuk wadah 7 merah dan 3 biru.</p>
  <h4>Batas Cakupan</h4><p>Kesimetrian ini hanya berlaku untuk peluang marginal (tanpa informasi posisi lain); begitu M1 diketahui, P(M2|M1) ≠ M/N.</p>
  <h4>Keterkaitan</h4><p>Memakai hukum peluang total Bab 7B untuk menghasilkan hasil elegan pada model Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa karena bola pertama tidak dikembalikan, peluang marginal bola kedua pasti lebih kecil dari M/N.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan cara aturan rantai versus kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi penggunaan aturan rantai bersyarat dibandingkan rasio kombinasi pada soal pengambilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih metode tercepat antara perkalian berurutan dan kombinasi tanpa pengembalian sesuai bentuk pertanyaan.</p>
  <h4>Poin bahasan</h4><p>Kasus urutan diperhatikan (lebih cepat aturan rantai); kasus hanya jumlah sukses yang diperhatikan (lebih cepat kombinasi); pengecekan hasil silang untuk verifikasi mandiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengambilan tanpa pengembalian k objek dari N, ruang sampel tak terurut berukuran C(N,k), sedangkan ruang sampel terurut berukuran P(N,k) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pilih: gunakan perkalian berurutan bila k ≤ 3 atau soal menanyakan urutan khusus; gunakan kombinasi bila k besar dan urutan tidak relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang mengambil 4 kartu hati dari 52 kartu paling ringkas dengan C(13,4)/C(52,4) = 715/270725 = 11/4165. Cek aturan rantai: (13/52)(12/51)(11/50)(10/49) = 17160/6497400 = 11/4165. Latihan: tentukan cara tercepat untuk peluang 2 as berurutan di awal (aturan rantai: 4/52 x 3/51).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik stars and bars atau permutasi melingkar (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Buku 02 dan Buku 04 dalam satu strategi hitung fleksibel.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan pembilang terurut dengan penyebut tak terurut, misalnya P(5,2)/C(12,2).</p>
  </details>
  <details>
  <summary><h3>E. Model guci Polya sebagai perluasan pengambilan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan secara singkat pengambilan yang mengembalikan bola beserta tambahan c bola sewarna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana perubahan aturan pengembalian menghasilkan ketergantungan positif antarpenarikan.</p>
  <h4>Poin bahasan</h4><p>Aturan guci Polya: tambah c bola sewarna setelah tiap penarikan; perbandingan ketergantungan guci Polya (positif) vs tanpa pengembalian (negatif); verifikasi sifat kesimetrian marginal P(M2) = M/N tetap berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada guci Polya awal (M merah, B biru, N = M+B), setelah bola terambil dikembalikan bersama c ≥ 1 bola sewarna sehingga total bola naik menjadi N + c [S2][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P(M2|M1) = (M+c)/(N+c) dan P(M2|B1) = M/(N+c). Hukum total memberi P(M2) = M/N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: guci berisi 2 merah dan 2 biru (N=4), dengan tambahan c = 2 bola sewarna. Maka P(M1)=1/2, P(M2|M1)=4/6=2/3 &gt; 1/2 (korelasi positif). Namun secara marginal P(M2) = (1/2)(2/3) + (1/2)(2/6) = 1/3 + 1/6 = 1/2. Latihan: hitung P(M1 irisan M2) untuk c = 1 (2/4 x 3/5 = 3/10).</p>
  <h4>Batas Cakupan</h4><p>Hanya memperkenalkan dua tahap untuk memperjelas spektrum ketergantungan; teori martingale Polya ada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9A (tanpa pengembalian, c=-1) dengan Bab 10 (dengan pengembalian, c=0).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena P(M2|M1) naik, maka peluang marginal P(M2) juga ikut naik; tetap tepat M/N.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengambilan dengan pengembalian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji proses pencuplikan dengan pengembalian yang mempertahankan komposisi populasi konstan, menghasilkan saling bebas antarpenarikan, serta membandingkannya secara kuantitatif dengan tanpa pengembalian.</p>
  <details>
  <summary><h3>A. Stabilitas peluang dan independensi antarpenarikan</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa pengembalian objek disertai pengocokan ulang membuat setiap penarikan saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan P(M2|M1) = P(M2) = M/N dan menghitung peluang urutan dengan pangkat sederhana.</p>
  <h4>Poin bahasan</h4><p>Syarat pengembalian diikuti pengocokan merata; independensi bersama n penarikan; bentuk pangkat p^r (1-p)^{k-r} untuk urutan spesifik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan pengembalian acak pada populasi berhingga (M sukses dari N total), tiap penarikan memiliki peluang sukses konstan p = M/N dan bebas dari hasil sebelumnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: peluang satu urutan berisi r sukses dan k-r gagal adalah p^r (1 - p)^{k-r}. Peluang total tepat r sukses dari k penarikan adalah C(k,r) p^r (1-p)^{k-r}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 10 bola (7 merah, 3 biru), diambil 3 kali dengan pengembalian. Peluang ketiganya merah adalah (0,7)^3 = 0,343. Peluang urutan merah-biru-merah adalah (0,7)(0,3)(0,7) = 0,147. Latihan: hitung peluang tepat 2 merah dalam 3 penarikan tersebut (3 x 0,147 = 0,441).</p>
  <h4>Batas Cakupan</h4><p>Sifat formal distribusi binomial (rataan, ragam, MGF) dibahas lengkap di Buku 07 (Rumpun 02 Variabel Acak Diskrit).</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap Bab 9A–9B dan ilustrasi praktis kebebasan bersama Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai formula dengan pengembalian ketika soal menyebutkan objek diambil sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan kuantitatif dengan dan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih peluang antara kedua skema pada populasi kecil untuk melihat besarnya efek koreksi berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan kedua nilai peluang dan menunjukkan mengapa selisihnya membesar saat rasio sampel k/N besar.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan P(semua merah) pada wadah N=10, 50, dan 500; selisih absolut dan relatif; kondisi saat kedua skema hampir identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan nilai diukur lewat selisih delta = P_dengan - P_tanpa atau rasio R = P_tanpa / P_dengan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung p = M/N, lalu bandingkan p^k dengan hasil kali berurutan (M)_k / (N)_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ambil 2 bola merah dari proporsi merah 60% (M/N = 0,6). Dengan pengembalian: 0,60^2 = 0,360. Tanpa pengembalian: untuk N=10 adalah (6/10)(5/9)=0,333 (selisih 0,027); untuk N=50 adalah (30/50)(29/49)=0,355 (selisih 0,005); untuk N=500 adalah (300/500)(299/499)=0,3595 (selisih 0,0005). Latihan: hitung rasio untuk k=3 pada N=10 dengan M=6 (0,1667 vs 0,2160).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi populasi berhingga untuk variansi sampel (cakupan Statistika).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dan Bab 10 menjadi keputusan pemodelan yang terukur.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua skema selalu memberikan nilai sangat dekat meski populasi hanya berisi 10 objek.</p>
  </details>
  <details>
  <summary><h3>C. Aturan pendekatan populasi besar (rasio k/N kecil)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan praktis n/N ≤ 0,05 untuk mengaproksimasi pengambilan tanpa pengembalian dengan model independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai kapan aproksimasi independen cukup akurat dalam batas galat praktis.</p>
  <h4>Poin bahasan</h4><p>Konsep fraksi pencuplikan f = k/N; aturan jempol 5% (k ≤ 0,05 N); trade-off kemudahan hitung versus akurasi; keterbatasan jika M sangat kecil (misalnya hanya 1 atau 2 barang cacat).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila ukuran sampel k jauh lebih kecil dari ukuran populasi N (umumnya k/N ≤ 0,05) dan jumlah sukses M cukup besar, ketergantungan antarpenarikan menjadi dapat diabaikan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kelayakan [S2]: (1) hitung f = k/N; (2) periksa f ≤ 0,05; (3) periksa juga k jauh lebih kecil dari M dan N-M agar tidak ada pembilang mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah gudang berisi N = 2.000 lampu dengan 5% cacat (100 lampu). Diambil k = 20 lampu tanpa pengembalian (f = 20/2000 = 0,01 ≤ 0,05). Aproksimasi independen memberi P(semua baik) = (0,95)^20 ≈ 0,3585, sedangkan nilai eksak tanpa pengembalian ≈ 0,3569 (selisih hanya 0,0016). Latihan: periksa apakah aproksimasi aman untuk N = 100, k = 15 (tidak aman, f = 0,15).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Poisson untuk peluang sangat kecil dibahas terpisah di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memberi alasan matematis atas asumsi independensi sampel di banyak soal praktis.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa k/N ≤ 0,05 tanpa memeriksa nilai M; jika M = 1 dan k = 5 pada N = 1000, peluang 2 sukses eksaknya 0 bukan aproksimasi positif.</p>
  </details>
  <details>
  <summary><h3>D. Pengembalian pada percobaan ulang independen (p dadu dan koin)</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi ide pengembalian ke perangkat fisik seperti dadu, koin, dan generator angka acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan model pengembalian untuk menghitung peluang minimal satu keberhasilan dan kejadian berurutan pada perangkat acak.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan memori pada koin dan dadu adil; perhitungan 'minimal satu' via komplemen; contoh penolakan kekeliruan penjudi (gambler's fallacy).</p>
  <h4>Definisi &amp; notasi</h4><p>Percobaan acak berulang tanpa pengaruh mekanis antarpercobaan secara matematis identik dengan pengambilan dengan pengembalian [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Peluang minimal satu sukses dalam k percobaan independen: P(≥1 sukses) = 1 - (1 - p)^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah 5 kali lemparan koin berturut-turut keluar Angka, peluang lemparan ke-6 keluar Gambar tetap tepat 1/2 (bukan lebih besar). Peluang minimal satu kali keluar mata 6 dalam 4 lemparan dadu adil adalah 1 - (5/6)^4 = 1 - 625/1296 = 671/1296 ≈ 0,5177. Latihan: berapa minimum lemparan dadu agar peluang minimal satu mata 6 melebihi 0,50 (jawaban: 4 lemparan).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan mendalam kekeliruan penjudi sebagai bias kognitif dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10A dengan aplikasi langsung ke masalah klasik peluang.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang 4 lemparan mendapat minimal satu mata 6 sebagai 4 x (1/6) = 2/3 karena menjumlahkan peristiwa yang tidak saling lepas.</p>
  </details>
  <details>
  <summary><h3>E. Jejak peluang kondisional saat komposisi guci tidak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Mengamati sekilas mengapa pengembalian pada parameter acak justru memunculkan ketergantungan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa independensi antarpenarikan membutuhkan nilai p = M/N yang pasti diketahui.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara p diketahui (bebas) versus p acak (bebas bersyarat namun tak bebas marginal); contoh satu koin diambil acak dari dua kotak (adil vs bias); penghubung ke penalaran informasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila pengamatan dilakukan dengan pengembalian tetapi peluang sukses p bergantung pada kondisi tersembunyi C, hasil penarikan menjadi bebas bersyarat terhadap C namun saling bergantung secara marginal [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dengan hukum peluang total: P(H1 irisan H2) = jumlah P(C_i) p_i^2, sedangkan P(H1) = jumlah P(C_i) p_i. Karena E[p^2] ≥ (E[p])^2, diperoleh P(H1 irisan H2) ≥ P(H1)P(H2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah koin dipilih acak dari kotak berisi koin adil (p=0,5) dan koin bermata dua angka (p=1,0). Secara marginal P(H1) = 0,5(0,5) + 0,5(1,0) = 0,75. P(H1 irisan H2) = 0,5(0,25) + 0,5(1,0) = 0,625. Karena 0,625 &gt; 0,75^2 = 0,5625, kedua lemparan berkorelasi positif. Latihan: hitung P(H2|H1) = 0,625/0,75 = 5/6.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pengayaan batas konsep independensi; inferensi Bayes mengenai jenis koin yang terpilih diserahkan ke Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kembali Bab 4D (kebebasan bersyarat) dan Bab 10A dalam satu contoh klasik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengembalian atau pelemparan ulang selalu menjamin independensi marginal meski identitas koinnya belum diketahui.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel kontingensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoperasionalkan tabel silang dua arah untuk menghitung peluang marginal, peluang bersama, peluang bersyarat baris/kolom, serta melakukan uji independensi aritmatika dari data nyata.</p>
  <details>
  <summary><h3>A. Struktur tabel kontingensi frekuensi dan peluang bersama</h3></summary>
  <p><strong>Catatan:</strong> Menyusun baris, kolom, sel isi, total marginal, serta total keseluruhan pada tabel 2x2 dan r x c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan mengubah tabel frekuensi silang menjadi tabel peluang bersama dengan total tepat 1.</p>
  <h4>Poin bahasan</h4><p>Pemisahan sel dalam (irisan) dan tepi (marginal); pembagian seluruh sel dengan grand total N; verifikasi jumlah baris dan kolom; konsistensi penjumlahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel kontingensi dua arah menyajikan distribusi bersama dari dua klasifikasi peristiwa {A_1, ..., A_r} dan {B_1, ..., B_c} dengan jumlah sel N = jumlah n_{ij} [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke peluang: p_{ij} = n_{ij} / N, peluang marginal baris p_{i.} = n_{i.} / N, peluang marginal kolom p_{.j} = n_{.j} / N. Syarat jumlah p_{ij} = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (N = 200 karyawan): Divisi Teknis (Lulus pelatihan 72, Tidak 18, total 90); Divisi Operasional (Lulus 68, Tidak 42, total 110). Total kolom: Lulus 140, Tidak 60. Tabel peluang bersama: Teknis-Lulus 0,36, Teknis-Tidak 0,09, Ops-Lulus 0,34, Ops-Tidak 0,21. Latihan: pastikan jumlah keempat sel peluang = 1,00 dan marginal kolom = (0,70, 0,30).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian chi-kuadrat statistik untuk signifikansi sampel (cakupan Statistika).</p>
  <h4>Keterkaitan</h4><p>Memperluas interpretasi frekuentis Bab 1D ke bentuk matriks silang rapi.</p>
  <h4>Kesalahan umum</h4><p>Membagi sel hanya dengan total baris saat tujuan sebenarnya adalah membuat tabel peluang bersama.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung peluang bersyarat baris versus bersyarat kolom</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pembagi total baris dan pembagi total kolom ketika membaca peluang bersyarat dari tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan P(A_i | B_j) dan P(B_j | A_i) secara akurat tanpa tertukar penyebut.</p>
  <h4>Poin bahasan</h4><p>Peluang bersyarat baris: tiap sel dibagi total baris n_{i.}; peluang bersyarat kolom: tiap sel dibagi total kolom n_{.j}; sifat setiap baris bersyarat berjumlah 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari tabel kontingensi, P(B_j | A_i) = n_{ij} / n_{i.} dan P(A_i | B_j) = n_{ij} / n_{.j} selama penyebut positif [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyebut: peristiwa di kanan garis tegak (syarat) menentukan apakah kita memakai total baris atau total kolom sebagai pembagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (data Bab 11A): P(Lulus | Teknis) = 72/90 = 0,80 (pembagi total baris Teknis). Sebaliknya P(Teknis | Lulus) = 72/140 ≈ 0,5143 (pembagi total kolom Lulus). Latihan: hitung P(Tidak lulus | Operasional) = 42/110 ≈ 0,3818 dan P(Operasional | Tidak lulus) = 42/60 = 0,70.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kedua arah bersyarat ini hanya deskriptif pada tabel diketahui, belum menggunakan istilah prior/posterior Bayes (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin arah notasi Bab 1C pada data tabular Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Selalu menggunakan total baris sebagai penyebut meski pertanyaan mengkondisikan pada kategori kolom.</p>
  </details>
  <details>
  <summary><h3>C. Melengkapi sel hilang dari sebagian peluang marginal dan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan teka-teki rekonstruksi tabel 2x2 ketika hanya sebagian angka yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi seluruh isi tabel kontingensi menggunakan hubungan aditif dan aturan perkalian.</p>
  <h4>Poin bahasan</h4><p>Penggunaan P(A irisan B) = P(B)P(A|B) untuk mengisi satu sel inti; pengurangan dari marginal baris/kolom untuk mengisi sisa sel; verifikasi kelengkapan nonnegatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 2x2 memiliki 3 derajat kebebasan probabilistik: tiga angka yang saling bebas secara informasi cukup untuk menentukan seluruh isi tabel [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur rekonstruksi: (1) tempatkan nilai yang diketahui pada tabel kosong 2x2; (2) ubah peluang bersyarat ke irisan memakai aturan perkalian; (3) lengkapi sel lain lewat selisih terhadap total baris, kolom, dan 1; (4) periksa seluruh sel ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui P(A) = 0,40, P(B) = 0,50, dan P(A|B) = 0,60. Maka P(A irisan B) = 0,50 x 0,60 = 0,30. Diperoleh P(A irisan B^c) = 0,40 - 0,30 = 0,10; P(A^c irisan B) = 0,50 - 0,30 = 0,20; dan P(A^c irisan B^c) = 0,60 - 0,20 = 0,40. Cek jumlah: 0,30 + 0,10 + 0,20 + 0,40 = 1,00. Latihan: cari P(B|A) = 0,30/0,40 = 0,75.</p>
  <h4>Batas Cakupan</h4><p>Rekonstruksi dilakukan pada tabel eksak; data survei yang tak konsisten akan menghasilkan sel negatif dan harus ditolak.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan definisi Bab 2A, aturan perkalian Bab 3A, dan tabel Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai P(A) + P(B) + P(A|B) sudah mencukupi tanpa mengalikan P(A|B) dengan P(B) terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Uji kebebasan dan arah ketergantungan langsung pada tabel</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah setiap sel memenuhi p_{ij} = p_{i.} p_{.j} atau apakah proporsi bersyarat antarbaris seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah klasifikasi baris dan kolom saling bebas atau berkorelasi positif/negatif dari satu tabel kontingensi.</p>
  <h4>Poin bahasan</h4><p>Metode ekspektasi sel E_{ij} = (n_{i.} n_{.j})/N; metode perbandingan proporsi bersyarat antarbaris; penentuan tanda deviasi (n_{ij} - E_{ij}) pada tabel 2x2.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua klasifikasi pada tabel kontingensi saling bebas secara tepat jika dan hanya jika n_{ij} = (n_{i.} n_{.j}) / N untuk semua sel (i, j) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) hitung E_{ij} = (total baris i x total kolom j) / N; (2) bandingkan n_{ij} dengan E_{ij}; (3) bila semua sel cocok maka bebas; pada 2x2, n_{11} &gt; E_{11} berarti korelasi positif antara A_1 dan B_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (data Bab 11A, N=200): untuk sel Teknis-Lulus, E_{11} = (90 x 140)/200 = 63. Nilai aktual n_{11} = 72 &gt; 63 (selisih +9), sehingga Teknis berkorelasi positif dengan kelulusan pelatihan (80% vs 61,8% di Operasional). Latihan: hitung E_{12}, E_{21}, E_{22} dan pastikan selisihnya masing-masing -9, -9, +9.</p>
  <h4>Batas Cakupan</h4><p>Bukan uji statistik chi-kuadrat untuk inferensi populasi; di sini menguji kebebasan matematis exact pada distribusi tabel.</p>
  <h4>Keterkaitan</h4><p>Menerapkan definisi Bab 4A dan Bab 6A dalam format tabel kerja dua dimensi.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan frekuensi mentah 72 vs 68 secara langsung lalu menyimpulkan lulusan Teknis lebih banyak tanpa menormalisasi terhadap ukuran total divisi (90 vs 110).</p>
  </details>
  <details>
  <summary><h3>E. Tabel kontingensi tiga dimensi sederhana (kondisi terpisah)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan penyajian dua tabel 2x2 yang dipisahkan menurut satu variabel ketiga C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan peluang bersyarat di dalam setiap lapisan C serta menghitung tabel gabungan marginalnya.</p>
  <h4>Poin bahasan</h4><p>Konsep lapisan tabel (strata) menurut C dan C^c; penjumlahan sel seletak antar lapisan untuk membentuk tabel gabungan; kewaspadaan terhadap perubahan ukuran lapisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 2x2 berlapis menampilkan distribusi bersama A dan B secara terpisah di dalam setiap nilai peristiwa pengkondisi C_k [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur agregasi: n_{ij}^{total} = n_{ij}^{(C)} + n_{ij}^{(C^c)}. Jangan pernah merata-ratakan persentase bersyarat antar lapisan secara langsung tanpa pembobotan ukuran n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada shift pagi (C, 100 unit), mesin X menghasilkan 40 unit (4 cacat, 10%), mesin Y 60 unit (12 cacat, 20%). Pada shift malam (C^c, 100 unit), mesin X menghasilkan 60 unit (18 cacat, 30%), mesin Y 40 unit (16 cacat, 40%). Total gabungan: X = 22/100 (22%), Y = 28/100 (28%). Latihan: verifikasi total cacat gabungan = 50/200 (25%).</p>
  <h4>Batas Cakupan</h4><p>Fenomena pembalikan arah peringkat (Simpson's paradox) yang dapat terjadi saat bobot sangat timpang dibahas tuntas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hukum peluang total bersyarat Bab 7C dengan format data nyata Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai persentase bersyarat dari kedua lapisan lalu membaginya dua ketika ukuran produksi mesin berbeda antar shift.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum peluang bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menginventarisasi jebakan klasik dalam perhitungan peluang bersyarat, aturan perkalian, dan pembacaan total, lengkap dengan prosedur diagnosis dan perbaikannya.</p>
  <details>
  <summary><h3>A. Kesalahan menukar arah syarat (transposed conditional)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kekeliruan menyamakan P(A|B) dengan P(B|A) pada soal tes, survei, dan pernyataan hukum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kesalahan pembalikan arah syarat dan menjelaskan besarnya perbedaan numerik keduanya.</p>
  <h4>Poin bahasan</h4><p>Kaitan eksak P(A|B)/P(B|A) = P(A)/P(B); contoh perbedaan drastis ketika P(A) sangat kecil dibanding P(B); jebakan bahasa sehari-hari 'peluang jika'.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekeliruan syarat terbalik (prosecutor's fallacy / transposed conditional) terjadi ketika P(B|A) diperlakukan seolah sama dengan P(A|B) [S2][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pembanding: P(A|B) = P(B|A) x [P(A) / P(B)]. Keduanya hanya sama bila P(A) = P(B) atau keduanya nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data kota, jika hari ini banjir besar (A, P = 0,02), peluang hujan deras (B, P = 0,20) adalah P(B|A) = 0,90. Namun peluang banjir jika hujan deras adalah P(A|B) = 0,90 x (0,02/0,20) = 0,09, hanya sepersepuluh dari P(B|A). Latihan: jika P(A)=0,10, P(B)=0,50, P(B|A)=0,80, hitung P(A|B) (0,16).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi inferensi medis menyeluruh dan istilah prior/posterior diserahkan ke Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 1C dan Bab 11B dengan analisis kuantitatif rasio P(A)/P(B).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan P(A|B) ≈ P(B|A) hanya karena kalimat kedua peristiwa terdengar serupa.</p>
  </details>
  <details>
  <summary><h3>B. Mengalikan peristiwa tak bebas seolah saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi galat memakai P(A)P(B) pada peristiwa yang sebenarnya berkorelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan asumsi bebas dilanggar dan menghitung besarnya galat relatif yang ditimbulkan.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik kegagalan komponen akibat satu sumber listrik bersama; contoh pencuplikan tanpa pengembalian; perbandingan nilai salah P(A)P(B) dengan nilai benar P(A)P(B|A).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat perkalian independen muncul saat D(A,B) ≠ 0 tetapi analis menghitung irisan sebagai P(A)P(B) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat absolut: |P(A)P(B) - P(A irisan B)| = |D(A,B)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua server cadangan di gedung sama masing-masing punya peluang padam 0,01. Jika diasumsikan bebas, peluang keduanya padam tampak 0,0001. Namun karena bergantung pada satu gardu listrik (peluang gardu padam 0,008), peluang padam bersama minimal 0,008, yaitu lebih dari 80 kali lipat perkiraan keliru. Latihan: bandingkan hasil salah dan benar pada 2 kartu As tanpa pengembalian (1/169 vs 1/221).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan korelasi kegagalan sistem kompleks dibahas di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A, Bab 5E, dan Bab 6A ke audit kelayakan asumsi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan label 'dua mesin terpisah' sebagai bukti otomatis bahwa kegagalan keduanya saling bebas.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan membaca total dan pembagi pada hukum total</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kekeliruan saat menjumlahkan peluang bersyarat langsung atau memakai penyebut salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendiagnosis hasil yang melampaui 1 atau melenceng dari rata-rata berbobot akibat salah menggunakan total.</p>
  <h4>Poin bahasan</h4><p>Kesalahan menjumlahkan P(A|B1) + P(A|B2) tanpa bobot P(B_i); kesalahan membagi n(A irisan B) dengan N bukan n(B); kesalahan melupakan satu anggota partisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap peluang bersyarat P(A|B_i) diukur dalam semesta lokal B_i yang berbeda, sehingga penjumlahan langsung tanpa bobot tidak memiliki arti probabilistik [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran cepat: pastikan P(A) terletak di selang [min P(A|B_i), max P(A|B_i)] dan pastikan jumlah bobot P(B_i) tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua cabang toko memiliki tingkat retur 0,08 (cabang A, 80% penjualan) dan 0,04 (cabang B, 20% penjualan). Kesalahan 1: 0,08 + 0,04 = 0,12 (salah, di luar [0,04, 0,08]). Kesalahan 2: rata-rata polos (0,08 + 0,04)/2 = 0,06 (salah bobot). Nilai benar: 0,80(0,08) + 0,20(0,04) = 0,072. Latihan: temukan galat jika porsi cabang B tercatat 0,30 sehingga total bobot 1,10.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan perhitungan ke depan (peluang total), bukan kesalahan base-rate neglect pada Bayes (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menjadi audit praktis terhadap rumus hukum peluang total Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai P(A|B_i) tanpa memeriksa apakah hasilnya masih mungkin berada di antara nilai terkecil dan terbesar.</p>
  </details>
  <details>
  <summary><h3>D. Mencampuradukkan peluang irisan dengan peluang bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kalimat 'A dan B terjadi' dari 'A terjadi diketahui B terjadi'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki salah tafsir antara P(A irisan B) dan P(A|B) dalam soal cerita multi-tahap.</p>
  <h4>Poin bahasan</h4><p>Perbedaan gramatikal 'dan' versus 'jika/diketahui'; hubungan rasio P(A|B) ≥ P(A irisan B) selalu berlaku karena 0 &lt; P(B) ≤ 1; contoh nyata dari tabel persentase.</p>
  <h4>Definisi &amp; notasi</h4><p>Selama 0 &lt; P(B) ≤ 1, selalu berlaku pertidaksamaan P(A irisan B) ≤ P(A|B), dengan kesamaan hanya bila P(B) = 1 atau P(A irisan B) = 0 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat [S1]: P(A irisan B) = P(A|B) x P(B). Jika hasil hitungan bersyarat Anda lebih kecil dari peluang irisan yang diberikan, pasti terjadi kekeliruan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam laporan mutu tertulis '12% barang berasal dari mesin A dan cacat' (P(A irisan C) = 0,12), serta '40% barang berasal dari mesin A' (P(A) = 0,40). Peluang cacat bila diketahui dari mesin A adalah P(C|A) = 0,12/0,40 = 0,30 (bukan 0,12). Latihan: cek apakah mungkin P(A irisan B) = 0,35 sedangkan P(A|B) = 0,25 (tidak mungkin).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pertidaksamaan Bonferroni lanjutan (Buku 01 dan Buku 03).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembedaan awal Bab 1B dan Bab 11B dengan uji pertidaksamaan sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menyalin angka persen sel dalam tabel langsung sebagai jawaban peluang bersyarat.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur empat langkah koreksi mandiri perhitungan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kebiasaan audit kerja untuk menemukan dan memperbaiki keempat galat utama di atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki alur periksa mandiri yang konsisten sebelum menuliskan jawaban akhir setiap soal peluang bersyarat.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: tulis notasi target; Langkah 2: periksa apakah syarat B menjadi penyebut; Langkah 3: periksa asumsi bebas atau ketergantungan; Langkah 4: uji batas [0,1] dan rata-rata berbobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa empat langkah adalah prosedur kendali mutu internal untuk mencegah galat struktural dalam perhitungan peluang [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: (1) notasi P(A|B) cocok redaksi soal? (2) penyebut = P(B) &gt; 0? (3) perkalian memakai syarat bila tak bebas? (4) nilai akhir berada di rentang logis dan jumlah cabang = 1?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh koreksi: seorang siswa menghitung peluang dua kartu bergambar berturut-turut tanpa pengembalian sebagai (12/52)^2 ≈ 0,0533. Dengan langkah 3 terdeteksi bahwa pengambilan tanpa pengembalian tidak bebas, lalu diperbaiki menjadi (12/52)(11/51) = 11/221 ≈ 0,0498. Latihan: gunakan checklist 4 langkah untuk mengaudit jawaban P(hujan | berawan) = 0,15 jika P(hujan irisan berawan) = 0,20 (gagal langkah 4).</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa konsistensi model dan perhitungan, bukan keandalan pengumpulan data lapangan.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok bab teori (Bab 1–12) sebelum masuk ke kelompok bab latihan dan aplikasi (Bab 13–18).</p>
  <h4>Kesalahan umum</h4><p>Langsung percaya pada angka keluaran kalkulator tanpa menjalankan uji batas kewajaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan bersyarat dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rangkaian soal terarah bertema kartu, bola berwarna, dadu, dan campuran dengan kunci langkah kerja lengkap untuk memantapkan definisi, aturan perkalian, dan uji kebebasan.</p>
  <details>
  <summary><h3>A. Latihan peluang bersyarat pada dek 52 kartu standar</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyempitan ruang sampel dan pencacahan pada kombinasi warna, lambang, dan peringkat kartu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan soal bersyarat satu dan dua kartu tanpa pengembalian secara tepat.</p>
  <h4>Poin bahasan</h4><p>Identifikasi ukuran subruang (26 warna, 13 lambang, 12 kartu wajah, 4 per peringkat); irisan kartu bergambar dan lambang; dua kartu berurutan tanpa pengembalian.</p>
  <h4>Definisi &amp; notasi</h4><p>Dek standar berisi 52 kartu: 2 warna (merah, hitam masing-masing 26), 4 lambang (hati, wajik, sekop, keriting masing-masing 13), 12 kartu wajah (J, Q, K tiap lambang), dan 4 kartu As [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan P(A|B) = n(A irisan B)/n(B) untuk satu kartu dan aturan rantai Bab 3B untuk pengambilan dua kartu berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: (1) satu kartu terambil adalah kartu hitam, peluangnya merupakan Queen (2/26 = 1/13); (2) satu kartu adalah kartu wajah, peluangnya hati (3/12 = 1/4); (3) dua kartu diambil tanpa pengembalian, peluang kartu kedua As jika pertama As (3/51 = 1/17). Latihan mandiri: peluang kartu merah diberikan bukan kartu wajah (20/40 = 1/2).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup peluang tangan poker 5 kartu kompleks yang mengandalkan kombinatorika berat (Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan Bab 2A dan Bab 9A pada konteks kartu yang sudah dikenalkan ruang sampelnya di Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kartu As sebagai kartu wajah sehingga menulis jumlah kartu wajah menjadi 16 alih-alih 12.</p>
  </details>
  <details>
  <summary><h3>B. Latihan bola berwarna dengan dan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Mengkontraskan perhitungan warna bola berurutan pada dua skema pencuplikan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rasio yang tepat antara komposisi tetap dan komposisi menyusut pada tiap soal.</p>
  <h4>Poin bahasan</h4><p>Pengambilan 2 dan 3 bola; peluang warna sama; peluang warna berbeda; peluang bersyarat posisi kedua diberikan posisi pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi M_i, B_i, H_i menyatakan warna merah, biru, hijau yang terambil pada tarikan ke-i [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa pengembalian: kurangi total N sebesar 1 tiap langkah; dengan pengembalian: pertahankan N dan pembilang tetap konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: kotak berisi 4 merah, 5 biru, 3 hijau (N = 12). Diambil 2 bola tanpa pengembalian: P(merah lalu hijau) = (4/12)(3/11) = 1/11; P(keduanya warna sama) = (4x3 + 5x4 + 3x2)/(12x11) = 38/132 = 19/66. Dengan pengembalian: P(keduanya warna sama) = (16+25+9)/144 = 50/144 = 25/72. Latihan: hitung P(bola ke-2 biru | bola ke-1 merah) pada kedua skema (5/11 dan 5/12).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu wadah; soal pemindahan antar dua kotak dibahas di Bab 14B.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 9 dan Bab 10 dalam satu set latihan pembanding.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan semua tiga warna saat menghitung peluang keduanya warna sama.</p>
  </details>
  <details>
  <summary><h3>C. Latihan uji kebebasan dan klasifikasi lepas pada dadu</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengujian numerik P(A irisan B) = P(A)P(B) dan identifikasi arah ketergantungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji status bebas, lepas, positif, atau negatif dari berbagai pasangan peristiwa pada satu dan dua dadu.</p>
  <h4>Poin bahasan</h4><p>Pendaftaran himpunan peristiwa pada dadu 1 dan dadu 2; pengujian eksak dengan pecahan; perhitungan nilai D(A,B) = P(A irisan B) - P(A)P(B).</p>
  <h4>Definisi &amp; notasi</h4><p>Status bebas diuji dengan membandingkan pecahan eksak tanpa pembulatan agar terhindar dari galat semu [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tulis A, B, A irisan B; hitung P(A), P(B), P(A irisan B) dengan penyebut 36 (untuk dua dadu); bandingkan P(A irisan B) dengan P(A)P(B).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh (dua dadu adil): A = {d1 genap} (18/36=1/2), B = {jumlah = 7} (6/36=1/6), C = {jumlah ≥ 10} (6/36=1/6). Cek A dan B: A irisan B = {(2,5),(4,3),(6,1)}, P = 3/36 = 1/12 = (1/2)(1/6) -&gt; bebas! Cek A dan C: A irisan C = {(4,6),(6,4),(6,5),(6,6)}, P = 4/36 = 1/9 &gt; 1/12 -&gt; korelasi positif (D = +1/36). Latihan: uji B dan C (saling lepas, korelasi negatif).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke dadu bersisi tak standar selain latihan modifikasi singkat.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 4, Bab 5, dan Bab 6 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menebak bahwa jumlah 7 dan mata dadu pertama genap pasti bergantung tanpa mengecek ketiga pasangan {(2,5),(4,3),(6,1)}.</p>
  </details>
  <details>
  <summary><h3>D. Latihan aljabar identitas peluang bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Melatih manipulasi rumus P(A|B), P(A^c|B), P(A gabung B), dan aturan perkalian tanpa bergantung pada benda fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan nilai peluang bersyarat yang hilang dari sekumpulan informasi numerik abstrak.</p>
  <h4>Poin bahasan</h4><p>Mencari P(B|A) dari P(A), P(B), P(A gabung B); memakai P(A irisan B^c) = P(A) - P(A irisan B); menguji apakah dua peristiwa mungkin saling bebas atau tidak.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap soal aljabar diselesaikan dengan sistem persamaan berdasarkan aksioma dan definisi P(A|B) = P(A irisan B)/P(B) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi: hitung terlebih dahulu P(A irisan B) = P(A) + P(B) - P(A gabung B), lalu turun ke semua besaran bersyarat dan komplemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: diketahui P(A) = 0,55, P(B) = 0,40, dan P(A gabung B) = 0,75. Diperoleh P(A irisan B) = 0,55 + 0,40 - 0,75 = 0,20. Maka P(A|B) = 0,20/0,40 = 0,50; P(B|A) = 0,20/0,55 = 4/11; P(A^c | B^c) = (1 - 0,75)/0,60 = 5/12. Latihan: tentukan apakah A dan B bebas (tidak, D = -0,02).</p>
  <h4>Batas Cakupan</h4><p>Tidak melibatkan pembalikan berbasis partisi banyak kategori (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2D, Bab 3A, dan Bab 11C dalam bentuk aljabar murni.</p>
  <h4>Kesalahan umum</h4><p>Menghitung P(A^c | B^c) sebagai 1 - P(A|B) alih-alih P(A^c irisan B^c)/P(B^c).</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan diagnostik dan rubrik pemeriksaan hasil latihan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kunci verifikasi langkah demi langkah untuk mencegah kesalahan yang berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pekerjaannya sendiri menggunakan kunci diagnostik dan uji batas nilai.</p>
  <h4>Poin bahasan</h4><p>Pengecekan tiga titik pada tiap soal (notasi, penyebut, penyederhanaan pecahan); penelusuran galat umum dari Bab 12; saran latihan ulang jika ada kekeliruan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik diagnostik menilai tiga komponen: ketepatan translasi notasi (30%), ketepatan rumus dan syarat (40%), serta kebenaran hitung dan uji kewajaran (30%) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jawaban sendiri terhadap: (1) apakah P(target|syarat) tertulis tepat? (2) apakah hasil pada [0,1]? (3) apakah pecahan sudah disederhanakan?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit: pada soal 13D, jawaban P(B|A) = 0,3636 sesuai dengan 4/11; jika tertulis 0,50 berarti penyebut tertukar menjadi P(B) bukan P(A). Latihan: lakukan koreksi mandiri terhadap empat soal latihan mandiri di Bab 13A–13D dan pastikan semua lolos uji batas.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai panduan evaluasi diri pembaca terhadap soal Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menerapkan checklist empat langkah Bab 12E pada latihan konkret Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan angka akhir tanpa memeriksa apakah alasan dan penyebut yang dipakai sudah sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan hukum total</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan hukum peluang total dan pohon peluang pada soal multi-jalur produksi, pemindahan bola antarkotak, dan campuran skenario seleksi.</p>
  <details>
  <summary><h3>A. Soal dua dan tiga jalur produksi dengan tingkat cacat berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tingkat cacat total dari beberapa jalur produksi dengan bobot keluaran tidak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun partisi jalur, menghitung bobot dan kontribusi, lalu memeriksa batas nilai hasil.</p>
  <h4>Poin bahasan</h4><p>Identifikasi porsi keluaran sebagai P(B_i); tingkat cacat bersyarat P(C|B_i); perkalian berbobot; analisis jalur penyumbang cacat terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap jalur J_i membentuk partisi keluaran harian dengan jumlah proporsi tepat 1 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>P(C) = jumlah P(J_i) P(C|J_i). Periksa min P(C|J_i) ≤ P(C) ≤ max P(C|J_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: pabrik memproduksi komponen di 3 jalur: J1 (45%, cacat 2%), J2 (35%, cacat 4%), J3 (20%, cacat 5%). Kontribusi: 0,009 + 0,014 + 0,010 = 0,033 (3,3%). Uji batas: 0,02 ≤ 0,033 ≤ 0,05. Latihan: jika J1 ditingkatkan sehingga cacatnya turun menjadi 1%, berapa persen tingkat cacat total yang baru (0,0285 atau 2,85%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pertanyaan balik 'jika cacat, berapa peluang berasal dari J2' (milik Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hukum peluang total Bab 7B dan tabel bobot Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa jumlah porsi seluruh jalur produksi sama dengan 100% sebelum mengalikan.</p>
  </details>
  <details>
  <summary><h3>B. Soal klasik dua kotak dan pemindahan bola berurutan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemodelan dua tahap saat hasil tahap pertama mengubah isi kotak tahap kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan hukum peluang total secara akurat untuk masalah dua kotak yang saling terhubung.</p>
  <h4>Poin bahasan</h4><p>Pemilihan acak kotak pertama; pembaruan isi kotak kedua tergantung warna bola yang dipindahkan; pencabangan pohon 2x2 lengkap; perhitungan peluang akhir warna bola dari kotak kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>Bola yang dipindahkan dari Kotak 1 (K1) ke Kotak 2 (K2) menciptakan partisi alami menurut warna bola pindahan [S2][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) definisikan B_1 = {pindah merah}, B_2 = {pindah biru}; (2) hitung P(B_1), P(B_2); (3) perbarui isi K2 pada masing-masing kasus (ukuran bertambah 1); (4) hitung P(target) = P(B_1)P(target|B_1) + P(B_2)P(target|B_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: K1 berisi 3 merah dan 2 biru; K2 berisi 2 merah dan 4 biru. Satu bola dipindahkan acak dari K1 ke K2, lalu diambil satu bola dari K2. P(M pindah) = 3/5 (K2 menjadi 3M, 4B -&gt; P(M2|B1) = 3/7). P(B pindah) = 2/5 (K2 menjadi 2M, 5B -&gt; P(M2|B2) = 2/7). Total P(M2) = (3/5)(3/7) + (2/5)(2/7) = (9+4)/35 = 13/35. Latihan: hitung P(B2) dan cek jumlahnya dengan P(M2) (22/35; total 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak memindahkan lebih dari 2 bola sekaligus yang memerlukan partisi kombinasi lebih besar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pohon peluang Bab 8B dengan hukum peluang total Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan penyebut K2 tetap 6 padahal satu bola telah ditambahkan sehingga total bola K2 menjadi 7.</p>
  </details>
  <details>
  <summary><h3>C. Soal pengiriman logistik melalui beberapa moda transportasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum total pada skenario distribusi multi-tahap dengan kejadian rusak atau terlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang paket tiba tepat waktu dan utuh melalui pohon tiga atau dua jalur moda.</p>
  <h4>Poin bahasan</h4><p>Partisi moda kirim (darat, laut, udara); peluang bersyarat terlambat dan rusak; penggabungan peristiwa 'bermasalah' memakai hukum total.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket tiba baik dan tepat waktu adalah komplemen dari peristiwa paket terlambat atau rusak [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap moda M_i, hitung terlebih dahulu P(bermasalah | M_i), lalu bobotkan dengan P(M_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: paket dikirim lewat kurir ekspres (50%, peluang gagal tepat waktu 0,04) dan reguler (50%, gagal 0,12). Peluang gagal total = 0,50(0,04) + 0,50(0,12) = 0,08, sehingga peluang tiba tepat waktu 0,92. Latihan: jika 20% dialihkan dari reguler ke ekspres (70% ekspres, 30% reguler), hitung peluang gagal total (0,064).</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya-manfaat pengalihan moda diserahkan ke cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7B dengan interpretasi dampak perubahan bobot partisi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peluang rusak tanpa syarat pada semua moda meski soal telah merinci persentase masing-masing moda.</p>
  </details>
  <details>
  <summary><h3>D. Soal campuran pencuplikan bola dari kantong yang dipilih acak</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian masalah penarikan dua bola berturut-turut setelah satu wadah dipilih secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memadukan hukum peluang total di tahap pemilihan wadah dengan aturan rantai di tahap penarikan.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: pilih wadah; Tahap 2: tarik dua bola tanpa pengembalian dari wadah terpilih; perkalian tiga faktor per lintasan; penjumlahan lintas wadah.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah wadah W_i dipilih, dua tarikan bola selanjutnya tetap saling bergantung (tanpa pengembalian) di dalam W_i [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>P(keduanya merah) = jumlah P(W_i) P(M1 | W_i) P(M2 | M1 irisan W_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: dua kantong dipilih sama mungkin (1/2). Kantong A berisi 4 merah dan 1 biru; kantong B berisi 2 merah dan 3 biru. Diambil 2 bola tanpa pengembalian dari kantong terpilih. P(keduanya merah) = 0,5[(4/5)(3/4)] + 0,5[(2/5)(1/4)] = 0,5(12/20 + 2/20) = 7/20 = 0,35. Latihan: hitung peluang kedua bola berbeda warna dari eksperimen yang sama (0,5[8/20 + 12/20] = 0,50).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji apakah kantong A atau B yang terpilih jika teramati 2 merah (fokus Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 9A (tanpa pengembalian) dan Bab 7B (peluang total).</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua tarikan bola dari kantong terpilih bersifat bebas sehingga memakai (4/5)^2 dan (2/5)^2.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi lengkap dan ringkasan strategi memilih partisi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengecekan ulang semua soal Bab 14 melalui uji komplemen dan uji jumlah seluruh daun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan akurasi jawaban hukum peluang total melalui perhitungan pasangan komplemen.</p>
  <h4>Poin bahasan</h4><p>Penggunaan P(A^c) = jumlah P(B_i) P(A^c|B_i); pengecekan P(A) + P(A^c) = 1; rekap perbandingan partisi langsung vs bersyarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas komplemen pada hukum total menyatakan bahwa jumlah kontribusi A dan A^c harus tepat 1 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: hitung P(A) dan P(A^c) secara terpisah lewat rumus hukum total, lalu cek P(A) + P(A^c) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (soal 14B): P(M2) = 13/35 dan P(B2) = (3/5)(4/7) + (2/5)(5/7) = (12+10)/35 = 22/35. Jumlah = 35/35 = 1, terverifikasi benar. Latihan: verifikasi soal 14D dengan menghitung P(keduanya biru) = 0,15 lalu jumlahkan 0,35 + 0,50 + 0,15 = 1,00.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konsistensi aritmatika internal Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin audit Bab 3E dan Bab 8D pada sekumpulan soal hukum total.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengurangkan 1 - P(A) tanpa menghitung ulang P(A^c) saat melakukan verifikasi mandiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita uji mutu dua mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan studi soal cerita utuh mengenai pengendalian mutu pada dua mesin pabrik (M1 dan M2), mulai dari membaca data produksi, menyusun tabel bersyarat, hingga merumuskan kesimpulan operasional.</p>
  <details>
  <summary><h3>A. Membaca dan menerjemahkan data produksi dua mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi porsi produksi, jumlah unit uji, dan definisi unit cacat dari narasi soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah paragraf laporan mutu menjadi notasi peluang bobot P(M_i) dan peluang bersyarat P(C|M_i).</p>
  <h4>Poin bahasan</h4><p>Pembedaan antara kapasitas mesin, porsi produksi aktual, dan jumlah unit cacat; penanganan satuan jumlah unit (buah) vs persentase (%); verifikasi kelengkapan dua mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan M1 dan M2 adalah peristiwa unit diproduksi oleh Mesin 1 dan Mesin 2, sedangkan C adalah peristiwa unit cacat (defective) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi: catat (1) total unit N dan jumlah per mesin n1, n2; (2) P(M1)=n1/N, P(M2)=n2/N; (3) P(C|M1) dan P(C|M2) beserta komplemen lolos uji L = C^c.</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus: pabrik menghasilkan 1.000 botol per hari; Mesin 1 menghasilkan 650 botol (tingkat cacat 4%) dan Mesin 2 menghasilkan 350 botol (tingkat cacat 6%). Notasi: P(M1)=0,65; P(M2)=0,35; P(C|M1)=0,04; P(C|M2)=0,06. Latihan: ubah tingkat cacat ke jumlah botol cacat eksak (M1: 26 botol; M2: 21 botol).</p>
  <h4>Batas Cakupan</h4><p>Model hanya dua mesin independen dalam satu hari kerja; data multihari dengan variasi tren dibahas di Statistika.</p>
  <h4>Keterkaitan</h4><p>Menggunakan keterampilan ekstraksi notasi Bab 1C dan partisi Bab 7A pada satu kasus kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menukar porsi produksi 65% sebagai peluang cacat Mesin 1.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung peluang irisan, total cacat, dan lolos uji</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan inti kasus dua mesin untuk memperoleh distribusi lengkap 4 sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung keempat peluang bersama, peluang cacat total P(C), serta peluang lolos uji P(L).</p>
  <h4>Poin bahasan</h4><p>Perkalian P(M1 irisan C) dan P(M2 irisan C); penjumlahan P(C); perhitungan pasangan lolos uji P(M1 irisan L) dan P(M2 irisan L); verifikasi kecocokan dengan jumlah unit eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang bersama mencerminkan porsi produksi harian yang sekaligus berasal dari mesin tertentu dan berstatus mutu tertentu [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P(M_i irisan C) = P(M_i) P(C|M_i); P(C) = P(M1 irisan C) + P(M2 irisan C); P(L) = 1 - P(C).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil kasus: P(M1 irisan C) = 0,65 x 0,04 = 0,026 (26 botol); P(M2 irisan C) = 0,35 x 0,06 = 0,021 (21 botol). Total P(C) = 0,047 (47 botol cacat). Lolos uji: P(M1 irisan L) = 0,624 (624 botol); P(M2 irisan L) = 0,329 (329 botol); total P(L) = 0,953 (953 botol). Latihan: cek 26+21+624+329 = 1.000.</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung P(M1|C) atau P(M2|C) secara inferensial (lihat catatan batas ke Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3A, Bab 7B, dan Bab 11A langsung pada data Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jumlah unit mentah 26 dan 21 lalu langsung menyimpulkan Mesin 1 memiliki tingkat cacat lebih buruk.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan kinerja mutu kedua mesin secara adil</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metrik bersyarat, selisih risiko, dan rasio risiko untuk menilai mesin mana yang perlu diprioritaskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyumbang jumlah cacat absolut terbesar dari mesin yang memiliki laju cacat tertinggi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan P(C|M1) = 0,04 vs P(C|M2) = 0,06; selisih risiko RD = 0,02; rasio risiko RR = 1,5; evaluasi absolut 26 botol (M1) vs 21 botol (M2).</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja teknis mesin diukur dari laju bersyarat P(C|M_i), sedangkan dampak volume harian diukur dari frekuensi irisan n(M_i irisan C) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: (1) laju cacat M2 - M1 = 0,02 (M2 1,5 kali lebih tinggi); (2) volume cacat M1 = 26 botol &gt; M2 = 21 botol.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis kasus: walaupun Mesin 1 menyumbang lebih banyak botol cacat secara absolut (26 dibanding 21), tingkat kerusakan Mesin 2 (6%) secara teknis 1,5 kali lebih buruk dari Mesin 1 (4%). Jika perusahaan hanya bisa menurunkan laju cacat 1 mesin sebesar 2 poin persentase, perbaikan pada Mesin 1 menghemat 13 botol/hari (0,65 x 0,02 x 1000) sedangkan Mesin 2 hanya 7 botol/hari (0,35 x 0,02 x 1000). Latihan: hitung penghematan bila laju cacat kedua mesin disamakan di 3% (17 botol/hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya dolar/rupiah pemeliharaan mesin (keputusan biaya berada di Analisis Keputusan).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran asosiasi Bab 6C dengan interpretasi praktis kasus dua mesin.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat satu metrik (volume cacat saja atau laju cacat saja) tanpa membandingkan keduanya.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi silang hasil dengan pohon peluang dan tabel 2x2</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi angka kasus dua mesin menggunakan dua representasi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonfirmasi tidak ada kesalahan salin atau salah kalikan melalui uji silang pohon-tabel.</p>
  <h4>Poin bahasan</h4><p>Penggambaran pohon 2x2 (M1/M2 -&gt; C/L); penyusunan tabel kontingensi 2x2 (frekuensi dan peluang); pemeriksaan jumlah lokal dan global.</p>
  <h4>Definisi &amp; notasi</h4><p>Korespondensi satu-satu antara empat daun pohon dan empat sel dalam tabel memastikan validitas aritmatika analisis [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: setiap daun pada pohon harus tepat sama dengan sel yang bersesuaian pada tabel kontingensi, dengan total marginal baris (0,65; 0,35) dan kolom (0,047; 0,953).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji silang kasus: daun M1-C (0,026) = sel (M1,C); daun M1-L (0,624) = sel (M1,L); daun M2-C (0,021) = sel (M2,C); daun M2-L (0,329) = sel (M2,L). Total baris M1 = 0,650, M2 = 0,350; total kolom C = 0,047, L = 0,953. Latihan: gambar pohon jika urutan cabang diubah menjadi (C/L -&gt; M1/M2) menggunakan data frekuensi eksak (47 dan 953) lalu periksa kesamaan keempat sel.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji signifikansi statistik perbedaan 4% vs 6% (cakupan Statistika).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik verifikasi Bab 8D dan Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kesesuaian hanya pada satu baris tabel dan melewatkan pemeriksaan total kolom.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun ringkasan laporan pengendalian mutu dua mesin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil hitungan, batas asumsi, dan rekomendasi terukur dalam satu laporan singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan temuan peluang bersyarat secara jernih bagi pembaca non-teknis maupun pengambil keputusan.</p>
  <h4>Poin bahasan</h4><p>Format ringkasan eksekutif 3 bagian: data dasar &amp; asumsi, angka kunci (laju cacat, total, RD/RR), serta rekomendasi teknis beserta batas berlakunya.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan keputusan berbasis peluang wajib memisahkan angka yang diamati, asumsi model, dan konsekuensi skenario perubahan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerangka laporan: (1) ringkas N = 1.000 botol dan porsi M1/M2; (2) sajikan P(C) = 4,7%, P(C|M1) = 4,0%, P(C|M2) = 6,0%; (3) nyatakan implikasi penghematan botol pada tiap skenario perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh poin laporan: 'Laju cacat gabungan adalah 4,7% (47 dari 1.000 botol). Mesin 2 memiliki tingkat cacat lebih tinggi (6% berbanding 4%, RR = 1,5), namun Mesin 1 menyumbang volume cacat lebih besar (26 dibanding 21 botol) karena porsi produksinya 65%.' Latihan: tulis satu kalimat peringatan asumsi jika besok porsi produksi berubah menjadi 50%-50% (P(C) naik menjadi 5,0%).</p>
  <h4>Batas Cakupan</h4><p>Berhenti pada laporan ke depan; penelusuran asal cacat dari botol yang sudah ditemukan (Bayes) adalah kajian kasus Buku 05 Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan format pelaporan profesional yang akan diperluas pada kajian kasus akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan rekomendasi tanpa menyebut asumsi porsi produksi yang mendasari angka 4,7%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir dampak informasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana mengetahui suatu peristiwa mengubah ketidakpastian peristiwa target, membandingkan informasi bernilai nol versus informatif, serta mengukur nilai informasi secara deskriptif.</p>
  <details>
  <summary><h3>A. Pergeseran peluang sebelum dan sesudah informasi tersedia</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar perubahan absolut |P(A|B) - P(A)| dan perubahan relatif akibat datangnya sinyal B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur seberapa besar informasi B menggeser peluang terjadinya peristiwa A.</p>
  <h4>Poin bahasan</h4><p>Definisi pergeseran absolut delta_abs = |P(A|B) - P(A)|; arah pergeseran (menguatkan atau melemahkan); perbandingan dengan batas 0 dan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak informasi suatu sinyal B terhadap peristiwa A diukur dari selisih absolut |P(A|B) - P(A)| (dengan P(B) &gt; 0) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: delta_abs = |P(A|B) - P(A)|. Bandingkan juga delta_abs^c = |P(A|B^c) - P(A)| untuk kedua kemungkinan sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang awal seorang pelanggan membeli paket tahunan adalah P(A) = 0,20. Jika diketahui ia menyelesaikan masa uji coba (B, P = 0,40), peluang beli naik menjadi P(A|B) = 0,45 (delta = +0,25), sedangkan jika tidak menyelesaikan uji coba (B^c, P = 0,60), peluang turun menjadi P(A|B^c) = 1/30 ≈ 0,033 (delta = -0,167). Uji total: 0,40(0,45) + 0,60(1/30) = 0,18 + 0,02 = 0,20. Latihan: hitung delta_abs bila sinyal C tidak informatif (0).</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung nilai harapan moneter informasi sempurna (EVPI) yang menjadi kajian cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan gagasan delta dari Bab 1B dan menyiapkan perbandingan multi-sinyal di Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan P(A|B) yang tinggi tanpa membandingkannya dengan peluang dasar P(A).</p>
  </details>
  <details>
  <summary><h3>B. Identitas keseimbangan rata-rata dan sinyal tak informatif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa P(A|B) dan P(A|B^c) selalu mengapit P(A) sehingga informasi baru tidak dapat selalu menaikkan peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan kapan sebuah sinyal bernilai nol secara informasi (independen) dan menguji konsistensi dua nilai bersyarat terhadap P(A).</p>
  <h4>Poin bahasan</h4><p>Bukti P(B)P(A|B) + P(B^c)P(A|B^c) = P(A); akibat bahwa bila P(A|B) &gt; P(A) maka wajib P(A|B^c) &lt; P(A); kondisi informasi kosong P(A|B) = P(A|B^c) = P(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal B disebut tak informatif terhadap A apabila P(A|B) = P(A|B^c) = P(A), yang setara dengan kebebasan A dan B [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keseimbangan: hitung P(A|B) - P(A) dan P(A|B^c) - P(A); keduanya wajib berlawanan tanda (atau sama-sama nol) dengan P(B)[P(A|B)-P(A)] + P(B^c)[P(A|B^c)-P(A)] = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang analis mengklaim peluang lulus tes awal adalah P(A) = 0,50, peluang lulus jika mengikuti kelas bimbel adalah 0,70, dan peluang lulus tanpa bimbel juga 0,55. Ini mustahil secara matematis karena kedua nilai berada di atas 0,50 sehingga tidak ada bobot positif yang merata-ratakannya ke 0,50. Latihan: jika P(B)=0,30, P(A)=0,50, dan P(A|B)=0,70, hitung nilai eksak P(A|B^c) (29/70 ≈ 0,414).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua hasil sinyal (B dan B^c); sinyal banyak kategori mengikuti hukum total Bab 7B.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan hukum peluang total Bab 7B dengan kriteria independensi Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menerima laporan yang mengklaim suatu fitur atau indikator selalu menaikkan peluang sukses di semua kategori sinyal.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan kualitas dua sinyal informasi berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menilai sinyal mana yang lebih tajam memisahkan peristiwa A dari A^c menggunakan rata-rata pergeseran absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua indikator biner (B dan C) berdasarkan besarnya selisih risiko atau pergeseran terbobot.</p>
  <h4>Poin bahasan</h4><p>Perhitungan pergeseran absolut berbobot E[|P(A|sinyal)-P(A)|]; perbandingan dengan selisih risiko RD = P(A|B)-P(A|B^c); identifikasi sinyal sempurna (0 dan 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal sempurna memisahkan A sepenuhnya sehingga nilai bersyaratnya selalu 1 atau 0, memberikan pergeseran berbobot maksimum sebesar 2 P(A)(1 - P(A)) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor pergeseran berbobot untuk sinyal biner B: S(B) = P(B)|P(A|B) - P(A)| + P(B^c)|P(A|B^c) - P(A)| = 2|D(A,B)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan P(A) = 0,20, sinyal B (data Bab 16A) memiliki S(B) = 0,40(0,25) + 0,60(0,1667) = 0,20. Misalkan sinyal C (P(C)=0,50) memiliki P(A|C)=0,30 dan P(A|C^c)=0,10, maka S(C) = 0,50(0,10) + 0,50(0,10) = 0,10. Jadi sinyal B dua kali lebih informatif dibanding C menurut skor S. Latihan: hitung skor maksimum teoretis untuk P(A) = 0,20 (2 x 0,2 x 0,8 = 0,32).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik entropi Shannon atau informasi mutual logaritmik (cakupan teori informasi / Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6A (nilai D(A,B)) dan Bab 6C (RD) ke pemeringkatan sinyal.</p>
  <h4>Kesalahan umum</h4><p>Memilih sinyal hanya karena memiliki satu angka P(A|C) tinggi padahal probabilitas sinyal itu muncul P(C) sangat langka.</p>
  </details>
  <details>
  <summary><h3>D. Dampak pengurangan ketidakpastian pada informasi berurutan</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana penambahan dua sinyal berurutan (B lalu C) terus mempersempit selang peluang A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran bertahap P(A) -&gt; P(A|B) -&gt; P(A|B irisan C) dan memaknai efek informasi tambahan.</p>
  <h4>Poin bahasan</h4><p>Pembaruan berurutan memakai definisi bersyarat; kasus sinyal kedua redundan (bebas bersyarat diberikan B); kasus sinyal kedua memperkuat atau mengoreksi sinyal pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal C tidak memberi informasi tambahan mengenai A setelah B diketahui apabila A dan C saling bebas bersyarat diberikan B [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji redundansi: cek apakah P(A | B irisan C) = P(A | B). Jika sama, nilai informasi marjinal C setelah B adalah nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sistem memantau potensi overheat (A, P = 0,10). Alarm 1 berbunyi (B) menaikkan peluang menjadi P(A|B) = 0,40. Jika Alarm 2 (C) hanyalah salinan digital identik dari Alarm 1, maka P(A | B irisan C) = 0,40 (nol informasi tambahan). Namun jika Alarm 2 adalah sensor suhu terpisah yang juga berbunyi dan memberi P(A | B irisan C) = 0,75, terjadi kenaikan marjinal +0,35. Latihan: hitung total kenaikan dari P(A) ke P(A | B irisan C) (+0,65).</p>
  <h4>Batas Cakupan</h4><p>Pembaruan berurutan Bayes dengan likelihood independen dibahas terstruktur di Buku 05 Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep kebebasan bersyarat Bab 4D dalam konteks nilai informasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kenaikan peluang dari dua alarm identik seolah keduanya memberikan bukti independen.</p>
  </details>
  <details>
  <summary><h3>E. Uji kewajaran praktis dan sensitivitas terhadap salah ukur</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa seberapa sensitif nilai P(A|B) terhadap perubahan kecil pada P(A irisan B) atau P(B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kestabilan taksiran peluang bersyarat ketika penyebut P(B) sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Efek pembagian oleh P(B) kecil; amplifikasi galat pembulatan pada pembilang; rentang sensitivitas dengan menaikkan/menurunkan data cacah sebesar 1 unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepekaan nisbah P(A|B) = n(A irisan B)/n(B) berbanding terbalik dengan besarnya frekuensi penyebut n(B) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji sensitivitas sederhana: hitung P(A|B) pada (n_{AB} + 1)/n_B dan (n_{AB} - 1)/n_B (atau ubah n_B sebesar +-1) untuk melihat lebar goyangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika n(A irisan B) = 2 dan n(B) = 4, maka P(A|B) = 0,50. Perubahan 1 pengamatan saja (1/4 atau 3/4) menggeser hasil sebesar +-0,25 (sangat tidak stabil). Bandingkan dengan n(A irisan B) = 200 dan n(B) = 400: pergeseran 1 pengamatan hanya +-0,0025. Latihan: hitung goyangan untuk n_AB = 5, n_B = 10 jika n_AB berubah +-1 (0,40 sampai 0,60).</p>
  <h4>Batas Cakupan</h4><p>Interval kepercayaan eksak (Wilson/Clopper-Pearson) dipelajari di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kehati-hatian taksiran data kecil Buku 01 dengan interpretasi bersyarat Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan perbedaan P(A|B) = 0,67 vs 0,50 pada subkelompok berisi 3 dan 4 orang sebagai bukti kuat ketergantungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel bersyarat lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep dalam Buku 04 menjadi satu lembar kerja tabel bersyarat lengkap (marginal, bersama, bersyarat dua arah, nilai ekspektasi bebas, serta deviasi D) beserta prosedur auditnya.</p>
  <details>
  <summary><h3>A. Desain kolom peristiwa, frekuensi, dan peluang bersama</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur kolom baku tabel analisis bersyarat untuk dua klasifikasi peristiwa lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat kerangka tabel berisi pasangan (A_i, B_j), frekuensi, peluang bersama p_{ij}, serta marginal p_{i.} dan p_{.j}.</p>
  <h4>Poin bahasan</h4><p>Penamaan simbol terstruktur; pencatatan ukuran populasi N; pengisian marginal baris dan kolom; pemisahan sel data mentah dari sel turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar kerja bersyarat lengkap menyatukan representasi himpunan, frekuensi, dan peluang dalam satu tabel audit terpadu [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom wajib bagian pertama: Pasangan (A_i, B_j) | Frekuensi n_{ij} | Peluang Bersama p_{ij} = n_{ij}/N | Marginal P(A_i) | Marginal P(B_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (N = 250 peserta kursus): (Selesai S, Lulus L) = 135 (0,54); (S, Tidak T) = 15 (0,06); (Belum B, L) = 40 (0,16); (B, T) = 60 (0,24). Marginal: P(S) = 0,60, P(B) = 0,40, P(L) = 0,70, P(T) = 0,30. Latihan: pastikan jumlah keempat p_{ij} = 1,00 dan kedua pasang marginal masing-masing = 1,00.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk data kategorik berhingga dua dimensi; tabel banyak dimensi direduksi menjadi lapisan (Bab 11E).</p>
  <h4>Keterkaitan</h4><p>Menstandarkan penyajian data dari Bab 11A untuk audit lebih mendalam di Bab 17B–17E.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan baris atau kolom total marginal sehingga menyulitkan pengecekan penjumlahan.</p>
  </details>
  <details>
  <summary><h3>B. Kolom peluang bersyarat dua arah dan nilai ekspektasi bebas</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kolom P(B_j|A_i), P(A_i|B_j), serta produk ekspektasi bebas P(A_i)P(B_j) ke dalam tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara sistematis seluruh peluang bersyarat dua arah dan nilai referensi independen pada tiap baris.</p>
  <h4>Poin bahasan</h4><p>Pengisian P(B_j|A_i) = p_{ij}/P(A_i); pengisian P(A_i|B_j) = p_{ij}/P(B_j); pengisian P_bebas = P(A_i)P(B_j); penghitungan deviasi D = p_{ij} - P_bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai D_{ij} = p_{ij} - P(A_i)P(B_j) secara serentak menguji kebebasan dan menunjukkan arah ketergantungan tiap pasangan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom tambahan: P(B_j|A_i) | P(A_i|B_j) | P(A_i)P(B_j) | D_{ij} = p_{ij} - P(A_i)P(B_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Lanjutan data Bab 17A: untuk (S, L): P(L|S) = 0,54/0,60 = 0,90; P(S|L) = 0,54/0,70 ≈ 0,7714; P(S)P(L) = 0,42; D = +0,12. Untuk (S, T): P(T|S) = 0,10; P(S|T) = 0,20; P(S)P(T) = 0,18; D = -0,12. Untuk (B, L): P(L|B) = 0,40; P(B|L) ≈ 0,2286; P(B)P(L) = 0,28; D = -0,12. Untuk (B, T): P(T|B) = 0,60; P(B|T) = 0,80; P(B)P(T) = 0,12; D = +0,12. Latihan: cek jumlah baris deviasi D untuk S (+0,12 - 0,12 = 0).</p>
  <h4>Batas Cakupan</h4><p>Untuk tabel lebih besar dari 2x2, besaran D_{ij} tetap berjumlah 0 di tiap baris/kolom namun nilainya dapat berbeda antar sel.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6A, Bab 11B, dan Bab 11D ke satu format lembar kerja.</p>
  <h4>Kesalahan umum</h4><p>Menulis P(L|S) = 0,90 lalu menyalin nilai yang sama untuk P(S|L).</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian utuh tabel bersyarat pada kasus 2x3</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan pengisian tabel lengkap untuk kasus 2 baris kali 3 kolom (6 pasangan peristiwa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan seluruh kolom lembar kerja pada tabel non-kuadrat (r ≠ c) secara akurat.</p>
  <h4>Poin bahasan</h4><p>Penyusunan 6 baris pasangan (2 kategori status x 3 kategori tingkat); verifikasi jumlah bersyarat tiap grup; pembacaan pola ketergantungan lintas tiga kategori.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tabel 2x3, dua status baris (A1, A2) dan tiga kategori kolom (B1, B2, B3) harus memenuhi jumlah_{j=1}^3 P(B_j|A_i) = 1 untuk tiap i [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung marginal 2 baris dan 3 kolom terlebih dahulu, isi 6 baris pasangan, periksa jumlah P(B_j|A_i)=1 per baris A_i dan jumlah P(A_i|B_j)=1 per kolom B_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (N = 200 pesanan): Bayar tepat waktu (T, total 160; P=0,80) terdiri dari Paket Dasar (D: 40), Standar (S: 60), Premium (P: 60). Terlambat (L, total 40; P=0,20) terdiri dari D: 20, S: 15, P: 5. Marginal kolom: D = 60 (0,30), S = 75 (0,375), P = 65 (0,325). Diperoleh P(T|D) = 40/60 ≈ 0,667; P(T|S) = 60/75 = 0,800; P(T|P) = 60/65 ≈ 0,923. Latihan: hitung D untuk pasangan (T, D) (0,20 - 0,24 = -0,04) dan (T, P) (0,30 - 0,26 = +0,04).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji apakah tren ordinal D -&gt; S -&gt; P signifikan secara statistik (cakupan regresi logistik / Statistika).</p>
  <h4>Keterkaitan</h4><p>Memperluas keterampilan Bab 17A–17B dari tabel 2x2 ke tabel 2x3.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa jumlah kolom P(T|D) + P(T|S) + P(T|P) = 1; ketiga nilai tersebut memiliki penyebut berbeda sehingga tidak harus berjumlah 1.</p>
  </details>
  <details>
  <summary><h3>D. Uji identitas dan audit konsistensi tabel bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan lima uji verifikasi matematis untuk memastikan tidak ada kesalahan hitung di lembar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi seluruh isi tabel bersyarat menggunakan lima identitas hukum peluang.</p>
  <h4>Poin bahasan</h4><p>Uji 1: jumlah p_{ij} = 1; Uji 2: jumlah P(B_j|A_i) = 1 untuk tiap i; Uji 3: hukum peluang total jumlah P(A_i)P(B_j|A_i) = P(B_j); Uji 4: jumlah D_{ij} = 0 per baris dan per kolom; Uji 5: cek p_{ij} = P(A_i)P(B_j|A_i) = P(B_j)P(A_i|B_j).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelima identitas di atas adalah syarat perlu dan cukup bagi konsistensi internal sebuah tabel bersyarat [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan kelima uji secara berurutan; bila ada deviasi &gt; 0,002 karena pembulatan desimal, hitung ulang memakai pecahan eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit kasus 17A/17B: (1) 0,54+0,06+0,16+0,24 = 1,00; (2) P(L|S)+P(T|S) = 0,90+0,10 = 1,00; (3) P(L) = 0,60(0,90)+0,40(0,40) = 0,54+0,16 = 0,70; (4) D baris S = +0,12-0,12 = 0; (5) P(S)P(L|S) = 0,54 = P(L)P(S|L) = 0,70 x (0,54/0,70). Semua lolos. Latihan: jalankan kelima uji pada tabel 2x3 Bab 17C.</p>
  <h4>Batas Cakupan</h4><p>Menguji konsistensi matematis tabel, bukan validitas metode survei pengumpul datanya.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keseluruhan teori Bab 2, 3, 4, 6, dan 7 sebagai satu rangkaian audit.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji jumlah D_{ij} = 0 yang sebenarnya paling cepat menangkap sel yang salah kali.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan interpretasi ketergantungan dari lembar kerja</h3></summary>
  <p><strong>Catatan:</strong> Menarik simpulan operasional yang padat dan akurat dari pola nilai P(B|A), RD, RR, dan D pada tabel lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan angka lembar kerja menjadi kalimat analisis yang akurat tanpa jatuh ke jebakan kausalitas atau syarat terbalik.</p>
  <h4>Poin bahasan</h4><p>Pernyataan arah asosiasi dari tanda D; perbandingan kekuatan memakai RD dan RR; penyajian angka pembanding marginal; pencantuman catatan kehati-hatian sebab-akibat.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpretasi lengkap memadukan arah (positif/negatif/bebas), besar selisih (RD/RR), dan konteks ukuran subkelompok [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Template kalimat: 'Pada data N pengamatan, peluang A diberikan B adalah p1 berbanding p2 pada B^c (RD = ..., RR = ..., D = ...). Ini menunjukkan asosiasi [positif/negatif] namun tidak membuktikan sebab-akibat langsung tanpa mengendalikan faktor perancu.'</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan pada Bab 17A/17B: 'Pada 250 peserta, peserta yang menyelesaikan kursus (60%) lulus dengan peluang 0,90 dibandingkan 0,40 pada peserta yang belum selesai (RD = +0,50, RR = 2,25, D = +0,12).' Latihan: susun kalimat interpretasi setara untuk Paket Premium vs Dasar pada data Bab 17C (P(T|P) = 0,923 vs P(T|D) = 0,667; RD = +0,256).</p>
  <h4>Batas Cakupan</h4><p>Simpulan terbatas pada himpunan data yang dianalisis; generalisasi ke populasi luar memerlukan inferensi statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung menuju penyusunan kajian kasus penuh pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'menyelesaikan kursus menyebabkan kenaikan kelulusan sebesar 50%' tanpa memverifikasi kemungkinan bias seleksi peserta.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus peluang lolos seleksi bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep Buku 04 dalam satu kajian kasus seleksi bertahap tiga saringan (berkas, tes tulis, wawancara) beserta evaluasi pohon, ketergantungan, dampak informasi, dan laporan akhir.</p>
  <details>
  <summary><h3>A. Deskripsi kasus dan pembacaan data seleksi tiga tahap</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur saringan, syarat kelolosan berjenjang, dan data historis dua jalur pelamar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan aturan seleksi bertahap tiga saringan ke dalam himpunan peristiwa dan notasi bersyarat berjenjang.</p>
  <h4>Poin bahasan</h4><p>Definisi peristiwa B (lulus berkas), T (lulus tes tulis), W (lulus wawancara), serta dua jalur pelamar (J1 = berpengalaman, J2 = lulusan baru); sifat berjenjang W subset T subset B.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada seleksi bertahap, kelulusan tahap ke-k hanya mungkin dievaluasi bagi pelamar yang sudah lolos tahap ke-(k-1), sehingga berlaku struktur inklusi W subset T subset B [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat porsi pelamar P(J_i), lalu laju lolos bersyarat berjenjang: P(B|J_i), P(T|B irisan J_i), dan P(W|T irisan J_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus (1.000 pelamar): Jalur J1 (berpengalaman) 400 orang (0,40) dengan P(B|J1)=0,80, P(T|B irisan J1)=0,60, P(W|T irisan J1)=0,50. Jalur J2 (lulusan baru) 600 orang (0,60) dengan P(B|J2)=0,50, P(T|B irisan J2)=0,40, P(W|T irisan J2)=0,45. Latihan: tuliskan makna notasi P(W|T irisan J2) = 0,45.</p>
  <h4>Batas Cakupan</h4><p>Model berhenti pada penerimaan akhir W; analisis keadilan/regulasi ketenagakerjaan berada di luar cakupan matematika dasar.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan notasi inklusi Bab 2E, aturan rantai Bab 3B, dan partisi Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan P(W|T irisan J1) = 0,50 sebagai setengah dari seluruh 400 pelamar J1, padahal hanya setengah dari pelamar J1 yang lolos berkas dan tes tulis.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung peluang lolos tiap tahap dengan aturan rantai</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan perkalian berjenjang untuk memperoleh peluang kumulatif lolos hingga tahap akhir per jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang lolos berkas, lolos tes tulis, dan diterima akhir secara terpisah bagi J1 dan J2.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai tiga tahap; konversi ke jumlah pelamar eksak di tiap pos saringan; perbandingan laju lolos kumulatif J1 terhadap J2.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang diterima akhir bagi jalur J_i adalah P(W|J_i) = P(B|J_i) P(T|B irisan J_i) P(W|T irisan J_i) karena W subset T subset B [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: kalikan berturut-turut tingkat lolos tiap tahap dalam masing-masing jalur, lalu kalikan dengan jumlah pelamar awal jalur tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil J1 (400 pelamar): lolos berkas = 400(0,80) = 320 (P=0,80); lolos tulis = 320(0,60) = 192 (P=0,48); diterima = 192(0,50) = 96 (P(W|J1)=0,24). Hasil J2 (600 pelamar): lolos berkas = 600(0,50) = 300 (P=0,50); lolos tulis = 300(0,40) = 120 (P=0,20); diterima = 120(0,45) = 54 (P(W|J2)=0,09). Latihan: hitung rasio peluang lolos akhir J1 terhadap J2 (0,24/0,09 = 8/3 ≈ 2,67).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kasus pelamar yang boleh melompati tahap seleksi.</p>
  <h4>Keterkaitan</h4><p>Menguji aplikasi nyata aturan rantai Bab 3B dan pohon tak simetris Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan porsi pelamar 0,40 pada perhitungan bersyarat P(W|J1) sehingga menghasilkan 0,096 alih-alih 0,24.</p>
  </details>
  <details>
  <summary><h3>C. Peluang lolos keseluruhan lewat hukum peluang total</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kedua jalur untuk menghitung peluang lolos masing-masing tahap dan total penerimaan perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung P(B), P(T), P(W) keseluruhan serta laju lolos marginal di tiap gerbang saringan.</p>
  <h4>Poin bahasan</h4><p>Penerapan hukum peluang total pada ketiga tahap; penghitungan total pelamar lolos 620, 312, dan 150 orang; evaluasi laju lolos bersyarat agregat P(T|B) dan P(W|T).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju lolos agregat tiap gerbang adalah rasio jumlah pelamar lolos tahap k terhadap jumlah pelamar lolos tahap k-1 lintas kedua jalur [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>P(B) = jumlah P(J_i)P(B|J_i); P(T) = jumlah P(J_i)P(T|J_i); P(W) = jumlah P(J_i)P(W|J_i). Lalu P(T|B) = P(T)/P(B) dan P(W|T) = P(W)/P(T).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil gabungan (N=1.000): lolos berkas P(B) = 0,40(0,80)+0,60(0,50) = 0,32+0,30 = 0,62 (620 orang); lolos tulis P(T) = 0,40(0,48)+0,60(0,20) = 0,192+0,120 = 0,312 (312 orang); diterima P(W) = 0,40(0,24)+0,60(0,09) = 0,096+0,054 = 0,150 (150 orang). Laju agregat: P(T|B) = 312/620 ≈ 0,5032; P(W|T) = 150/312 ≈ 0,4808. Latihan: cek 0,62 x (312/620) x (150/312) = 0,150.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mundur seperti P(J1|W) tidak menjadi inti bab ini (dirujuk ke Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hukum peluang total Bab 7B dan verifikasi berantai Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan P(T|B irisan J1)=0,60 dan P(T|B irisan J2)=0,40 menjadi 0,50 tanpa membobot jumlah pelamar lolos berkas (320 dan 300).</p>
  </details>
  <details>
  <summary><h3>D. Analisis ketergantungan jalur dengan kelulusan akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel kontingensi 2x2 antara jalur (J1, J2) dan status akhir (W, W^c) beserta ukuran asosiasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung D, selisih risiko RD, dan rasio risiko RR antara pengalaman dan penerimaan kerja.</p>
  <h4>Poin bahasan</h4><p>Tabel frekuensi (96, 304) dan (54, 546); tabel peluang bersama (0,096; 0,304) dan (0,054; 0,546); perhitungan ekspektasi bebas, D, RD, dan RR.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 2x2 ringkasan menggabungkan hasil seluruh saringan untuk menguji asosiasi marginal jalur dengan kelulusan akhir [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_{11} = (400 x 150)/1000 = 60, D = (96-60)/1000 = +0,036, RD = P(W|J1) - P(W|J2), dan RR = P(W|J1)/P(W|J2).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: J1 memiliki peluang diterima 0,24 sedangkan J2 hanya 0,09. Diperoleh D(J1, W) = 0,096 - (0,40)(0,15) = +0,036; RD = 0,24 - 0,09 = +0,15; RR = 0,24/0,09 ≈ 2,67. Jalur berpengalaman memiliki ketergantungan positif kuat dengan penerimaan akhir. Latihan: cek deviasi D pada ketiga sel lainnya (-0,036, -0,036, +0,036).</p>
  <h4>Batas Cakupan</h4><p>Asosiasi ini bersifat deskriptif pada data seleksi yang ada; belum memisahkan pengaruh kualitas berkas vs bias pewawancara.</p>
  <h4>Keterkaitan</h4><p>Menerapkan lembar kerja lengkap Bab 17A–17B dan ukuran asosiasi Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio risiko dengan membandingkan 96/54 ≈ 1,78 tanpa membagi masing-masing dengan ukuran total jalur (400 dan 600).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi dampak informasi saringan per tahap</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar informasi kelolosan tiap tahap menggeser peluang penerimaan akhir seorang pelamar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan kenaikan peluang diterima dari titik awal hingga lulus tes tulis.</p>
  <h4>Poin bahasan</h4><p>Perbandingan P(W) = 0,150 -&gt; P(W|B) = 150/620 -&gt; P(W|T) = 150/312; kenaikan absolut tiap saringan; perbandingan nilai saringan bagi J1 versus J2.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya saring informasi suatu tahap diukur dari seberapa besar perubahan peluang akhir |P(W|tahap) - P(W|sebelum)| [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung urutan: P(W), P(W|B) = P(W)/P(B), P(W|T) = P(W)/P(T), beserta selisih lonjakan di antara tahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil agregat: awal P(W) = 0,150. Setelah lolos berkas: P(W|B) = 150/620 ≈ 0,2419 (+0,0919). Setelah lolos tes tulis: P(W|T) = 150/312 ≈ 0,4808 (+0,2388). Jika gagal berkas atau gagal tulis, peluang menjadi 0. Tahap tes tulis menghasilkan lonjakan informasi terbesar (+0,2388) bagi pelamar yang masih bertahan. Latihan: hitung urutan serupa khusus bagi jalur J2 (0,09 -&gt; 0,18 -&gt; 0,45).</p>
  <h4>Batas Cakupan</h4><p>Nilai moneter atau biaya waktu perekrut untuk tiap tahap seleksi tidak dimodelkan di sini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep dampak informasi Bab 16A dan Bab 16D pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang diterima setelah lolos berkas adalah 0,60 x 0,50 (laju J1 saja) untuk semua pelamar tanpa memperhatikan campuran J1 dan J2.</p>
  </details>
  <details>
  <summary><h3>F. Penyusunan laporan akhir dan jembatan ke Buku 05</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan temuan kasus seleksi bertahap, mengaudit konsistensi seluruh angka, dan menetapkan batas transisi ke Teorema Bayes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum laporan analisis peluang bersyarat lengkap sekaligus mengenali pertanyaan lanjutan yang membutuhkan Buku 05.</p>
  <h4>Poin bahasan</h4><p>Audit 5 uji konsistensi pada pohon dan tabel kasus; ringkasan eksekutif bagi tim rekrutmen; identifikasi batas cakupan (pertanyaan sebab-mundur seperti P(J1|W)).</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan ke Buku 05 ditandai oleh pergeseran pertanyaan dari peluang maju P(W|J_i) menuju peluang balik P(J_i|W) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit akhir: (1) periksa jumlah jalur 0,40+0,60=1; (2) periksa total tahap akhir 96+54=150; (3) periksa jumlah semua daun pohon terminal (gagal berkas 380 + gagal tulis 308 + gagal wawancara 162 + diterima 150 = 1.000).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi daun terminal: gagal berkas = 80 (J1) + 300 (J2) = 380; gagal tulis = 128 (J1) + 180 (J2) = 308; gagal wawancara = 96 (J1) + 66 (J2) = 162; diterima = 96 (J1) + 54 (J2) = 150. Jumlah = 380 + 308 + 162 + 150 = 1.000 (100%). Pertanyaan penutup menuju Buku 05: 'bila seorang kandidat telah diterima kerja (W), berapa peluang ia berasal dari jalur berpengalaman (J1)?' (pratinjau angka: 96/150 = 0,64). Latihan: rangkum rekomendasi penyesuaian kuota jika pelamar J2 naik menjadi 700 dan J1 turun 300.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh cakupan Buku 04. Pembahasan sistematis rumus Bayes, pembaruan prior-posterior, dan uji diagnostik secara penuh dimulai pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi simpul penutup seluruh 18 bab Buku 04 dan gerbang langsung ke Buku 05 (Teorema Bayes dan Penalaran Sebab-Mundur).</p>
  <h4>Kesalahan umum</h4><p>Menyajikan analisis seleksi tanpa memverifikasi bahwa seluruh pelamar gagal dan lolos tepat berjumlah 1.000 orang.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>[S1] Ross, S. M. (2020). <em>A First Course in Probability</em> (10th ed., Global Edition). Pearson Education Limited. Chapter 3: <em>Conditional Probability and Independence</em> (Sec. 3.1 hingga 3.5). ISBN 978-1-292-26920-7; eBook ISBN 978-1-292-26923-8.</li>
  <li>[S2] Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC. Chapter 2: <em>Conditional Probability</em> (Sec. 2.1 hingga 2.7). ISBN 978-1-138-36991-7.</li>
  <li>[S3] Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific. Chapter 1: <em>Sample Space and Probability</em> (Sec. 1.3 hingga 1.5). ISBN 978-1-886529-23-6.</li>
  <li>[S4] Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press. Chapter 1: <em>Events and Their Probabilities</em> (Sec. 1.4 hingga 1.5). ISBN 978-0-19-884759-5 (pbk); 978-0-19-884760-1 (hbk).</li>
</ol>
