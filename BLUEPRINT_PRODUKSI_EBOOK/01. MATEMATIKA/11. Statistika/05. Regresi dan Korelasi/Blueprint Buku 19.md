<h1>Regresi Linier Sederhana: Model dan Metode Kuadrat Terkecil</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> model regresi linier satu peubah, pendugaan kuadrat terkecil, dan interpretasi koefisien. Diagnostik serta inferensinya menjadi milik Buku 20, korelasi menjadi milik Buku 22, teori matriks sebagai alat menjadi milik cabang Aljabar.</p>

<details>
<summary><h2>Bab 1: Gagasan regresi linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan inti regresi linier sederhana: memodelkan nilai harapan satu peubah respon menggunakan satu peubah penjelas melalui satu garis lurus terbaik.</p>

  <details>
  <summary><h3>A. Menerangkan peubah dengan peubah lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan peubah penjelas (prediktor) X dan peubah respon Y serta alasan membangun hubungan fungsional rata-rata (Montgomery et al., 2021, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi peran X sebagai penjelas dan Y sebagai respon</li>
    <li>Perbedaan hubungan deterministik dan hubungan statistik</li>
    <li>Nilai harapan bersyarat E(Y | X = x) sebagai objek utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam regresi linier sederhana, hubungan antara <em>peubah penjelas</em> X dan <em>peubah respon</em> Y tidak bersifat pasti seperti hukum fisika ideal, melainkan mengandung variasi acak sehingga kita memodelkan rata-rata bersyarat E(Y | X = x) = &beta;<sub>0</sub> + &beta;<sub>1</sub>x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan terlebih dahulu peubah mana yang diukur sebagai masukan/penjelas (X) dan mana yang menjadi keluaran/respon (Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi konsumsi bahan bakar mobil: berat kendaraan (kg) berperan sebagai X, sedangkan konsumsi bensin (liter/100 km) berperan sebagai Y. Dua mobil dengan berat sama tetap dapat memiliki konsumsi sedikit berbeda karena gaya mengemudi. Latihan: pada hubungan jam belajar dan nilai ujian, mana X dan mana Y? (Kunci: X = jam belajar, Y = nilai ujian.)</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemilihan peran X dan Y serta konsep rata-rata bersyarat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk seluruh Buku 19; analisis korelasi simetris dibahas terpisah pada Buku 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap regresi hanya cocok untuk hubungan eksak tanpa variasi acak.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis satu himpunan data sederhana berukuran kecil untuk melihat bagaimana nilai Y berubah rata-rata seiring kenaikan X (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan data (x<sub>i</sub>, y<sub>i</sub>) untuk i = 1, ..., n</li>
    <li>Pola umum kenaikan atau penurunan nilai rata-rata Y</li>
    <li>Tujuan awal merangkum tren data dengan satu garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah contoh kasus regresi selalu disajikan dalam pasangan pengamatan terurut (x<sub>1</sub>, y<sub>1</sub>), (x<sub>2</sub>, y<sub>2</sub>), ..., (x<sub>n</sub>, y<sub>n</sub>) dengan ukuran contoh n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun data berpasangan, hitung rata-rata x&#772; dan y&#772;, lalu amati arah gerak y saat x naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima pengamatan biaya produksi (X = unit, Y = ribu rupiah): (1, 12), (2, 17), (3, 21), (4, 26), (5, 34). Di sini x&#772; = 3 dan y&#772; = (12 + 17 + 21 + 26 + 34)/5 = 110/5 = 22. Terlihat Y naik sekitar 5 ribu per unit tambahan. Latihan: tentukan x&#772; dan y&#772; bila ada tambahan titik keenam (6, 40). (Kunci: x&#772; = 3,5 dan y&#772; = 150/6 = 25.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengamatan visual dan rata-rata awal sebelum penurunan rumus kuadrat terkecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data pembanding bagi perhitungan garis pada Bab 4 sampai Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai x dan y dari baris yang tertukar pasangannya.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah tren data benar-benar tampak mendekati garis lurus serta mengecek keberadaan nilai menyimpang jauh (Weisberg, 2014, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kewajaran rentang nilai X dan Y</li>
    <li>Deteksi tren melengkung atau terputus</li>
    <li>Pencarian titik pencilan awal sebelum memasang garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum memasang garis lurus, kita harus memverifikasi bahwa hubungan rata-rata antara X dan Y wajar didekati fungsi linier pada rentang data yang diamati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selisih Y antar langkah kenaikan X yang sama (&Delta;y/&Delta;x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 1B: (12&rarr;17: +5), (17&rarr;21: +4), (21&rarr;26: +5), (26&rarr;34: +8). Kenaikan relatif stabil di kisaran 4 sampai 8 per unit sehingga pendekatan linier masuk akal sebagai model awal. Latihan: jika data justru (1, 1), (2, 4), (3, 9), (4, 16), apakah trennya linier? (Kunci: tidak, selisihnya 3, 5, 7 yang terus membesar; itu pola kuadratik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kewajaran linieritas awal secara deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Mendahului diagnostik sisaan formal di Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasang garis lurus pada data berbentuk parabola atau eksponensial tajam.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun simpulan awal mengenai layak tidaknya pemodelan regresi linier sederhana beserta batasan ruang data (Montgomery et al., 2021, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan arah hubungan (positif, negatif, atau datar)</li>
    <li>Menyebut rentang data X tempat pola diamati</li>
    <li>Mencatat apakah hubungan linier cukup memadai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan awal yang disiplin selalu membatasi klaim tren pada rentang nilai X yang benar-benar teramati (misalnya 1 &le; x &le; 5), bukan untuk seluruh bilangan real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan satu kalimat deskriptif memuat arah, objek, dan rentang nilai X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh simpulan: "Untuk 5 pengamatan biaya produksi pada rentang X = 1 sampai 5 unit, terdapat tren kenaikan rata-rata biaya yang cukup linier sekitar 5 ribu rupiah per unit." Latihan: buat simpulan serupa bila Y turun 3 satuan tiap X naik 1 pada X = 10 hingga 20. (Kunci: tren penurunan linier sekitar 3 satuan per kenaikan 1 unit X pada rentang X = 10 sampai 20.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penarikan simpulan deskriptif di tahap eksplorasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan narasi hasil sebelum perhitungan formal Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hubungan sebab-akibat hanya dari tren naik pada data pengamatan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih intuisi menggambar garis lurus pendekatan secara manual di tengah sebaran titik pengamatan (Weisberg, 2014, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menempatkan garis melewati titik pusat (x&#772;, y&#772;)</li>
    <li>Menyeimbangkan titik di atas dan di bawah garis</li>
    <li>Membandingkan dua garis tebakan memakai jumlah simpangan kuadrat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap garis tebakan y&#770; = a + bx dapat dinilai mutunya secara langsung dengan menjumlahkan kuadrat jarak tegaknya ke titik data: S = &Sigma;(y<sub>i</sub> &minus; y&#770;<sub>i</sub>)<sup>2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua titik acuan pada sebaran data, tarik garis lurus, lalu hitung S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data (1, 2), (2, 4), (3, 5), bandingkan garis G1: y&#770; = 1 + x dengan G2: y&#770; = 0,67 + 1,5x. Pada G1: prediksi (2, 3, 4), sisaan (0, 1, 1), sehingga S<sub>1</sub> = 0 + 1 + 1 = 2. Pada G2: prediksi (2,17, 3,67, 5,17), sisaan (&minus;0,17, 0,33, &minus;0,17), sehingga S<sub>2</sub> &asymp; 0,0289 + 0,1089 + 0,0289 = 0,1667 (jauh lebih baik!). Latihan: apakah garis G3: y&#770; = 2x lebih baik dari G1? (Kunci: prediksi (2, 4, 6), sisaan (0, 0, &minus;1), S<sub>3</sub> = 1, lebih baik dari G1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perbandingan langsung mutu garis lewat jumlah kuadrat simpangan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi intuisi geometris untuk metode kuadrat terkecil Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai garis berdasarkan jumlah simpangan biasa &Sigma;(y<sub>i</sub> &minus; y&#770;<sub>i</sub>) yang dapat saling meniadakan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep sisaan (jarak vertikal titik data ke garis) sebagai alat cek cepat seberapa rapat garis mengikuti data (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jarak vertikal e<sub>i</sub> = y<sub>i</sub> &minus; y&#770;<sub>i</sub></li>
    <li>Sisaan positif (data di atas garis) dan negatif (di bawah garis)</li>
    <li>Keseimbangan pola tanda sisaan sepanjang X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisaan pengamatan ke-i didefinisikan sebagai <em>selisih nilai aktual terhadap nilai dugaan garis</em>: e<sub>i</sub> = y<sub>i</sub> &minus; y&#770;<sub>i</sub>. Jarak ini selalu diukur secara tegak (searah sumbu Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung y&#770;<sub>i</sub> untuk tiap x<sub>i</sub>, lalu kurangkan dari y<sub>i</sub> asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data (1, 2), (2, 4), (3, 5) dengan garis G3: y&#770; = 2x, nilai dugaan ialah (2, 4, 6), sehingga sisaannya e = (0, 0, &minus;1). Jumlah sisaan &Sigma;e<sub>i</sub> = &minus;1 (belum nol karena bukan garis kuadrat terkecil optimal). Latihan: hitung sisaan titik (4, 10) terhadap garis y&#770; = 1 + 2x. (Kunci: y&#770; = 9, jadi e = 10 &minus; 9 = +1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan perhitungan sisaan dasar pada tingkat Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Akan diperdalam di Bab 10; uji kenormalan dan ragam sisaan menjadi milik Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak tegak lurus ke garis alih-alih jarak vertikal sepanjang sumbu Y.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Diagram sebar dan arah hubungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan diagram sebar (scatter plot) untuk mengenali arah, kekuatan visual, bentuk tren, dan pencilan sebelum melakukan perhitungan apa pun.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan menafsirkan diagram sebar untuk membedakan hubungan positif, negatif, dan tanpa pola linier (Weisberg, 2014, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah naik dari kiri bawah ke kanan atas (positif)</li>
    <li>Arah turun dari kiri atas ke kanan bawah (negatif)</li>
    <li>Pola awan titik mendatar tanpa arah jelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram sebar memplot setiap pasangan (x<sub>i</sub>, y<sub>i</sub>) pada bidang kartesius dengan peubah penjelas X pada sumbu mendatar dan peubah respon Y pada sumbu tegak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau posisi rata-rata Y pada separuh kiri sumbu X dibanding separuh kanan sumbu X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data suhu ruangan (&deg;C) vs waktu pendinginan kopi (menit): saat suhu ruangan naik, waktu pendinginan memanjang sehingga titik bergerak naik ke kanan (hubungan positif). Pada data umur mobil vs harga jual: titik bergerak turun ke kanan (hubungan negatif). Latihan: arah apa yang muncul antara jarak tempuh lari dan sisa bahan bakar tangki? (Kunci: negatif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi visual arah hubungan dua peubah kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat visual sebelum menaksir tanda kemiringan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar sumbu mendatar dan tegak sehingga makna hubungan terbalik.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa aspek bentuk, kekuatan sebaran, dan pencilan secara bersama-sama pada satu diagram sebar (Montgomery et al., 2021, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk: linier vs melengkung</li>
    <li>Kekuatan: titik rapat di sekitar garis vs tersebar lebar</li>
    <li>Titik pencilan atau titik ungkit jauh pada sumbu X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan diagram sebar yang lengkap selalu mengulas empat unsur baku: <em>bentuk</em> (form), <em>arah</em> (direction), <em>kekuatan</em> (strength), dan <em>penyimpangan khusus</em> (outliers/clusters).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa empat unsur tersebut untuk setiap grafik yang dianalisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu himpunan data memperlihatkan titik rapat mengikuti garis turun, kecuali satu titik di kanan atas yang jauh terpisah. Laporan yang benar tidak hanya menyebut 'negatif kuat', melainkan mencatat adanya satu pencilan berpengaruh. Latihan: sebutkan empat unsur untuk awan titik naik perlahan dengan satu klaster terpisah. (Kunci: bentuk linier, arah positif, kekuatan sedang/lemah, ada dua kelompok terpisah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kualitatif empat unsur diagram sebar.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah pilih model pada data berkelompok atau nonlinier.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyebut 'berhubungan positif' tanpa melaporkan kelengkungan atau pencilan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun putusan apakah data siap dimodelkan dengan regresi linier sederhana, perlu transformasi, atau perlu pemisahan kelompok (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linier rapat/sedang: lanjut ke kuadrat terkecil</li>
    <li>Pola melengkung jelas: tunda regresi linier murni</li>
    <li>Ada kelompok berbeda: selidiki peubah pembeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak semua data yang menunjukkan hubungan kuat layak langsung dipasang garis lurus; bentuk lengkung seperti kurva U menandakan model linier sederhana akan menghasilkan bias sistematis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil keputusan tiga cabang: lanjut, selidiki pencilan, atau ubah bentuk model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diagram sebar kecepatan mobil (X) vs konsumsi bahan bakar (Y) membentuk kurva U (boros saat terlalu pelan maupun terlalu cepat), maka regresi linier sederhana bukan pilihan tepat. Latihan: apa keputusan terbaik bila satu titik ternyata salah ketik satuan? (Kunci: koreksi atau tandai titik salah input lalu periksa ulang diagram sebar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penambilan keputusan pemodelan berdasarkan bukti visual.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar ke perumusan model Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan garis lurus pada kurva berbentuk U atau L.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan temuan diagram sebar termasuk skala sumbu, ukuran contoh n, dan koordinat titik mencolok (Weisberg, 2014, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat nama dan satuan kedua sumbu</li>
    <li>Mencatat jumlah titik n dan rentang [x<sub>min</sub>, x<sub>max</sub>]</li>
    <li>Mencatat koordinat titik pencilan bila ada</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan visual yang rapi wajib mencantumkan rentang X dan Y sehingga pembaca tahu apakah sumbu terpotong atau diperluas secara tidak wajar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan templat singkat: n, rentang X, rentang Y, empat unsur pola, dan koordinat anomali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: n = 20 | X = luas rumah [40, 180] m<sup>2</sup> | Y = harga [300, 1500] juta Rp | pola: linier positif cukup rapat | anomali: titik (175, 420) jauh di bawah tren. Latihan: mengapa koordinat (175, 420) penting dicatat sejak awal? (Kunci: karena terletak di ujung kanan X dan menyimpang jauh, berpotensi menarik garis ke bawah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pencatatan eksplorasi grafik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keterlacakan saat menyusun laporan kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menuliskan satuan pengukuran di samping label sumbu.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan sebaran vertikal pada diagram sebar dengan besarnya sisaan yang akan muncul setelah garis dipasang (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar pita vertikal titik terhadap garis tren</li>
    <li>Keseragaman lebar pita dari kiri ke kanan</li>
    <li>Tanda awal penyebaran bentuk kipas (heteroskedastisitas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika jarak vertikal titik-titik ke garis tren makin melebar seiring bertambahnya X (pola corong/kipas), maka sisaan model kelak tidak akan memiliki ragam konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan lebar sebaran vertikal di sepertiga kiri grafik versus sepertiga kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data pendapatan rumah tangga (X) vs belanja liburan (Y), pada pendapatan rendah titik berjarak &plusmn;1 juta, sedangkan pada pendapatan tinggi berjarak &plusmn;10 juta. Ini sinyal awal ragam tak konstan. Latihan: ke mana rujukan analisis formal ragam sisaan tak konstan? (Kunci: Buku 20 tentang diagnostik regresi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengamatan dini keseragaman lebar sisaan langsung dari diagram sebar.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi pengantar intuitif bagi pemeriksaan sisaan Bab 10 dan Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pola kipas melebar tidak memengaruhi keandalan garis ramalan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk model regresi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan persamaan matematis model regresi linier sederhana populasi, memisahkan komponen garis sistematis dari suku galat acak.</p>

  <details>
  <summary><h3>A. Intersep dan kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami notasi dan makna parameter populasi intersep &beta;<sub>0</sub> dan kemiringan &beta;<sub>1</sub> serta pembedaannya dari taksiran contoh b<sub>0</sub>, b<sub>1</sub> (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model populasi: Y<sub>i</sub> = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i</sub> + &epsilon;<sub>i</sub></li>
    <li>Garis taksiran contoh: y&#770;<sub>i</sub> = b<sub>0</sub> + b<sub>1</sub>x<sub>i</sub></li>
    <li>Beda parameter tetap (&beta;) vs statistik contoh (b)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model populasi membedakan bagian tetap <em>intersep</em> (&beta;<sub>0</sub>) dan <em>kemiringan</em> (&beta;<sub>1</sub>) yang tidak diketahui, serta taksiran dari data contoh yaitu b<sub>0</sub> dan b<sub>1</sub> (sering juga ditulis &beta;&#770;<sub>0</sub>, &beta;&#770;<sub>1</sub>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simbol Yunani untuk populasi dan huruf Latin/topi untuk taksiran contoh secara konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model populasi tertulis Y<sub>i</sub> = 50 + 2,5x<sub>i</sub> + &epsilon;<sub>i</sub>, maka &beta;<sub>0</sub> = 50 dan &beta;<sub>1</sub> = 2,5. Dari data contoh 10 pengamatan, kita mungkin memperoleh b<sub>0</sub> = 48,7 dan b<sub>1</sub> = 2,61. Latihan: sebutkan perbedaan antara y&#770;<sub>i</sub> dan E(Y<sub>i</sub>). (Kunci: E(Y<sub>i</sub>) adalah rata-rata populasi sejati, sedangkan y&#770;<sub>i</sub> adalah taksirannya dari contoh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan notasi parameter populasi vs statistik contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa baku di seluruh Buku 19 dan Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis y&#770;<sub>i</sub> = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i</sub> + &epsilon;<sub>i</sub> (mencampurkan taksiran contoh dengan galat populasi).</p>
  </details>

  <details>
  <summary><h3>B. Suku sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan suku galat populasi (&epsilon;<sub>i</sub>) yang tak teramati dari sisaan contoh (e<sub>i</sub>) yang dapat dihitung dari data (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat populasi &epsilon;<sub>i</sub> = Y<sub>i</sub> &minus; (&beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i</sub>)</li>
    <li>Sisaan contoh e<sub>i</sub> = y<sub>i</sub> &minus; (b<sub>0</sub> + b<sub>1</sub>x<sub>i</sub>)</li>
    <li>Asumsi dasar E(&epsilon;<sub>i</sub>) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku galat acak &epsilon;<sub>i</sub> mewakili seluruh faktor lain yang memengaruhi Y di luar X serta kesalahan pengukuran. Karena &beta;<sub>0</sub> dan &beta;<sub>1</sub> tidak diketahui, kita menaksir &epsilon;<sub>i</sub> memakai sisaan teramati e<sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tanda selalu: Aktual dikurangi Dugaan (Y &minus; &mu; atau y &minus; y&#770;).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila model sejati adalah Y = 10 + 3x + &epsilon; dan titik teramati (2, 18), maka nilai galat sejatinya &epsilon; = 18 &minus; 16 = +2. Jika garis taksiran kita y&#770; = 9 + 3,2x, maka dugaan di x = 2 ialah 15,4 sehingga sisaan e = 18 &minus; 15,4 = +2,6. Latihan: mengapa e tidak selalu sama dengan &epsilon;? (Kunci: karena b<sub>0</sub> dan b<sub>1</sub> hanyalah taksiran contoh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembedaan konseptual antara &epsilon; dan e beserta asumsi rata-rata nol.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi Bab 10 (sisaan) dan inferensi Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sisaan e<sub>i</sub> sama persis dengan galat sejati &epsilon;<sub>i</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan model regresi linier sederhana lengkap untuk tiga skenario bidang ilmu berbeda (Wackerly et al., 2008, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model ekonomi: pendapatan vs pengeluaran</li>
    <li>Model pertanian: dosis pupuk vs hasil panen</li>
    <li>Model fisika/teknik: beban vs perpanjangan pegas dengan variasi ukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat 'linier' dalam regresi linier sederhana merujuk pada <em>linieritas dalam parameter</em> (&beta;<sub>0</sub> dan &beta;<sub>1</sub>), bukan semata-mata harus berbentuk garis lurus pada X mentah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan definisi X, Y, satuan keduanya, dan rumus model lengkap beserta indeks i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh model pertanian: Y<sub>i</sub> = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i</sub> + &epsilon;<sub>i</sub> (i = 1, ..., n), di mana x<sub>i</sub> adalah dosis pupuk (kg/ha) dan Y<sub>i</sub> adalah hasil gabah (ton/ha). Latihan: apakah model Y = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sup>2</sup> + &epsilon; masih linier dalam parameter? (Kunci: ya, karena &beta;<sub>0</sub> dan &beta;<sub>1</sub> berpangkat satu dan tidak saling dikalikan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan notasi model ke beragam konteks ilmiah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perumusan model untuk soal cerita Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan indeks pengamatan i dan suku galat &epsilon;<sub>i</sub> pada model teoretis.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan komponen model dan kesesuaian satuan parameter &beta;<sub>0</sub> dan &beta;<sub>1</sub> (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan &beta;<sub>0</sub> sama dengan satuan Y</li>
    <li>Satuan &beta;<sub>1</sub> sama dengan satuan Y per satuan X</li>
    <li>Satuan &epsilon;<sub>i</sub> sama dengan satuan Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dimensi merupakan cara tercepat memverifikasi rumusan model: setiap suku di sisi kanan persamaan Y<sub>i</sub> = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i</sub> + &epsilon;<sub>i</sub> harus memiliki satuan fisis yang identik dengan Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan setiap suku di bawah persamaan dan periksa pencoretan satuan pada &beta;<sub>1</sub>x<sub>i</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Y dalam rupiah dan X dalam unit barang, maka &beta;<sub>0</sub> bersatuan rupiah, &beta;<sub>1</sub> bersatuan rupiah/unit, hasil kali &beta;<sub>1</sub>x<sub>i</sub> bersatuan (rupiah/unit)&times;unit = rupiah, dan &epsilon;<sub>i</sub> bersatuan rupiah. Latihan: apa satuan &beta;<sub>1</sub> jika X adalah suhu (&deg;C) dan Y adalah daya listrik (kWh)? (Kunci: kWh/&deg;C.)</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi dimensi pada persamaan regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir koefisien pada Bab 7 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis satuan &beta;<sub>1</sub> sama dengan satuan Y saja tanpa membagi satuan X.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan spesifikasi model teoretis dan model dugaan contoh secara terpisah dan jelas (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan persamaan populasi untuk teori</li>
    <li>Menuliskan persamaan garis dugaan untuk prediksi</li>
    <li>Mencantumkan definisi variabel dan rentang domain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan tertulis antara 'Model Populasi' dan 'Persamaan Regresi Dugaan' mencegah kerancuan notasi di dalam laporan penelitian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan blok spesifikasi dua baris ditambah keterangan satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: Model populasi: Y<sub>i</sub> = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i</sub> + &epsilon;<sub>i</sub>. Garis dugaan (n = 12, X &isin; [10, 40] &deg;C): y&#770; = 15,2 + 1,85x. Latihan: sebutkan komponen mana yang hilang bila seseorang menulis 'y&#770; = 15,2 + 1,85x + &epsilon;'. (Kunci: simbol &epsilon; tidak seharusnya ada pada garis dugaan y&#770;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kerapian notasi spesifikasi model.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebelum penurunan metode kuadrat terkecil Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan suku galat acak &epsilon; di dalam persamaan prediksi y&#770;.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Garis kuadrat terkecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode kuadrat terkecil biasa (OLS) yang memilih b0 dan b1 untuk meminimalkan jumlah kuadrat sisaan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan fungsi tujuan jumlah kuadrat sisaan Q(b<sub>0</sub>, b<sub>1</sub>) dan menurunkan persamaan normal (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tujuan Q = &Sigma;(y<sub>i</sub> &minus; b<sub>0</sub> &minus; b<sub>1</sub>x<sub>i</sub>)<sup>2</sup></li>
    <li>Turunan parsial &part;Q/&part;b<sub>0</sub> = 0 dan &part;Q/&part;b<sub>1</sub> = 0</li>
    <li>Dua persamaan normal simultan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode <em>kuadrat terkecil biasa</em> (ordinary least squares, OLS) mencari pasangan (b<sub>0</sub>, b<sub>1</sub>) yang meminimalkan Q(b<sub>0</sub>, b<sub>1</sub>) = &Sigma;(y<sub>i</sub> &minus; b<sub>0</sub> &minus; b<sub>1</sub>x<sub>i</sub>)<sup>2</sup>. Syarat stasioner menghasilkan dua <em>persamaan normal</em>: nb<sub>0</sub> + b<sub>1</sub>&Sigma;x<sub>i</sub> = &Sigma;y<sub>i</sub> dan b<sub>0</sub>&Sigma;x<sub>i</sub> + b<sub>1</sub>&Sigma;x<sub>i</sub><sup>2</sup> = &Sigma;x<sub>i</sub>y<sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n, &Sigma;x<sub>i</sub>, &Sigma;y<sub>i</sub>, &Sigma;x<sub>i</sub><sup>2</sup>, dan &Sigma;x<sub>i</sub>y<sub>i</sub> lalu selesaikan kedua persamaan normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data (1, 2), (2, 4), (3, 5): n = 3, &Sigma;x = 6, &Sigma;y = 11, &Sigma;x<sup>2</sup> = 14, &Sigma;xy = 25. Persamaan normal: 3b<sub>0</sub> + 6b<sub>1</sub> = 11 dan 6b<sub>0</sub> + 14b<sub>1</sub> = 25. Kalikan persamaan pertama dengan 2 lalu kurangkan: 2b<sub>1</sub> = 3 &rarr; b<sub>1</sub> = 1,5. Substitusi: 3b<sub>0</sub> + 9 = 11 &rarr; b<sub>0</sub> = 2/3 &asymp; 0,667. Latihan: cek nilai Q(2/3, 1,5). (Kunci: sisaan (&minus;1/6, +2/6, &minus;1/6), Q = 1/36 + 4/36 + 1/36 = 1/6 &asymp; 0,167.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan dan pemecahan persamaan normal untuk data kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis bagi rumus cepat Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi jumlah kuadrat atau salah tanda saat mengurangkan kedua persamaan normal.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa bahwa pasangan (b<sub>0</sub>, b<sub>1</sub>) memenuhi kedua sifat aljabar wajib garis kuadrat terkecil (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat 1: jumlah seluruh sisaan &Sigma;e<sub>i</sub> = 0</li>
    <li>Sifat 2: garis selalu melewati titik pusat (x&#772;, y&#772;)</li>
    <li>Sifat 3: &Sigma;x<sub>i</sub>e<sub>i</sub> = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi persamaan normal selalu menjamin dua cek cepat bebas kalkulator berat: (1) &Sigma;e<sub>i</sub> = 0, (2) b<sub>0</sub> + b<sub>1</sub>x&#772; = y&#772;, dan (3) &Sigma;x<sub>i</sub>e<sub>i</sub> = 0 (sisaan tak berkorelasi linier dengan X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan (b<sub>0</sub>, b<sub>1</sub>) kembali ke ketiga sifat cek tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada hasil Bab 4A (b<sub>0</sub> = 2/3, b<sub>1</sub> = 1,5, x&#772; = 2, y&#772; = 11/3): b<sub>0</sub> + b<sub>1</sub>x&#772; = 2/3 + 3 = 11/3 = y&#772; (cocok!). Sisaan e = (&minus;1/6, +2/6, &minus;1/6) memberi &Sigma;e = 0 (cocok!) dan &Sigma;xe = 1(&minus;1/6) + 2(2/6) + 3(&minus;1/6) = 0 (cocok!). Latihan: apakah garis y&#770; = 1 + x memenuhi sifat 1? (Kunci: &Sigma;e = 0+1+1 = 2 &ne; 0, gagal.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit identitas wajib solusi OLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan verifikasi setelah setiap perhitungan garis.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan garis hasil hitung tanpa memverifikasi bahwa ia melewati (x&#772;, y&#772;).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa solusi kuadrat terkecil merupakan titik minimum global unik ketika tidak semua x<sub>i</sub> bernilai sama (Wackerly et al., 2008, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keunikan: S<sub>xx</sub> = &Sigma;(x<sub>i</sub> &minus; x&#772;)<sup>2</sup> positif</li>
    <li>Jika semua x<sub>i</sub> sama, kemiringan b<sub>1</sub> tak terdefinisi</li>
    <li>Sifat minimum unik dari fungsi kuadrat cembung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama terdapat variasi pada nilai X (artinya ada minimal dua nilai x<sub>i</sub> berbeda sehingga S<sub>xx</sub> &gt; 0), fungsi Q(b<sub>0</sub>, b<sub>1</sub>) berbentuk parabola cembung ketat dengan satu titik minimum tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan minimal ada dua nilai X berbeda sebelum menerapkan rumus OLS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seluruh pengamatan diambil pada X = 5 (yaitu (5, 10), (5, 12), (5, 14)), maka S<sub>xx</sub> = 0 sehingga kita tidak bisa menentukan kemiringan garis! Latihan: berapa nilai S<sub>xx</sub> untuk data x = (2, 2, 2, 2)? (Kunci: 0, garis OLS tidak unik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat eksistensi dan ketunggalan solusi kuadrat terkecil.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar teoretis Bab 4A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus b<sub>1</sub> ketika semua pengamatan memiliki nilai X identik.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat seluruh jumlah dasar (n, &Sigma;x, &Sigma;y, &Sigma;x<sup>2</sup>, &Sigma;xy), persamaan normal, dan nilai Q minimum secara rapi (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkas lima jumlah dasar</li>
    <li>Hasil b<sub>0</sub> dan b<sub>1</sub> beserta ketelitian desimal</li>
    <li>Nilai minimum SSE = Q(b<sub>0</sub>, b<sub>1</sub>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyimpan lima jumlah dasar memungkinkan siapa saja menghitung ulang b<sub>0</sub>, b<sub>1</sub>, dan SSE (jumlah kuadrat sisaan) tanpa mengulang penjumlahan dari awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan minimal empat angka desimal di tahap antara sebelum membulatkan hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: n = 3, &Sigma;x = 6, &Sigma;y = 11, &Sigma;x<sup>2</sup> = 14, &Sigma;xy = 25 &rarr; b<sub>0</sub> = 0,6667, b<sub>1</sub> = 1,5000, SSE = 0,1667. Latihan: mengapa pembulatan terlalu dini pada b<sub>1</sub> berbahaya? (Kunci: mengubah nilai b<sub>0</sub> dan merusak identitas &Sigma;e = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar ketelitian numerik pencatatan OLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan templat tabel kerja Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan b<sub>1</sub> menjadi 1 angka desimal lalu memakainya untuk menghitung b<sub>0</sub>.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan nilai Q garis kuadrat terkecil terhadap dua garis tebakan lain pada data yang sama (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung Q untuk garis tebakan visual</li>
    <li>Menghitung Q untuk garis konstan y&#770; = y&#772;</li>
    <li>Memverifikasi bahwa Q<sub>OLS</sub> selalu terkecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis mendatar y&#770; = y&#772; menghasilkan Q = S<sub>yy</sub> = &Sigma;(y<sub>i</sub> &minus; y&#772;)<sup>2</sup> (jumlah kuadrat total). Setiap garis OLS dengan b<sub>1</sub> &ne; 0 pasti memberi SSE &lt; S<sub>yy</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai SSE garis OLS langsung terhadap nilai S<sub>yy</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data (1, 2), (2, 4), (3, 5) dengan y&#772; = 11/3: S<sub>yy</sub> = (2&minus;11/3)<sup>2</sup> + (4&minus;11/3)<sup>2</sup> + (5&minus;11/3)<sup>2</sup> = 25/9 + 1/9 + 16/9 = 42/9 &asymp; 4,667. Sementara SSE garis OLS hanya 0,167 (turun sangat drastis!). Latihan: jika garis OLS memberi SSE = 5 pada data itu, apa artinya? (Kunci: pasti ada kesalahan hitung karena SSE tidak pernah melebihi S<sub>yy</sub> = 4,667.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perbandingan langsung efisiensi garis OLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1E dan Bab 4A dengan gagasan pengurangan ragam (R<sup>2</sup> di Buku 20).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji batas atas SSE &le; S<sub>yy</sub> saat memeriksa jawaban.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa ketiga identitas sisaan (&Sigma;e = 0, &Sigma;xe = 0, dan &Sigma;y&#770;e = 0) pada solusi kuadrat terkecil (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&Sigma;e<sub>i</sub> = 0 (rata-rata sisaan nol)</li>
    <li>&Sigma;x<sub>i</sub>e<sub>i</sub> = 0 (tegak lurus terhadap X)</li>
    <li>&Sigma;y&#770;<sub>i</sub>e<sub>i</sub> = 0 (tegak lurus terhadap nilai dugaan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara geometris, vektor sisaan e tegak lurus (ortogonal) terhadap kolom 1, kolom x, dan vektor ramalan y&#770;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan y&#770;<sub>i</sub> dengan e<sub>i</sub> untuk tiap baris lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 4A: y&#770; = (2,167, 3,667, 5,167) dan e = (&minus;0,167, +0,333, &minus;0,167). Maka &Sigma;y&#770;<sub>i</sub>e<sub>i</sub> = (2,167)(&minus;0,167) + (3,667)(0,333) + (5,167)(&minus;0,167) = (&minus;1/6)(13/6 + 31/6) + (2/6)(22/6) = &minus;44/36 + 44/36 = 0! Latihan: berapa nilai rata-rata dari y&#770;<sub>i</sub>? (Kunci: selalu sama dengan y&#772; = 11/3.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan sifat ortogonalitas sisaan OLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum rumus ringkas kemiringan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira &Sigma;e<sub>i</sub> = 0 sudah membuktikan tidak ada pola melengkung pada data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menghitung kemiringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyederhanakan persamaan normal menjadi rumus langsung b1 = Sxy / Sxx yang cepat, stabil secara numerik, dan mudah dipakai.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kemiringan b<sub>1</sub> menggunakan bentuk deviasi S<sub>xy</sub> / S<sub>xx</sub> dan bentuk jumlah mentah (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>S<sub>xx</sub> = &Sigma;(x<sub>i</sub> &minus; x&#772;)<sup>2</sup> = &Sigma;x<sub>i</sub><sup>2</sup> &minus; n x&#772;<sup>2</sup></li>
    <li>S<sub>xy</sub> = &Sigma;(x<sub>i</sub> &minus; x&#772;)(y<sub>i</sub> &minus; y&#772;) = &Sigma;x<sub>i</sub>y<sub>i</sub> &minus; n x&#772;y&#772;</li>
    <li>Rumus kemiringan: b<sub>1</sub> = S<sub>xy</sub> / S<sub>xx</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari kedua persamaan normal pada Bab 4A, eliminasi b<sub>0</sub> menghasilkan rumus tertutup yang sangat ringkas: b<sub>1</sub> = S<sub>xy</sub> / S<sub>xx</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih bentuk deviasi bila x&#772; dan y&#772; bulat; gunakan rumus mentah bila rata-rata berupa desimal panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 1B: (1, 12), (2, 17), (3, 21), (4, 26), (5, 34), n = 5, x&#772; = 3, y&#772; = 22. Deviasi x: (&minus;2, &minus;1, 0, 1, 2) &rarr; S<sub>xx</sub> = 4+1+0+1+4 = 10. Deviasi y: (&minus;10, &minus;5, &minus;1, 4, 12). Maka S<sub>xy</sub> = (&minus;2)(&minus;10) + (&minus;1)(&minus;5) + 0(&minus;1) + 1(4) + 2(12) = 20+5+0+4+24 = 53. Jadi b<sub>1</sub> = 53/10 = 5,3. Latihan: cek S<sub>xx</sub> memakai &Sigma;x<sup>2</sup> &minus; n x&#772;<sup>2</sup>. (Kunci: 55 &minus; 5(9) = 10.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan b<sub>1</sub> lewat rumus deviasi dan rumus jumlah mentah.</p>

  <h4>Keterkaitan</h4>
  <p>Lanjutan langsung dari Bab 4A; dipakai ulang pada Bab 6 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi S<sub>xy</sub> dengan S<sub>yy</sub> alih-alih S<sub>xx</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa tanda, besaran, dan kesetaraan hasil b<sub>1</sub> terhadap kemiringan antar pasangan titik ujung (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek tanda S<sub>xy</sub> cocok dengan arah diagram sebar</li>
    <li>Pastikan S<sub>xx</sub> selalu positif ketat</li>
    <li>Bandingkan nilai b<sub>1</sub> dengan kemiringan kasar (&Delta;y/&Delta;x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena S<sub>xx</sub> selalu positif, tanda kemiringan b<sub>1</sub> sepenuhnya ditentukan oleh tanda S<sub>xy</sub>: positif jika X dan Y cenderung bergerak searah, negatif jika berlawanan arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek kewajaran kasar (y<sub>max</sub> &minus; y<sub>min</sub>)/(x<sub>max</sub> &minus; x<sub>min</sub>) sebagai pembanding skala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 5A, selisih ujung adalah (34 &minus; 12)/(5 &minus; 1) = 22/4 = 5,5, sangat dekat dengan b<sub>1</sub> = 5,3! Bila hitungan Anda menghasilkan 53 atau 0,53, cek segera faktor pembagi S<sub>xx</sub>. Latihan: jika S<sub>xy</sub> = &minus;24 dan S<sub>xx</sub> = 12, berapa b<sub>1</sub>? (Kunci: &minus;2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Cek kewajaran tanda dan orde besaran b<sub>1</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah letak koma desimal atau pembagi tertukar.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung S<sub>xx</sub> menjadi negatif karena lupa menguadratkan tanda minus.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan pengaruh perubahan skala atau pergeseran satuan X dan Y terhadap nilai numerik b<sub>1</sub> (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran X + c atau Y + d tidak mengubah b<sub>1</sub></li>
    <li>Mengalikan Y dengan k mengalikan b<sub>1</sub> dengan k</li>
    <li>Mengalikan X dengan m membagi b<sub>1</sub> dengan m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggeser asal pengukuran (misalnya dari tahun 2020 menjadi t = tahun &minus; 2020) menjaga nilai b<sub>1</sub> tetap sama persis, sementara mengubah satuan (misalnya meter ke sentimeter) menskalakan b<sub>1</sub> secara proporsional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan b<sub>1,baru</sub> = (k/m) b<sub>1,lama</sub> saat Y* = kY + d dan X* = mX + c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 5A, b<sub>1</sub> = 5,3 ribu rupiah/unit. Jika Y diubah ke rupiah penuh (k = 1000), maka b<sub>1,baru</sub> = 5.300 rupiah/unit. Jika X diubah ke lusin (m = 1/12), maka b<sub>1,baru</sub> = 5,3 / (1/12) = 63,6 ribu rupiah/lusin. Latihan: apakah menambah 10 ke semua nilai Y mengubah b<sub>1</sub>? (Kunci: tidak, b<sub>1</sub> tetap 5,3.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas b<sub>1</sub> terhadap transformasi linier satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemahaman konversi satuan pada soal cerita Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira b<sub>1</sub> tidak berubah saat satuan X diganti dari kilogram ke gram.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan S<sub>xx</sub>, S<sub>xy</sub>, nilai b<sub>1</sub>, dan satuan eksplisitnya dalam catatan perhitungan standar (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai S<sub>xx</sub> beserta satuan (X<sup>2</sup>)</li>
    <li>Nilai S<sub>xy</sub> beserta satuan (X&middot;Y)</li>
    <li>Rasio b<sub>1</sub> = S<sub>xy</sub> / S<sub>xx</sub> beserta satuan (Y/X)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan S<sub>xx</sub> dan S<sub>xy</sub> secara terpisah mempermudah pengecekan saat b<sub>1</sub> dipakai ulang untuk menghitung b<sub>0</sub>, galat baku di Buku 20, atau korelasi di Buku 22.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketiga angka dalam satu baris berurutan agar mudah diaudit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan contoh: S<sub>xx</sub> = 10 (unit<sup>2</sup>) | S<sub>xy</sub> = 53 (unit&middot;ribu Rp) | b<sub>1</sub> = 5,3 (ribu Rp/unit). Latihan: sebutkan satuan S<sub>xy</sub> bila X dalam jam dan Y dalam skor. (Kunci: jam&middot;skor.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kerapian arsip perhitungan kemiringan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan tabel regresi Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan satuan saat menuliskan nilai b<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah kemiringan b<sub>1</sub> yang telah dihitung benar-benar menghilangkan tren linier pada sisaan (&Sigma;(x<sub>i</sub> &minus; x&#772;)e<sub>i</sub> = 0) (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis sisaan dalam bentuk (y<sub>i</sub> &minus; y&#772;) &minus; b<sub>1</sub>(x<sub>i</sub> &minus; x&#772;)</li>
    <li>Cek bahwa &Sigma;(x<sub>i</sub> &minus; x&#772;)e<sub>i</sub> = S<sub>xy</sub> &minus; b<sub>1</sub>S<sub>xx</sub> = 0</li>
    <li>Pastikan tak ada tren tersisa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas &Sigma;(x<sub>i</sub> &minus; x&#772;)e<sub>i</sub> = S<sub>xy</sub> &minus; b<sub>1</sub>S<sub>xx</sub> adalah bukti aljabar langsung bahwa pemilihan b<sub>1</sub> = S<sub>xy</sub>/S<sub>xx</sub> adalah satu-satunya nilai yang membuat sisaan bebas dari korelasi linier terhadap X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi S<sub>xy</sub> &minus; b<sub>1</sub>S<sub>xx</sub> untuk memastikan hasilnya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 5A: S<sub>xy</sub> &minus; b<sub>1</sub>S<sub>xx</sub> = 53 &minus; (5,3)(10) = 0! Andai seseorang salah menghitung b<sub>1</sub> = 5,0, maka sisaan masih menyimpan tren sisa +3 terhadap X. Latihan: berapa nilai S<sub>xy</sub> &minus; b<sub>1</sub>S<sub>xx</sub> bila b<sub>1</sub> = 5,5? (Kunci: 53 &minus; 55 = &minus;2, masih ada sisa tren negatif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit matematis ketepatan nilai kemiringan b<sub>1</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum masuk ke perhitungan intersep Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa ketepatan b<sub>1</sub> hanya lewat satu titik data tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Menghitung intersep</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan perhitungan intersep b0 setelah kemiringan b1 diketahui, menggunakan syarat wajib bahwa garis melewati titik pusat data (x-rata-rata, y-rata-rata).</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung intersep b<sub>0</sub> = y&#772; &minus; b<sub>1</sub>x&#772; dengan memanfaatkan nilai b<sub>1</sub> dan rata-rata kedua peubah (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus langsung: b<sub>0</sub> = y&#772; &minus; b<sub>1</sub>x&#772;</li>
    <li>Ketergantungan b<sub>0</sub> pada ketepatan b<sub>1</sub></li>
    <li>Pembentukan persamaan garis lengkap y&#770; = b<sub>0</sub> + b<sub>1</sub>x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari persamaan normal pertama nb<sub>0</sub> + b<sub>1</sub>&Sigma;x<sub>i</sub> = &Sigma;y<sub>i</sub>, membagi kedua ruas dengan n langsung menghasilkan rumus intersep: b<sub>0</sub> = y&#772; &minus; b<sub>1</sub>x&#772;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung x&#772; dan y&#772;, ambil b<sub>1</sub> dengan ketelitian penuh, lalu kurangkan b<sub>1</sub>x&#772; dari y&#772;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan data Bab 5A (x&#772; = 3, y&#772; = 22, b<sub>1</sub> = 5,3): b<sub>0</sub> = 22 &minus; (5,3)(3) = 22 &minus; 15,9 = 6,1. Maka persamaan garis kuadrat terkecil lengkapnya adalah y&#770; = 6,1 + 5,3x. Latihan: hitung b<sub>0</sub> jika x&#772; = 10, y&#772; = 50, dan b<sub>1</sub> = &minus;2,5. (Kunci: b<sub>0</sub> = 50 &minus; (&minus;25) = 75.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan b<sub>0</sub> dan penulisan persamaan garis akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung hasil Bab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar x&#772; dan y&#772; menjadi b<sub>0</sub> = x&#772; &minus; b<sub>1</sub>y&#772; atau menjumlahkan b<sub>1</sub>x&#772; alih-alih mengurangkan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi b<sub>0</sub> terhadap satu nilai dugaan tepat di x = x&#772; dan dua titik ujung data (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek b<sub>0</sub> + b<sub>1</sub>x&#772; tepat sama dengan y&#772;</li>
    <li>Periksa nilai y&#770; di x<sub>min</sub> dan x<sub>max</sub></li>
    <li>Cek apakah tanda b<sub>0</sub> masuk akal secara geometris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun b<sub>0</sub> bernilai negatif pada beberapa kasus (misal saat tren positif curam dan x&#772; besar), itu tetap sah secara matematis selama garis melewati (x&#772;, y&#772;) dan melintas di dekat seluruh titik data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis mental dari (x&#772;, y&#772;) ke sumbu x = 0 memakai kemiringan b<sub>1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada garis y&#770; = 6,1 + 5,3x: di x = 1, y&#770; = 11,4 (data aktual 12); di x = 3, y&#770; = 22,0 (sama dengan y&#772;!); di x = 5, y&#770; = 32,6 (data aktual 34). Latihan: jika b<sub>1</sub> = 2 dan (x&#772;, y&#772;) = (10, 15), berapa b<sub>0</sub> dan wajarkah bernilai negatif? (Kunci: b<sub>0</sub> = 15 &minus; 20 = &minus;5; wajar secara geometris karena garis turun 20 satuan saat mundur ke x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi geometris dan numerik nilai intersep b<sub>0</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit b<sub>1</sub> Bab 5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda negatif b<sub>0</sub> karena menganggap intersep tidak boleh negatif.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak pergeseran titik asal (pemusatan data x* = x &minus; x&#772;) terhadap nilai b<sub>0</sub> (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model terpusat: y&#770; = b<sub>0</sub>* + b<sub>1</sub>(x &minus; x&#772;)</li>
    <li>Pada model terpusat, b<sub>0</sub>* selalu tepat sama dengan y&#772;</li>
    <li>Keuntungan kestabilan numerik dan kemudahan tafsir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila peubah penjelas dipusatkan menjadi x* = x &minus; x&#772;, maka intersep baru b<sub>0</sub>* langsung bermakna 'nilai dugaan rata-rata Y pada nilai rata-rata X', sehingga jauh lebih bermakna secara praktis!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti x dengan (x &minus; x&#772;) ketika nilai x = 0 berada jauh di luar rentang data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 6A, bentuk terpusatnya ialah y&#770; = 22 + 5,3(x &minus; 3). Langsung terlihat bahwa di x = 3 unit, dugaan biaya adalah 22 ribu rupiah. Latihan: tuliskan bentuk terpusat untuk y&#770; = &minus;40 + 3x bila x&#772; = 20. (Kunci: y&#770; = 20 + 3(x &minus; 20).)</p>

  <h4>Batas Cakupan</h4>
  <p>Keunggulan penulisan model dalam bentuk terpusat (centered predictor).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan tafsir intersep Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan b<sub>0</sub> tetap sama ketika sumbu X digeser.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan rumus substitusi b<sub>0</sub>, bentuk standar y&#770; = b<sub>0</sub> + b<sub>1</sub>x, dan bentuk terpusatnya (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan rata-rata x&#772; dan y&#772;</li>
    <li>Menuliskan bentuk standar b<sub>0</sub> + b<sub>1</sub>x</li>
    <li>Menuliskan satuan b<sub>0</sub> sama dengan Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan bentuk standar maupun bentuk terpusat secara berdampingan memudahkan pembaca langsung melihat nilai di x = 0 sekaligus nilai di pusat data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan dua baris persamaan beserta rentang domain X yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan: x&#772; = 3 unit, y&#772; = 22 ribu Rp, b<sub>1</sub> = 5,3 ribu Rp/unit, b<sub>0</sub> = 6,1 ribu Rp. Standar: y&#770; = 6,1 + 5,3x; terpusat: y&#770; = 22 + 5,3(x &minus; 3) (X &isin; [1, 5]). Latihan: sebutkan satuan b<sub>0</sub> dalam contoh itu. (Kunci: ribu rupiah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kerapian arsip persamaan regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan rujukan untuk Bab 7 sampai Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus ketika b<sub>1</sub> bernilai negatif pada b<sub>0</sub> = y&#772; &minus; b<sub>1</sub>x&#772;.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan efek menggeser intersep b<sub>0</sub> naik atau turun terhadap jumlah kuadrat sisaan SSE saat b<sub>1</sub> dijaga tetap (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pergeseran b<sub>0</sub> + &Delta; ke atas dan bawah</li>
    <li>Bukti aljabar: SSE(b<sub>0</sub> + &Delta;) = SSE(b<sub>0</sub>) + n&Delta;<sup>2</sup></li>
    <li>Melihat langsung nilai minimum di &Delta; = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kemiringan b<sub>1</sub> sudah tetap, menggeser garis sejajar sebesar &Delta; akan selalu menaikkan jumlah kuadrat sisaan sebesar tepat n&Delta;<sup>2</sup>!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kenaikan penalti n&Delta;<sup>2</sup> untuk dua nilai pergeseran berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 6A (n = 5, b<sub>0</sub> = 6,1, b<sub>1</sub> = 5,3): menggeser b<sub>0</sub> menjadi 7,1 (&Delta; = +1) menaikkan SSE tepat sebesar 5(1)<sup>2</sup> = 5 satuan tanpa perlu menghitung ulang tiap titik! Latihan: berapa kenaikan SSE bila b<sub>0</sub> digeser ke 5,1? (Kunci: 5(&minus;1)<sup>2</sup> = 5 satuan juga.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian praktis keoptimalan b<sub>0</sub> melalui identitas n&Delta;<sup>2</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan pemahaman mendalam tentang peran intersep.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggeser garis sebesar &Delta; menaikkan SSE hanya sebesar &Delta;<sup>2</sup>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menafsirkan kemiringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan menerjemahkan nilai angka kemiringan b1 ke dalam bahasa substantif yang akurat, terukur, dan bebas klaim sebab-akibat berlebihan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan koefisien kemiringan b<sub>1</sub> sebagai rata-rata perubahan dugaan Y untuk setiap kenaikan satu satuan X (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalimat baku memuat kata 'rata-rata' atau 'dugaan'</li>
    <li>Menyebutkan besaran kenaikan +1 satuan X lengkap dengan satuannya</li>
    <li>Menyebutkan arah naik (b<sub>1</sub> positif) atau turun (b<sub>1</sub> negatif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tafsiran baku b<sub>1</sub> adalah: <em>untuk setiap kenaikan 1 [satuan X], rata-rata (nilai dugaan) [peubah Y] diperkirakan meningkat/menurun sebesar |b<sub>1</sub>| [satuan Y]</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari kata 'pasti menyebabkan' pada data observasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model biaya produksi y&#770; = 6,1 + 5,3x (X dalam unit, Y dalam ribu rupiah): setiap penambahan produksi 1 unit berasosiasi dengan kenaikan rata-rata biaya sebesar 5,3 ribu rupiah (Rp5.300). Untuk b<sub>1</sub> = &minus;2,4 pada umur mobil (tahun) vs harga (juta Rp): setiap bertambah 1 tahun umur mobil, rata-rata harga jual turun Rp2,4 juta. Latihan: tafsirkan b<sub>1</sub> = 0,85 pada jam belajar vs skor ujian. (Kunci: setiap tambahan 1 jam belajar berasosiasi dengan kenaikan rata-rata skor ujian sebesar 0,85 poin.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pola kalimat tafsiran baku untuk b<sub>1</sub> positif maupun negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti keterampilan komunikasi statistik Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kata 'rata-rata' sehingga terdengar seolah setiap pengamatan pasti naik tepat sebesar b<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah besaran praktis (magnitude) dari kemiringan b<sub>1</sub> bermakna bagi pengambil keputusan ketika dikalikan perubahan nyata &Delta;X (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran per perubahan &Delta;X = 10 atau 100 satuan</li>
    <li>Membandingkan b<sub>1</sub>&Delta;X terhadap rentang nilai Y</li>
    <li>Menghindari kekeliruan karena satuan X terlalu kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terkadang b<sub>1</sub> tampak sangat kecil (misalnya 0,002) hanya karena satuan X sangat kecil (misalnya rupiah atau gram). Mengalikannya dengan perubahan realistis &Delta;X langsung menampakkan makna praktisnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perubahan rata-rata &Delta;y&#770; = b<sub>1</sub> &middot; &Delta;X untuk perubahan X yang lazim di lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dosis obat dalam miligram (X) memberi b<sub>1</sub> = 0,04 mmHg/mg pada penurunan tekanan darah (Y), maka kenaikan realistis 100 mg berasosiasi dengan perubahan rata-rata 0,04 &times; 100 = 4 mmHg. Latihan: untuk b<sub>1</sub> = 0,005 kg/gram, berapa perubahan rata-rata Y bila X naik 200 gram? (Kunci: 1 kg.)</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi makna praktis kemiringan lewat penskalaan &Delta;X.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 7A dengan konteks ukuran efek nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut kemiringan tidak berarti hanya karena angkanya kecil akibat satuan X yang mikro.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan interpretasi asosiatif (data pengamatan) dari interpretasi kausal (eksperimen acak terkontrol) (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data observasional hanya menunjukkan asosiasi</li>
    <li>Klaim sebab-akibat memerlukan rancangan eksperimen acak</li>
    <li>Peran peubah perancu (confounding variable)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regresi linier sederhana hanya mengukur pola statistik antara dua peubah; dua hal yang bergerak bersama pada data pengamatan dapat sama-sama dipengaruhi oleh peubah ketiga yang tidak masuk model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kata 'berasosiasi' atau 'diperkirakan berbeda sebesar' pada data survei.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh klasik: data jumlah penjual es krim (X) vs angka tenggelam (Y) memiliki b<sub>1</sub> positif. Tafsiran keliru: es krim menyebabkan tenggelam. Peubah perancu sebenarnya adalah suhu/musim panas! Latihan: pada eksperimen acak pemberian pupuk dengan beberapa dosis, apakah tafsiran kausal lebih kuat? (Kunci: ya, karena pengacakan memutus bias peubah perancu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Batas logika penarikan kesimpulan kausal pada regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan nalar kebijakan sederhana di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata 'mengakibatkan' secara bebas pada data survei tanpa pengacakan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tafsiran kemiringan beserta konteks satuan, perubahan &Delta;X bermakna, dan status desain data (observasional/eksperimen) (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran per +1 satuan X</li>
    <li>Tafsiran per perubahan &Delta;X realistis</li>
    <li>Peringatan batas kausal bila observasional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan tiga lapis ini memastikan pengambil keputusan membaca angka b<sub>1</sub> secara utuh, tidak berlebihan, dan tepat skala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dalam tiga kalimat ringkas berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan contoh: (1) Per +1 m<sup>2</sup> luas rumah, rata-rata harga naik Rp8,2 juta. (2) Per +10 m<sup>2</sup>, naik Rp82 juta. (3) Data survei pasar, sehingga mencerminkan asosiasi, bukan jaminan kausal renovasi. Latihan: ubah contoh (2) untuk +25 m<sup>2</sup>. (Kunci: Rp205 juta.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format pencatatan tafsiran koefisien untuk laporan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 14 dan laporan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyalin angka b<sub>1</sub> dari keluaran hitung tanpa kalimat makna.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan kemiringan dua garis berbeda secara visual dan numerik pada satu diagram sebar yang sama (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis curam (|b<sub>1</sub>| besar) vs garis landai (|b<sub>1</sub>| kecil)</li>
    <li>Garis mendatar (b<sub>1</sub> = 0) berarti tak ada perubahan rata-rata linier</li>
    <li>Dampak memiringkan garis di sekitar titik pusat (x&#772;, y&#772;)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap perbedaan sudut kemiringan garis sekitar titik pusat (x&#772;, y&#772;) langsung mencerminkan perbedaan laju perubahan rata-rata Y per satuan X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua titik pada garis untuk menghitung kembali &Delta;y&#770;/&Delta;x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua program pelatihan memiliki garis nilai ujian: Program A y&#770; = 60 + 2x dan Program B y&#770; = 65 + 1x (x = jam belajar). Untuk x &lt; 5, Program B unggul; di x = 5 keduanya sama (70); untuk x &gt; 5, Program A unggul. Latihan: di x = 10, berapa selisih nilai dugaan A dibanding B? (Kunci: 80 &minus; 75 = 5 poin.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan laju perubahan dua garis regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi Bab 7A dalam konteks perbandingan dua kelompok.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap garis dengan b<sub>1</sub> lebih besar selalu menghasilkan nilai y&#770; lebih tinggi di semua X.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah tafsiran kemiringan b<sub>1</sub> tetap seragam di seluruh rentang X dengan melihat pola sisaan dari kiri ke kanan (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola sisaan datar acak mendukung kemiringan konstan</li>
    <li>Pola sisaan melengkung menandakan kemiringan berubah menurut X</li>
    <li>Sisaan ekstrem di ujung X dapat mendistorsi nilai b<sub>1</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu nilai kemiringan tunggal b<sub>1</sub> hanya adil ditafsirkan bila laju perubahan Y memang serupa di bagian kiri, tengah, dan kanan rentang data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tanda sisaan (positif/negatif) di daerah kiri, tengah, dan kanan secara berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sisaan berpola (+, +, &minus;, &minus;, &minus;, +, +), itu tanda kuat bahwa garis lurus terlalu kaku dan kemiringan sejati berubah mengikuti X (hubungan melengkung). Latihan: bagaimana tanda sisaan yang diharapkan untuk kemiringan konstan yang baik? (Kunci: acak bercampur antara positif dan negatif di seluruh rentang X.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kewajaran keseragaman kemiringan lewat tanda sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan mengantar ke tafsiran intersep Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan satu angka b<sub>1</sub> sebagai konstan padahal pola sisaan jelas melengkung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Menafsirkan intersep dan batasnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kapan intersep b0 memiliki makna fisis yang sah dan kapan ia hanyalah konstanta penyesuai garis tanpa arti nyata.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan intersep b<sub>0</sub> sebagai nilai dugaan rata-rata Y ketika X = 0 dan menilai kelayakan fisis nilai X = 0 (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran matematis: y&#770; saat X = 0</li>
    <li>Uji syarat 1: apakah X = 0 masuk akal secara fisis?</li>
    <li>Uji syarat 2: apakah X = 0 berada dalam/dekat rentang data?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intersep b<sub>0</sub> secara teknis adalah taksiran rata-rata Y ketika X = 0. Namun ia hanya <em>bermakna secara praktis</em> bila kedua syarat terpenuhi: X = 0 mungkin terjadi di dunia nyata dan berada dalam cakupan rentang data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan dua pertanyaan saringan sebelum menulis tafsiran fisis b<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada hubungan tinggi badan dewasa (X = 150&ndash;195 cm) vs berat badan (Y, kg), mungkin didapat y&#770; = &minus;85 + 0,9x. Secara matematis b<sub>0</sub> = &minus;85 kg saat tinggi 0 cm, tetapi secara fisis mustahil dan jauh di luar rentang data! Latihan: pada hubungan jam lembur (X = 0&ndash;20 jam) vs gaji mingguan (Y, ribu Rp), apakah b<sub>0</sub> = 1200 bermakna? (Kunci: ya, itu rata-rata gaji pokok mingguan tanpa lembur.)</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi dua syarat makna praktis intersep b<sub>0</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan tafsir klasik di Bab 12A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan cerita fisis yang tidak masuk akal untuk intersep ketika X = 0 mustahil.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa cara melaporkan intersep yang tak bermakna fisis tanpa menghilangkan nilai numeriknya dari persamaan garis (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>b<sub>0</sub> tetap wajib ditulis dalam persamaan y&#770; = b<sub>0</sub> + b<sub>1</sub>x</li>
    <li>Berikan catatan eksplisit bahwa x = 0 di luar cakupan</li>
    <li>Alternatif pemusatan x* = x &minus; x&#772; agar intersep bermakna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun b<sub>0</sub> tidak memiliki arti substantif di x = 0, ia tetap mutlak diperlukan dalam rumus prediksi agar garis melalui titik pusat (x&#772;, y&#772;).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menghapus b<sub>0</sub> dari rumus hanya karena tafsirnya tak masuk akal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model tinggi vs berat (y&#770; = &minus;85 + 0,9x), tulis: "Intersep &minus;85 berperan sebagai konstanta penyesuai posisi garis; nilai ini tidak ditafsirkan secara fisis karena X = 0 cm berada di luar rentang data [150, 195] cm." Latihan: apa yang terjadi bila seseorang membuang &minus;85 dan memakai y&#770; = 0,9x untuk tinggi 170 cm? (Kunci: prediksi melonjak menjadi 153 kg, salah total!)</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pelaporan b<sub>0</sub> yang bijak dan akurat.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8A dan solusi pemusatan Bab 6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus intersep b<sub>0</sub> yang bernilai negatif agar terlihat 'lebih masuk akal'.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan alasan statistik mengapa ketidakpastian taksiran di X = 0 membesar saat rentang data jauh dari nol (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak (0 &minus; x&#772;) memperbesar dampak kesalahan kemiringan b<sub>1</sub></li>
    <li>Perubahan kecil b<sub>1</sub> menggeser b<sub>0</sub> secara drastis</li>
    <li>Keunggulan pemusatan peubah X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena b<sub>0</sub> = y&#772; &minus; b<sub>1</sub>x&#772;, kesalahan kecil &Delta;b<sub>1</sub> pada kemiringan akan diperbesar sebesar x&#772; kali pada intersep: &Delta;b<sub>0</sub> = &minus;x&#772;&Delta;b<sub>1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan |x&#772;| dengan selisih kemiringan kecil untuk melihat kepekaan b<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika x&#772; = 2000 (misalnya tahun kalender 2000), perubahan kecil b<sub>1</sub> sebesar 0,1 saja langsung menggeser intersep b<sub>0</sub> sebesar 2000 &times; 0,1 = 200 satuan! Itulah mengapa regresi tahun kalender selalu lebih baik digeser menjadi t = tahun &minus; 2000. Latihan: bila x&#772; = 100 dan b<sub>1</sub> meleset 0,5, berapa pergeseran b<sub>0</sub>? (Kunci: 50 satuan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kepekaan numerik intersep terhadap jarak x&#772; dari nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan praktis di balik pemusatan peubah X.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka b<sub>0</sub> selalu setepat nilai rata-rata y&#772; meski x&#772; sangat besar.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat status kelayakan tafsir intersep (bermakna / tidak bermakna fisis) dan bentuk terpusat alternatifnya (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status: bermakna di x = 0 atau hanya konstanta penyesuai</li>
    <li>Alasan singkat (rentang X dan kelayakan fisis)</li>
    <li>Bentuk terpusat bila X = 0 jauh dari data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan ini memastikan pembaca laporan langsung tahu apakah angka b<sub>0</sub> boleh dijadikan acuan titik dasar (baseline) atau tidak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan satu kalimat status tepat di bawah tafsiran kemiringan b<sub>1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: b<sub>0</sub> = 1200 ribu Rp (bermakna fisis; x = 0 jam lembur berada dalam rentang [0, 20] jam dan menyatakan gaji pokok rata-rata). Latihan: buat catatan serupa untuk model tahun kelahiran (1970&ndash;2005) vs penghasilan. (Kunci: b<sub>0</sub> hanya konstanta penyesuai karena X = 0 tidak bermakna; gunakan X* = tahun &minus; 1970.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format standar pelaporan status intersep.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi dokumentasi tafsiran Bab 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tafsiran fisis b<sub>0</sub> tanpa mengecek apakah X = 0 teramati.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah pemaksaan garis melewati titik asal (0, 0) menimbulkan bias sisaan sistematis pada data (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan sisaan model dengan intersep vs tanpa intersep</li>
    <li>Pada model tanpa intersep, &Sigma;e<sub>i</sub> belum tentu nol</li>
    <li>Bahaya memaksa b<sub>0</sub> = 0 tanpa alasan kuat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghapus intersep hanya karena data tampak 'seharusnya nol di nol' dapat merusak kecocokan garis di rentang data yang diamati bila hubungan aslinya sedikit melengkung di dekat nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai SSE dan pola tanda sisaan sebelum memutuskan memakai model tanpa intersep.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data X = (10, 12, 14) dengan Y = (25, 29, 33): garis berintersep memberi y&#770; = 5 + 2x (SSE = 0, semua sisaan nol!). Jika dipaksa lewat (0, 0) memakai y&#770; = b<sub>1</sub>x, garis wajib miring ke atas dan menghasilkan sisaan besar bertanda tak seimbang. Latihan: kapan model tanpa intersep dibahas secara mendalam? (Kunci: Buku 21, Bab 11 tentang regresi tanpa intersep.)</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan terhadap penghapusan intersep prematur.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan batas cakupan ke Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa b<sub>0</sub> = 0 hanya karena 'tidak masuk akal bila X = 0 lalu Y &ne; 0' padahal data jauh dari nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Meramal dengan model</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan garis kuadrat terkecil untuk menghitung ramalan titik (interpolasi vs ekstrapolasi) serta menimbang kewajarannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ramalan titik y&#770;(x<sub>0</sub>) = b<sub>0</sub> + b<sub>1</sub>x<sub>0</sub> untuk nilai baru x<sub>0</sub> di dalam rentang pengamatan (interpolasi) (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi langsung x<sub>0</sub> ke persamaan garis dugaan</li>
    <li>Perbedaan interpolasi (di dalam rentang X) dan ekstrapolasi (di luar rentang X)</li>
    <li>Makna y&#770;(x<sub>0</sub>) sebagai ramalan rata-rata maupun nilai baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk nilai baru x<sub>0</sub>, ramalan titik yang sama y&#770;<sub>0</sub> = b<sub>0</sub> + b<sub>1</sub>x<sub>0</sub> digunakan baik untuk menaksir rata-rata E(Y | X = x<sub>0</sub>) maupun satu pengamatan baru Y<sub>0</sub> (ketidakpastian keduanya baru dibedakan pada selang di Buku 20).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu apakah x<sub>min</sub> &le; x<sub>0</sub> &le; x<sub>max</sub> sebelum melaporkan hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan model biaya produksi y&#770; = 6,1 + 5,3x pada rentang X &isin; [1, 5], ramalan untuk x<sub>0</sub> = 3,5 unit (interpolasi sah) adalah y&#770;(3,5) = 6,1 + 5,3(3,5) = 6,1 + 18,55 = 24,65 ribu rupiah. Latihan: hitung ramalan untuk x<sub>0</sub> = 2,5 unit dan sebutkan jenisnya. (Kunci: 6,1 + 13,25 = 19,35 ribu rupiah, interpolasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ramalan titik dan klasifikasi interpolasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan materi selang kepercayaan dan ramalan Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut ramalan titik sebagai angka pasti tanpa variasi acak.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kewajaran angka ramalan terhadap dua titik tetangga terdekat dan batas fisik peubah Y (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek ramalan berada di antara nilai prediksi x<sub>kiri</sub> dan x<sub>kanan</sub></li>
    <li>Cek batas fisik (misal tidak bernilai negatif bila Y harus positif)</li>
    <li>Deteksi bahaya ekstrapolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk hubungan linier monoton, ramalan interpolasi di x<sub>0</sub> pasti selalu terletak di antara y&#770;(x<sub>kiri</sub>) dan y&#770;(x<sub>kanan</sub>). Jika hasil hitung keluar dari selang itu, pasti ada salah hitung aritmetika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji apit cepat serta uji akal sehat satuan fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x<sub>0</sub> = 3,5 (Bab 9A), y&#770;(3) = 22,0 dan y&#770;(4) = 27,3. Ramalan 24,65 terletak tepat di tengah-tengah keduanya (terverifikasi!). Sebaliknya, jika seseorang meramal berat badan bayi memakai ekstrapolasi umur 50 tahun, hasilnya akan melenceng fantastis. Latihan: jika y&#770;(2) = 16,7 dan y&#770;(3) = 22,0, mungkinkah y&#770;(2,5) = 25,0? (Kunci: tidak mungkin, salah hitung.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit aritmetika dan akal sehat fisik pada ramalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan Bab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil ekstrapolasi yang menabrak batas fisis (misalnya persentase lebih dari 100%).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan tingkat kepercayaan kualitatif ramalan berdasarkan jarak x<sub>0</sub> terhadap pusat data x&#772; (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paling andal di sekitar pusat data x&#772;</li>
    <li>Makin tidak pasti saat mendekati tepi x<sub>min</sub> atau x<sub>max</sub></li>
    <li>Sangat berisiko di luar rentang data (ekstrapolasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak semua ramalan titik memiliki tingkat keandalan yang sama: ramalan di x<sub>0</sub> = x&#772; paling akurat, sedangkan ramalan yang makin jauh dari x&#772; membawa ketidakpastian makin besar akibat galat kemiringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan tiap ramalan sebagai interpolasi pusat, interpolasi tepi, atau ekstrapolasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rentang data suhu X &isin; [15, 35] &deg;C dengan x&#772; = 25 &deg;C: ramalan di 24 &deg;C berkeandalan tinggi (dekat pusat); di 34 &deg;C sedang (tepi); di 50 &deg;C sangat berisiko (ekstrapolasi jauh di mana pola linier dapat patah). Latihan: mana yang lebih andal, meramal di x = 26 &deg;C atau x = 15 &deg;C? (Kunci: 26 &deg;C karena lebih dekat ke x&#772; = 25 &deg;C.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penilaian risiko kualitatif lokasi titik ramalan x<sub>0</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi rumus lebar selang prediksi Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ramalan ekstrapolasi sama akuratnya dengan interpolasi di dekat x&#772;.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan nilai x<sub>0</sub>, substitusi lengkap, hasil y&#770;<sub>0</sub>, satuan, dan label interpolasi/ekstrapolasi (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Input x<sub>0</sub> dan posisinya terhadap [x<sub>min</sub>, x<sub>max</sub>]</li>
    <li>Angka hasil ramalan lengkap dengan satuan</li>
    <li>Peringatan tertulis jika ekstrapolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Label status interpolasi atau ekstrapolasi wajib ditempelkan tepat di sebelah angka ramalan agar pengguna laporan tidak memakainya di luar domain yang sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format: x<sub>0</sub> | status | y&#770;<sub>0</sub> | catatan kehati-hatian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan contoh: x<sub>0</sub> = 3,5 unit | interpolasi [1, 5] | y&#770;<sub>0</sub> = 24,65 ribu Rp | estimasi titik rata-rata biaya. Latihan: buat catatan serupa untuk x<sub>0</sub> = 10 unit pada model yang sama. (Kunci: x<sub>0</sub> = 10 unit | ekstrapolasi jauh di atas [1, 5] | y&#770;<sub>0</sub> = 59,1 ribu Rp | gunakan sangat hati-hati.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pencatatan hasil ramalan titik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penyusunan laporan akhir Bab 16 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyampaikan angka ramalan ekstrapolasi tanpa menandainya sebagai ekstrapolasi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan ramalan di x<sub>0</sub> yang sama dari dua model garis berbeda (garis OLS vs garis rata-rata y&#772;) (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ramalan garis rata-rata: selalu y&#772; berapa pun x<sub>0</sub></li>
    <li>Ramalan garis OLS: y&#772; + b<sub>1</sub>(x<sub>0</sub> &minus; x&#772;)</li>
    <li>Suku koreksi b<sub>1</sub>(x<sub>0</sub> &minus; x&#772;) sebagai nilai tambah X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk terpusat menunjukkan secara transparan bagaimana informasi X mengubah ramalan dari sekadar rata-rata umum y&#772; sebesar b<sub>1</sub>(x<sub>0</sub> &minus; x&#772;).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah y&#770;<sub>0</sub> menjadi komponen rata-rata dasar (y&#772;) ditambah koreksi posisi X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 9A (x&#772; = 3, y&#772; = 22, b<sub>1</sub> = 5,3): untuk x<sub>0</sub> = 5, ramalan dasar = 22, koreksi = 5,3(5 &minus; 3) = +10,6, sehingga y&#770;<sub>0</sub> = 32,6. Latihan: hitung komponen koreksi untuk x<sub>0</sub> = 1. (Kunci: 5,3(1 &minus; 3) = &minus;10,6, sehingga y&#770;<sub>0</sub> = 11,4.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dekomposisi aditif ramalan titik terhadap pusat data.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum masuk ke kajian lengkap sisaan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif koreksi ketika x<sub>0</sub> lebih kecil dari x&#772;.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Sisaan dan maknanya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perhitungan, dekomposisi, dan makna substantif sisaan e_i = y_i - y-topi_i sebagai ukuran ketidaksesuaian garis terhadap data.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisaan lengkap untuk seluruh pengamatan dan memahami arti nilai positif, negatif, dan nol (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus e<sub>i</sub> = y<sub>i</sub> &minus; y&#770;<sub>i</sub></li>
    <li>e<sub>i</sub> positif berarti data aktual di atas ramalan garis</li>
    <li>e<sub>i</sub> negatif berarti data aktual di bawah ramalan garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisaan e<sub>i</sub> merangkum seluruh variasi nilai aktual y<sub>i</sub> yang belum dijelaskan oleh garis regresi dugaan y&#770;<sub>i</sub> = b<sub>0</sub> + b<sub>1</sub>x<sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun empat kolom sejajar: x<sub>i</sub>, y<sub>i</sub>, y&#770;<sub>i</sub>, dan e<sub>i</sub> = y<sub>i</sub> &minus; y&#770;<sub>i</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 5A (y&#770; = 6,1 + 5,3x): (1, 12) &rarr; y&#770;=11,4, e=+0,6; (2, 17) &rarr; y&#770;=16,7, e=+0,3; (3, 21) &rarr; y&#770;=22,0, e=&minus;1,0; (4, 26) &rarr; y&#770;=27,3, e=&minus;1,3; (5, 34) &rarr; y&#770;=32,6, e=+1,4. Perhatikan &Sigma;e = 0,6+0,3&minus;1,0&minus;1,3+1,4 = 0,0! Latihan: hitung jumlah kuadrat sisaan SSE. (Kunci: 0,36+0,09+1,00+1,69+1,96 = 5,10.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan dan tafsiran tanda sisaan per titik data.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1F dan Bab 4F menjadi evaluasi penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan terbalik menjadi y&#770;<sub>i</sub> &minus; y<sub>i</sub> sehingga tanda atas/bawah tertukar.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa identitas aljabar &Sigma;e<sub>i</sub> = 0, &Sigma;x<sub>i</sub>e<sub>i</sub> = 0, serta batas SSE terhadap S<sub>yy</sub> (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah &Sigma;e<sub>i</sub> &approx; 0 (dalam batas pembulatan)</li>
    <li>Cek &Sigma;x<sub>i</sub>e<sub>i</sub> &approx; 0</li>
    <li>Cek SSE = S<sub>yy</sub> &minus; b<sub>1</sub>S<sub>xy</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas pintas SSE = S<sub>yy</sub> &minus; b<sub>1</sub>S<sub>xy</sub> memungkinkan kita memverifikasi jumlah kuadrat sisaan tanpa harus menghitung ulang setiap baris sisaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil penjumlahan &Sigma;e<sub>i</sub><sup>2</sup> dengan rumus pintas S<sub>yy</sub> &minus; b<sub>1</sub>S<sub>xy</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 10A: S<sub>yy</sub> = (&minus;10)<sup>2</sup>+(&minus;5)<sup>2</sup>+(&minus;1)<sup>2</sup>+4<sup>2</sup>+12<sup>2</sup> = 100+25+1+16+144 = 286. Maka S<sub>yy</sub> &minus; b<sub>1</sub>S<sub>xy</sub> = 286 &minus; (5,3)(53) = 286 &minus; 280,9 = 5,10 (tepat sama dengan &Sigma;e<sub>i</sub><sup>2</sup>!). Latihan: cek &Sigma;x<sub>i</sub>e<sub>i</sub>. (Kunci: 1(0,6)+2(0,3)+3(&minus;1,0)+4(&minus;1,3)+5(1,4) = 0,6+0,6&minus;3,0&minus;5,2+7,0 = 0,0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit identitas sisaan dan rumus cepat SSE.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan varians sisaan s<sup>2</sup> = SSE/(n &minus; 2) di Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung SSE dari hasil pembulatan sisaan 1 angka desimal sehingga tidak cocok dengan S<sub>yy</sub> &minus; b<sub>1</sub>S<sub>xy</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan mutu kecocokan garis secara deskriptif melalui ukuran akar kuadrat rata-rata sisaan s = &radic;[SSE/(n &minus; 2)] (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat bebas sisaan adalah n &minus; 2 (dua parameter ditaksir)</li>
    <li>Satuan galat baku sisaan s sama dengan satuan Y</li>
    <li>Arti s sebagai 'simpangan khas' titik data dari garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku regresi s = &radic;[SSE / (n &minus; 2)] mengukur ukuran tipikal jarak vertikal titik data terhadap garis kuadrat terkecil dalam satuan asli Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagilah SSE dengan (n &minus; 2) lalu tarik akar kuadratnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 10A (n = 5, SSE = 5,10): s<sup>2</sup> = 5,10 / (5 &minus; 2) = 1,70, sehingga s = &radic;1,70 &asymp; 1,30 ribu rupiah. Artinya, biaya aktual biasanya meleset sekitar 1,30 ribu rupiah dari garis dugaan. Latihan: mengapa pembaginya n &minus; 2, bukan n? (Kunci: karena dua derajat bebas dipakai untuk menaksir b<sub>0</sub> dan b<sub>1</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tafsiran ukuran tipikal galat sisaan dalam satuan asli Y.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar inferensi galat baku di Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi SSE dengan n atau n &minus; 1 saat menghitung galat baku regresi s.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan daftar sisaan, nilai maksimum |e<sub>i</sub>|, SSE, dan galat baku s dalam laporan ringkas (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SSE dan S<sub>yy</sub></li>
    <li>Galat baku sisaan s beserta satuan</li>
    <li>Titik pengamatan dengan |e<sub>i</sub>| terbesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencatat pengamatan dengan |e<sub>i</sub>| terbesar menyoroti titik mana yang paling menyimpang dan layak diperiksa ulang kebenaran pencatatannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu baris khusus untuk pengamatan dengan sisaan mutlak terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan contoh: SSE = 5,10 | S<sub>yy</sub> = 286 | s = 1,30 ribu Rp | sisaan terbesar: pengamatan ke-5 (5, 34) dengan e<sub>5</sub> = +1,40. Latihan: bandingkan s = 1,30 terhadap rentang Y [12, 34]. (Kunci: s sekitar 5,9% dari rentang 22, cukup rapat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kerapian arsip metrik sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung format tabel Bab 11 dan kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan SSE saja tanpa menyertakan ukuran contoh n dan nilai s.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membaca dampak satu titik bersisaan besar terhadap pergeseran garis kuadrat terkecil (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung garis dengan dan tanpa titik mencolok</li>
    <li>Bandingkan perubahan nilai b<sub>1</sub>, b<sub>0</sub>, dan s</li>
    <li>Kenali sifat kepekaan OLS terhadap pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena OLS meminimalkan <em>kuadrat</em> sisaan, satu pengamatan yang menyimpang 3 kali lebih jauh memberikan penalti 9 kali lebih besar, sehingga dapat menarik garis secara kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan analisis sensitivitas sederhana: pasang ulang garis tanpa titik ekstrem tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika titik ke-5 pada data Bab 10A diubah dari (5, 34) menjadi (5, 44), maka sisaan kuadratnya melonjak drastis dan menarik kemiringan naik tajam dari 5,3 ke 7,3! Latihan: mengapa efeknya menjadi begitu besar? (Kunci: titik itu berada di ujung kanan X dan penaltinya dikuadratkan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemahaman praktis kerentanan OLS terhadap titik pencilan di ujung X.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 dengan diagnostik pencilan berpengaruh di Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik pencilan secara diam-diam tanpa melaporkannya terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah sisaan e<sub>i</sub> memiliki pola tersisa (lengkung, berkelompok, atau melebar) saat diurutkan menurut nilai X (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan pasangan (x<sub>i</sub>, e<sub>i</sub>) dari X terkecil ke terbesar</li>
    <li>Amati perubahan tanda (+, &minus;) secara berurutan</li>
    <li>Tandai pola sistematis yang perlu diperiksa lanjut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola sisaan yang ideal tampak seperti pita datar acak di sekitar garis nol tanpa membentuk lengkungan huruf U, kurva S, ataupun bentuk kipas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan barisan tanda e<sub>i</sub> terurut naik menurut X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data Bab 10A (terurut X = 1..5), barisan sisaan adalah (+0,6, +0,3, &minus;1,0, &minus;1,3, +1,4) atau tanda (+, +, &minus;, &minus;, +). Dengan n = 5 terlalu sedikit untuk uji formal, tetapi bila pola lengkung serupa bertahan pada n = 30, model linier perlu ditinjau ulang! Latihan: ke mana rujukan uji formal plot sisaan? (Kunci: Buku 20, Bab 8 sampai Bab 10.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan visual dan tanda sisaan tingkat awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan jembatan ke diagnostik Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sisaan &Sigma;e = 0 berarti tidak ada kelengkungan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel hitung regresi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merancang templat tabel kerja standar lima sampai tujuh kolom agar perhitungan Sxx, Syy, Sxy, b1, b0, dan SSE berjalan rapi tanpa salah hitung.</p>

  <details>
  <summary><h3>A. Kolom pengamatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kolom nomor indeks i, pengamatan x<sub>i</sub>, dan y<sub>i</sub> beserta baris jumlah dan rata-rata (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom indeks i = 1, ..., n</li>
    <li>Kolom x<sub>i</sub> dan y<sub>i</sub> lengkap dengan satuan di kepala kolom</li>
    <li>Baris bawah khusus Jumlah (&Sigma;) dan Rata-rata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling umum dalam perhitungan manual adalah salah menyalin pasangan data atau salah menghitung ukuran contoh n. Kolom indeks mencegah keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri nomor urut 1 sampai n di kolom pertama sebelum menyalin angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kepala tabel: | i | x<sub>i</sub> (unit) | y<sub>i</sub> (ribu Rp) |. Untuk 5 pengamatan, baris &Sigma; menunjukkan &Sigma;x = 15 dan &Sigma;y = 110; baris rata-rata menunjukkan x&#772; = 3 dan y&#772; = 22. Latihan: berapa n bila indeks berjalan dari 1 sampai 12? (Kunci: 12 pengamatan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur dasar kolom input tabel kerja regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi kolom perhitungan di Bab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan satuan di kepala kolom x<sub>i</sub> dan y<sub>i</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Kolom hasil kali dan kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kolom x<sub>i</sub><sup>2</sup>, y<sub>i</sub><sup>2</sup>, dan x<sub>i</sub>y<sub>i</sub> (atau kolom deviasi) untuk memperoleh S<sub>xx</sub>, S<sub>yy</sub>, dan S<sub>xy</sub> (Wackerly et al., 2008, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode mentah: kolom x<sub>i</sub><sup>2</sup>, y<sub>i</sub><sup>2</sup>, x<sub>i</sub>y<sub>i</sub></li>
    <li>Metode deviasi: (x<sub>i</sub> &minus; x&#772;), (y<sub>i</sub> &minus; y&#772;), kuadrat, dan hasil kali</li>
    <li>Kapan memilih metode deviasi untuk mencegah galat pembulatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika nilai x<sub>i</sub> sangat besar dan berdekatan (misalnya 2018, 2019, 2020), metode mentah rentan kehilangan presisi karena pengurangan dua bilangan sangat besar yang hampir sama; metode deviasi jauh lebih stabil secara numerik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jumlah kolom (x<sub>i</sub> &minus; x&#772;) dan (y<sub>i</sub> &minus; y&#772;) harus tepat nol sebelum mengkuadratkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data (1, 12), (2, 17), (3, 21), (4, 26), (5, 34): metode mentah memberi &Sigma;x<sup>2</sup> = 55, &Sigma;y<sup>2</sup> = 2706, &Sigma;xy = 383. Maka S<sub>xx</sub> = 55 &minus; 5(9) = 10, S<sub>yy</sub> = 2706 &minus; 5(484) = 286, S<sub>xy</sub> = 383 &minus; 5(3)(22) = 53. Latihan: mengapa S<sub>xx</sub> dengan metode mentah dan deviasi harus sama? (Kunci: identitas aljabar &Sigma;(x<sub>i</sub> &minus; x&#772;)<sup>2</sup> = &Sigma;x<sub>i</sub><sup>2</sup> &minus; n x&#772;<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan antara tabel mentah dan tabel deviasi yang stabil.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan data siap pakai bagi Bab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis (&Sigma;x<sub>i</sub>)<sup>2</sup> alih-alih &Sigma;(x<sub>i</sub><sup>2</sup>) saat menghitung S<sub>xx</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperagakan pengisian tabel hitung regresi lengkap dari awal hingga nilai b<sub>1</sub>, b<sub>0</sub>, SSE, dan s (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian seluruh 4 baris data lengkap</li>
    <li>Penjumlahan tiap kolom di baris bawah</li>
    <li>Penurunan b<sub>1</sub>, b<sub>0</sub>, SSE, dan s dari baris jumlah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu tabel kerja penuh membuat seluruh alur perhitungan transparan sehingga satu kesalahan aritmetika langsung terlihat saat menjumlahkan kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ulang penjumlahan tiap kolom dua kali (atas-ke-bawah dan bawah-ke-atas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data: (2, 5), (4, 9), (6, 11), (8, 15). Di sini n = 4, &Sigma;x = 20 (x&#772; = 5), &Sigma;y = 40 (y&#772; = 10). Deviasi x: (&minus;3, &minus;1, 1, 3) &rarr; S<sub>xx</sub> = 20. Deviasi y: (&minus;5, &minus;1, 1, 5) &rarr; S<sub>yy</sub> = 52. Hasil kali: (15, 1, 1, 15) &rarr; S<sub>xy</sub> = 32. Jadi b<sub>1</sub> = 32/20 = 1,6; b<sub>0</sub> = 10 &minus; 1,6(5) = 2; SSE = 52 &minus; 1,6(32) = 0,8; s = &radic;(0,8/2) = &radic;0,4 &asymp; 0,632. Latihan: cek y&#770; di x = 6. (Kunci: 2 + 1,6(6) = 11,6; sisaan e = 11 &minus; 11,6 = &minus;0,6.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tabel hitung utuh 4 pengamatan dari hulu ke hilir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi latihan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 52 &minus; 51,2 sehingga menghasilkan SSE negatif atau meleset.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan empat cek cepat di bawah tabel hitung untuk menangkap salah hitung dalam 30 detik (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: S<sub>xx</sub> &gt; 0 dan S<sub>yy</sub> &ge; 0</li>
    <li>Cek 2: |S<sub>xy</sub>| &le; &radic;(S<sub>xx</sub>S<sub>yy</sub>) (Cauchy-Schwarz)</li>
    <li>Cek 3: SSE &ge; 0 dan b<sub>0</sub> + b<sub>1</sub>x&#772; = y&#772;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksamaan Cauchy-Schwarz S<sub>xy</sub><sup>2</sup> &le; S<sub>xx</sub>S<sub>yy</sub> menjamin nilai SSE = S<sub>yy</sub> &minus; S<sub>xy</sub><sup>2</sup>/S<sub>xx</sub> tidak pernah negatif. Bila hasil Anda negatif, pasti ada salah hitung di tabel!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Centang keempat cek cepat sebelum menulis persamaan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 11C: S<sub>xx</sub> = 20 &gt; 0, S<sub>yy</sub> = 52 &gt; 0, S<sub>xy</sub><sup>2</sup> = 1024 &le; 20 &times; 52 = 1040 (lolos!), SSE = 0,8 &ge; 0 (lolos!), b<sub>0</sub> + b<sub>1</sub>x&#772; = 2 + 8 = 10 = y&#772; (lolos!). Latihan: apakah mungkin S<sub>xx</sub> = 10, S<sub>yy</sub> = 10, dan S<sub>xy</sub> = 12? (Kunci: tidak mungkin karena 144 &gt; 100.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji integritas aritmetika berbasis Cauchy-Schwarz.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi setiap soal latihan Bab 13 dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil SSE negatif tanpa mengulang pemeriksaan tabel.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan dua kolom terakhir (y&#770;<sub>i</sub> dan e<sub>i</sub>) pada tabel kerja sebagai verifikasi akhir baris demi baris (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom y&#770;<sub>i</sub> = b<sub>0</sub> + b<sub>1</sub>x<sub>i</sub></li>
    <li>Kolom e<sub>i</sub> = y<sub>i</sub> &minus; y&#770;<sub>i</sub></li>
    <li>Cek &Sigma;y&#770;<sub>i</sub> = &Sigma;y<sub>i</sub> dan &Sigma;e<sub>i</sub> = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memeriksa bahwa jumlah kolom ramalan &Sigma;y&#770;<sub>i</sub> tepat sama dengan &Sigma;y<sub>i</sub> dan jumlah kolom sisaan tepat nol mengunci ketepatan seluruh tabel dari awal hingga akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan dua kolom penutup pada tabel Bab 11C dan jumlahkan ke bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 11C (y&#770; = 2 + 1,6x): y&#770; = (5,2, 8,4, 11,6, 14,8), jumlah = 40,0 = &Sigma;y! Sisaan e = (&minus;0,2, +0,6, &minus;0,6, +0,2), jumlah = 0,0! Kuadrat sisaan = 0,04 + 0,36 + 0,36 + 0,04 = 0,80 = SSE! Latihan: berapa nilai &Sigma;x<sub>i</sub>e<sub>i</sub>? (Kunci: 2(&minus;0,2)+4(0,6)+6(&minus;0,6)+8(0,2) = &minus;0,4+2,4&minus;3,6+1,6 = 0,0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi penutup baris-demi-baris tabel hitung regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum mengulas kesalahan umum Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan kolom cek y&#770;<sub>i</sub> dan e<sub>i</sub> setelah selesai menghitung b<sub>0</sub> dan b<sub>1</sub>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum regresi sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tiga kesalahan konseptual yang paling sering terjadi dalam regresi linier sederhana beserta langkah perbaikan praktisnya.</p>

  <details>
  <summary><h3>A. Menafsirkan intersep di luar jangkauan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bahaya menafsirkan intersep b<sub>0</sub> secara fisis ketika X = 0 tidak masuk akal atau jauh di luar rentang data (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: tinggi badan vs berat badan, umur dewasa vs tekanan darah</li>
    <li>Kesalahan membaca nilai negatif b<sub>0</sub> sebagai kerusakan model</li>
    <li>Dampak tidak adanya pengamatan di sekitar X = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intersep b<sub>0</sub> hanyalah jangkar posisi garis pada sumbu tegak x = 0. Ketika X = 0 jauh dari rentang pengamatan, menafsirkannya secara harfiah hampir selalu menghasilkan pernyataan yang keliru secara fisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah x = 0 berada di dalam selang [x<sub>min</sub>, x<sub>max</sub>] sebelum menafsirkannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model regresi berat lahir vs usia kehamilan (34&ndash;42 minggu) memberi y&#770; = &minus;3800 + 185x gram. Menafsirkan 'bayi usia 0 minggu berbobot &minus;3,8 kg' adalah kesalahan fatal! Perbaikannya: pusat X pada x* = x &minus; 38 sehingga intersep menyatakan berat rata-rata pada usia 38 minggu (3230 gram). Latihan: hitung berat dugaan di 38 minggu. (Kunci: &minus;3800 + 185(38) = 3230 gram.)</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi dan koreksi salah tafsir intersep di luar jangkauan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang dan menegaskan konsep Bab 8A dan Bab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan arti literal pada b<sub>0</sub> hanya karena ia muncul pertama kali dalam persamaan.</p>
  </details>

  <details>
  <summary><h3>B. Menukar peubah penjelas dan respon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa garis regresi Y terhadap X tidak sama dengan hasil membalik aljabar garis regresi X terhadap Y (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>OLS Y atas X meminimalkan jarak vertikal (searah Y)</li>
    <li>OLS X atas Y meminimalkan jarak mendatar (searah X)</li>
    <li>Hasil kemiringan b<sub>1(Y|X)</sub> tidak sama dengan 1/b<sub>1(X|Y)</sub> kecuali r = &plusmn;1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena fungsi tujuan kuadrat terkecil tidak simetris antara X dan Y, Anda tidak boleh membalik persamaan y&#770; = b<sub>0</sub> + b<sub>1</sub>x secara aljabar untuk meramal X dari Y bila hubungan datanya tidak sempurna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sejak awal peubah mana yang diramal, lalu pasang garis yang meminimalkan sisaan searah peubah itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal S<sub>xx</sub> = 10, S<sub>yy</sub> = 20, dan S<sub>xy</sub> = 10. Regresi Y atas X memberi b<sub>1(Y|X)</sub> = 10/10 = 1,0. Regresi X atas Y memberi b<sub>1(X|Y)</sub> = 10/20 = 0,5 (kebalikannya adalah 2,0, bukan 1,0!). Latihan: kapan b<sub>1(Y|X)</sub> &middot; b<sub>1(X|Y)</sub> = 1? (Kunci: hanya saat semua titik tepat segaris tanpa sisaan, yaitu S<sub>xy</sub><sup>2</sup> = S<sub>xx</sub>S<sub>yy</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan asimetri regresi OLS ketika X dan Y ditukar.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah balik rumus saat meramal nilai X dari Y.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan x = (y &minus; b<sub>0</sub>)/b<sub>1</sub> lalu menganggapnya sebagai garis OLS terbaik untuk meramal X.</p>
  </details>

  <details>
  <summary><h3>C. Memakai model untuk meramal jauh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali risiko ekstrapolasi jauh di luar rentang [x<sub>min</sub>, x<sub>max</sub>] tempat pola linier dapat berubah bentuk atau melanggar batas fisis (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis lurus sering hanya merupakan pendekatan lokal</li>
    <li>Hubungan biologis dan ekonomi dapat mengalami kejenuhan (datar)</li>
    <li>Ketidakpastian melebar pesat di luar cakupan data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data yang tampak sangat linier pada rentang sempit [10, 20] bisa saja melengkung menjadi logistik, kuadratik, atau jenuh di luar rentang itu. Ekstrapolasi jauh adalah spekulasi, bukan ramalan ilmiah yang terjamin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai dengan tegas setiap nilai x<sub>0</sub> di luar [x<sub>min</sub>, x<sub>max</sub>] sebagai ekstrapolasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pertumbuhan tinggi tanaman jagung terhadap hari (hari ke-10 sampai 30) sangat linier (+3 cm/hari). Jika diekstrapolasi ke hari ke-300, model meramal tinggi jagung lebih dari 9 meter! Latihan: mengapa model gagal di hari ke-300? (Kunci: pertumbuhan tanaman melambat dan berhenti saat memasuki fase dewasa/jenuh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis bahaya ekstrapolasi jauh di luar rentang pengamatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan peringatan Bab 9C dan Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan garis lurus berlaku selamanya tanpa batas atas atau bawah.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan protokol koreksi konkret untuk ketiga kesalahan klasik di Bab 12A sampai 12C (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbaikan 12A: pusatkan peubah penjelas X* = X &minus; x&#772; atau beri catatan penyesuai</li>
    <li>Perbaikan 12B: jalankan ulang OLS dengan peubah target di sisi kiri</li>
    <li>Perbaikan 12C: kumpulkan data tambahan di rentang baru atau batasi klaim pada [x<sub>min</sub>, x<sub>max</sub>]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kesalahan umum memiliki prosedur perbaikan standar yang tidak rumit dan langsung mengembalikan validitas analisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan setiap gejala kesalahan dengan satu tindakan perbaikan tertulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Anda perlu meramal dosis pupuk (X) dari target hasil panen (Y), jangan membalik aljabar garis panen atas pupuk; cukup pasang ulang regresi linier dengan Y sebagai penjelas dan X sebagai respon (atau nyatakan tegas bahwa itu hanya estimasi invers deskriptif). Latihan: sebutkan perbaikan cepat jika X = tahun 2010&ndash;2025. (Kunci: gunakan t = tahun &minus; 2010.)</p>

  <h4>Batas Cakupan</h4>
  <p>Checklist perbaikan operasional untuk kesalahan klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat saat mengerjakan Bab 13 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan masalah tetap ada hanya dengan menuliskan kata 'kira-kira' di akhir kalimat.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa audit empat butir sebelum mempublikasikan persamaan regresi linier sederhana (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudah cek peran X &rarr; Y?</li>
    <li>Sudah cek kelayakan tafsir intersep b<sub>0</sub>?</li>
    <li>Sudah cek batas rentang [x<sub>min</sub>, x<sub>max</sub>] dan &Sigma;e = 0?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa empat butir yang dicentang setiap selesai menganalisis data secara drastis menekan risiko kesalahan tafsir maupun salah hitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan blok centang singkat di akhir setiap laporan regresi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit akhir: [OK] X = suhu, Y = daya listrik; [OK] b<sub>0</sub> ditandai konstanta penyesuai; [OK] semua ramalan berada dalam [18, 36] &deg;C; [OK] &Sigma;e = 0 dan b<sub>0</sub> + b<sub>1</sub>x&#772; = y&#772;. Latihan: butir mana yang gagal bila seseorang memakai model [18, 36] &deg;C untuk meramal pada 5 &deg;C? (Kunci: butir batas rentang / ekstrapolasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar kendali mutu penutup Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian konseptual sebelum rangkaian latihan Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selesai setelah mendapatkan angka b<sub>0</sub> dan b<sub>1</sub> dari kalkulator.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan menghitung garis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan soal latihan berjenjang untuk menghitung persamaan garis kuadrat terkecil, SSE, dan galat baku sisaan pada data kecil, sedang, dan campuran.</p>

  <details>
  <summary><h3>A. Soal data kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan cepat garis OLS, b<sub>1</sub>, b<sub>0</sub>, dan SSE pada dua himpunan data berukuran n = 4 dan n = 5 (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal A1: data tren positif rapi (n = 4)</li>
    <li>Soal A2: data tren negatif (n = 5)</li>
    <li>Verifikasi wajib &Sigma;e = 0 dan b<sub>0</sub> + b<sub>1</sub>x&#772; = y&#772;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan metode deviasi ketika nilai rata-rata x&#772; dan y&#772; berupa bilangan bulat agar perhitungan lebih cepat dan minim salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung x&#772;, y&#772;, S<sub>xx</sub>, S<sub>xy</sub>, S<sub>yy</sub>, b<sub>1</sub>, b<sub>0</sub>, SSE, dan s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal A1: (1, 3), (2, 5), (3, 8), (4, 8). (Kunci: x&#772;=2,5, y&#772;=6, S<sub>xx</sub>=5, S<sub>xy</sub>=9, S<sub>yy</sub>=18, b<sub>1</sub>=1,8, b<sub>0</sub>=1,5, SSE=1,8, s=&radic;0,9&asymp;0,949.) Soal A2: (0, 10), (1, 8), (2, 7), (3, 4), (4, 1). (Kunci: x&#772;=2, y&#772;=6, S<sub>xx</sub>=10, S<sub>xy</sub>=&minus;22, S<sub>yy</sub>=50, b<sub>1</sub>=&minus;2,2, b<sub>0</sub>=10,4, SSE=1,6, s=&radic;(1,6/3)&asymp;0,730.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perhitungan inti OLS ukuran kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan tabel kerja Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi SSE dengan n &minus; 2 saat mencari s.</p>
  </details>

  <details>
  <summary><h3>B. Soal data sedang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian aritmetika pada himpunan data berukuran sedang (n = 8) menggunakan rumus jumlah mentah atau deviasi (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengolah ringkasan jumlah n, &Sigma;x, &Sigma;y, &Sigma;x<sup>2</sup>, &Sigma;y<sup>2</sup>, &Sigma;xy</li>
    <li>Menghindari pembulatan terlalu dini</li>
    <li>Melakukan cek Cauchy-Schwarz</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data berukuran sedang atau besar, soal sering menyajikan enam jumlah ringkasan agar fokus latihan berada pada ketepatan aljabar rumus OLS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah enam jumlah ringkasan menjadi S<sub>xx</sub>, S<sub>yy</sub>, dan S<sub>xy</sub> lebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal B1: diketahui n = 8, &Sigma;x = 40, &Sigma;y = 120, &Sigma;x<sup>2</sup> = 240, &Sigma;y<sup>2</sup> = 1900, &Sigma;xy = 660. Tentukan persamaan garis, SSE, dan s. (Kunci: x&#772;=5, y&#772;=15, S<sub>xx</sub>=240&minus;200=40, S<sub>yy</sub>=1900&minus;1800=100, S<sub>xy</sub>=660&minus;600=60; b<sub>1</sub>=60/40=1,5; b<sub>0</sub>=15&minus;7,5=7,5; SSE=100&minus;90=10; s=&radic;(10/6)&asymp;1,291.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengolahan ringkasan statistik ukuran sedang.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan rumus mentah Bab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi n&middot;x&#772;<sup>2</sup> dengan memakai (&Sigma;x)<sup>2</sup> tanpa membagi n.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan soal campuran yang melibatkan perubahan satuan peubah serta pemusatan data x* = x &minus; x&#772; (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi satuan X atau Y pada hasil OLS</li>
    <li>Penulisan ulang persamaan ke bentuk terpusat</li>
    <li>Perhitungan ramalan titik untuk satu nilai baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemahaman sifat penskalaan membuat Anda mampu menyesuaikan persamaan regresi saat satuan laporan berubah tanpa harus mengulang seluruh tabel dari nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan b<sub>1,baru</sub> = (k/m)b<sub>1</sub> dan hitung ulang b<sub>0,baru</sub> lewat titik pusat baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal C1: dari hasil Soal B1 (y&#770; = 7,5 + 1,5x, x&#772; = 5, y&#772; = 15), (a) tulis bentuk terpusat; (b) hitung ramalan di x = 7; (c) tulis persamaan baru bila Y digandakan 10 kali. (Kunci: (a) y&#770; = 15 + 1,5(x &minus; 5); (b) 18; (c) y&#770;<sub>baru</sub> = 75 + 15x.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan transformasi linier persamaan regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5C, 6C, dan 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan b<sub>1</sub> dengan 10 tetapi lupa ikut mengalikan b<sub>0</sub> dengan 10.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan langkah pembahasan terperinci bagi Soal A2 dan B1 lengkap dengan cek integritas (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah deviasi nol</li>
    <li>Cek batas Cauchy-Schwarz S<sub>xy</sub><sup>2</sup> &le; S<sub>xx</sub>S<sub>yy</sub></li>
    <li>Cek titik pusat (x&#772;, y&#772;)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membiasakan audit di setiap langkah pembahasan meminimalkan galat hitung berantai dari b<sub>1</sub> ke b<sub>0</sub> lalu ke SSE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti urutan tiga pos: hitung S, hitung b, lalu cek SSE dan identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembahasan Soal B1: S<sub>xx</sub> = 240 &minus; 8(5<sup>2</sup>) = 40; S<sub>yy</sub> = 1900 &minus; 8(15<sup>2</sup>) = 100; S<sub>xy</sub> = 660 &minus; 8(5)(15) = 60. Cek Cauchy-Schwarz: 60<sup>2</sup> = 3600 &le; 40 &times; 100 = 4000 (sah!). Maka b<sub>1</sub> = 1,5, b<sub>0</sub> = 7,5, cek b<sub>0</sub>+b<sub>1</sub>(5) = 15 = y&#772; (sah!), SSE = 100 &minus; 1,5(60) = 10 (sah!). Latihan: berapa persentase penurunan jumlah kuadrat (S<sub>yy</sub> &minus; SSE)/S<sub>yy</sub>? (Kunci: 90/100 = 90%, yang kelak disebut R<sup>2</sup> di Buku 20.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci audit langkah penuh atas soal Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi R<sup>2</sup> untuk Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek Cauchy-Schwarz saat membaca ringkasan jumlah.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyesuaian garis pada data dengan tambahan satu pengamatan baru di pusat data (x&#772;, y&#772;) (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambah titik tepat di (x&#772;, y&#772;) tidak mengubah b<sub>1</sub> maupun b<sub>0</sub></li>
    <li>Menambah titik di luar (x&#772;, y&#772;) tetapi tepat pada garis tetap menjaga garis</li>
    <li>Dampak pada nilai s karena n bertambah 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu pengamatan baru jatuh tepat di atas garis dugaan (x<sub>0</sub>, y&#770;<sub>0</sub>), maka sisaannya 0 sehingga b<sub>0</sub>, b<sub>1</sub>, dan SSE tidak berubah sama sekali; namun galat baku s mengecil karena pembagi n &minus; 2 membesar!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi sisaan titik baru terhadap garis lama sebelum memutuskan menghitung ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal B1 (y&#770; = 7,5 + 1,5x, n = 8, SSE = 10, s = 1,291), bila ditambahkan titik ke-9 tepat di (7, 18), maka y&#770;(7) = 18 sehingga e<sub>9</sub> = 0! Garis tetap sama, SSE tetap 10, dan s baru = &radic;(10/7) &asymp; 1,195 (lebih kecil!). Latihan: apakah s berubah bila titik ke-9 adalah (7, 20)? (Kunci: ya, garis sedikit berubah dan SSE membesar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat titik baru tepat di atas garis OLS.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam pemahaman struktur geometris OLS.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang semua hitungan padahal titik baru memiliki sisaan nol.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelima sisaan pada Soal A2 untuk memastikan jumlah nol dan ketepatan SSE (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung e<sub>i</sub> untuk tiap titik A2</li>
    <li>Pastikan &Sigma;e<sub>i</sub> = 0 dan &Sigma;x<sub>i</sub>e<sub>i</sub> = 0</li>
    <li>Cocokkan &Sigma;e<sub>i</sub><sup>2</sup> dengan SSE = 1,6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi manual pada contoh kecil menumbuhkan kepekaan terhadap kesalahan tanda dan ketelitian desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar (x<sub>i</sub>, y<sub>i</sub>, y&#770;<sub>i</sub>, e<sub>i</sub>) dan jumlahkan kolom e<sub>i</sub> serta e<sub>i</sub><sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal A2 (y&#770; = 10,4 &minus; 2,2x): (0, 10) &rarr; y&#770;=10,4, e=&minus;0,4; (1, 8) &rarr; y&#770;=8,2, e=&minus;0,2; (2, 7) &rarr; y&#770;=6,0, e=+1,0; (3, 4) &rarr; y&#770;=3,8, e=+0,2; (4, 1) &rarr; y&#770;=1,6, e=&minus;0,6. Cek: &Sigma;e = 0,0; &Sigma;e<sup>2</sup> = 0,16+0,04+1,00+0,04+0,36 = 1,60 = SSE! Latihan: cek &Sigma;x<sub>i</sub>e<sub>i</sub>. (Kunci: 0(&minus;0,4)+1(&minus;0,2)+2(1,0)+3(0,2)+4(&minus;0,6) = 0,0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit tuntas sisaan Soal A2.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum latihan interpretasi Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sisaan nol di satu titik menandakan seluruh model tanpa galat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan menafsirkan koefisien</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengasah keterampilan menulis tafsiran kemiringan dan intersep yang akurat, proporsional, dan terbebas dari klaim kausal berlebihan.</p>

  <details>
  <summary><h3>A. Soal kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menulis kalimat tafsiran kemiringan b<sub>1</sub> untuk berbagai konteks positif, negatif, dan bernilai kecil (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konteks kesehatan: dosis vs tekanan darah</li>
    <li>Konteks bisnis: iklan vs penjualan</li>
    <li>Konteks teknik: umur mesin vs biaya perawatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji mutu setiap kalimat tafsiran kemiringan memakai tiga cek: ada kata 'rata-rata/dugaan', menyebut '+1 satuan X lengkap', dan tidak mengklaim sebab-akibat jika observasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kalimat baku lalu periksa ketiga cek tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: tafsirkan (1) b<sub>1</sub> = &minus;1,8 (umur kendaraan dalam tahun vs nilai jual dalam juta Rp); (2) b<sub>1</sub> = 4,2 (belanja iklan dalam juta Rp vs omzet dalam juta Rp). (Kunci: (1) setiap bertambah 1 tahun umur kendaraan, rata-rata nilai jual diperkirakan turun Rp1,8 juta; (2) setiap kenaikan Rp1 juta belanja iklan berasosiasi dengan kenaikan rata-rata omzet Rp4,2 juta.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penulisan kalimat tafsiran b<sub>1</sub> lintas bidang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7A sampai 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'pasti naik tepat Rp4,2 juta' tanpa kata rata-rata.</p>
  </details>

  <details>
  <summary><h3>B. Soal intersep</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menilai apakah intersep b<sub>0</sub> bermakna fisis atau sekadar konstanta penyesuai pada tiga skenario berbeda (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: X = 0 masuk akal dan teramati</li>
    <li>Skenario 2: X = 0 mustahil secara fisik</li>
    <li>Skenario 3: X = 0 mungkin tetapi jauh di luar rentang data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua syarat makna praktis (logis secara fisik dan berada dalam/dekat rentang data) harus dipenuhi bersamaan agar b<sub>0</sub> boleh ditafsirkan secara substantif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis keputusan 'bermakna' atau 'hanya konstanta penyesuai' beserta satu kalimat alasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: nilai kelayakan tafsir b<sub>0</sub> pada (1) X = jumlah jam parkir [0, 12] jam vs tarif parkir (b<sub>0</sub> = 3000 Rp); (2) X = ukuran sepatu [36, 45] vs tinggi badan (b<sub>0</sub> = 90 cm). (Kunci: (1) bermakna, rata-rata biaya dasar masuk parkir; (2) tidak bermakna karena ukuran sepatu 0 mustahil dan jauh di luar [36, 45].)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penyaringan dua syarat makna praktis b<sub>0</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8A dan 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan b<sub>0</sub> = 90 cm seolah orang berukuran sepatu nol memiliki tinggi 90 cm.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan soal campuran yang memadukan perubahan skala &Delta;X, penilaian intersep, dan kewajaran ramalan (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung dampak kenaikan &Delta;X = 10 atau 50 satuan</li>
    <li>Menandai ekstrapolasi vs interpolasi</li>
    <li>Memperbaiki kalimat tafsiran yang keliru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan mengoreksi kalimat tafsiran yang terlalu berani atau melompat satuan adalah keterampilan kunci dalam membaca laporan statistik publik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan setiap perbaikan menjadi: kesalahan semula dan versi revisi yang benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: perbaiki kalimat "Dari survei 40 rumah [60&ndash;200 m<sup>2</sup>], model y&#770; = &minus;150 + 12x juta Rp membuktikan bahwa merenovasi tambah 1 m<sup>2</sup> pasti menaikkan harga Rp12 juta dan tanah kosong bernilai &minus;Rp150 juta." (Kunci revisi: hapus klaim kausal 'membuktikan' dan 'pasti', gunakan 'berasosiasi dengan rata-rata perbedaan Rp12 juta', dan tandai &minus;150 hanya konstanta penyesuai di luar rentang [60, 200] m<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penyuntingan dan perbaikan kalimat tafsiran statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji seluruh kepekaan konsep Bab 7 sampai Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kata 'membuktikan' bertahan pada data survei observasional.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan alasan ringkas di balik setiap kunci jawaban dan menunjukkan contoh kalimat yang tepat vs berlebihan (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan kalimat sebelum dan sesudah revisi</li>
    <li>Penjelasan peran perubahan &Delta;X</li>
    <li>Batas ruang klaim kausal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan kalimat salah dan benar secara berdampingan mempercepat pembentukan kepekaan bahasa statistik baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap revisi masih mempertahankan seluruh angka asli tanpa mengubah makna data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal revisi Bab 14C, angka tetap &minus;150 dan 12 (tidak ada data yang diubah); yang dikoreksi adalah klaim kausal, kepastian individual, dan tafsir b<sub>0</sub> di luar domain. Latihan: sebutkan taksiran selisih harga rata-rata untuk rumah yang lebih luas 15 m<sup>2</sup>. (Kunci: 15 &times; 12 = Rp180 juta.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kontras kalimat tepat vs keliru.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan Bab 14A sampai 14C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah angka koefisien saat hanya diminta memperbaiki redaksi tafsir.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat kembali bahwa kalimat tafsiran koefisien yang paling rapi pun harus didukung oleh pola sisaan yang wajar tanpa kelengkungan kuat (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan satu kemiringan pada data melengkung</li>
    <li>Kewajiban cek ringkas nilai s dan |e<sub>max</sub>|</li>
    <li>Rujukan ke uji formal di Buku 20</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sisaan menunjukkan pola kurva U yang jelas, menafsirkan b<sub>1</sub> sebagai laju perubahan konstan dapat menyesatkan meski secara bahasa terdengar benar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu kalimat catatan mutu kecocokan (nilai s) di bawah tafsiran koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penutup lengkap: "... dengan simpangan baku sisaan s = 1,30 ribu Rp pada rentang [1, 5] unit." Latihan: sebutkan buku mana yang membahas uji t kemiringan dan uji kenormalan sisaan. (Kunci: Buku 20.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan antara kehati-hatian tafsir dan pemeriksaan sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan penyebutan galat baku s atau sebaran sisaan saat melapor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita hubungan pupuk dan hasil</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerapan menyeluruh regresi linier sederhana pada satu soal cerita eksperimen pertanian mengenai dosis pupuk dan hasil panen.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak peubah penjelas X (dosis pupuk), respon Y (hasil panen), satuan, dan rentang pengamatan dari narasi soal (Wackerly et al., 2008, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi desain data (eksperimen terkontrol pada petak sawah)</li>
    <li>Menyusun pasangan (x<sub>i</sub>, y<sub>i</sub>)</li>
    <li>Menghitung n, x&#772;, y&#772;, dan memeriksa tren awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data eksperimen pertanian dengan pengacakan petak memberi dasar lebih kuat bagi interpretasi pengaruh dosis pupuk terhadap hasil panen di dalam rentang dosis yang diuji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin data ke tabel kerja dan periksa apakah tren masih tampak linier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 5 petak: dosis pupuk X (kg/ha) = (20, 40, 60, 80, 100) dan hasil gabah Y (ton/ha) = (4,2, 4,8, 5,5, 6,1, 6,4). Di sini n = 5, x&#772; = 60 kg/ha, y&#772; = 27,0/5 = 5,4 ton/ha. Rentang dosis: [20, 100] kg/ha. Latihan: apakah kenaikan Y tampak mulai melambat di dosis tinggi? (Kunci: ya sedikit, selisihnya +0,6, +0,7, +0,6, +0,3; masih cukup linier sebagai pendekatan awal namun perlu diwaspadai bila diekstrapolasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi data dan pengamatan tren awal soal cerita pertanian.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan input hitungan untuk Bab 15B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan kg/ha vs ton/ha saat mencatat data.</p>
  </details>

  <details>
  <summary><h3>B. Memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persamaan garis kuadrat terkecil, SSE, dan galat baku s untuk data pupuk dan hasil panen Bab 15A (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung S<sub>xx</sub>, S<sub>yy</sub>, dan S<sub>xy</sub> memakai deviasi</li>
    <li>Menentukan b<sub>1</sub> dan b<sub>0</sub></li>
    <li>Verifikasi b<sub>0</sub> + b<sub>1</sub>x&#772; = y&#772; dan hitung SSE</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan deviasi (x<sub>i</sub> &minus; 60) sangat rapi pada dosis kelipatan 20: (&minus;40, &minus;20, 0, 20, 40).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan tabel deviasi, hitung b<sub>1</sub> dan b<sub>0</sub>, lalu cek Cauchy-Schwarz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Deviasi x: (&minus;40, &minus;20, 0, 20, 40) &rarr; S<sub>xx</sub> = 1600+400+0+400+1600 = 4000. Deviasi y: (&minus;1,2, &minus;0,6, 0,1, 0,7, 1,0) &rarr; S<sub>yy</sub> = 1,44+0,36+0,01+0,49+1,00 = 3,30. Hasil kali: (48, 12, 0, 14, 40) &rarr; S<sub>xy</sub> = 114. Maka b<sub>1</sub> = 114/4000 = 0,0285 ton/kg; b<sub>0</sub> = 5,4 &minus; 0,0285(60) = 5,4 &minus; 1,71 = 3,69 ton/ha; SSE = 3,30 &minus; 0,0285(114) = 3,30 &minus; 3,249 = 0,051; s = &radic;(0,051/3) = &radic;0,017 &asymp; 0,130 ton/ha. Latihan: cek y&#770;(60). (Kunci: 3,69 + 1,71 = 5,40 ton/ha = y&#772;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan penuh garis OLS pada soal cerita pupuk.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode Bab 5, 6, dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan koma desimal pada 114/4000 (menulis 0,285 alih-alih 0,0285).</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan kemiringan b<sub>1</sub> dalam perubahan realistis (+10 atau +20 kg/ha) serta menilai kelayakan tafsir intersep b<sub>0</sub> (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran per +1 kg/ha dan per +20 kg/ha pupuk</li>
    <li>Evaluasi batas tafsir b<sub>0</sub> = 3,69 ton/ha (dosis 0 di luar [20, 100])</li>
    <li>Catatan agronomis kejenuhan dosis tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konteks pertanian, perubahan +20 kg/ha jauh lebih mudah dipahami petani dibanding +1 kg/ha.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan b<sub>1</sub> dengan &Delta;X = 20 kg/ha dan beri catatan status untuk b<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap tambahan 20 kg/ha pupuk pada rentang [20, 100] kg/ha diperkirakan meningkatkan rata-rata hasil gabah sebesar 20 &times; 0,0285 = 0,57 ton/ha (570 kg/ha). Intersep 3,69 ton/ha berperan sebagai konstanta penyesuai garis (dosis 0 kg/ha berada di luar rentang uji [20, 100]). Latihan: hitung ramalan untuk dosis 70 kg/ha. (Kunci: 3,69 + 0,0285(70) = 5,685 ton/ha.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penerjemahan koefisien regresi ke bahasa penyuluhan pertanian.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7B dan Bab 8A pada data nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjamin hasil akan terus naik 0,57 ton/ha meski dosis didorong ke 500 kg/ha.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun simpulan operasional yang memadukan taksiran hasil, ketepatan s, dan peringatan bahaya ekstrapolasi dosis ekstrem (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan model y&#770; = 3,69 + 0,0285x pada [20, 100] kg/ha</li>
    <li>Sebutkan galat baku tipikal s = 0,130 ton/ha</li>
    <li>Peringatan agronomi: gejala melambat di dosis tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan operasional yang jujur menyebutkan baik manfaat dosis pupuk maupun batas atas rentang pengujian di mana respon tanaman mulai melandai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai menjadi satu paragraf ringkas berisi persamaan, makna praktis, nilai s, dan batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simpulan contoh: "Model y&#770; = 3,69 + 0,0285x cocok rapat pada data uji (s = 0,130 ton/ha) dan menunjukkan rata-rata kenaikan 0,57 ton/ha per tambahan 20 kg/ha pupuk dalam rentang 20&ndash;100 kg/ha. Jangan mengekstrapolasi jauh di atas 100 kg/ha karena tambahan hasil mulai melambat dan tanaman dapat mengalami kejenuhan." Latihan: bandingkan ramalan 100 kg/ha dengan data aktualnya. (Kunci: y&#770;(100) = 6,54 vs aktual 6,40, sisaan &minus;0,14 ton/ha.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penarikan simpulan praktis soal cerita eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan narasi laporan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan catatan perlambatan hasil di ujung dosis 100 kg/ha.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan hasil lengkap analisis dosis pupuk dalam format arsip empat baris beserta daftar sisaan (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsip: X, Y, n, rentang</li>
    <li>Arsip: persamaan garis, S<sub>xx</sub>, S<sub>yy</sub>, S<sub>xy</sub>, SSE, s</li>
    <li>Arsip: sisaan per petak sebagai cek nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan lengkap memudahkan peneliti pertanian menggabungkan hasil ini dengan percobaan musim berikutnya atau uji inferensi di Buku 20.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan &Sigma;e<sub>i</sub> = 0 tertera pada catatan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisaan 5 petak: (20: &minus;0,06), (40: &minus;0,03), (60: +0,10), (80: +0,13), (100: &minus;0,14). Cek: &Sigma;e = 0,00; &Sigma;e<sup>2</sup> = 0,0036+0,0009+0,0100+0,0169+0,0196 = 0,0510 = SSE! Latihan: perhatikan pola tanda (&minus;, &minus;, +, +, &minus;); apa maknanya secara visual? (Kunci: titik tengah sedikit di atas garis dan kedua ujung sedikit di bawah, tanda awal lengkungan lembut.)</p>

  <h4>Batas Cakupan</h4>
  <p>Arsip audit lengkap soal cerita Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebelum pembahasan taksiran ramalan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan cek penjumlahan sisaan pada akhir soal cerita.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir nilai ramalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penaksiran cepat kewajaran nilai ramalan y-topi(x0) dengan membandingkannya terhadap interpolasi linier lokal, rata-rata, dan batas fisis.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tiga cara menaksir respon di x<sub>0</sub>: rata-rata umum y&#772;, interpolasi dua titik tetangga, dan ramalan garis OLS (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran naif: y&#772; (mengabaikan X)</li>
    <li>Taksiran lokal: rata-rata/interpolasi dua titik tetangga</li>
    <li>Taksiran global linier: y&#770; = b<sub>0</sub> + b<sub>1</sub>x<sub>0</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan ramalan garis OLS terhadap rata-rata umum y&#772; dan dua titik tetangga langsung memperlihatkan apakah garis kita seimbang dan mengurangi galat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketiga angka taksiran untuk satu nilai x<sub>0</sub> yang sama lalu bandingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data pupuk Bab 15 (x&#772;=60, y&#772;=5,40), tinjau x<sub>0</sub> = 70 kg/ha. Rata-rata umum memberi 5,40; titik tengah tetangga (60, 5,5) dan (80, 6,1) memberi 5,80; garis OLS memberi 5,685 ton/ha (lebih halus karena memanfaatkan seluruh 5 petak!). Latihan: bandingkan pada x<sub>0</sub> = 30 kg/ha. (Kunci: rata-rata umum 5,40; titik tengah (4,2+4,8)/2 = 4,50; OLS = 4,545 ton/ha.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan tiga pendekatan penaksiran nilai respon.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 9E dengan pembanding tetangga lokal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu pasangan titik tetangga lebih andal daripada garis OLS dari seluruh contoh.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah selisih antara ramalan OLS dan titik tetangga masih berada dalam kisaran &plusmn;2s (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung selisih |y&#770;(x<sub>0</sub>) &minus; y<sub>tetangga</sub>|</li>
    <li>Bandingkan terhadap skala simpangan baku sisaan s</li>
    <li>Deteksi bila ada loncatan tidak wajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah ramalan OLS di dalam rentang data berbeda lebih dari 2s&ndash;3s dari titik data yang berdekatan di sumbu X, itu sinyal kuat bahwa hubungan sebenarnya tidak linier atau terdapat pencilan besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selisih terhadap 2s sebagai saringan kewajaran cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 16A (s = 0,130, jadi 2s = 0,260): di x<sub>0</sub> = 70, selisih |5,685 &minus; 5,80| = 0,115 &lt; 0,260 (sangat wajar!). Latihan: cek selisih pada x<sub>0</sub> = 30 (|4,545 &minus; 4,50|). (Kunci: 0,045 &lt; 0,260, sangat wajar!)</p>

  <h4>Batas Cakupan</h4>
  <p>Saringan kuantitatif berbasis kelipatan galat baku sisaan s.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10C dengan audit ramalan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kewajaran selisih ramalan tanpa membandingkannya dengan skala s.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan tingkat kepercayaan kualitatif ramalan dengan membedakan prediksi rata-rata kelompok dari prediksi satu pengamatan baru (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ramalan titik keduanya bernilai sama y&#770;<sub>0</sub></li>
    <li>Sebaran pengamatan individu lebih lebar daripada rata-rata</li>
    <li>Taksiran kasar individu berada di kisaran y&#770;<sub>0</sub> &plusmn; 2s (pendekatan awal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun nilai dugaan titiknya identik, satu pengamatan individu baru selalu lebih bervariasi daripada nilai rata-rata banyak pengamatan pada x<sub>0</sub> yang sama. Rumus selang eksak memakai distribusi t dibahas di Buku 20.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu nyatakan jelas apakah angka ditujukan untuk rata-rata atau satu kasus tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model pupuk (x<sub>0</sub> = 70 kg/ha, y&#770; = 5,685, s = 0,130), perkiraan rata-rata sangat dekat di 5,69 ton/ha, sedangkan hasil satu petak tunggal masih wajar meleset sekitar &plusmn;0,26 ton/ha (kira-kira 5,4&ndash;5,9 ton/ha). Latihan: mana yang lebih sempit selangnya nanti di Buku 20? (Kunci: selang kepercayaan rata-rata.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembedaan praktis antara taksiran rata-rata dan taksiran individu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 19 ke selang ramalan Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan hasil satu pengamatan baru pasti tepat sama dengan rata-rata dugaannya.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan tabel kecil ramalan untuk beberapa nilai x<sub>0</sub> penting beserta label interpolasi/ekstrapolasi dan catatan &plusmn;2s kasar (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar nilai x<sub>0</sub> yang relevan bagi pengambil keputusan</li>
    <li>Nilai y&#770;(x<sub>0</sub>) dan status cakupan</li>
    <li>Catatan bahwa selang formal t dihitung di Buku 20</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan ramalan untuk 3 sampai 5 skenario nilai x<sub>0</sub> memudahkan pembaca melihat sensitivitas hasil tanpa harus menghitung sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dalam tabel ringkas tiga kolom: x<sub>0</sub>, y&#770;<sub>0</sub>, dan status.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel pupuk: 30 kg/ha &rarr; 4,55 ton/ha (interpolasi); 60 kg/ha &rarr; 5,40 ton/ha (pusat data); 90 kg/ha &rarr; 6,26 ton/ha (interpolasi); 130 kg/ha &rarr; 7,40 ton/ha (ekstrapolasi, berisiko!). Latihan: beri catatan singkat untuk baris 130 kg/ha. (Kunci: di luar [20, 100], rawan meleset akibat kejenuhan tanaman.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format penyajian tabel skenario ramalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan nilai ekstrapolasi tanpa pemisahan label dari interpolasi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan keakuratan ramalan garis OLS terhadap dua titik sampel baru (validasi sederhana di luar data latih) (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung galat ramalan e<sub>baru</sub> = y<sub>baru</sub> &minus; y&#770;(x<sub>baru</sub>)</li>
    <li>Bandingkan |e<sub>baru</sub>| terhadap s data awal</li>
    <li>Nilai apakah model tetap layak dipakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji persamaan garis pada beberapa pengamatan baru yang tidak dipakai saat menghitung b<sub>0</sub> dan b<sub>1</sub> adalah cara paling jujur mengukur daya ramal nyata model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan x<sub>baru</sub> ke garis lama lalu hitung selisihnya terhadap y<sub>baru</sub> aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal musim tanam berikutnya diuji dua petak baru: (50, 5,20) dan (90, 6,15). Model Bab 15 memberi y&#770;(50) = 5,115 (e = +0,085) dan y&#770;(90) = 6,255 (e = &minus;0,105). Keduanya lebih kecil dari s = 0,130! Latihan: apakah model lolos uji validasi awal ini? (Kunci: ya, kedua galat baru lebih kecil dari 1s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan evaluasi galat pada data baru (holdout intuition).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan ramalan sebelum masuk ke kebijakan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keandalan ramalan semata-mata dari kecocokan pada data yang sama.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah pola sisaan di ujung rentang data memberi sinyal bahwa ramalan di dekat batas atas atau bawah cenderung meleset satu arah (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amati tanda sisaan pada dua titik terkecil dan dua titik terbesar</li>
    <li>Bila sama-sama negatif di ujung kanan, ramalan tepi cenderung terlalu tinggi</li>
    <li>Sarankan pembaruan data atau model lengkung bila bias bertahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal sisaan di tepi rentang sangat berharga karena kesalahan ekstrapolasi paling cepat terjadi tepat di luar tepi data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda e<sub>1</sub>, e<sub>2</sub> serta e<sub>n&minus;1</sub>, e<sub>n</sub> secara khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data pupuk Bab 15E, sisaan paling kanan (x = 100) bernilai &minus;0,14 (data di bawah garis), dan pada petak uji baru x = 90 juga bernilai &minus;0,105 (di bawah garis!). Kedua sinyal selaras bahwa garis sedikit menaksir terlalu tinggi di dosis atas. Latihan: apa implikasinya bagi ramalan di 120 kg/ha? (Kunci: kemungkinan besar akan terlalu optimistis / lebih tinggi dari hasil nyata.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembacaan sinyal bias tepi dari sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dengan kehati-hatian ramalan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda sisaan negatif beruntun di ujung atas data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Regresi dan kebijakan sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana persamaan regresi linier sederhana dipakai secara bijak untuk mendukung keputusan operasional tanpa melampaui batas bukti statistik.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kemiringan b<sub>1</sub> untuk memperkirakan dampak biaya-manfaat sederhana dari perubahan satu peubah kendali (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung tambahan hasil per +&Delta;X dari b<sub>1</sub>&Delta;X</li>
    <li>Membandingkan nilai manfaat tambahan terhadap biaya tambahan</li>
    <li>Menjaga perubahan &Delta;X tetap di dalam rentang data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam analisis kebijakan sederhana, kemiringan b<sub>1</sub> memberikan taksiran efek marjinal: berapa rata-rata tambahan Y jika masukan X digeser sebesar satu satuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan perubahan hasil b<sub>1</sub>&Delta;X dengan harga jual Y, lalu bandingkan dengan biaya X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data pupuk Bab 15 (b<sub>1</sub> = 0,0285 ton/kg gabah): jika harga gabah Rp6.000/kg (Rp6 juta/ton) dan harga pupuk Rp15.000/kg, maka tambahan 1 kg pupuk memberi tambahan pendapatan kotor rata-rata 0,0285 &times; Rp6.000.000 = Rp171.000 dibanding biaya Rp15.000 (sangat menguntungkan dalam rentang 20&ndash;100 kg/ha!). Latihan: bagaimana bila harga gabah turun jadi Rp500/kg? (Kunci: tambahan pendapatan hanya Rp14.250 &lt; biaya Rp15.000, tidak menguntungkan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan marjinal b<sub>1</sub> untuk hitungan biaya-manfaat dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dan Bab 15 ke pengambilan keputusan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus keuntungan linier ini untuk mendorong pemupukan tak terbatas di atas 100 kg/ha.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah keputusan kebijakan berbasis regresi melibatkan asumsi kausal yang belum teruji atau pengabaian peubah perancu (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji apakah data berasal dari eksperimen acak atau survei</li>
    <li>Identifikasi faktor luar lain yang ikut memengaruhi Y</li>
    <li>Menilai kebutuhan regresi berganda (Buku 21)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebijakan nyata yang mengubah X hanya akan menghasilkan efek mendekati b<sub>1</sub> bila perubahan tersebut memang kausal dan tidak tercampur pengaruh faktor lain yang berubah bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis daftar minimal dua faktor lain yang tidak ada dalam model sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah toko mendapati regresi belanja iklan vs omzet menunjukkan b<sub>1</sub> positif pada data masa lalu, perlu diperiksa apakah iklan selalu dinaikkan tepat saat musim lebaran (peubah perancu musim!). Latihan: buku mana yang membahas memasukkan beberapa faktor penjelas sekaligus? (Kunci: Buku 21 tentang regresi linier berganda.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kelemahan kebijakan dari faktor luar yang diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi jembatan logis menuju Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan koefisien b<sub>1</sub> dari data observasional sebagai jaminan hasil kebijakan tanpa uji coba.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan rekomendasi kebijakan bertahap (pilot kecil di dalam rentang data) beserta tolok ukur evaluasi (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi tidak melompat ke luar rentang data</li>
    <li>Cantumkan perkiraan ketidakpastian s atau kisaran &plusmn;2s</li>
    <li>Tetapkan langkah evaluasi pasca-uji coba</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi yang matang selalu mengusulkan pergeseran kecil dalam rentang teruji, disertai evaluasi hasil aktual sebelum memperluas kebijakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup rekomendasi dengan target terukur dan tanggal peninjauan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh rekomendasi: "Uji kenaikan dosis pupuk dari 60 ke 80 kg/ha pada sebagian lahan dulu; proyeksi rata-rata tambahan gabah ialah +0,57 ton/ha (s = 0,130 ton/ha). Bandingkan hasil panen aktual terhadap proyeksi sebelum menaikkan ke 100 kg/ha." Latihan: sebutkan batas atas aman dari data uji. (Kunci: 100 kg/ha.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perumusan kebijakan berbasis bukti yang berhati-hati.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 17A dan Bab 17B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyarankan lonjakan kebijakan ekstrem berbasis ekstrapolasi satu garis.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan asumsi ekonomi/operasional, nilai b<sub>1</sub> yang dipakai, risiko utama, dan rencana pemantauan dalam ringkasan satu halaman (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dan rentang data rujukan</li>
    <li>Asumsi harga/biaya yang dipakai</li>
    <li>Daftar risiko (ekstrapolasi, perancu, kejenuhan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan angka statistik (b<sub>1</sub> = 0,0285) dari asumsi harga (Rp6 juta/ton) membuat laporan mudah diperbarui saat harga pasar berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis blok asumsi terpisah dari blok persamaan regresi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan contoh: Model: y&#770; = 3,69 + 0,0285x [20, 100]; Asumsi harga: gabah Rp6.000/kg, pupuk Rp15.000/kg; Risiko: perlambatan hasil di atas 100 kg/ha dan faktor cuaca. Latihan: mengapa cuaca tetap masuk daftar risiko? (Kunci: karena cuaca memengaruhi sisaan &epsilon; dan bisa menggeser hasil panen aktual.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pemisahan fakta model dan asumsi keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan format pelaporan proyek Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur asumsi harga langsung ke dalam teks koefisien tanpa menandainya.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah ada kasus khusus (outlier positif atau negatif) yang berpotensi mengubah keputusan kebijakan secara sepihak (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa sisaan pengamatan yang berbiaya atau berdampak besar</li>
    <li>Uji apakah satu titik menggeser tanda b<sub>1</sub></li>
    <li>Catat ketahanan rekomendasi terhadap variasi data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan kebijakan bernilai besar tidak boleh bertumpu pada kemiringan garis yang hanya muncul karena satu titik pencilan ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai b<sub>1</sub> dengan dan tanpa titik bersisaan terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada analisis pelatihan karyawan, satu cabang ekstrem menaikkan b<sub>1</sub> dari 0,1 menjadi 1,5, kebijakan pelatihan menyeluruh berisiko merugi! Pastikan cek sensitivitas dilakukan sebelum memutuskan. Latihan: apa tindakan tepat bila ada titik ekstrem? (Kunci: selidiki penyebabnya dan laporkan hasil dengan serta tanpa titik itu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji ketahanan keputusan terhadap pengamatan ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus penutup Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan keputusan anggaran besar tanpa mengecek apakah b<sub>1</sub> stabil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus hubungan suhu dan pemakaian listrik</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh alur kerja Buku 19 (eksplorasi, tabel hitung, OLS, tafsir, ramalan, sisaan, dan laporan) pada kasus nyata hubungan suhu harian dan pemakaian listrik.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun data kasus suhu harian (X, &deg;C) vs pemakaian listrik (Y, kWh), menentukan peran peubah, dan memeriksa tren awal (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan X = suhu harian rata-rata (&deg;C), Y = pemakaian listrik (kWh)</li>
    <li>Memeriksa rentang data [20, 35] &deg;C dan n = 6</li>
    <li>Mengecek kewajaran arah hubungan positif (beban pendingin AC)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di wilayah beriklim tropis, kenaikan suhu harian biasanya menaikkan pemakaian listrik akibat peningkatan kerja pendingin ruangan (AC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh 6 pasangan data, hitung x&#772; dan y&#772;, lalu periksa kenaikan &Delta;y/&Delta;x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 6 hari: (20, 42), (23, 49), (26, 54), (29, 62), (32, 69), (35, 78). Di sini n = 6, &Sigma;x = 165 &rarr; x&#772; = 27,5 &deg;C; &Sigma;y = 354 &rarr; y&#772; = 59,0 kWh. Kenaikan per +3 &deg;C ialah (+7, +5, +8, +7, +9), sangat konsisten dan linier! Latihan: sebutkan satuan kemiringan b<sub>1</sub> untuk kasus ini. (Kunci: kWh/&deg;C.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap pembacaan dan validasi awal data kajian kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1 sampai Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar suhu menjadi Y dan listrik menjadi X padahal tujuannya meramal beban listrik dari prakiraan suhu.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan perhitungan tabel regresi lengkap untuk memperoleh S<sub>xx</sub>, S<sub>yy</sub>, S<sub>xy</sub>, b<sub>1</sub>, b<sub>0</sub>, SSE, s, dan daftar sisaan (Kutner et al., 2005, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan deviasi (x<sub>i</sub> &minus; 27,5) dan (y<sub>i</sub> &minus; 59,0)</li>
    <li>Verifikasi Cauchy-Schwarz dan b<sub>0</sub> + b<sub>1</sub>x&#772; = y&#772;</li>
    <li>Hitung semua 6 sisaan e<sub>i</sub> dan pastikan &Sigma;e<sub>i</sub> = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan kasus penuh menguji seluruh disiplin numerik dari Bab 4 hingga Bab 11.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dengan ketelitian penuh lalu verifikasi ulang SSE = S<sub>yy</sub> &minus; b<sub>1</sub>S<sub>xy</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Deviasi x: (&minus;7,5, &minus;4,5, &minus;1,5, 1,5, 4,5, 7,5) &rarr; S<sub>xx</sub> = 2(56,25 + 20,25 + 2,25) = 157,5. Deviasi y: (&minus;17, &minus;10, &minus;5, 3, 10, 19) &rarr; S<sub>yy</sub> = 289+100+25+9+100+361 = 884. Hasil kali: (127,5, 45,0, 7,5, 4,5, 45,0, 142,5) &rarr; S<sub>xy</sub> = 372,0. Cek Cauchy-Schwarz: 372<sup>2</sup> = 138.384 &le; 157,5 &times; 884 = 139.230 (sah!). Maka b<sub>1</sub> = 372 / 157,5 &asymp; 2,3619 kWh/&deg;C; b<sub>0</sub> = 59,0 &minus; (2,3619)(27,5) &asymp; 59,0 &minus; 64,9524 = &minus;5,9524 kWh; SSE = 884 &minus; (372)(372/157,5) = 884 &minus; 878,6286 = 5,3714; s = &radic;(5,3714/4) &asymp; 1,1588 kWh. Latihan: cek y&#770;(27,5). (Kunci: &minus;5,9524 + 64,9524 = 59,00 kWh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Eksekusi penuh metode kuadrat terkecil pada kajian kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4, 5, 6, 10, dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan b<sub>1</sub> menjadi 2,4 sebelum menghitung b<sub>0</sub> dan SSE.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan koefisien b<sub>1</sub>, status intersep b<sub>0</sub>, nilai s, serta menghitung ramalan untuk dua skenario suhu baru (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran b<sub>1</sub> per +1 &deg;C dan per +5 &deg;C</li>
    <li>Status b<sub>0</sub> = &minus;5,95 kWh (di luar cakupan [20, 35] &deg;C)</li>
    <li>Ramalan interpolasi (30 &deg;C) dan peringatan ekstrapolasi (42 &deg;C)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intersep negatif (&minus;5,95 kWh) dalam kasus suhu tropis adalah contoh sempurna mengapa b<sub>0</sub> tidak boleh dipaksakan bermakna fisis di suhu 0 &deg;C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan persamaan, tafsiran skala realistis, status intersep, dan ramalan berlabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simpulan kasus: setiap kenaikan suhu 1 &deg;C berasosiasi dengan kenaikan rata-rata beban listrik sebesar 2,36 kWh (+11,8 kWh untuk kenaikan 5 &deg;C), dengan simpangan baku sisaan s = 1,16 kWh. Intersep &minus;5,95 kWh hanya konstanta penyesuai di luar rentang [20, 35] &deg;C. Ramalan 30 &deg;C (interpolasi): &minus;5,9524 + 2,3619(30) &asymp; 64,9 kWh. Ramalan 42 &deg;C (ekstrapolasi berisiko): &asymp; 93,2 kWh. Latihan: mengapa ramalan 42 &deg;C berisiko? (Kunci: di luar rentang [20, 35] &deg;C; kapasitas AC dapat jenuh atau tarif berubah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis hasil statistik menjadi informasi operasional yang akurat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 7, 8, 9, 16, dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan b<sub>0</sub> = &minus;5,95 kWh sebagai 'rumah menghasilkan listrik 5,95 kWh pada suhu 0 &deg;C'.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur laporan ringkas empat bagian yang memuat data, persamaan &amp; cek audit, tafsiran/ramalan, serta batas analisis (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: konteks data dan tujuan</li>
    <li>Bagian 2: tabel hitung dan verifikasi (Cauchy-Schwarz, &Sigma;e = 0, s)</li>
    <li>Bagian 3: tafsiran, ramalan berlabel, dan rekomendasi batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan yang siap diserahkan kepada pembaca non-statistik tetap memuat seluruh bukti teknis utama dalam satu kotak ringkasan yang bersih dan mudah diaudit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tiga bagian utama ditambah satu catatan batas cakupan menuju Buku 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan batas cakupan penutup laporan: "Laporan ini menyelesaikan pemodelan kuadrat terkecil sederhana (Buku 19). Untuk menguji keberartian statistik kemiringan (uji t/F), menghitung R<sup>2</sup> formal, memeriksa kenormalan sisaan, serta menyusun selang prediksi 95%, lanjutkan ke Buku 20." Latihan: sebutkan minimal satu nilai yang akan dipakai ulang di Buku 20. (Kunci: S<sub>xx</sub> = 157,5, b<sub>1</sub> = 2,3619, SSE = 5,3714, dan s = 1,1588.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penyajian laporan akhir regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur kerja Buku 19 dan menyerahkan keluaran ke Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan laporan akhir tanpa mencantumkan rentang data [20, 35] &deg;C.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 19 dengan arsip audit sisaan akhir dan peta transisi menuju Buku 20, 21, dan 22 (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi keenam sisaan kasus suhu-listrik</li>
    <li>Daftar periksa akhir seluruh kompetensi Buku 19</li>
    <li>Peta lanjut ke inferensi/diagnostik (Buku 20), regresi berganda (Buku 21), dan korelasi (Buku 22)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan ini mengunci penguasaan dasar regresi linier sederhana sebelum melangkah ke pengujian hipotesis, diagnostik asumsi, dan koefisien determinasi pada Buku 20.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang daftar centang 5 butir dan simpan arsip nilai ringkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar sisaan kasus (20..35 &deg;C): y&#770; = (41,29, 48,37, 55,46, 62,54, 69,63, 76,71); e = (+0,71, +0,63, &minus;1,46, &minus;0,54, &minus;0,63, +1,29). Cek: &Sigma;e = 0,00; &Sigma;e<sup>2</sup> = 0,50+0,40+2,13+0,29+0,40+1,66 = 5,38 (&asymp; SSE 5,37 akibat pembulatan dua desimal!). Latihan: sebutkan pembeda utama cakupan Buku 19 dan Buku 20. (Kunci: Buku 19 membangun dan menafsirkan garis OLS, sedangkan Buku 20 menguji signifikansi, R<sup>2</sup>, diagnostik sisaan, dan selang ramalan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rekapitulasi akhir seluruh isi Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 19 dan mengantar pembaca ke Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan batas cakupan Buku 19 dengan uji t dan F milik Buku 20.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Draper, N. R., &amp; Smith, H. (1998). <em>Applied Regression Analysis</em> (ed. ke-3). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-ca/Applied+Regression+Analysis,+3rd+Edition-p-9780471170822">https://www.wiley.com/en-ca/Applied+Regression+Analysis,+3rd+Edition-p-9780471170822</a></li>
  <li>Kutner, M. H., Nachtsheim, C. J., Neter, J., &amp; Li, W. (2005). <em>Applied Linear Statistical Models</em> (ed. ke-5). McGraw-Hill/Irwin. <a href="https://books.google.com/books/about/Applied_Linear_Statistical_Models.html?hl=id&amp;id=0xqCAAAACAAJ">https://books.google.com/books/about/Applied_Linear_Statistical_Models.html?hl=id&amp;id=0xqCAAAACAAJ</a></li>
  <li>Montgomery, D. C., Peck, E. A., &amp; Vining, G. G. (2021). <em>Introduction to Linear Regression Analysis</em> (ed. ke-6). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-jp/Introduction+to+Linear+Regression+Analysis%2C+6th+Edition-p-9781119578727">https://www.wiley.com/en-jp/Introduction+to+Linear+Regression+Analysis%2C+6th+Edition-p-9781119578727</a></li>
  <li>Wackerly, D. D., Mendenhall, W., &amp; Scheaffer, R. L. (2008). <em>Mathematical Statistics with Applications</em> (ed. ke-7). Cengage Learning. <a href="https://www.cengage.com/c/mathematical-statistics-with-applications-7e-wackerly-mendenhall-scheaffer/9780495110811">https://www.cengage.com/c/mathematical-statistics-with-applications-7e-wackerly-mendenhall-scheaffer/9780495110811</a></li>
  <li>Weisberg, S. (2014). <em>Applied Linear Regression</em> (ed. ke-4). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-us/shop/general-introductory-statistics/applied-linear-regression-4th-edition-p-9781118386088">https://www.wiley.com/en-us/shop/general-introductory-statistics/applied-linear-regression-4th-edition-p-9781118386088</a></li>
</ul>
</details>
