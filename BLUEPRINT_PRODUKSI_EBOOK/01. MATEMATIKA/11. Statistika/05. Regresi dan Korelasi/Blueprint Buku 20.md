<h1>Inferensi dan Diagnostik Model Regresi</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> uji t dan F parameter, R-kuadrat, analisis sisaan, pemeriksaan asumsi, dan prediksi. Pendugaan kuadrat terkecil dasar menjadi milik Buku 19, regresi berganda serta pemilihan model menjadi milik Buku 21.</p>

<details>
<summary><h2>Bab 1: Gagasan inferensi regresi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun jembatan dari pendugaan kuadrat terkecil di Buku 19 menuju inferensi statistik: bagaimana menilai ketidakpastian taksiran parameter ketika model dibangun dari contoh terbatas.</p>

  <details>
  <summary><h3>A. Koefisien ditaksir dari contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa taksiran intersep dan kemiringan merupakan peubah acak yang nilainya berubah antar contoh dari populasi yang sama (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan parameter populasi beta_0, beta_1 dan statistik contoh b_0, b_1</li>
    <li>Sebaran penarikan contoh bagi penduga kuadrat terkecil</li>
    <li>Asumsi galat normal bebas beragam sama N(0, sigma^2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model populasi ditulis Y<sub>i</sub> = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i</sub> + &varepsilon;<sub>i</sub> dengan &varepsilon;<sub>i</sub> ~ N(0, &sigma;<sup>2</sup>) saling bebas. Karena nilai Y<sub>i</sub> berubah tiap pengambilan contoh, statistik b<sub>0</sub> dan b<sub>1</sub> juga merupakan peubah acak yang memiliki rata-rata, ragam, dan sebaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membedakan parameter dan statistik, pisahkan simbol Yunani (&beta;<sub>0</sub>, &beta;<sub>1</sub>, &sigma;) sebagai besaran populasi yang tidak diketahui dari simbol Latin (b<sub>0</sub>, b<sub>1</sub>, s) sebagai angka yang dihitung dari contoh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua tim mengambil masing-masing 20 mobil berbeda dari populasi yang sama untuk memodelkan konsumsi bensin terhadap berat. Tim A memperoleh b<sub>1</sub> = 0,0071, Tim B memperoleh b<sub>1</sub> = 0,0065. Keduanya menaksir parameter &beta;<sub>1</sub> yang sama. Latihan: mengapa b<sub>1</sub> berubah antar contoh sementara &beta;<sub>1</sub> tetap? (Kunci: karena &beta;<sub>1</sub> adalah konstanta populasi, sedangkan b<sub>1</sub> bergantung pada realisasi galat acak &varepsilon;<sub>i</sub> dalam contoh yang terambil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsep peubah acak bagi penduga regresi sederhana sebelum masuk ke galat baku.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil kuadrat terkecil Buku 19; penurunan rumus galat baku dibahas pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai b<sub>1</sub> dari satu contoh sebagai nilai pasti parameter populasi tanpa ketidakpastian.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi komponen inferensi regresi pada satu kasus nyata yang menyajikan data contoh dan pertanyaan pengujian (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan pertanyaan bisnis atau ilmiah dalam bentuk hipotesis parameter</li>
    <li>Daftar asumsi yang harus diperiksa sebelum menafsirkan uji</li>
    <li>Identifikasi ukuran contoh n dan derajat bebas n - 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inferensi regresi selalu bermula dari pertanyaan tentang parameter populasi, misalnya apakah kemiringan berbeda dari nol atau berada pada selang tertentu. Derajat bebas galat pada regresi linier sederhana adalah df = n - 2 karena dua parameter (&beta;<sub>0</sub> dan &beta;<sub>1</sub>) ditaksir dari contoh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun langkah pemeriksaan inferensi secara berurutan.</p>
  <ul>
    <li>Tentukan parameter yang ingin diuji (&beta;<sub>1</sub> atau rata-rata respon).</li>
    <li>Catat ukuran contoh n dan derajat bebas n - 2.</li>
    <li>Tentukan asumsi model dan taraf nyata &alpha; sebelum melihat nilai p.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data n = 12 pengamatan jam belajar (X) dan nilai ujian (Y) diperoleh b<sub>1</sub> = 4,2 dan s = 5,1. Pertanyaan inferensi: apakah benar setiap tambahan satu jam belajar menaikkan rata-rata nilai ujian secara nyata? Derajat bebas galat = 12 - 2 = 10. Latihan: jika contoh berisi n = 25 pasangan data, berapa derajat bebas galat untuk regresi sederhana? (Kunci: 25 - 2 = 23.)</p>

  <h4>Batas Cakupan</h4>
  <p>Mengenalkan struktur kasus inferensi sebelum menghitung statistik uji.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh jam belajar dipakai kembali untuk ilustrasi selang dan uji pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan dua derajat bebas dan memakai n - 1 seperti pada uji rata-rata satu contoh.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan awal output regresi melalui tanda koefisien, besaran ragam sisaan, dan kecocokan dengan konteks masalah (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kewajaran tanda dan satuan b_1</li>
    <li>Pengertian ragam sisaan MSE = SSE / (n - 2)</li>
    <li>Simpangan baku galat s = akar(MSE) dalam satuan Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Mean Square Error</em> (MSE) dihitung sebagai MSE = SSE / (n - 2) dan menjadi penduga tak bias bagi &sigma;<sup>2</sup>. Akarnya, s = &radic;MSE, disebut galat baku regresi dan menyatakan simpangan khas pengamatan dari garis pas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kewajaran hasil dengan membandingkan s terhadap rentang nilai Y dan memeriksa satuan b<sub>1</sub> (satuan Y per satuan X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika nilai ujian berkisar 45 sampai 95 dan diperoleh s = 5,1 poin, simpangan sekitar 5 poin wajar. Jika b<sub>1</sub> = -4,2 padahal data meningkat, curigai salah urutan sumbu atau salah hitung S<sub>xy</sub>. Latihan: diketahui SSE = 250 dan n = 12, hitung MSE dan s. (Kunci: MSE = 250 / 10 = 25; s = &radic;25 = 5,0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kewajaran dasar hasil inferensi; pemeriksaan plot sisaan dibahas pada Bab 8 sampai Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Besaran s = &radic;MSE digunakan langsung pada rumus galat baku kemiringan di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan s sebagai galat baku kemiringan SE(b<sub>1</sub>), padahal s adalah simpangan galat respon Y.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kalimat kesimpulan inferensi yang tepat dalam konteks subjek tanpa melebih-lebihkan makna statistik (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan taraf nyata dan arah efek</li>
    <li>Membedakan bukti statistik dari sebab-akibat</li>
    <li>Menyertakan satuan asli peubah X dan Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan inferensi yang baik menyebutkan (1) keputusan uji atau selang kepercayaan, (2) arah dan besaran kemiringan dalam satuan asli, dan (3) batas bahwa data observasional membuktikan asosiasi linier, bukan kausalitas mutlak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola kalimat kesimpulan kontekstual yang mencakup peubah, satuan, dan ketidakpastian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baik: pada taraf nyata 5%, terdapat bukti cukup bahwa rata-rata nilai ujian meningkat seiring jam belajar, dengan taksiran kenaikan sekitar 4,2 poin per jam. Latihan: perbaiki kalimat 'jam belajar terbukti pasti menaikkan nilai 4,2 poin'. (Kunci: tambahkan kata 'taksiran rata-rata', 'sekitar', serta taraf kepercayaan/nyata.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan perumusan kesimpulan statistik pada regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Pola ini dipakai ulang pada Bab 3, Bab 4, Bab 5, dan kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'tidak ada hubungan sama sekali' hanya karena H<sub>0</sub> gagal ditolak pada contoh kecil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi hipotesis nol, hipotesis tandingan, dan derajat bebas untuk berbagai pertanyaan penelitian regresi (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan uji dua arah dan satu arah</li>
    <li>Merumuskan H_0 terhadap nilai acuan beta_10 bukan hanya 0</li>
    <li>Menentukan nilai kritis t dari derajat bebas n - 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hipotesis uji kemiringan umum ditulis H<sub>0</sub>: &beta;<sub>1</sub> = &beta;<sub>10</sub> melawan H<sub>1</sub>: &beta;<sub>1</sub> &ne; &beta;<sub>10</sub> (dua arah), atau satu arah (&gt; / &lt;) bila teori menetapkan arah sebelum melihat data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan H<sub>0</sub> dan H<sub>1</sub> sebelum menghitung statistik uji agar pemilihan arah uji tidak bias oleh data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi menduga bahwa setiap kenaikan 1 derajat Celsius menaikkan tekanan lebih dari 2 kPa pada n = 15 pengamatan. H<sub>0</sub>: &beta;<sub>1</sub> = 2, H<sub>1</sub>: &beta;<sub>1</sub> &gt; 2, dengan df = 13. Latihan: tulis H<sub>0</sub> dan H<sub>1</sub> jika peneliti hanya ingin mengetahui apakah ada hubungan linier antara suhu dan tekanan. (Kunci: H<sub>0</sub>: &beta;<sub>1</sub> = 0, H<sub>1</sub>: &beta;<sub>1</sub> &ne; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perumusan hipotesis sebelum perhitungan t-hitung.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan numerik penuh pada Bab 3 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih uji satu arah setelah melihat tanda positif atau negatif pada data contoh.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari mengapa inferensi regresi tidak boleh dipercaya sebelum sisaan diperiksa terhadap pelanggaran asumsi (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisaan e_i sebagai cerminan galat acak epsilon_i</li>
    <li>Tiga asumsi utama yang paling memengaruhi uji t dan F</li>
    <li>Alur kerja: taksir, periksa sisaan, baru tafsirkan inferensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisaan e<sub>i</sub> = y<sub>i</sub> - &ycirc;<sub>i</sub> adalah angka teramati yang mewakili galat populasi &varepsilon;<sub>i</sub>. Uji t, uji F, dan selang kepercayaan membutuhkan linearitas, ragam sisaan sama, kebebasan antar pengamatan, dan kenormalan yang memadai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa plot sisaan terhadap nilai pas setiap kali selesai menaksir model, bahkan sebelum melaporkan nilai p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data pertumbuhan bakteri yang berbentuk eksponensial, uji t kemiringan tetap menghasilkan p sangat kecil, tetapi plot sisaan melengkung tajam seperti huruf U. Artinya model garis lurus tidak layak meskipun p &lt; 0,001. Latihan: apa tanda visual bahwa sisaan mendukung model linier? (Kunci: titik tersebar acak di sekitar garis nol tanpa pola lengkung atau corong.)</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran umum peran pemeriksaan sisaan; teknik rinci berada pada Bab 8 sampai Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan inferensi parameter di Bab 1 sampai Bab 5 dengan diagnostik di Bab 8 sampai Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai p kecil sebagai bukti otomatis bahwa seluruh asumsi model sudah terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Galat baku kemiringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menafsirkan galat baku kemiringan SE(b1), yaitu ukuran ketelitian penduga kemiringan garis regresi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung galat baku kemiringan SE(b_1) dari ringkasan data S_xx dan MSE (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ragam Var(b_1) = sigma^2 / S_xx</li>
    <li>Rumus galat baku SE(b_1) = s / akar(S_xx)</li>
    <li>Tiga faktor penentu ketelitian: s, n, dan sebaran x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ragam penduga kemiringan adalah Var(b<sub>1</sub>) = &sigma;<sup>2</sup> / S<sub>xx</sub> dengan S<sub>xx</sub> = &Sigma;(x<sub>i</sub> - x&#772;)<sup>2</sup>. Karena &sigma; tidak diketahui, kita menggantinya dengan s = &radic;MSE sehingga SE(b<sub>1</sub>) = s / &radic;S<sub>xx</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti tiga langkah hitung galat baku kemiringan.</p>
  <ul>
    <li>Hitung MSE = SSE / (n - 2).</li>
    <li>Ambil akar s = &radic;MSE.</li>
    <li>Bagi s dengan &radic;S<sub>xx</sub> untuk memperoleh SE(b<sub>1</sub>).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui n = 10, SSE = 72, dan S<sub>xx</sub> = 40. Maka MSE = 72 / 8 = 9, s = 3, dan SE(b<sub>1</sub>) = 3 / &radic;40 &approx; 0,4743. Latihan: jika SSE = 128, n = 10, dan S<sub>xx</sub> = 64, hitung SE(b<sub>1</sub>). (Kunci: MSE = 128 / 8 = 16; s = 4; SE(b<sub>1</sub>) = 4 / &radic;64 = 0,50.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan SE(b_1) untuk regresi sederhana satu peubah penjelas.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai SE(b_1) langsung menjadi penyebut pada uji t (Bab 3) dan selang kepercayaan (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi s dengan n atau &radic;n alih-alih &radic;S<sub>xx</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi satuan dan pengaruh perubahan sebaran X terhadap besarnya SE(b_1) (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan SE(b_1) sama dengan satuan b_1</li>
    <li>Pengaruh skala X ketika X diubah satuan (misal meter ke cm)</li>
    <li>Pengaruh memperlebar rentang X terhadap S_xx</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan SE(b<sub>1</sub>) selalu sama dengan satuan Y dibagi satuan X, persis seperti b<sub>1</sub>. Jika X tersebar lebih lebar (S<sub>xx</sub> membesar), nilai SE(b<sub>1</sub>) mengecil sehingga taksiran kemiringan menjadi lebih tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua rancangan percobaan dengan s yang sama: rancangan dengan S<sub>xx</sub> lebih besar selalu memiliki SE(b<sub>1</sub>) lebih kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika s = 4 dan rancangan A memiliki S<sub>xx</sub> = 16 sedangkan rancangan B memiliki S<sub>xx</sub> = 64, maka SE<sub>A</sub>(b<sub>1</sub>) = 1,0 sedangkan SE<sub>B</sub>(b<sub>1</sub>) = 0,5. Rentang X lebih lebar memotong ketidakpastian menjadi setengahnya. Latihan: jika seluruh nilai x digeser +10 satuan, apakah SE(b<sub>1</sub>) berubah? (Kunci: tidak berubah, karena S<sub>xx</sub> tidak bergantung pada pergeseran rata-rata X.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan sifat skala dan sebaran X pada SE(b_1).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa rancangan percobaan perlu memvariasikan X secara memadai.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggeser X dengan konstanta mengubah S<sub>xx</sub> dan memperkecil SE(b<sub>1</sub>).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan besaran SE(b_1) secara praktis dalam konteks ketelitian taksiran kemiringan (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna tipikal jarak b_1 terhadap beta_1</li>
    <li>Rasio b_1 / SE(b_1) sebagai sinyal dibanding derau</li>
    <li>Kapan SE(b_1) terlalu besar untuk keputusan praktis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai SE(b<sub>1</sub>) menyatakan simpangan baku khas sebaran taksiran b<sub>1</sub> di sekitar &beta;<sub>1</sub> bila pengambilan contoh diulang berkali-kali. Semakin kecil SE(b<sub>1</sub>) relatif terhadap |b<sub>1</sub>|, semakin kuat sinyal hubungan linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan SE(b<sub>1</sub>) berdampingan dengan b<sub>1</sub> dan satuan aslinya agar pembaca menilai presisi taksiran secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b<sub>1</sub> = 2,5 ton/kg pupuk dengan SE(b<sub>1</sub>) = 0,4 ton/kg pupuk, taksiran kemiringan relatif presisi karena simpangan khasnya kurang dari seperlima taksiran. Latihan: bandingkan b<sub>1</sub> = 2,5 (SE = 2,1) dengan b<sub>1</sub> = 2,5 (SE = 0,4), mana yang memberi bukti lebih kuat? (Kunci: SE = 0,4 memberi bukti jauh lebih kuat karena rasio sinyal terhadap derau lebih besar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penafsiran praktis presisi kemiringan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran presisi dengan perhitungan statistik t pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan SE(b<sub>1</sub>) = 0 berarti garis cocok sempurna tanpa memahami bahwa itu terjadi hanya ketika SSE = 0.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun catatan ringkas komponen pembentuk SE(b_1) agar perhitungan mudah diaudit ulang (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel mini komponen: n, df, SSE, MSE, s, S_xx, SE(b_1)</li>
    <li>Aturan pembulatan antara vs hasil akhir</li>
    <li>Verifikasi ulang satuan dan urutan besaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyimpan langkah antara dengan minimal empat angka di belakang koma mencegah galat pembulatan merambat ke nilai t dan selang kepercayaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh tujuh besaran pembentuk SE(b<sub>1</sub>) dalam satu baris ringkas sebelum lanjut ke uji t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: n = 12 | df = 10 | SSE = 160,00 | MSE = 16,00 | s = 4,0000 | S<sub>xx</sub> = 100,00 | SE(b<sub>1</sub>) = 0,4000. Latihan: jika di tengah perhitungan S<sub>xx</sub> = 100 salah ketik menjadi 10, seberapa besar SE(b<sub>1</sub>) melonjak? (Kunci: melonjak menjadi 4 / &radic;10 &approx; 1,2649, atau &radic;10 kali lebih besar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar dokumentasi angka antara pada regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Format pencatatan ini dipakai kembali pada Bab 17 Tabel diagnostik model.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan s terlalu dini hingga dua desimal lalu membagi dengan akar S<sub>xx</sub> yang juga dibulatkan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami akibat ragam sisaan tidak konstan atau autokorelasi terhadap keandalan SE(b_1) (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Heteroskedastisitas membuat rumus SE(b_1) biasa meleset</li>
    <li>Pencilan dengan x jauh memperbesar S_xx secara semu</li>
    <li>Pengamatan berurutan waktu dapat mengecilkan SE(b_1) secara palsu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus SE(b<sub>1</sub>) = s / &radic;S<sub>xx</sub> hanya sah bila ragam galat konstan dan galat saling bebas. Jika ragam galat berubah menurut X (bentuk corong) atau galat berkorelasi positif, nilai SE(b<sub>1</sub>) biasanya menjadi terlalu kecil sehingga uji t terlalu mudah menolak H<sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sebaran sisaan stabil di sepanjang sumbu X sebelum memercayai nilai SE(b<sub>1</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah titik pencilan pada x ekstrem membuat S<sub>xx</sub> melonjak dua kali lipat sehingga SE(b<sub>1</sub>) tampak kecil, padahal ketelitian pada rentang X utama sebenarnya buruk. Latihan: apa akibatnya bagi uji t jika SE(b<sub>1</sub>) terlalu kecil dari yang seharusnya? (Kunci: nilai |t| membesar secara semu dan risiko menolak H<sub>0</sub> secara keliru meningkat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan antara validitas asumsi galat dan akurasi SE(b_1).</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian visual ragam sisaan dijelaskan mendalam di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai SE(b<sub>1</sub>) keluaran perangkat lunak tanpa mengecek heteroskedastisitas atau pencilan berdaya ungkit tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Uji t kemiringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengujian hipotesis bagi kemiringan regresi menggunakan distribusi t dengan derajat bebas n - 2.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung statistik uji t untuk hipotesis kemiringan serta menentukan keputusan pada taraf nyata tertentu (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Statistik t = (b_1 - beta_10) / SE(b_1)</li>
    <li>Kasus umum beta_10 = 0 untuk menguji keberadaan hubungan linier</li>
    <li>Penggunaan nilai kritis t_(alpha/2, n-2) dan nilai p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah H<sub>0</sub>: &beta;<sub>1</sub> = &beta;<sub>10</sub>, statistik uji t<sub>hitung</sub> = (b<sub>1</sub> - &beta;<sub>10</sub>) / SE(b<sub>1</sub>) mengikuti sebaran t dengan derajat bebas df = n - 2 apabila asumsi model normal terpenuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan empat langkah uji t kemiringan secara urut.</p>
  <ul>
    <li>Tulis H<sub>0</sub> dan H<sub>1</sub> serta tetapkan &alpha;.</li>
    <li>Hitung t<sub>hitung</sub> = (b<sub>1</sub> - &beta;<sub>10</sub>) / SE(b<sub>1</sub>).</li>
    <li>Cari nilai kritis t pada df = n - 2 atau hitung nilai p.</li>
    <li>Ambil keputusan dan tafsirkan dalam konteks masalah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari n = 12 (df = 10) diperoleh b<sub>1</sub> = 2,10 dan SE(b<sub>1</sub>) = 0,50. Untuk H<sub>0</sub>: &beta;<sub>1</sub> = 0 melawan H<sub>1</sub>: &beta;<sub>1</sub> &ne; 0 pada &alpha; = 0,05, nilai t<sub>hitung</sub> = 2,10 / 0,50 = 4,20. Karena |4,20| &gt; t<sub>0,025;10</sub> = 2,228, tolak H<sub>0</sub>. Latihan: jika b<sub>1</sub> = 1,00 dan SE(b<sub>1</sub>) = 0,50 dengan df = 10, apakah H<sub>0</sub> ditolak pada &alpha; = 0,05 dua arah? (Kunci: t = 2,00; |2,00| &lt; 2,228 sehingga gagal tolak H<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji t kemiringan pada regresi linier sederhana; uji parsial berganda ada di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan SE(b_1) dari Bab 2 dan terhubung langsung ke selang kepercayaan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai kritis z = 1,96 pada contoh kecil padahal &sigma; ditaksir dengan s.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keputusan uji t melalui hubungan antara nilai p, wilayah tolak, dan tanda koefisien (Wackerly et al., 2008, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keselarasan tanda t_hitung dengan tanda (b_1 - beta_10)</li>
    <li>Aturan keputusan nilai p lebih kecil dari alpha</li>
    <li>Uji satu arah vs dua arah membagi dua nilai p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk uji dua arah, nilai p = 2 &middot; P(T<sub>n-2</sub> &ge; |t<sub>hitung</sub>|). Keputusan menolak H<sub>0</sub> menggunakan nilai kritis selalu sama dengan keputusan menolak H<sub>0</sub> menggunakan aturan p &le; &alpha;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa konsistensi antara statistik t, derajat bebas, dan nilai p yang tercetak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika komputer menampilkan t = -2,50 pada df = 10 dengan p dua arah = 0,0314, maka p satu arah untuk H<sub>1</sub>: &beta;<sub>1</sub> &lt; 0 adalah 0,0157, tetapi untuk H<sub>1</sub>: &beta;<sub>1</sub> &gt; 0 adalah 1 - 0,0157 = 0,9843. Latihan: bila p dua arah = 0,064 dan &alpha; = 0,05, bagaimana keputusannya? (Kunci: gagal tolak H<sub>0</sub> karena 0,064 &gt; 0,05.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecekan konsistensi statistik t dan nilai p.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir keluaran uji dari perangkat lunak statistik.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dua nilai p dua arah meskipun arah t<sub>hitung</sub> berlawanan dengan hipotesis tandingan satu arah.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan makna statistik dan makna praktis dari hasil uji t kemiringan (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Signifikan secara statistik tidak selalu penting secara praktis</li>
    <li>Pengaruh ukuran contoh besar terhadap nilai p</li>
    <li>Bahasa kesimpulan yang berimbang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran contoh sangat besar mampu membuat efek sangat kecil menjadi signifikan secara statistik. Oleh sebab itu, selalu sertakan besaran taksiran b<sub>1</sub> bersama hasil uji t agar pembaca menilai kepentingan praktisnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan empat unsur: t-hitung, derajat bebas, nilai p, dan tafsiran besar efek dalam satuan asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 50.000 transaksi, kenaikan 0,002 ribu rupiah per klik memiliki p = 0,001 tetapi dampaknya terlalu kecil bagi kebijakan biaya. Latihan: sebutkan perbedaan antara signifikan secara statistik dan bermakna secara praktis. (Kunci: signifikan statistik berarti bukti data menentang H<sub>0</sub>, sedangkan bermakna praktis berarti besar efek cukup berarti untuk keputusan nyata.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penafsiran hasil uji t dalam pengambilan keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung ke selang kepercayaan Bab 4 yang menampilkan rentang besar efek.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan p = 0,001 dengan efek besar atau menganggap p = 0,04 jauh lebih meyakinkan dari p = 0,06.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat hasil uji t dalam format tabel ringkas standar pelaporan ilmiah (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Parameter, Taksiran, SE, t-hitung, df, nilai p, Keputusan</li>
    <li>Konsistensi desimal nilai p (misal p &lt; 0,001)</li>
    <li>Mencatat taraf nyata alpha yang dipakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel inferensi standar membuat hasil uji mudah dibandingkan dengan uji F pada Bab 5 dan selang kepercayaan pada Bab 4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu baris terstruktur untuk kemiringan dan simpan keterangan uji (dua arah atau satu arah) di catatan kaki tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: Kemiringan (X) | b<sub>1</sub> = 2,10 | SE = 0,50 | t = 4,20 | df = 10 | p = 0,0018 | Tolak H<sub>0</sub> (&alpha; = 0,05, dua arah). Latihan: informasi apa yang wajib tertulis agar pembaca dapat memverifikasi ulang nilai t? (Kunci: nilai b<sub>1</sub>, nilai acuan &beta;<sub>10</sub>, SE(b<sub>1</sub>), dan df.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penyajian hasil uji t kemiringan.</p>

  <h4>Keterkaitan</h4>
  <p>Format ini dipakai lagi pada Bab 17 Tabel diagnostik model.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan p = 0,000 tanpa menuliskan p &lt; 0,001.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyelesaian soal uji t untuk kasus nilai acuan nol maupun nilai acuan bukan nol (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal uji H_0: beta_1 = 0</li>
    <li>Soal uji H_0: beta_1 = beta_10 (bukan nol)</li>
    <li>Menafsirkan penolakan atau gagal tolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kemiringan tidak selalu menguji nol. Saat memeriksa klaim standar industri seperti kenaikan 1 unit per jam, nilai &beta;<sub>10</sub> diganti dengan 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembilang menggunakan selisih (b<sub>1</sub> - &beta;<sub>10</sub>) sebelum membagi dengan SE(b<sub>1</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 18 (df = 16), diperoleh b<sub>1</sub> = 3,40 dan SE(b<sub>1</sub>) = 0,40. Uji klaim H<sub>0</sub>: &beta;<sub>1</sub> = 2,50 melawan H<sub>1</sub>: &beta;<sub>1</sub> &ne; 2,50 pada &alpha; = 0,05 (t<sub>0,025;16</sub> = 2,120). t = (3,40 - 2,50) / 0,40 = 2,25 &gt; 2,120, tolak H<sub>0</sub>. Latihan: uji klaim yang sama bila b<sub>1</sub> = 3,10 dan SE(b<sub>1</sub>) = 0,40. (Kunci: t = (3,10 - 2,50) / 0,40 = 1,50; |1,50| &lt; 2,120, gagal tolak H<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan singkat uji koefisien satu peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan campuran berskala lebih luas tersedia pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai b<sub>1</sub> / SE(b<sub>1</sub>) ketika soal meminta menguji &beta;<sub>1</sub> = 2,50.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Selang kepercayaan kemiringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun dan menafsirkan selang kepercayaan untuk kemiringan populasi beta_1 serta menjelaskan dualitasnya dengan uji t dua arah.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selang kepercayaan 100(1 - alpha)% bagi kemiringan populasi beta_1 (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus b_1 plus/minus t_(alpha/2, n-2) * SE(b_1)</li>
    <li>Pengertian batas bawah, batas atas, dan galat batas</li>
    <li>Pengaruh tingkat kepercayaan terhadap lebar selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan 100(1 - &alpha;)% bagi &beta;<sub>1</sub> diberikan oleh b<sub>1</sub> &plusmn; t<sub>&alpha;/2, n-2</sub> &middot; SE(b<sub>1</sub>). Separuh lebar selang disebut galat batas (<em>margin of error</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun perhitungan selang kepercayaan dalam tiga langkah.</p>
  <ul>
    <li>Tentukan nilai kritis t<sub>&alpha;/2, n-2</sub>.</li>
    <li>Hitung galat batas = t<sub>&alpha;/2, n-2</sub> &times; SE(b<sub>1</sub>).</li>
    <li>Kurangkan dan tambahkan galat batas terhadap b<sub>1</sub>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan b<sub>1</sub> = 2,10, SE(b<sub>1</sub>) = 0,50, dan df = 10, untuk kepercayaan 95% dipakai t<sub>0,025;10</sub> = 2,228. Galat batas = 2,228 &times; 0,50 = 1,114. Selang 95% = [0,986; 3,214]. Latihan: hitung selang 95% bila b<sub>1</sub> = 5,00, SE = 0,80, df = 10. (Kunci: 5,00 &plusmn; 2,228 &times; 0,80 = 5,00 &plusmn; 1,7824 = [3,218; 6,782].)</p>

  <h4>Batas Cakupan</h4>
  <p>Selang kepercayaan untuk satu parameter kemiringan populasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil uji t Bab 3; berbeda dari selang ramalan yang dibahas di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar koefisien t<sub>&alpha;/2, n-2</sub> dengan t<sub>&alpha;, n-2</sub> pada selang dua sisi.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa dualitas antara selang kepercayaan 100(1 - alpha)% dan uji t dua arah pada taraf nyata alpha (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai beta_10 di luar selang ekuivalen dengan tolak H_0</li>
    <li>Simetri selang di sekitar taksiran titik b_1</li>
    <li>Periksa lebar selang bila n atau S_xx bertambah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji t dua arah pada taraf &alpha; menolak H<sub>0</sub>: &beta;<sub>1</sub> = &beta;<sub>10</sub> jika dan hanya jika nilai &beta;<sub>10</sub> berada di luar selang kepercayaan 100(1 - &alpha;)% bagi &beta;<sub>1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan titik tengah (batas bawah + batas atas)/2 untuk memastikan perhitungan simetris di sekitar b<sub>1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada selang 95% [0,986; 3,214], titik tengahnya (0,986 + 3,214)/2 = 2,10 = b<sub>1</sub>. Nilai 0 berada di luar selang, selaras dengan penolakan H<sub>0</sub>: &beta;<sub>1</sub> = 0 di Bab 3. Nilai 2,00 berada di dalam selang sehingga H<sub>0</sub>: &beta;<sub>1</sub> = 2,00 gagal ditolak. Latihan: jika selang 95% adalah [-0,4; 1,8], apakah H<sub>0</sub>: &beta;<sub>1</sub> = 0 ditolak pada &alpha; = 0,05? (Kunci: gagal ditolak karena 0 termuat dalam selang.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dualitas selang kepercayaan dan uji t dua arah.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pengecekan silang hasil Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selang yang memuat 0 otomatis membuktikan &beta;<sub>1</sub> tepat bernilai 0.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan makna frekuensi jangka panjang selang kepercayaan dengan bahasa yang tepat (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi prosedur berulang 95%</li>
    <li>Membaca rentang nilai yang masih masuk akal bagi beta_1</li>
    <li>Menghindari klaim probabilitas bagi parameter tetap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kerangka frekuensi klasik, kalimat '95% yakin &beta;<sub>1</sub> berada di antara L dan U' bermakna jika pengambilan contoh dan konstruksi selang diulang sangat banyak kali, sekitar 95% dari selang yang terbentuk akan mencakup &beta;<sub>1</sub> yang sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan selang bersama satuan asli kemiringan agar pembaca segera melihat nilai terendah dan tertinggi yang masih didukung data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selang 95% [0,986; 3,214] kg/jam berarti data konsisten dengan kenaikan rata-rata mulai dari sekitar 1,0 hingga 3,2 kg per jam. Latihan: jika selang kepercayaan 99% dihitung dari data yang sama, apakah lebih lebar atau lebih sempit dari selang 95%? (Kunci: lebih lebar karena nilai kritis t lebih besar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penafsiran tepat selang kepercayaan parameter regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan bahasa pelaporan di kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'ada peluang 95% parameter &beta;<sub>1</sub> bergerak di dalam selang' seolah-olah &beta;<sub>1</sub> adalah peubah acak.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan taksiran titik, galat batas, tingkat kepercayaan, dan batas selang dalam format rapi (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format: b_1 = ...; SK 95% [L; U]</li>
    <li>Menyertakan derajat bebas dan nilai t kritis</li>
    <li>Pembulatan konsisten dengan b_1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan selang kepercayaan selalu mencantumkan tingkat kepercayaan (misal 95%) dan batas dalam kurung siku dengan titik koma sebagai pemisah di Bahasa Indonesia agar tidak bentrok dengan koma desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat dalam satu baris ringkas agar mudah dirujuk saat menyusun laporan manajemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: b<sub>1</sub> = 2,10; SE = 0,50; t<sub>0,025;10</sub> = 2,228; SK 95%: [0,99; 3,21] unit/jam. Latihan: mengapa pemisah titik koma lebih disarankan daripada koma? (Kunci: agar tidak tertukar dengan koma sebagai pemisah desimal di Bahasa Indonesia.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar notasi pelaporan selang kepercayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai kembali pada Bab 11 (selang ramalan) dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan batas bawah dan atas dengan koma biasa saat memakai desimal koma seperti [0,99, 3,21].</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan selang kepercayaan untuk langsung menjawab beberapa hipotesis nilai acuan sekaligus (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai 3 kandidat nilai beta_10 dari satu selang</li>
    <li>Menghitung lebar selang sebagai ukuran ketelitian</li>
    <li>Membandingkan SK 90%, 95%, dan 99%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu selang kepercayaan 95% sekaligus menguji tak terhingga banyaknya hipotesis nol dua arah H<sub>0</sub>: &beta;<sub>1</sub> = &beta;<sub>10</sub> pada taraf &alpha; = 0,05.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap nilai acuan &beta;<sub>10</sub> terhadap batas bawah dan batas atas selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui SK 95% untuk &beta;<sub>1</sub> adalah [1,20; 3,80]. Nilai acuan &beta;<sub>10</sub> = 0 ditolak, &beta;<sub>10</sub> = 1,0 ditolak, sedangkan &beta;<sub>10</sub> = 2,5 gagal ditolak. Latihan: dari selang [1,20; 3,80], berapa taksiran titik b<sub>1</sub> dan galat batasnya? (Kunci: b<sub>1</sub> = (1,20 + 3,80)/2 = 2,50; galat batas = (3,80 - 1,20)/2 = 1,30.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pemanfaatan dualitas selang kepercayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman Bab 3 dan mempersiapkan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji hipotesis satu arah dengan nilai kritis dua arah dari selang 95%.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah pelanggaran asumsi normalitas atau heteroskedastisitas mendistorsi cakupan selang 95% (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ragam tak konstan menyebabkan cakupan nyata meleset dari 95%</li>
    <li>Ekor sangat berat membutuhkan contoh lebih besar agar selang akurat</li>
    <li>Cara mendeteksi lewat plot sisaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan klasik menuntut kenormalan galat pada contoh kecil dan kesamaan ragam di seluruh rentang X. Jika ragam membesar bersama X, galat baku bisa bias sehingga cakupan sebenarnya jauh di bawah atau di atas 95%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai selang kepercayaan sebagai sementara hingga sisaan diperiksa pada Bab 8 sampai Bab 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika data biaya perawatan mesin memiliki beberapa kerusakan ekstrem yang jauh di atas garis, selang kepercayaan klasik menjadi terlalu lebar atau tidak simetris terhadap distribusi nyata. Latihan: asumsi apa yang membuat lebar selang konstan terdistribusi t secara tepat? (Kunci: galat acak berdistribusi normal, bebas, dan beragam sama.)</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi keandalan cakupan selang kepercayaan terhadap sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke diagnostik kenormalan (Bab 9) dan kesamaan ragam (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap menaikkan tingkat kepercayaan ke 99% otomatis memperbaiki model yang asumsi linearitasnya salah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Uji F keseluruhan model</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan dekomposisi jumlah kuadrat ANOVA regresi dan uji F keseluruhan untuk menilai apakah model menjelaskan keragaman respon Y.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel ANOVA regresi sederhana dari SSR, SSE, dan SST serta menghitung statistik F (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas SST = SSR + SSE</li>
    <li>Derajat bebas: df_reg = 1, df_galat = n - 2, df_total = n - 1</li>
    <li>Statistik F = MSR / MSE</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keragaman total Y dipecah menjadi SST = &Sigma;(y<sub>i</sub> - y&#772;)<sup>2</sup> = SSR + SSE, dengan SSR = &Sigma;(&ycirc;<sub>i</sub> - y&#772;)<sup>2</sup> dan SSE = &Sigma;(y<sub>i</sub> - &ycirc;<sub>i</sub>)<sup>2</sup>. Kuadrat tengahnya MSR = SSR / 1 dan MSE = SSE / (n - 2), sehingga F = MSR / MSE ~ F<sub>1, n-2</sub> di bawah H<sub>0</sub>: &beta;<sub>1</sub> = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel ANOVA lengkap dari jumlah kuadrat hingga nilai F.</p>
  <ul>
    <li>Hitung SSR = SST - SSE.</li>
    <li>Bagi SSR dengan 1 (MSR) dan SSE dengan n - 2 (MSE).</li>
    <li>Hitung F = MSR / MSE dan bandingkan dengan F<sub>&alpha;; 1, n-2</sub>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui n = 12, SST = 280, SSE = 100. Maka SSR = 180. MSR = 180 / 1 = 180, MSE = 100 / 10 = 10, sehingga F = 180 / 10 = 18,00. Karena F<sub>hitung</sub> = 18,00 &gt; F<sub>0,05;1,10</sub> = 4,96, tolak H<sub>0</sub>. Latihan: jika SSR = 90, SSE = 180, dan n = 11, hitung F. (Kunci: df<sub>galat</sub> = 9; MSR = 90; MSE = 180 / 9 = 20; F = 90 / 20 = 4,50.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel ANOVA dan uji F untuk regresi linier sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Rasio SSR / SST langsung menghasilkan R-kuadrat pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi SSR dengan n - 1 alih-alih 1, atau membagi SSE dengan n - 1 alih-alih n - 2.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi identitas kuadrat F sama dengan kuadrat t pada regresi linier sederhana (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan eksak F_hitung = t_hitung^2</li>
    <li>Kesamaan nilai p uji F dan uji t dua arah</li>
    <li>Cek jumlah baris derajat bebas dan jumlah kuadrat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Khusus pada regresi linier sederhana (satu peubah penjelas), nilai F<sub>hitung</sub> selalu tepat sama dengan t<sub>hitung</sub><sup>2</sup>, dan nilai p uji F selalu tepat sama dengan nilai p uji t dua arah untuk H<sub>0</sub>: &beta;<sub>1</sub> = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemeriksaan t<sup>2</sup> = F sebagai uji silang wajib terhadap salah hitung di tabel ANOVA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 3 diperoleh t = 4,20 sehingga t<sup>2</sup> = 17,64. Jika pada tabel ANOVA untuk data yang sama diperoleh F = 17,64 (sampai pembulatan), berarti perhitungan konsisten. Latihan: jika uji t kemiringan menghasilkan t = -3,00 pada df = 15, berapa nilai F pada tabel ANOVA model yang sama? (Kunci: F = (-3,00)<sup>2</sup> = 9,00 dengan df = (1; 15).)</p>

  <h4>Batas Cakupan</h4>
  <p>Cek silang matematis antara uji F dan uji t pada regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Pada regresi berganda (Buku 21), uji F menguji seluruh kemiringan bersama-sama sehingga tidak lagi sama dengan kuadrat satu uji t.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap uji F yang signifikan memberi informasi tambahan tentang arah (positif atau negatif) kemiringan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan makna uji F keseluruhan tanpa menyatakan model sudah sempurna atau bebas masalah (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menolak H_0 berarti garis lurus lebih baik dari rata-rata y-bar</li>
    <li>Uji F tidak menjamin hubungan benar-benar linier</li>
    <li>Uji F tidak mengukur ketepatan ramalan secara langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan menolak H<sub>0</sub> pada uji F berarti model garis lurus menjelaskan porsi keragaman Y yang nyata lebih besar dibanding sekadar menebak dengan rata-rata y&#772;. Keputusan itu belum membuktikan tidak ada pola lengkung yang terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan nilai F, kedua derajat bebas (1 dan n - 2), dan nilai p dalam kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji F keseluruhan model signifikan (F<sub>1,10</sub> = 18,00; p = 0,0017), menunjukkan peubah X membantu menjelaskan keragaman rata-rata Y. Latihan: mengapa uji F bisa sangat signifikan pada hubungan berbentuk parabola? (Kunci: karena jika data miring dominan naik atau turun, garis lurus tetap lebih baik dari garis mendatar y&#772;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Batas tafsir kesimpulan uji F keseluruhan.</p>

  <h4>Keterkaitan</h4>
  <p>Dilengkapi oleh R-kuadrat (Bab 6) dan plot sisaan (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'model regresi sudah akurat untuk meramal' hanya karena nilai p uji F kecil.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel ANOVA regresi lengkap dengan format empat kolom standar (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris: Regresi, Galat (Sisaan), Total</li>
    <li>Kolom: Sumber, JK (SS), db (df), KT (MS), F, nilai p</li>
    <li>Memastikan JK Regresi + JK Galat = JK Total</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ANOVA standar merangkum pembagian variasi dalam bentuk matriks ringkas yang seragam antar buku ajar dan perangkat lunak statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris Regresi di atas, Galat di tengah, Total di bawah, dan biarkan kolom KT/F/p kosong pada baris Total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regresi (JK=180, db=1, KT=180, F=18,00, p=0,0017) | Galat (JK=100, db=10, KT=10) | Total (JK=280, db=11). Latihan: jika baris Regresi db = 1 dan Total db = 19, berapa ukuran contoh n dan db Galat? (Kunci: n = 20 dan db Galat = 18.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penyajian tabel ANOVA regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Angka SSR dan SST di tabel ini langsung dipakai pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi nilai F atau KT untuk baris Total yang sebenarnya tidak memiliki arti uji.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa pencilan atau ketidaknormalan ekstrem dapat mendistorsi rasio MSR / MSE (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu titik pencilan Y ekstrem dapat melambungkan SSE dan menekan F</li>
    <li>Satu titik berdaya ungkit tinggi dapat melambungkan SSR dan menaikkan F</li>
    <li>Asumsi kenormalan dan ragam sama tetap diperlukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena F memakai jumlah kuadrat, satu pengamatan ekstrem memiliki pengaruh kuadratik baik pada SSR maupun SSE. Uji F yang tampak sangat kuat bisa saja semata-mata digerakkan oleh satu titik terpencil di ujung sumbu X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa diagram pencar dan plot sisaan sebelum melaporkan nilai F tinggi sebagai bukti hubungan kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kelompok titik terpisah jauh (klaster kiri bawah dan klaster kanan atas) tanpa titik di tengah dapat menghasilkan F = 100 meskipun di dalam tiap klaster tidak ada hubungan sama sekali. Latihan: bagaimana cara mendeteksi kasus klaster atau pencilan yang mendongkrak F? (Kunci: buat diagram pencar Y terhadap X dan plot sisaan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Keterbatasan uji F terhadap struktur data menyimpang.</p>

  <h4>Keterkaitan</h4>
  <p>Diagnostik pencilan dibahas lebih lanjut pada Bab 8 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada F besar tanpa memvisualisasikan sebaran data mentah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Koefisien determinasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan koefisien determinasi R-kuadrat sebagai proporsi keragaman total respon Y yang dijelaskan oleh model garis lurus.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien determinasi R-kuadrat dari SSR, SSE, dan SST (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R^2 = SSR / SST = 1 - SSE / SST</li>
    <li>Rentang nilai 0 sampai 1 (0% sampai 100%)</li>
    <li>Hubungan R^2 = r^2 pada regresi linier sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Koefisien determinasi</em> didefinisikan sebagai R<sup>2</sup> = SSR / SST = 1 - (SSE / SST). Nilai ini berada di antara 0 dan 1 dan menyatakan berapa bagian keragaman Y di sekitar rata-ratanya yang berhasil diterangkan oleh hubungan linier dengan X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R<sup>2</sup> langsung dari tabel ANOVA pada Bab 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan SSR = 180, SSE = 100, dan SST = 280: R<sup>2</sup> = 180 / 280 = 0,6429 atau 64,29%. Artinya sekitar 64,3% keragaman Y diterangkan oleh model linier dengan X, sedangkan 35,7% sisanya berada pada sisaan. Latihan: jika SST = 500 dan SSE = 125, hitung R<sup>2</sup>. (Kunci: R<sup>2</sup> = 1 - 125/500 = 0,75 atau 75%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien determinasi R<sup>2</sup> biasa untuk regresi sederhana; R<sup>2</sup> terkoreksi dibahas pada Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan langsung keluaran SSR/SST Bab 5; batasan tafsir R<sup>2</sup> dibahas pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap R<sup>2</sup> negatif pada regresi linier sederhana berintersep (padahal selalu 0 &le; R<sup>2</sup> &le; 1).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi R-kuadrat terhadap korelasi Pearson r dan kekuatan sebaran titik di diagram pencar (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang R^2 = r^2 pada model sederhana berintersep</li>
    <li>R^2 tinggi tidak selalu berarti kemiringan curam</li>
    <li>R^2 = 0 ketika garis mendatar b_1 = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada regresi sederhana dengan intersep, R<sup>2</sup> sama persis dengan kuadrat koefisien korelasi Pearson r. Namun R<sup>2</sup> tidak memiliki tanda, sehingga arah hubungan harus dibaca dari tanda b<sub>1</sub> atau r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kembali apakah tanda r dan tanda b<sub>1</sub> sama, lalu kuadratkan r untuk menguji R<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika korelasi antara suhu dan cacat produk adalah r = -0,80, maka b<sub>1</sub> negatif dan R<sup>2</sup> = (-0,80)<sup>2</sup> = 0,64. Latihan: diketahui R<sup>2</sup> = 0,49 dan kemiringan garis regresi bernilai negatif, berapa korelasi Pearson r? (Kunci: r = -&radic;0,49 = -0,70.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan silang R<sup>2</sup> dan korelasi Pearson.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan sifat simetris korelasi r berada pada Buku 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis r = +0,70 padahal kemiringan garis regresi negatif.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan besaran R-kuadrat secara proporsional sesuai bidang kajian (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 = 0,60 bisa sangat baik di ilmu sosial namun rendah di kalibrasi laboratorium</li>
    <li>Menyatakan persentase yang dijelaskan dan yang belum dijelaskan</li>
    <li>Tidak memakai ambang tunggal kaku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu ambang universal untuk 'R<sup>2</sup> bagus'. Dalam kalibrasi fisika atau kimia, R<sup>2</sup> sering di atas 0,98; dalam perilaku manusia atau ekonomi mikro, R<sup>2</sup> = 0,30 sampai 0,50 sudah dapat sangat informatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan R<sup>2</sup> dengan konteks bidang dan tingkat keacakan alami data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model konsumsi listrik rumah tangga hanya memakai luas bangunan memperoleh R<sup>2</sup> = 0,58. Angka ini wajar karena jumlah penghuni, suhu, dan kebiasaan memakai AC belum masuk ke model. Latihan: jika R<sup>2</sup> = 0,81, berapa persen keragaman Y yang belum dijelaskan model? (Kunci: 100% - 81% = 19%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penafsiran kontekstual R<sup>2</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Dijabarkan lebih tajam pada Bab 7 tentang jebakan tafsiran R<sup>2</sup>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak model perilaku manusia hanya karena R<sup>2</sup> = 0,40 dengan patokan kaku harus di atas 0,80.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat nilai R-kuadrat bersamaan dengan s (galat baku regresi) agar ukuran nisbi dan mutlak keduanya tampak (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 adalah ukuran relatif tanpa satuan</li>
    <li>s = akar(MSE) adalah ukuran mutlak dalam satuan Y</li>
    <li>Menyertakan SST dan SSE sebagai audit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melaporkan R<sup>2</sup> tanpa s menyembunyikan besarnya kesalahan ramalan nyata dalam satuan asli Y. Kombinasi keduanya memberikan gambaran menyeluruh kecocokan model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu pasangan R<sup>2</sup> dan s dalam satu kalimat ringkas di samping tabel ANOVA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R<sup>2</sup> = 64,3% (SSR = 180; SST = 280), s = 3,16 unit Y. Latihan: mana yang berubah jika seluruh nilai Y dikali 10, R<sup>2</sup> atau s? (Kunci: R<sup>2</sup> tetap sama karena bebas satuan, sedangkan s ikut dikali 10.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pelaporan berpasangan ukuran relatif dan mutlak.</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan pada Bab 16 (ketepatan ramalan) dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menulis R<sup>2</sup> tanpa menyebut galat baku regresi s.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kaitan aljabar langsung antara R-kuadrat, statistik F, dan ukuran contoh n (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus penghubung F = (n - 2) * R^2 / (1 - R^2)</li>
    <li>R^2 moderat bisa signifikan bila n besar</li>
    <li>R^2 tinggi bisa gagal signifikan bila n sangat kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada regresi sederhana berlaku hubungan F = (n - 2) &middot; R<sup>2</sup> / (1 - R<sup>2</sup>). Rumus ini memperlihatkan mengapa R<sup>2</sup> rendah tetap dapat menghasilkan nilai p kecil ketika contoh sangat besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus penghubung tersebut untuk mengecek konsistensi F dan R<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R<sup>2</sup> = 0,20 dan n = 52 (df = 50): F = 50 &times; 0,20 / 0,80 = 12,50, yang sangat signifikan (p &lt; 0,001). Sebaliknya untuk R<sup>2</sup> = 0,60 dan n = 5 (df = 3): F = 3 &times; 0,60 / 0,40 = 4,50, yang belum signifikan pada &alpha; = 0,05 (F<sub>0,05;1,3</sub> = 10,13). Latihan: hitung F bila n = 22 dan R<sup>2</sup> = 0,50. (Kunci: F = 20 &times; 0,50 / 0,50 = 20,00.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan keterkaitan R<sup>2</sup> dengan uji F.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian inferensi parameter dasar (Bab 1 sampai Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira R<sup>2</sup> tinggi pada n = 4 otomatis membuktikan hubungan linier signifikan secara statistik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Tafsiran koefisien determinasi yang tepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas secara khusus batas makna R-kuadrat dan alasan angka R-kuadrat tinggi tidak menjamin model benar atau tepat untuk meramal.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan contoh data melengkung dengan R-kuadrat tinggi yang tetap melanggar asumsi linearitas (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh fungsi kuadratik monoton pada rentang sempit</li>
    <li>Nilai R^2 &gt; 0,95 namun sisaan berpola lengkung jelas</li>
    <li>Perbandingan dengan diagram pencar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R<sup>2</sup> hanya mengukur proporsi variasi Y yang terjelaskan oleh garis lurus relatif terhadap rata-rata konstan. Ketika data naik tajam mengikuti kurva monoton, sebuah garis lurus bisa menghasilkan R<sup>2</sup> sangat tinggi meskipun sistematis meleset di ujung dan tengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sandingkan nilai R<sup>2</sup> dengan diagram pencar dan plot sisaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data Y = X<sup>2</sup> pada X = 1, 2, 3, 4, 5, 6 menghasilkan R<sup>2</sup> = 0,959 pada garis lurus. Namun sisaan berturut-turut bernilai positif di kedua ujung dan negatif tajam di tengah. Latihan: mengapa R<sup>2</sup> bisa tinggi padahal model garis lurus salah bentuk? (Kunci: karena kecenderungan naik yang kuat tetap ditangkap garis lurus jauh lebih baik dari rata-rata datar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus batas tafsir R<sup>2</sup> terhadap linearitas.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar langsung bagi analisis sisaan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira R<sup>2</sup> &gt; 0,95 berarti model pasti benar-benar linier.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pengaruh memperlebar atau mempersempit rentang X terhadap besarnya R-kuadrat (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang X lebar memperbesar SST dan R^2</li>
    <li>Rentang X sempit menekan R^2 walau sigma sama</li>
    <li>Bandingkan s yang stabil antar rentang X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk model yang benar dengan &sigma;<sup>2</sup> sama, memperlebar rentang X memperbesar variasi yang dijelaskan (SSR) sehingga R<sup>2</sup> naik mendekati 1. Sebaliknya, membatasi contoh pada rentang X sempit membuat R<sup>2</sup> jatuh drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membandingkan dua model dengan rentang X berbeda, gunakan s (galat baku regresi), bukan hanya R<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model tinggi badan anak dari usia 2 sampai 18 tahun punya R<sup>2</sup> tinggi sekali dibanding anak usia 10 sampai 11 tahun saja, walaupun ketidakpastian &sigma; di sekitar garis sama. Latihan: jika contoh dipersempit ke rentang X sangat sempit, apa yang terjadi pada R<sup>2</sup> dan s? (Kunci: R<sup>2</sup> cenderung turun tajam, sedangkan s relatif stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas R<sup>2</sup> terhadap desain rentang X.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan melaporkan s berdampingan dengan R<sup>2</sup>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan R<sup>2</sup> dua penelitian yang rentang X-nya sangat berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan perbedaan tegas antara kecocokan dalam contoh (R-kuadrat) dan ketepatan ramalan data baru (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 mengukur kecocokan pada data latih</li>
    <li>R^2 tinggi belum tentu berarti selang ramalan sempit</li>
    <li>Kaitkan R^2 dengan tujuan prediksi vs eksplanasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat yang benar adalah 'R<sup>2</sup> menjelaskan proporsi variasi dalam contoh'. Untuk memutuskan apakah ramalan cukup tepat bagi keputusan nyata, periksa lebar selang ramalan pada Bab 11 dan besar galat s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari frasa 'model benar sebesar R<sup>2</sup>%' atau 'model berhasil memprediksi dengan akurasi R<sup>2</sup>%'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model harga rumah dengan R<sup>2</sup> = 0,85 tetap bisa memiliki selang ramalan selebar &plusmn;300 juta rupiah jika variasi harga rumah total sangat besar. Latihan: perbaiki kalimat 'R<sup>2</sup> = 0,80 berarti peluang prediksi benar 80%'. (Kunci: '80% keragaman nilai Y dalam contoh dapat dijelaskan oleh hubungan linier dengan X'.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan ketepatan bahasa dalam menafsirkan R<sup>2</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Berujung pada topik selang ramalan Bab 11 dan ketepatan ramalan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan R<sup>2</sup> sebagai probabilitas prediksi benar.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat keterbatasan R-kuadrat sebagai bagian dari catatan diagnostik model (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan: R^2 tidak mendeteksi kausalitas</li>
    <li>Catatan: R^2 peka terhadap pencilan</li>
    <li>Catatan: R^2 tidak memvalidasi asumsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambahkan satu kalimat peringatan diagnostik setiap kali melaporkan R<sup>2</sup> tinggi maupun rendah agar pembaca tidak salah mengambil kesimpulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi pelaporan R<sup>2</sup> dengan status hasil pemeriksaan sisaan dan jumlah pengamatan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: R<sup>2</sup> = 0,72 (n = 24, s = 2,4 unit). Plot sisaan tidak memperlihatkan pola lengkung atau pencilan berpengaruh, namun hubungan tidak serta-merta membuktikan sebab-akibat. Latihan: sebutkan tiga hal yang tidak dapat dijawab oleh R<sup>2</sup> sendirian. (Kunci: linearitas bentuk, kausalitas, dan lebar mutlak galat ramalan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik pelaporan transparan untuk R<sup>2</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 12 (kesalahan umum diagnostik).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan R<sup>2</sup> satu-satunya angka penentu layak atau tidaknya model.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan dua dataset bergaya kuartet Anscombe yang memiliki R-kuadrat sama tetapi bentuk sangat berbeda (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua dataset dengan b_0, b_1, R^2 sama namun pola beda</li>
    <li>Menentukan mana yang layak untuk inferensi</li>
    <li>Mengidentifikasi pengaruh satu pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuartet Anscombe membuktikan bahwa empat kumpulan data berbeda dapat menghasilkan rata-rata, kemiringan, dan R<sup>2</sup> yang hampir identik, padahal hanya satu yang benar-benar cocok dimodelkan garis lurus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu buat plot sebelum membandingkan koefisien dan R<sup>2</sup> antar kelompok data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelompok I menyebar acak di sekitar garis lurus; Kelompok II membentuk parabola halus; Kelompok III memiliki satu pencilan Y ekstrem; Kelompok IV seluruh titik X menumpuk di satu nilai kecuali satu titik jauh. Semuanya memiliki R<sup>2</sup> &approx; 0,67. Latihan: kelompok mana yang sah dipakai untuk uji t kemiringan klasik? (Kunci: hanya Kelompok I.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan kritis terhadap ringkasan statistik tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas pentingnya plot sisaan pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua dataset dengan R<sup>2</sup> dan b<sub>1</sub> identik memiliki pola hubungan yang sama.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan plot sisaan untuk mengonfirmasi apakah R-kuadrat benar-benar mencerminkan hubungan linier bersih (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisaan acak memvalidasi makna R^2</li>
    <li>Sisaan berpola menunjukkan R^2 bias atau kurang tepat</li>
    <li>Memeriksa titik ekstrem yang menggelembungkan R^2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika plot sisaan menyebar acak di sekitar garis nol dengan lebar pita seragam, barulah R<sup>2</sup> benar-benar mengukur kekuatan hubungan linier yang bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda penafsiran akhir R<sup>2</sup> sampai plot sisaan diperiksa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu pengamatan ekstrem menggeser R<sup>2</sup> dari 0,30 menjadi 0,82, maka R<sup>2</sup> = 0,82 tidak mewakili perilaku mayoritas data. Latihan: tindakan awal apa yang harus dilakukan bila R<sup>2</sup> anjlok drastis saat satu titik dikeluarkan? (Kunci: selidiki keabsahan pengukuran dan status titik tersebut sebagai titik berpengaruh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi visual terhadap makna R<sup>2</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Pintu masuk langsung ke Bab 8 Analisis sisaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik pencilan hanya demi menaikkan R<sup>2</sup> tanpa investigasi substantif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Analisis sisaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi sisaan biasa dan terstandar serta cara membaca plot sisaan untuk mendeteksi ketidaklinieran dan pencilan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisaan biasa e_i dan memeriksa dua sifat aljabar pokoknya pada regresi linier sederhana berintersep (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus e_i = y_i - y_hat_i</li>
    <li>Jumlah sisaan sama dengan nol</li>
    <li>Jumlah hasil kali x_i dan e_i sama dengan nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sisaan biasa</em> adalah e<sub>i</sub> = y<sub>i</sub> - &ycirc;<sub>i</sub>. Pada regresi sederhana dengan intersep, metode kuadrat terkecil menjamin &Sigma;e<sub>i</sub> = 0 dan &Sigma;x<sub>i</sub>e<sub>i</sub> = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai pas terlebih dahulu, kurangkan dari pengamatan asli, lalu periksa bahwa total sisaan mendekati nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika garis pas &ycirc; = 2 + 1,5x dan data titik adalah (0, 2,5), (2, 4,5), (4, 8,0): nilai pas = 2,0; 5,0; 8,0 sehingga e<sub>i</sub> = +0,5; -0,5; 0,0. Jumlahnya +0,5 - 0,5 + 0,0 = 0. Latihan: pada data 4 titik diperoleh tiga sisaan pertama +1,2; -0,8; +0,3. Berapa sisaan keempat? (Kunci: e<sub>4</sub> = -(1,2 - 0,8 + 0,3) = -0,7.)</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi dan sifat aljabar sisaan pada regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar plot kenormalan (Bab 9) dan kesamaan ragam (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung sisaan dengan urutan terbalik &ycirc;<sub>i</sub> - y<sub>i</sub> sehingga tanda sisaan tertukar.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca pola pada plot sisaan terhadap nilai pas untuk mendiagnosis ketidaklinieran dan pencilan (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pita mendatar acak sebagai patokan ideal</li>
    <li>Pola melengkung U atau terbalik sebagai tanda ketidaklinieran</li>
    <li>Titik jauh dari pita utama sebagai kandidat pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plot sisaan terhadap nilai pas &ycirc;<sub>i</sub> menghilangkan kemiringan garis regresi sehingga penyimpangan kecil langsung tampak jelas. Titik ideal tersebar acak di dalam pita mendatar berpusat di nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga pola utama secara visual pada plot e<sub>i</sub> terhadap &ycirc;<sub>i</sub>.</p>
  <ul>
    <li>Tarik garis bantu mendatar di e = 0.</li>
    <li>Cari pola lengkung sistematis dari kiri ke kanan.</li>
    <li>Amati lebar pita vertikal dan titik yang jauh terpencil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sisaan bernilai positif untuk &ycirc; kecil, negatif untuk &ycirc; sedang, dan positif kembali untuk &ycirc; besar, maka model garis lurus gagal menangkap kelengkungan kuadratik. Latihan: apa yang biasanya terlihat jika satu titik memiliki salah ketik nilai Y yang jauh terlalu tinggi? (Kunci: satu titik menonjol tinggi di atas pita mendatar utama.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembacaan diagnostik plot sisaan terhadap nilai pas.</p>

  <h4>Keterkaitan</h4>
  <p>Mencakup cek ketidaklinieran; uji corong ragam dikupas khusus di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sumbu tegak tidak berpusat di garis nol sehingga pola simetri sulit dilihat.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami sisaan terstandar dan membedakan pencilan Y dari titik berpengaruh (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisaan terstandar r_i = e_i / s (pendekatan sederhana)</li>
    <li>Patokan kasar |r_i| &gt; 2 atau 3 perlu diperiksa</li>
    <li>Perbedaan pencilan sumbu Y dan daya ungkit sumbu X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membagi sisaan dengan galat baku regresi s menghasilkan sisaan terstandar kasar yang bebas satuan. Nilai mutlak di atas 2 pada contoh kecil atau di atas 3 pada contoh besar patut diperiksa sebagai kandidat pencilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu investigasi sebab substantif kandidat pencilan (salah ketik, alat rusak, atau fenomena nyata baru).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data berat dan konsumsi bensin dengan s = 0,8 liter/100 km, satu mobil mencatat e<sub>i</sub> = +2,8 liter/100 km sehingga e<sub>i</sub>/s = +3,5. Mobil itu layak dicek apakah memakai mesin rusak atau salah pencatatan satuan. Latihan: jika s = 2,0 dan sebuah pengamatan memiliki e<sub>i</sub> = -5,0, apakah layak diperiksa? (Kunci: ya, karena |e<sub>i</sub>/s| = 2,5 cukup besar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan identifikasi awal pencilan; ukuran Cook kompleks ada pada Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 12 bagian mengabaikan pencilan berpengaruh.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus setiap titik dengan |e<sub>i</sub>/s| &gt; 2 tanpa memeriksa asal datanya.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat ringkasan tabel sisaan beserta hasil pemeriksaan visual secara sistematis (Draper &amp; Smith, 1998, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: No, x_i, y_i, y_hat_i, e_i, e_i/s</li>
    <li>Mencatat sisaan terbesar positif dan negatif</li>
    <li>Mencatat pola visual secara eksplisit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencatat sisaan ekstrem dan rata-rata sisaan (harus &approx; 0) memudahkan audit numerik dan pelaporan transparansi model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan temuan pola (acak, melengkung, atau melebar) beserta indeks titik yang perlu diperiksa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: &Sigma;e<sub>i</sub> = 0,00; rentang e<sub>i</sub> [-2,4; +2,1]; titik #7 memiliki e<sub>7</sub>/s = +2,8 (teridentifikasi sebagai kandidat pencilan). Latihan: mengapa menulis &Sigma;e<sub>i</sub> = 0,00 penting di tabel? (Kunci: membuktikan nilai pas &ycirc;<sub>i</sub> dan sisaan e<sub>i</sub> terhitung konsisten.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi tabel sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 14 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya statistik R<sup>2</sup> dan p tanpa mendokumentasikan sisaan maksimum atau pola plot.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sisaan menurut urutan waktu pengambilan data untuk mendeteksi ketergantungan antar pengamatan (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot sisaan terhadap urutan indeks waktu</li>
    <li>Pola bergelombang atau berjalan bersama sebagai tanda autokorelasi</li>
    <li>Bahaya galat tidak saling bebas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila pengamatan dikumpulkan berurutan waktu, sisaan positif yang cenderung diikuti sisaan positif lain menunjukkan pelanggaran asumsi kebebasan (autokorelasi positif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika data memiliki urutan waktu, selalu buat plot e<sub>i</sub> terhadap indeks waktu t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik mencatat hasil uji produk per hari selama 20 hari. Sisaan hari 1 sampai 10 semuanya negatif, lalu hari 11 sampai 20 semuanya positif, menandakan ada pergeseran kalibrasi mesin di pertengahan periode. Latihan: pola apa pada plot waktu yang menandakan kebebasan galat? (Kunci: pergantian tanda positif dan negatif tampak acak tanpa blok panjang.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan visual awal kebebasan sisaan; deret waktu mendalam di cabang Deret Waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemeriksaan sisaan terhadap nilai pas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan urutan pengumpulan data ketika memeriksa asumsi kebebasan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Memeriksa asumsi kenormalan sisaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara memeriksa apakah sisaan mengikuti sebaran normal menggunakan plot kuantil normal (Q-Q plot) dan histogram.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kesesuaian sisaan dengan sebaran normal melalui plot kuantil normal (Q-Q plot) dan histogram (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Q-Q plot membandingkan kuantil sisaan dengan kuantil normal baku</li>
    <li>Titik mengikuti garis lurus diagonal sebagai tanda normalitas</li>
    <li>Bentuk S dan ekor melengkung menunjukkan penyimpangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plot kuantil normal (<em>Normal Q-Q plot</em>) memplot sisaan yang diurutkan terhadap nilai harapan kuantil sebaran normal baku. Jika asumsi kenormalan masuk akal, titik-titik akan menempel rapat di sekitar garis lurus diagonal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Q-Q plot sebagai alat utama karena lebih andal daripada histogram pada contoh kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 25, jika titik-titik Q-Q plot di kedua ujung melengkung jauh ke atas (kanan) dan jauh ke bawah (kiri), artinya sisaan memiliki ekor lebih berat daripada normal. Latihan: bentuk histogram seperti apa yang mencerminkan kelengkungan ke atas di kedua ujung Q-Q plot? (Kunci: puncak sempit dengan ekor panjang di kedua sisi, atau miring tajam bila hanya satu ujung.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan visual kenormalan sisaan regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan sisaan Bab 8; bukan memeriksa kenormalan X atau Y mentah.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa kenormalan peubah respon Y mentah alih-alih kenormalan sisaan e<sub>i</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyimpangan normalitas yang ringan dari yang serius berdasarkan ukuran contoh (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji t dan F cukup kokoh pada contoh besar (n &gt; 30)</li>
    <li>Contoh kecil (n &lt; 20) lebih peka terhadap ekor berat dan kemencengan</li>
    <li>Membedakan kemencengan dari pencilan tunggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkat Teorema Limit Pusat, uji t dan F regresi cukup tangguh terhadap ketidaknormalan ringan ketika ukuran contoh cukup besar. Sebaliknya, pada contoh kecil, satu atau dua pencilan dapat merusak validitas nilai p secara nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat bentuk Q-Q plot bersama ukuran contoh n sebelum menyatakan asumsi gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika n = 100 dan hanya satu titik di ujung sedikit menjauh dari garis Q-Q, inferensi kemiringan biasanya tetap stabil. Jika n = 12 dan plot miring kuat ke kanan, nilai p t perlu diwaspadai. Latihan: mengapa contoh kecil jauh lebih sensitif terhadap ketidaknormalan? (Kunci: karena belum cukup besar bagi Teorema Limit Pusat untuk meratakan sebaran taksiran b<sub>1</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi praktis tingkat keparahan pelanggaran normalitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan dengan sifat sebaran t pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membuang model pada n = 200 hanya karena uji normalitas formal memberi p = 0,04 meskipun Q-Q plot hampir lurus.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan status kenormalan sisaan dan memilih langkah lanjutan jika terjadi pelanggaran berat (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan: lanjutkan, transformasi Y, atau investigasi pencilan</li>
    <li>Kemencengan kanan sering membaik dengan transformasi log</li>
    <li>Ketepatan taksiran b_1 tetap tak bias walau tidak normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaknormalan sisaan tidak membuat penduga kuadrat terkecil b<sub>1</sub> menjadi bias, tetapi memengaruhi ketepatan nilai p dan selang kepercayaan (terutama selang ramalan individu pada Bab 11).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat dengan jelas apakah sisaan layak dianggap mendekati normal atau memerlukan transformasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data biaya rumah sakit yang menceng kanan tajam, transformasi log(Y) sering menghasilkan sisaan yang jauh lebih simetris dan mendekati garis Q-Q. Latihan: besaran mana yang paling cepat terdampak oleh sisaan menceng kanan, ketakbiasan b<sub>1</sub> atau selang ramalan individu? (Kunci: selang ramalan individu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dampak ketidaknormalan dan opsi tindak lanjut dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Transformasi mendalam berada di Buku 29 atau analisis lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketidaknormalan sisaan otomatis membuat rumus garis kuadrat terkecil menjadi bias.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat hasil pemeriksaan kenormalan sisaan dengan menyebutkan jenis grafik dan pola penyimpangan (Draper &amp; Smith, 1998, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebut alat: Normal Q-Q plot dan histogram sisaan</li>
    <li>Mencatat bentuk: lurus, miring kanan/kiri, ekor berat, atau pencilan</li>
    <li>Menyertakan ukuran contoh n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan diagnostik kenormalan yang baik menjelaskan apa yang terlihat pada grafik, bukan sekadar menulis kata 'lulus' atau 'gagal'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu kalimat ringkas yang menggabungkan alat visual, pola, dan dampaknya pada inferensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berdasarkan Normal Q-Q plot (n = 28), titik sisaan mengikuti garis diagonal dengan sedikit deviasi pada satu titik ujung (#14); asumsi normalitas dinilai memadai untuk uji t dan F. Latihan: tulis catatan jika titik ekor kanan jauh di atas garis diagonal. (Kunci: Q-Q plot menunjukkan ekor kanan lebih berat atau kemencengan kanan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi diagnostik kenormalan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 17 Tabel diagnostik model.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'uji normalitas lulus' padahal sebenarnya menguji Y mentah, bukan sisaan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan keputusan uji t kemiringan tetap dapat dipercaya setelah memeriksa kenormalan sisaan (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai kepercayaan p-value perbatasan (misal p = 0,048)</li>
    <li>Menilai kepercayaan p-value sangat kecil (misal p &lt; 0,0001)</li>
    <li>Langkah kehati-hatian pada n kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika nilai p berada tepat di sekitar batas 0,05 sementara Q-Q plot menunjukkan penyimpangan kuat, keputusan menolak atau gagal menolak H<sub>0</sub> harus dilaporkan secara hati-hati karena sedikit perubahan distribusi dapat membalik keputusan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengecekan sensitivitas dengan atau tanpa pencilan bila p berada dekat &alpha;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 14 dengan satu pencilan ekstrem, uji t menghasilkan p = 0,042; ketika pencilan diperiksa, model berubah. Sebaliknya, jika p = 0,0002 dengan penyimpangan normalitas sangat ringan, kesimpulan adanya hubungan jauh lebih kokoh. Latihan: keputusan mana yang lebih rentan terhadap ekor berat, p = 0,048 atau p = 0,0001? (Kunci: p = 0,048 karena tepat di ambang batas 0,05.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan integrasi diagnostik normalitas dan keputusan uji t.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3 dan Bab 9 sebelum lanjut ke kesamaan ragam di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan kaku dari p = 0,049 pada contoh kecil tanpa memeriksa Q-Q plot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Memeriksa kesamaan ragam sisaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan pemeriksaan asumsi homoskedastisitas (ragam sisaan konstan) melalui plot sisaan dan akibat heteroskedastisitas terhadap inferensi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola corong (heteroskedastisitas) pada plot sisaan terhadap nilai pas dibandingkan pita seragam (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pita sejajar mendatar sebagai tanda homoskedastisitas</li>
    <li>Pola melebar seperti corong kanan (ragam naik bersama y_hat)</li>
    <li>Pola menyempit seperti corong kiri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi <em>homoskedastisitas</em> menyatakan ragam galat Var(&varepsilon;<sub>i</sub> | x<sub>i</sub>) = &sigma;<sup>2</sup> konstan di sepanjang seluruh nilai X. Jika penyebaran vertikal sisaan melebar atau menyempit secara sistematis saat &ycirc;<sub>i</sub> membesar, terjadilah <em>heteroskedastisitas</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati selisih titik tertinggi dan terendah sisaan di bagian kiri, tengah, dan kanan plot e<sub>i</sub> terhadap &ycirc;<sub>i</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data pengeluaran makanan keluarga terhadap pendapatan: keluarga berpendapatan rendah memiliki variasi sisaan &plusmn;300 ribu rupiah, sedangkan keluarga berpendapatan tinggi memiliki variasi sisaan &plusmn;2,5 juta rupiah. Plot membentuk corong terbuka ke kanan. Latihan: apakah pola corong ini memenuhi asumsi kesamaan ragam? (Kunci: tidak, ini contoh klasik heteroskedastisitas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi visual heteroskedastisitas pada regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi plot kenormalan Bab 9; uji ragam formal lanjutan ada di Buku 29.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pola corong hanya terjadi karena jumlah titik lebih sedikit di satu sisi.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ragam sisaan tidak konstan akibat sebaran nyata dari ilusi akibat kepadatan titik (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa rentang vertikal (bukan sekadar banyaknya titik)</li>
    <li>Gunakan plot |e_i| atau e_i^2 terhadap y_hat</li>
    <li>Waspadai pengaruh skala besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah dengan banyak pengamatan secara alami lebih sering menampilkan satu titik agak ekstrem meskipun ragam sebenarnya sama. Memplot nilai mutlak sisaan |e<sub>i</sub>| terhadap &ycirc;<sub>i</sub> membuat kecenderungan perubahan ragam jauh lebih mudah dibaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sebaran kuartil sisaan di tiga kelompok X (rendah, sedang, tinggi) bila jumlah data memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 60, kelompok X rendah hanya memiliki 5 titik sedangkan kelompok tengah memiliki 45 titik. Tampak lebih lebar di tengah belum tentu heteroskedastisitas. Latihan: plot tambahan apa yang memperjelas apakah ragam benar-benar naik seiring &ycirc;? (Kunci: plot nilai mutlak sisaan |e<sub>i</sub>| atau akar(|e<sub>i</sub>|) terhadap &ycirc;<sub>i</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi visual agar tidak salah mendiagnosis heteroskedastisitas.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu mencegah penolakan palsu pada model yang sebenarnya baik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan heteroskedastisitas hanya dari kepadatan titik di tengah rentang X.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak heteroskedastisitas terhadap ketakbiasan b_1, efisiensi, galat baku, dan selang ramalan (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>b_1 tetap tak bias tetapi tidak lagi ragam terkecil</li>
    <li>Galat baku biasa SE(b_1) bisa meleset sehingga uji t dan F tidak tepat</li>
    <li>Selang ramalan terlalu sempit di ujung ragam besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heteroskedastisitas tidak membuat taksiran b<sub>0</sub> dan b<sub>1</sub> menjadi bias. Akan tetapi, rumus galat baku biasa SE(b<sub>1</sub>) tidak lagi akurat, dan selang ramalan berlebar tetap menjadi terlalu lebar di wilayah ragam kecil serta terlalu sempit di wilayah ragam besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi apakah arah dan besaran taksiran b<sub>1</sub> masih masuk akal, lalu perbaiki inferensi bila corong jelas terlihat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika galat biaya perawatan mesin membesar bersama umur mesin, selang ramalan berlebar konstan akan terlalu optimis (terlalu sempit) untuk mesin tua. Latihan: apa yang terjadi pada selang ramalan untuk X rendah dan X tinggi ketika ragam membesar ke kanan? (Kunci: terlalu lebar di X rendah dan terlalu sempit di X tinggi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dampak praktis heteroskedastisitas pada inferensi dan ramalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 langsung ke selang ramalan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan seluruh nilai b<sub>1</sub> menjadi salah total/bias saat terjadi heteroskedastisitas.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat hasil pemeriksaan kesamaan ragam dan rekomendasi perbaikan seperti transformasi Y atau galat baku kokoh (Draper &amp; Smith, 1998, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat pola pita: seragam, melebar ke kanan, menyempit</li>
    <li>Usulan tindak lanjut: transformasi log/akar(Y) atau kuadrat terkecil terbobot</li>
    <li>Hubungkan dengan status kelayakan uji t dan selang ramalan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi kesamaan ragam yang jelas memberi tahu pembaca apakah selang ramalan dan nilai p dapat dipakai apa adanya atau memerlukan transformasi peubah respon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pengamatan pola pita bersama rasio perkiraan rentang sisaan ujung kanan vs ujung kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plot sisaan terhadap &ycirc;<sub>i</sub> membentuk corong melebar; rentang sisaan naik dari sekitar 2 unit (kiri) menjadi 9 unit (kanan). Disarankan menguji transformasi log(Y). Latihan: transformasi sederhana apa yang sering menstabilkan ragam ketika simpangan baku sebanding dengan rata-rata Y? (Kunci: transformasi logaritma alami atau logaritma basis 10 pada Y.)</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan diagnostik dan rekomendasi penanganan dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 17 Tabel diagnostik model.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat 'asumsi terpenuhi' padahal plot sisaan tampak jelas melebar seperti kipas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih membandingkan tiga skenario pola sisaan dan memutuskan apakah uji t klasik masih aman dipakai (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: pita mendatar seragam</li>
    <li>Skenario 2: pola corong jelas</li>
    <li>Skenario 3: satu pencilan besar di ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan melanjutkan uji t atau memperbaiki model bergantung pada pola keseluruhan pita sisaan, bukan semata-mata pada angka nilai p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap skenario, tentukan (a) asumsi mana yang terganggu dan (b) tindakan korektif utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skenario A (pita seragam): lanjutkan uji t. Skenario B (corong terbuka ke kanan): perbaiki dulu dengan transformasi atau galat baku kokoh sebelum memercayai nilai p. Latihan: bila ragam sisaan sama di seluruh X kecuali satu titik sangat ekstrem, apakah itu heteroskedastisitas atau pencilan? (Kunci: kandidat pencilan tunggal, bukan heteroskedastisitas menyeluruh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan keputusan diagnostik terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3, Bab 8, Bab 9, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menerapkan transformasi log pada seluruh data padahal masalahnya hanya satu titik salah ketik.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kembali plot sisaan setelah transformasi sederhana untuk memastikan pola corong benar-benar berkurang (Weisberg, 2014, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan plot sisaan sebelum dan sesudah transformasi</li>
    <li>Pastikan linearitas tidak rusak akibat transformasi</li>
    <li>Periksa normalitas ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tindakan perbaikan model (seperti mengganti Y dengan log Y) wajib diikuti pemeriksaan ulang sisaan. Transformasi yang berhasil akan meratakan pita sisaan sekaligus mempertahankan atau memperbaiki linearitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga plot sekaligus: e vs y_hat, Q-Q plot, dan diagram pencar pada skala baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah mengubah Y menjadi ln(Y) pada data pendapatan-pengeluaran, pola corong berubah menjadi pita mendatar merata dan Q-Q plot jauh lebih lurus. Latihan: jika transformasi log membuat sisaan berubah melengkung parah, apa yang harus dilakukan? (Kunci: pertimbangkan transformasi lain seperti akar kuadrat atau periksa apakah bentuk asli perlu peubah tambahan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Siklus iteratif perbaikan dan pemeriksaan ulang sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian diagnostik asumsi sebelum masuk ke ramalan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan transformasi lalu langsung melaporkan hasil tanpa memplot ulang sisaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Ramalan dan selangnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan taksiran rata-rata respon E(Y | x0) dan ramalan satu pengamatan baru Y0 beserta rumus selang kepercayaan dan selang ramalannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selang kepercayaan untuk rata-rata respon E(Y | x_0) dan selang ramalan untuk pengamatan baru Y_0 (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus SE rata-rata: s * akar(1/n + (x_0 - x_bar)^2 / S_xx)</li>
    <li>Rumus SE ramalan: s * akar(1 + 1/n + (x_0 - x_bar)^2 / S_xx)</li>
    <li>Tambahan angka 1 di bawah akar untuk variasi individu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk nilai baru x<sub>0</sub>, taksiran titik keduanya sama: &ycirc;<sub>0</sub> = b<sub>0</sub> + b<sub>1</sub>x<sub>0</sub>. Namun <em>selang kepercayaan rata-rata</em> memakai SE<sub>rata</sub> = s&radic;[1/n + (x<sub>0</sub> - x&#772;)<sup>2</sup>/S<sub>xx</sub>], sedangkan <em>selang ramalan individu</em> menambah ragam satu pengamatan baru sehingga memakai SE<sub>ramal</sub> = s&radic;[1 + 1/n + (x<sub>0</sub> - x&#772;)<sup>2</sup>/S<sub>xx</sub>].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti langkah perhitungan dua jenis selang pada satu titik x<sub>0</sub>.</p>
  <ul>
    <li>Hitung &ycirc;<sub>0</sub> = b<sub>0</sub> + b<sub>1</sub>x<sub>0</sub>.</li>
    <li>Hitung porsi posisi h<sub>0</sub> = 1/n + (x<sub>0</sub> - x&#772;)<sup>2</sup>/S<sub>xx</sub>.</li>
    <li>Untuk rata-rata gunakan &radic;h<sub>0</sub>; untuk individu gunakan &radic;(1 + h<sub>0</sub>).</li>
    <li>Kalikan dengan s dan t<sub>&alpha;/2, n-2</sub>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui n = 10, x&#772; = 5, S<sub>xx</sub> = 40, s = 2, t<sub>0,025;8</sub> = 2,306, dan &ycirc;<sub>0</sub> = 20 pada x<sub>0</sub> = 7. Maka 1/n + (x<sub>0</sub> - x&#772;)<sup>2</sup>/S<sub>xx</sub> = 0,1 + 4/40 = 0,20. SK rata-rata: 20 &plusmn; 2,306 &times; 2&radic;0,20 = [17,94; 22,06]. Selang ramalan: 20 &plusmn; 2,306 &times; 2&radic;1,20 = [14,95; 25,05]. Latihan: mana yang selalu lebih lebar untuk x<sub>0</sub> yang sama, SK rata-rata atau selang ramalan? (Kunci: selang ramalan selalu lebih lebar karena adanya suku +1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dua jenis selang pada regresi sederhana di satu titik x<sub>0</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Kesalahan menyamakan kedua selang dibahas khusus pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus selang rata-rata untuk meramalkan satu kejadian/individu baru.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa pengaruh jarak titik ramalan x_0 dari rata-rata x_bar terhadap lebar kedua selang (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang paling sempit tepat di x_0 = x_bar</li>
    <li>Selang melebar kuadratik saat menjauhi x_bar</li>
    <li>Bahaya ekstrapolasi jauh di luar rentang data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku (x<sub>0</sub> - x&#772;)<sup>2</sup> / S<sub>xx</sub> bernilai nol ketika x<sub>0</sub> = x&#772; dan membesar secara kuadratik saat x<sub>0</sub> bergerak ke tepi atau keluar rentang data. Ekstrapolasi jauh dari rentang contoh bukan hanya menghasilkan selang sangat lebar, melainkan juga rawan salah bentuk model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah x<sub>0</sub> berada di dalam rentang [x<sub>min</sub>, x<sub>max</sub>] data latih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x<sub>0</sub> = x&#772; = 5 (contoh sebelumnya), h<sub>0</sub> turun dari 0,20 menjadi 0,10 sehingga lebar SK rata-rata mengecil drastis. Sebaliknya pada x<sub>0</sub> = 15, (15 - 5)<sup>2</sup>/40 = 2,50 sehingga selang membengkak. Latihan: pada nilai x<sub>0</sub> berapa selang kepercayaan rata-rata memiliki lebar minimum? (Kunci: tepat di x<sub>0</sub> = x&#772;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Geometri lebar pita kepercayaan dan pita ramalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke penilaian ketepatan ramalan pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan ekstrapolasi jauh di luar rentang X dengan asumsi garis lurus masih berlaku.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan makna praktis kedua selang sesuai jenis keputusan: rata-rata kelompok vs satu kasus baru (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan anggaran agregat memakai SK rata-rata</li>
    <li>Keputusan jaminan/kapasitas satu unit memakai selang ramalan</li>
    <li>Menyatakan apakah prediksi cukup presisi untuk digunakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan SK rata-rata bila pertanyaannya tentang rata-rata seluruh unit dengan ciri x<sub>0</sub>. Gunakan selang ramalan bila pertanyaannya tentang satu unit spesifik berikutnya yang memiliki ciri x<sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan secara eksplisit apakah selang tersebut untuk rata-rata atau satu pengamatan baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang menaksir rata-rata konsumsi listrik dari 100 unit mesin tipe baru memakai SK rata-rata. Pelanggan yang menanyakan berapa konsumsi listrik satu mesin yang baru dibelinya harus diberi selang ramalan. Latihan: mana yang cocok untuk menjawab 'berapa kisaran nilai ujian satu mahasiswa yang belajar 6 jam?' (Kunci: selang ramalan individu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan jenis selang sesuai konteks keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab pertanyaan tentang satu individu menggunakan selang rata-rata yang jauh lebih sempit.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat hasil ramalan lengkap beserta titik x_0, nilai taksiran, jenis selang, dan status interpolasi/ekstrapolasi (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencantumkan x_0 dan status terhadap [x_min, x_max]</li>
    <li>Mencantumkan y_hat_0 dan selang [L; U]</li>
    <li>Menyertakan tingkat kepercayaan dan label jenis selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan ramalan yang lengkap mencegah pembaca memakai angka ramalan di luar wilayah validitas model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan hasil dalam satu baris terstruktur dengan status 'interpolasi' atau 'ekstrapolasi'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x<sub>0</sub> = 7 (interpolasi dalam [2; 10]), taksiran &ycirc;<sub>0</sub> = 20,0; SK 95% rata-rata [17,94; 22,06]; SR 95% individu [14,95; 25,05]. Latihan: label apa yang wajib ditambahkan jika x<sub>0</sub> = 14 sementara rentang data hanya [2; 10]? (Kunci: ekstrapolasi, disertai peringatan kehati-hatian.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format standar pelaporan ramalan regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 16 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat angka ramalan tunggal tanpa selang ketidakpastian.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa selang ramalan individu jauh lebih peka terhadap ketidaknormalan dan heteroskedastisitas daripada selang rata-rata (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Limit Pusat tidak meratakan satu pengamatan baru Y_0</li>
    <li>Bentuk sebaran galat langsung menentukan batas selang ramalan</li>
    <li>Cek plot Q-Q dan plot pita sebelum menerbitkan selang ramalan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh besar, taksiran rata-rata &ycirc;<sub>0</sub> cenderung mendekati normal meskipun galat tidak normal. Namun satu pengamatan baru Y<sub>0</sub> tetap mewarisi bentuk utuh sebaran galat &varepsilon;<sub>0</sub>. Bila sisaan menceng kanan atau membentuk corong, cakupan selang ramalan 95% bisa meleset jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketat Q-Q plot dan plot pita sisaan sebelum memercayai selang ramalan individu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sisaan waktu tunggu antrean menceng kanan tajam, selang ramalan normal simetris bisa menghasilkan batas bawah negatif yang tidak masuk akal dan batas atas terlalu pendek. Latihan: mengapa menaikkan ukuran contoh n menjadi sangat besar tidak menghilangkan lebar minimum selang ramalan? (Kunci: karena suku +1 di dalam akar tetap ada sehingga lebar minimum tetap sekitar &plusmn;t&middot;s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas selang ramalan terhadap pelanggaran asumsi galat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian inti teori (Bab 1 sampai Bab 11) sebelum rangkuman kesalahan umum Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan selang ramalan individu menyusut mendekati nol saat n sangat besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum diagnostik</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum tiga kesalahan paling sering terjadi dalam inferensi dan diagnostik regresi sederhana beserta cara sistematis memperbaikinya.</p>

  <details>
  <summary><h3>A. Melaporkan R-kuadrat tanpa memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bahaya melaporkan R-kuadrat tinggi atau nilai p kecil tanpa memeriksa plot sisaan (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ilusi model bagus dari angka ringkasan tunggal</li>
    <li>Kasus pola melengkung dan pola corong tersembunyi</li>
    <li>Dampak pada keputusan ramalan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka R<sup>2</sup> dan nilai p hanya merangkum kecocokan linier rata-rata, bukan memvalidasi asumsi. Melaporkannya tanpa plot sisaan membuat analis gagal mengenali model yang keliru bentuk atau ragamnya tidak stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan pemeriksaan plot sisaan sebagai syarat wajib sebelum menyetujui angka R<sup>2</sup> apa pun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laporan menampilkan R<sup>2</sup> = 0,94 untuk memodelkan waktu reaksi kimia terhadap suhu, padahal plot sisaan menunjukkan pola parabola jelas. Ramalan di ujung suhu meleset 20%. Latihan: dua grafik minimum apa yang wajib menyertai pelaporan R<sup>2</sup>? (Kunci: plot sisaan terhadap nilai pas dan Normal Q-Q plot.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan umum pertama dalam diagnostik regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk kembali ke contoh Bab 7 (tafsiran R<sup>2</sup>) dan Bab 8 (analisis sisaan).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap R<sup>2</sup> di atas 0,90 membuat pemeriksaan sisaan menjadi opsional.</p>
  </details>

  <details>
  <summary><h3>B. Mengabaikan pencilan berpengaruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pencilan biasa dari titik berpengaruh yang menarik kemiringan garis regresi (Montgomery et al., 2021, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak titik berdaya ungkit tinggi pada b_1 dan SE(b_1)</li>
    <li>Cara uji sensitivitas dengan dan tanpa titik</li>
    <li>Keputusan etis: jangan hapus titik valid tanpa alasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu pengamatan yang letaknya jauh di sumbu X (daya ungkit tinggi) sekaligus jauh dari pola Y dapat membelokkan garis regresi, mengubah tanda kemiringan, atau memalsukan signifikansi uji t dan F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan analisis sensitivitas: bandingkan b<sub>1</sub>, SE(b<sub>1</sub>), R<sup>2</sup>, dan nilai p dengan dan tanpa titik dicurigai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 15 titik, satu kesalahan input x = 100 (seharusnya x = 10) menarik kemiringan dari b<sub>1</sub> = 2,1 menjadi b<sub>1</sub> = 0,3 dan menurunkan R<sup>2</sup> dari 0,80 menjadi 0,12. Latihan: bila titik ekstrem terbukti merupakan data sah dari kondisi nyata yang berbeda, apa tindakan terbaik? (Kunci: laporkan kedua model atau catat batas cakupan model, bukan menghapus titik diam-diam.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan konseptual titik berpengaruh; jarak Cook formal berada di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pembahasan sisaan terstandar Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik data secara diam-diam hanya agar nilai p menjadi signifikan.</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan selang ramalan sebagai selang rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan menukar selang kepercayaan rata-rata dan selang ramalan individu dalam laporan (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak salah pakai: perkiraan terlalu sempit untuk satu kasus</li>
    <li>Perbedaan risiko bagi perencanaan operasional</li>
    <li>Cara cek cepat rumus dan label</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan umum berikutnya adalah memberi pengambil keputusan angka selang rata-rata (sempit) padahal yang dibutuhkan adalah rentang hasil satu pengamatan baru (jauh lebih lebar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang kalimat pertanyaan apakah mengandung kata 'rata-rata' atau 'satu/individu/berikutnya'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang analis menjanjikan satu gerai baru akan menghasilkan penjualan Rp18 juta sampai Rp22 juta (dari SK rata-rata), padahal selang ramalan satu gerai sebenarnya Rp10 juta sampai Rp30 juta. Gerai tersebut bisa rugi bila merencanakan stok dari batas terlalu sempit. Latihan: selang mana yang mengandung suku '+1' di bawah tanda akar? (Kunci: selang ramalan individu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan umum ketiga terkait inferensi prediksi.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk kembali ke rumus Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencantumkan keterangan 'rata-rata' atau 'individu' pada tabel selang.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar langkah perbaikan terstruktur untuk setiap jenis penyimpangan diagnostik (Draper &amp; Smith, 1998, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi ketidaklinieran: transformasi X/Y atau suku kuadratik</li>
    <li>Solusi heteroskedastisitas: transformasi Y atau bobot</li>
    <li>Solusi pencilan: verifikasi data mentah dan uji sensitivitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap gejala diagnostik memiliki tindakan korektif standar. Tidak semua masalah mengharuskan membuang data; sering kali cukup memeriksa ulang catatan mentah atau mengganti skala peubah respon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan alur perbaikan tiga tingkat: periksa data, periksa bentuk/skala, baru pertimbangkan model lebih umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gejala: pola corong pada plot sisaan biaya. Langkah: (1) pastikan tidak ada salah satuan, (2) coba transformasi ln(Y), (3) periksa ulang plot sisaan dan Q-Q plot. Latihan: jika sisaan melengkung tajam seperti U, apakah transformasi atau menambah suku kuadratik yang lebih tepat daripada menghapus titik ujung? (Kunci: ya, karena kelengkungan adalah pola struktural seluruh data, bukan pencilan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan perbaikan praktis pada tingkat regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan ketika mengerjakan kajian kasus Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengobati model melengkung dengan menghapus titik ujung kiri dan kanan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat temuan kesalahan umum dan bukti perbaikannya secara transparan dalam log audit model (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat gejala awal, tindakan, dan hasil sesudah perbaikan</li>
    <li>Menjaga jejak perubahan data/model</li>
    <li>Menghindari bias seleksi model tersembunyi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencatat apa yang awalnya salah dan bagaimana perbaikannya meningkatkan kredibilitas laporan serta memudahkan orang lain meninjau ulang analisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua baris perbandingan singkat: kondisi model awal vs kondisi model perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model awal (Y mentah) menunjukkan pola corong dan satu titik e/s = +3,4 (#9); verifikasi menunjukkan salah ketik 180 menjadi 810. Setelah dikoreksi, R<sup>2</sup> naik dari 0,51 ke 0,78 dan plot sisaan seragam. Latihan: mengapa alasan koreksi titik #9 wajib dicatat? (Kunci: agar transparan bahwa koreksi didasarkan pada kesalahan input nyata, bukan manipulasi agar model bagus.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar transparansi revisi model.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan model akhir yang bagus tanpa mencatat koreksi data atau transformasi yang dilakukan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan uji kemiringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang untuk uji t kemiringan, selang kepercayaan, uji F, dan R-kuadrat pada contoh kecil, contoh besar, dan soal campuran.</p>

  <details>
  <summary><h3>A. Soal contoh kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan rangkaian lengkap uji t kemiringan dan selang kepercayaan pada contoh kecil n = 8 sampai 12 (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung MSE, s, SE(b_1), dan t_hitung</li>
    <li>Membaca t kritis df = n - 2</li>
    <li>Menghitung SK 95% dan menyimpulkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh kecil menuntut penggunaan distribusi t yang tepat karena selisih antara nilai kritis t dan z cukup besar pada derajat bebas di bawah 15.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan berurutan: df &rarr; MSE &rarr; s &rarr; SE(b<sub>1</sub>) &rarr; t<sub>hitung</sub> &rarr; SK 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: n = 10, b<sub>1</sub> = 1,80, SSE = 72, S<sub>xx</sub> = 25, &alpha; = 0,05 (t<sub>0,025;8</sub> = 2,306). Uji H<sub>0</sub>: &beta;<sub>1</sub> = 0 dan susun SK 95%. (Kunci: df = 8; MSE = 72/8 = 9; s = 3; SE(b<sub>1</sub>) = 3/&radic;25 = 0,60; t = 1,80/0,60 = 3,00 &gt; 2,306, tolak H<sub>0</sub>; SK 95% = 1,80 &plusmn; 2,306 &times; 0,60 = [0,42; 3,18].)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan contoh kecil terfokus pada kemiringan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 2 sampai Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai z = 1,96 pada df = 8 sehingga selang terlalu sempit.</p>
  </details>

  <details>
  <summary><h3>B. Soal contoh besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan signifikansi statistik dan makna praktis pada contoh besar n &ge; 60 (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung t dan R^2 saat n besar</li>
    <li>Menilai besar efek praktis</li>
    <li>Memeriksa hubungan F = t^2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh besar, galat baku menjadi sangat kecil sehingga efek yang sangat tipis pun menghasilkan nilai p sangat kecil. Evaluasi harus selalu mencakup besar efek b<sub>1</sub> dan selang kepercayaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selain menyatakan tolak/gagal tolak H<sub>0</sub>, tuliskan apakah rentang SK 95% penting secara praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: n = 102 (df = 100), b<sub>1</sub> = 0,08, SE(b<sub>1</sub>) = 0,02, SST = 400, SSE = 385. Hitung t, F, dan R<sup>2</sup>. (Kunci: t = 0,08/0,02 = 4,00; F = 16,00; SSR = 15; R<sup>2</sup> = 15/400 = 0,0375 atau 3,75%. Meski p sangat kecil, daya jelas model hanya 3,75%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan inferensi pada ukuran contoh besar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 3 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan daya jelas kuat semata-mata karena t = 4,00.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal campuran yang menggabungkan uji nilai acuan bukan nol, tabel ANOVA rumpang, dan dualitas selang (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melengkapi baris kosong tabel ANOVA</li>
    <li>Menguji H_0: beta_1 = c dengan c bukan 0</li>
    <li>Menarik kesimpulan dari selang kepercayaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soal campuran menguji apakah pembaca memahami kaitan aljabar antar semua ukuran inferensi regresi sederhana tanpa menghafal rumus terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas SST = SSR + SSE, df<sub>total</sub> = df<sub>reg</sub> + df<sub>galat</sub>, dan F = t<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: pada regresi sederhana n = 16, diketahui SSR = 140 dan MSE = 10. Lengkapi SSE, SST, F, dan R<sup>2</sup>. (Kunci: df<sub>galat</sub> = 14; SSE = 14 &times; 10 = 140; SST = 280; MSR = 140; F = 140/10 = 14,00; R<sup>2</sup> = 140/280 = 0,50.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan gabungan seluruh parameter inferensi.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan bagian pembahasan di subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa df<sub>reg</sub> pada regresi linier sederhana selalu sama dengan 1.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan pembahasan langkah demi langkah dan cek silang aljabar untuk seluruh tipe soal Bab 13 (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi t^2 = F dan SK simetris</li>
    <li>Verifikasi satuan jawaban akhir</li>
    <li>Identifikasi langkah paling rawan salah hitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meninjau pembahasan dengan metode cek silang memastikan kesalahan tanda atau derajat bebas langsung tertangkap sebelum jawaban dipakai dalam laporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa tiga hal: jumlah derajat bebas, konsistensi F = t<sup>2</sup>, dan apakah b<sub>1</sub> berada tepat di tengah selang kepercayaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal A di atas, nilai F seharusnya t<sup>2</sup> = 3,00<sup>2</sup> = 9,00; cek: SSR = b<sub>1</sub><sup>2</sup> &middot; S<sub>xx</sub> = 1,80<sup>2</sup> &times; 25 = 81, MSR = 81, MSE = 9, F = 81/9 = 9,00. Cocok sempurna. Latihan: bila b<sub>1</sub> = 2,00 dan S<sub>xx</sub> = 36, berapa SSR? (Kunci: SSR = 4 &times; 36 = 144.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dan validasi silang hasil latihan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus SSR = b<sub>1</sub><sup>2</sup>S<sub>xx</sub> berguna untuk audit cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak melakukan cek silang t<sup>2</sup> = F sehingga salah ketik di tabel ANOVA lolos.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih uji satu arah dan pembacaan kesimpulan verbal yang bebas salah kaprah (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih arah H_1 dari kalimat masalah</li>
    <li>Membandingkan p satu arah vs alpha</li>
    <li>Menulis kalimat kesimpulan kontekstual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal terapan, kata seperti 'meningkat', 'melebihi', atau 'berkurang' menentukan apakah uji satu arah masuk akal, dengan syarat teori sudah ada sebelum data dilihat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tanda t<sub>hitung</sub> searah dengan H<sub>1</sub> sebelum menyimpulkan tolak H<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: teori menyatakan tambahan pupuk menaikkan hasil (&beta;<sub>1</sub> &gt; 0). Dari n = 22 (df = 20) diperoleh b<sub>1</sub> = -0,60 dan SE = 0,30. Apakah H<sub>0</sub>: &beta;<sub>1</sub> = 0 ditolak melawan H<sub>1</sub>: &beta;<sub>1</sub> &gt; 0? (Kunci: t = -2,00 berlawanan arah dengan H<sub>1</sub>, nilai p satu arah sangat besar (&gt; 0,95), sehingga gagal tolak H<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan uji arah dan interpretasi kalimat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan salah baca uji satu arah dari Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak H<sub>0</sub> pada uji satu arah kanan hanya karena |t| besar padahal t negatif.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingatkan syarat kelayakan sisaan sebelum menerima seluruh jawaban angka latihan Bab 13 (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar cek cepat: linearitas, normalitas, ragam sama, kebebasan</li>
    <li>Apa yang berubah bila asumsi gagal</li>
    <li>Kaitkan dengan latihan Bab 14</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh perhitungan t, F, dan selang kepercayaan pada Bab 13 bersyarat pada pemenuhan asumsi galat. Tanpa pemeriksaan sisaan, hasil angka hanya valid secara hitung, belum tentu valid secara statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu kalimat penutup 'asumsi model perlu diverifikasi lewat plot sisaan' pada setiap latihan numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah soal menyatakan 'diketahui data berpola melengkung kuat', uji t dan selang kepercayaan pada Bab 13 tidak layak langsung dipakai. Latihan: asumsi mana yang tetap menjaga b<sub>1</sub> tak bias walau sisaan tidak normal? (Kunci: nilai harapan galat nol dan bentuk hubungan benar-benar linier.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengingat integrasi inferensi dan diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 14 Latihan memeriksa sisaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan latihan regresi sebagai soal aritmatika murni tanpa memeriksa asumsi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan memeriksa sisaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca membaca berbagai pola sisaan, mendeteksi kandidat pencilan, dan merumuskan tindak lanjut perbaikan model.</p>

  <details>
  <summary><h3>A. Soal pola sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi empat pola sisaan khas (acak, melengkung U, corong, gelombang) beserta asumsi yang dilanggar (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasangkan gejala grafik dengan asumsi spesifik</li>
    <li>Membedakan ketidaklinieran dari heteroskedastisitas</li>
    <li>Menentukan langkah perbaikan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterampilan utama diagnostik adalah mengenali pola secara cepat: pola U = ketidaklinieran, pola corong = heteroskedastisitas, gelombang berurutan waktu = autokorelasi, dan satu titik jauh = kandidat pencilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca setiap pola berdasarkan (a) bentuk kurva tengah, (b) perubahan lebar pita, dan (c) ada tidaknya titik terpencil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: dari kiri ke kanan, sisaan dimulai positif (+3), turun ke nol (0), naik ke negatif terdalam (-4), lalu naik kembali (+3). Pola apa ini dan apa solusinya? (Kunci: pola melengkung U, tanda ketidaklinieran; pertimbangkan suku kuadratik atau transformasi peubah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengenalan pola sisaan visual.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 8 sampai Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut pola melengkung sebagai heteroskedastisitas.</p>
  </details>

  <details>
  <summary><h3>B. Soal pencilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisaan biasa dan sisaan terstandar kasar untuk menandai kandidat pencilan dari tabel data kecil (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung e_i = y_i - y_hat_i</li>
    <li>Menghitung e_i / s</li>
    <li>Menilai status kandidat pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan yang memiliki |e<sub>i</sub> / s| lebih besar dari 2 pada contoh kecil atau lebih besar dari 3 pada contoh besar perlu diperiksa kebenaran datanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung semua sisaan terlebih dahulu, periksa &Sigma;e<sub>i</sub> &approx; 0, lalu bagi tiap sisaan dengan s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: garis pas &ycirc; = 10 + 2x dengan s = 1,5. Tiga titik: (1, 12), (3, 15), (5, 26). Hitung sisaan dan e<sub>i</sub>/s. (Kunci: nilai pas 12, 16, 20; sisaan 0, -1, +6; e<sub>i</sub>/s = 0, -0,67, +4,00. Titik (5, 26) adalah kandidat pencilan kuat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan numerik deteksi awal pencilan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Bab 8 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak pencilan hanya dari besarnya Y tanpa menghitung jarak vertikal ke garis regresi.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kasus campuran yang menggabungkan Q-Q plot, plot sisaan terhadap waktu, dan kandidat pencilan sekaligus (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memprioritaskan perbaikan bentuk sebelum kenormalan</li>
    <li>Memeriksa apakah satu pencilan merusak dua plot sekaligus</li>
    <li>Menulis ringkasan diagnosis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu masalah tunggal sering memicu gejala di beberapa grafik sekaligus. Satu pencilan besar dapat membuat Q-Q plot melengkung di ujung sekaligus tampak mengganggu pita sisaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan pemeriksaan: (1) salah data/pencilan, (2) linearitas, (3) kesamaan ragam, (4) kebebasan, (5) kenormalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: plot e vs y_hat membentuk pita seragam kecuali satu titik e/s = +4,2, sementara Q-Q plot lurus kecuali satu titik di kanan atas. Apa diagnosis paling efisien? (Kunci: investigasi satu titik pencilan tersebut terlebih dahulu sebelum mengubah bentuk model.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan diagnosis multi-grafik.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memperbaiki ketidaknormalan sebelum memperbaiki kesalahan linearitas atau pencilan.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan pembahasan lengkap urutan diagnosis dan alasan pemilihan tindakan korektif (Draper &amp; Smith, 1998, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjelasan mengapa urutan pemeriksaan penting</li>
    <li>Evaluasi dampak perbaikan terhadap uji t dan selang ramalan</li>
    <li>Menjaga keutuhan data valid</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan perbaikan yang benar mencegah pekerjaan berulang: memperbaiki bentuk fungsi dan memeriksa salah ketik sering otomatis memperbaiki sisaan yang semula tampak tidak normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap tindakan korektif selalu diakhiri pemeriksaan ulang plot sisaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembahasan soal C: jika titik e/s = +4,2 ternyata salah ketik satuan, koreksi satu titik itu mengembalikan kelurusan Q-Q plot sekaligus menurunkan s. Latihan: bila tidak ada kesalahan ketik pada titik tersebut, apa langkah etis selanjutnya? (Kunci: lakukan analisis sensitivitas dengan dan tanpa titik itu lalu laporkan keduanya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sistematis latihan diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan pengerjaan tabel diagnostik Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan transformasi rumit untuk 'menyembuhkan' satu kesalahan input data.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa verifikasi ulang setelah perbaikan model selesai dilakukan (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah jumlah sisaan tetap nol</li>
    <li>Apakah pola utama hilang</li>
    <li>Apakah tidak muncul masalah baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan ulang pasca perbaikan memastikan masalah lama benar-benar selesai tanpa memicu penyimpangan baru (misalnya transformasi yang merusak linearitas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa lima poin singkat untuk menutup setiap iterasi perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar periksa: (1) tidak ada pola lengkung, (2) lebar pita seragam, (3) tidak ada pola gelombang waktu, (4) Q-Q plot wajar, (5) tidak ada titik berpengaruh yang terlewat. Latihan: jika poin (2) membaik tetapi poin (1) memburuk, apakah perbaikan dapat diterima? (Kunci: belum, perlu mencari spesifikasi lain yang memenuhi keduanya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penutupan siklus verifikasi sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke kajian soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa sisaan tepat setelah satu grafik membaik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita memeriksa kelayakan model</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan inferensi dan diagnostik dalam soal cerita terapan dari pembacaan data hingga rekomendasi keputusan.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak peubah X, Y, ukuran contoh, satuan, konteks pengumpulan data, dan pertanyaan keputusan dari narasi kasus (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi X, Y, dan satuannya</li>
    <li>Identifikasi tujuan: penjelasan rata-rata atau ramalan individu</li>
    <li>Identifikasi potensi urutan waktu atau klaster</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus nyata, langkah pertama bukan langsung menghitung, melainkan memastikan apa yang ingin dijawab pengambil keputusan dan apakah data diperoleh secara acak atau berurutan waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ringkasan konteks empat baris sebelum membaca angka statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus: manajer koperasi ingin memodelkan biaya listrik bulanan (Y, ribu rupiah) dari jumlah jam operasi mesin pendingin (X, jam) selama 24 bulan berurutan. Karena data berurutan waktu, pemeriksaan plot sisaan terhadap urutan bulan wajib dilakukan. Latihan: jenis selang apa yang diperlukan untuk menaksir tagihan listrik bulan depan? (Kunci: selang ramalan individu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap pemahaman masalah pada soal cerita regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 1 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan uji t tanpa menyadari data bersifat berurutan waktu.</p>
  </details>

  <details>
  <summary><h3>B. Mendiagnosis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis hasil keluaran regresi dan temuan sisaan pada kasus terapan untuk menemukan titik lemah model (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca kombinasi R^2, s, t, F, dan pola sisaan</li>
    <li>Menemukan konflik antara angka ringkasan bagus dan grafik buruk</li>
    <li>Menentukan kelayakan asumsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagnosis kasus menggabungkan angka inferensi dan bukti visual sisaan. Model dianggap layak hanya bila keduanya saling mendukung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah tanda b<sub>1</sub> masuk akal secara domain, lalu tinjau pola plot sisaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus listrik koperasi, diperoleh b<sub>1</sub> = 12,5 ribu/jam, p &lt; 0,001, R<sup>2</sup> = 0,88, tetapi plot sisaan terhadap urutan bulan menunjukkan lonjakan tinggi pada bulan kemarau (bulan 7 sampai 9). Diagnosis: model melewatkan pengaruh suhu musim. Latihan: apakah uji F signifikan cukup membuktikan tidak ada peubah penting yang terlewat? (Kunci: tidak.)</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi pembacaan angka dan grafik pada kasus nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Peubah penjelas kedua (seperti suhu) dipelajari pada Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima model karena R<sup>2</sup> = 0,88 tanpa menyelidiki lonjakan musiman pada sisaan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kesimpulan bisnis atau teknis yang jujur terhadap keterbatasan model (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyampaikan apa yang boleh dan tidak boleh disimpulkan</li>
    <li>Menyertakan ketidakpastian selang</li>
    <li>Memberi rekomendasi operasional terukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan terapan harus mudah dipahami pihak nonteknis namun tetap setia pada batas bukti statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kesimpulan dalam tiga kalimat: temuan utama, tingkat ketidakpastian, dan syarat pemakaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jam operasi menjelaskan 88% keragaman biaya listrik (kenaikan rata-rata Rp12.500/jam, SK 95% [Rp10.200; Rp14.800]). Namun karena sisaan melonjak pada bulan kemarau, ramalan biaya di musim panas harus memakai batas atas yang lebih longgar atau menambahkan peubah suhu. Latihan: mengapa menyebut SK 95% lebih baik daripada hanya angka Rp12.500? (Kunci: karena menunjukkan kisaran ketidakpastian taksiran rata-rata.)</p>

  <h4>Batas Cakupan</h4>
  <p>Komunikasi keputusan berbasis bukti regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas dalam laporan penuh pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan satu angka proyeksi pasti tanpa menyebutkan syarat musim atau ketidakpastian.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kembali konsistensi seluruh angka yang dikutip dalam rekomendasi terhadap keluaran statistik (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang satuan rupiah, jam, dan persentase</li>
    <li>Uji silang apakah x_0 masih interpolasi</li>
    <li>Uji silang dualitas t dan SK</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan kecil seperti menukar satuan ribu rupiah dengan rupiah penuh dapat menyebabkan rekomendasi anggaran meleset seribu kali lipat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang setiap angka dalam narasi kesimpulan dan cocokkan dengan tabel hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya dicatat dalam ribuan rupiah dan b<sub>1</sub> = 12,5, maka dalam rupiah penuh berarti Rp12.500 per jam (bukan Rp12,5). Latihan: jika jam operasi bulan depan adalah 320 jam padahal data historis berkisar 100 sampai 220 jam, status prediksi apa itu? (Kunci: ekstrapolasi jauh di luar rentang data.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit akhir konsistensi kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan wajib pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan ramalan ekstrapolasi seolah-olah sama andalnya dengan interpolasi.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat ringkasan kasus, diagnosis, dan keputusan akhir dalam satu lembar kerja terstruktur (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur: Konteks, Model, Hasil Uji, Diagnosis Sisaan, Rekomendasi</li>
    <li>Mencantumkan tanggal data dan keterbatasan</li>
    <li>Siap dirujuk untuk revisi periode berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsip ringkas membuat analisis dapat diperbarui secara konsisten ketika data bulan-bulan berikutnya masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan empat komponen angka utama (b<sub>0</sub>, b<sub>1</sub>, R<sup>2</sup>, s) berdampingan dengan catatan sisaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh arsip: n = 24 bulan | &ycirc; = 450 + 12,5x | R<sup>2</sup> = 0,88 | s = 180 ribu | Catatan: sisaan tinggi di bulan kemarau, perlu revisi model dua peubah pada tahap berikutnya. Latihan: manfaat apa dari mencatat s = 180 ribu di arsip? (Kunci: memudahkan perbandingan ketepatan saat model baru nanti dibangun.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pengarsipan kajian kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar ke penilaian ketepatan ramalan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan hanya kesimpulan verbal tanpa menyimpan nilai s dan rentang X.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir ketepatan ramalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menilai seberapa akurat ramalan model melalui galat baku s, lebar selang ramalan, dan pembanding rata-rata sederhana.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketepatan ramalan model regresi terhadap acuan dasar menebak rata-rata y_bar (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Acuan dasar simpangan baku sampel s_y</li>
    <li>Galat khas model regresi s = akar(MSE)</li>
    <li>Persentase pengurangan simpangan galat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku sampel s<sub>y</sub> mengukur seberapa meleset kita bila selalu menebak dengan rata-rata y&#772;. Model regresi berguna secara ramalan apabila s jauh lebih kecil daripada s<sub>y</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio s / s<sub>y</sub> untuk menilai seberapa besar penyempitan kesalahan ramalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika s<sub>y</sub> = 10 unit dan model regresi memberi s = 4 unit, simpangan galat ramalan menyusut 60% dibanding tebakan rata-rata polos. Latihan: hubungan apa antara s<sup>2</sup>/s<sub>y</sub><sup>2</sup> dan R<sup>2</sup>? (Kunci: s<sup>2</sup>/s<sub>y</sub><sup>2</sup> &approx; 1 - R<sup>2</sup> dengan koreksi derajat bebas (n-1)/(n-2).)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembanding akurasi dasar pada regresi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas makna R<sup>2</sup> Bab 6 dan selang ramalan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan ramalan sudah akurat tanpa membandingkan s terhadap s<sub>y</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah lebar selang ramalan masih masuk akal terhadap kebutuhan nyata dan batas fisik peubah Y (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas fisik seperti nilai negatif untuk biaya atau berat</li>
    <li>Toleransi keputusan bisnis</li>
    <li>Kapan selang terlalu lebar meski p &lt; 0,001</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model dapat signifikan secara statistik namun tetap terlalu kasar untuk dipakai secara operasional jika lebar selang ramalannya melampaui toleransi risiko pengguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan separuh lebar selang ramalan dengan ambang toleransi keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Toleransi biaya proyek adalah &plusmn;50 juta rupiah. Jika selang ramalan 95% menghasilkan rentang &plusmn;140 juta rupiah, model belum cukup tajam untuk mengunci kontrak harga tetap. Latihan: jika selang ramalan waktu tempuh memberi [-10 menit; 40 menit], apa yang diindikasikan batas negatif? (Kunci: asumsi normalitas/ragam konstan kurang tepat atau bentuk model perlu ditinjau.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kelayakan praktis lebar selang ramalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan batas selang Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai batas bawah negatif untuk besaran fisik yang mustahil negatif tanpa catatan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan tingkat ketepatan ramalan dengan menyebut satuan asli, titik x_0, dan syarat interpolasi (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan ketepatan di dekat x_bar vs di tepi data</li>
    <li>Sebutkan lebar galat batas dalam satuan Y</li>
    <li>Beri peringatan bila terjadi ekstrapolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan ramalan bukan satu angka tunggal untuk seluruh sumbu X: ramalan paling presisi di pusat data (x&#772;) dan makin lebar saat mendekati tepi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan kesimpulan ketepatan spesifik pada wilayah nilai X yang relevan bagi pengguna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di sekitar rata-rata x&#772; = 100 unit, ramalan individu akurat dalam kisaran &plusmn;8 kg (SR 95%). Pada x<sub>0</sub> = 160 unit (ekstrapolasi), galat batas melebar hingga &plusmn;15 kg dan keandalannya menurun. Latihan: mengapa lebar SR 95% di x<sub>0</sub> = 160 lebih besar daripada di x<sub>0</sub> = 100? (Kunci: karena jarak kuadrat (x<sub>0</sub> - x&#772;)<sup>2</sup> membesar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penafsiran ketepatan ramalan berbasis posisi X.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 11 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip satu angka galat batas sebagai berlaku merata untuk semua nilai X.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel perbandingan ketepatan ramalan di tiga titik acuan: tepi bawah, tengah, dan tepi atas rentang X (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik: x_min, x_bar, x_max</li>
    <li>Kolom: x_0, y_hat_0, lebar SK rata-rata, lebar SR individu</li>
    <li>Tambahan s dan s_y sebagai rujukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel tiga titik memperlihatkan secara sekilas bagaimana ketepatan model berubah di sepanjang rentang data yang sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris tepi bawah, rata-rata, dan tepi atas berurutan agar simetri pelebaran mudah dicek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal pada x = 2 (tepi bawah): SR &plusmn;5,2; x = 6 (tengah): SR &plusmn;4,6; x = 10 (tepi atas): SR &plusmn;5,2. Kesimetrisan tepi mengonfirmasi perhitungan benar. Latihan: mengapa lebar SR di tepi bawah dan tepi atas sama jika keduanya berjarak 4 unit dari x&#772;? (Kunci: karena (x<sub>0</sub> - x&#772;)<sup>2</sup> bernilai sama, yaitu 16.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pelaporan ringkas sensitivitas lebar selang ramalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penyusunan laporan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung selang ramalan hanya di x&#772; padahal kasus nyata sering berada di dekat tepi data.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi ukuran galat ramalan pada titik x_0 baru dan menilai pengaruh penambahan ukuran contoh n (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung SE_ramal saat n naik dari 10 ke 40</li>
    <li>Memahami batas bawah galat s</li>
    <li>Mengaitkan ketepatan dengan desain pengambilan contoh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambah ukuran contoh n mengecilkan bagian 1/n + (x<sub>0</sub> - x&#772;)<sup>2</sup>/S<sub>xx</sub>, tetapi tidak pernah menghilangkan variasi alami individu s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dampak menaikkan n terhadap SK rata-rata vs SR individu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan s = 4 dan x<sub>0</sub> = x&#772;: bila n = 10, SE<sub>rata</sub> = 1,26 dan SE<sub>ramal</sub> = 4,19. Bila n = 40, SE<sub>rata</sub> turun separuh menjadi 0,63, sedangkan SE<sub>ramal</sub> hanya turun sedikit menjadi 4,05. Latihan: jika ingin mempersempit selang ramalan individu di bawah &plusmn;4 pada s = 4, apakah menambah n cukup? (Kunci: tidak cukup; perlu mengurangi variasi sisaan s dengan menambah peubah penjelas yang relevan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan batas penurunan ketidakpastian ramalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi alamiah menuju regresi berganda pada Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan biaya besar menambah contoh semata-mata untuk menghilangkan galat individu yang berasal dari peubah lain yang belum dimodelkan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari bahwa metrik ketepatan rata-rata s bisa menyesatkan jika ragam sisaan tidak seragam di seluruh X (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>s adalah rata-rata galat gabungan seluruh X</li>
    <li>Heteroskedastisitas membuat prediksi terlalu optimistis di ujung ragam besar</li>
    <li>Cek plot sisaan sebelum memercayai s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai s menggabungkan seluruh pengamatan menjadi satu simpangan baku tunggal. Apabila ragam sebenarnya kecil di X rendah dan besar di X tinggi, maka s melebih-lebihkan galat di X rendah dan meremehkan galat di X tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pita sisaan seragam agar satu nilai s mewakili ketepatan di seluruh rentang X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data pendapatan dan pengeluaran, s gabungan tidak akurat untuk memprediksi keluarga berpenghasilan tinggi karena galat mereka jauh lebih besar daripada rata-rata gabungan. Latihan: apa gejala grafik yang memperingatkan bahwa satu angka s tidak berlaku merata? (Kunci: pola corong pada plot sisaan terhadap nilai pas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan langsung ketepatan ramalan dengan homoskedastisitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim s berlaku seragam padahal ragam data membesar bersama X.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel diagnostik model</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh pemeriksaan inferensi dan diagnostik regresi sederhana dalam satu tabel terpadu yang siap digunakan pada setiap proyek.</p>

  <details>
  <summary><h3>A. Kolom pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang daftar kolom standar dalam tabel diagnostik regresi sederhana (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok 1: Ringkasan parameter (b_0, b_1, SE, t, SK 95%)</li>
    <li>Kelompok 2: Kecocokan (F, p, R^2, s)</li>
    <li>Kelompok 3: Asumsi sisaan (linearitas, ragam, normalitas, bebas, pencilan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel diagnostik terpadu memaksa analis memeriksa ketiga kelompok informasi secara berdampingan sehingga keputusan kelayakan model tidak pernah bertumpu pada satu angka saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun minimal tujuh baris pemeriksaan pokok dari parameter hingga titik berpengaruh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris pemeriksaan: Uji t kemiringan | Uji F model | R<sup>2</sup> dan s | Plot e vs y_hat (linearitas) | Plot e vs y_hat (ragam) | Normal Q-Q plot | Plot e vs waktu | Sisaan ekstrem |e/s|. Latihan: mengapa baris s wajib mendampingi baris R<sup>2</sup>? (Kunci: karena R<sup>2</sup> tanpa satuan sementara s menyatakan besar galat dalam satuan asli Y.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan struktur tabel diagnostik model.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh materi Bab 1 sampai Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kolom pemeriksaan sisaan dari lembar ringkasan model.</p>
  </details>

  <details>
  <summary><h3>B. Kolom tanda masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kriteria tanda bahaya (bendera merah) untuk tiap baris tabel diagnostik (Kutner et al., 2005, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda bahaya statistik: p &gt; 0,05 atau SK memuat 0</li>
    <li>Tanda bahaya visual: pola U, corong, gelombang, ekor berat</li>
    <li>Tanda bahaya titik: |e/s| &gt; 2 atau 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom tanda masalah menerjemahkan gejala angka atau grafik menjadi sinyal keputusan tegas: 'Aman', 'Perlu Dicek', atau 'Perlu Perbaikan'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria yang terukur dan konsisten agar dua analis berbeda mencapai penilaian yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kriteria untuk baris pencilan: 'Aman' jika semua |e/s| &le; 2,5; 'Perlu Dicek' jika ada satu titik 2,5 &lt; |e/s| &le; 3; 'Perlu Perbaikan' jika ada |e/s| &gt; 3 atau mengubah b<sub>1</sub> secara drastis. Latihan: status apa yang diberikan bila plot e vs y_hat membentuk pola U tajam meskipun R<sup>2</sup> = 0,92? (Kunci: 'Perlu Perbaikan' karena melanggar asumsi linearitas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penetapan ambang bendera merah pada tabel diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan audit cepat pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ambang tunggal kaku untuk R<sup>2</sup> di semua bidang ilmu.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi satu contoh tabel diagnostik lengkap untuk kasus nyata beserta catatan singkat tiap baris (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh n = 20 data jam belajar vs nilai ujian</li>
    <li>Pengisian angka, status, dan catatan tindak lanjut</li>
    <li>Menjaga keterbacaan tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh terisi menjadi templat praktis yang dapat langsung disalin dan diadaptasi untuk proyek regresi sederhana apa pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap baris memiliki nilai/temuan nyata, status, dan satu catatan tindakan bila belum 'Aman'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengisian ringkas: b<sub>1</sub> = 4,10 (SE=0,65; t=6,31; p&lt;0,001) [Aman] | R<sup>2</sup> = 0,688; s = 4,9 poin [Aman] | Linearitas: acak [Aman] | Ragam: pita seragam [Aman] | Q-Q: sedikit ekor kanan [Aman] | Pencilan: maks |e/s| = 2,1 [Aman]. Latihan: informasi penting apa jika data dikumpulkan berurutan waktu? (Kunci: tambahkan baris plot sisaan terhadap urutan waktu untuk memeriksa autokorelasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Templat pengisian tabel diagnostik lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis status 'Aman' pada semua baris tanpa menuliskan angka atau pengamatan visual pendukungnya.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan dan konsistensi silang seluruh baris tabel diagnostik sebelum laporan diterbitkan (Draper &amp; Smith, 1998, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kesesuaian t^2 = F</li>
    <li>Cek apakah status keseluruhan selaras dengan baris terburuk</li>
    <li>Cek ketepatan satuan pada semua angka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status kelayakan keseluruhan model ditentukan oleh baris terlemah yang serius (prinsip mata rantai terlemah), bukan oleh rata-rata jumlah baris yang 'Aman'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ada satu pelanggaran berat pada linearitas atau ragam, beri status akhir 'Belum Layak Tanpa Perbaikan'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 6 baris berstatus 'Aman' namun baris linearitas berstatus 'Perlu Perbaikan (pola U tajam)', maka model secara keseluruhan belum layak digunakan untuk inferensi atau ramalan. Latihan: apakah keputusan akhir boleh 'Layak' jika 5 dari 6 baris aman? (Kunci: tidak, jika satu baris yang gagal adalah pelanggaran serius seperti ketidaklinieran.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit konsistensi tabel diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah penerbitan model bermasalah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kelayakan model dengan cara menghitung suara mayoritas baris tabel.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sisaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun catatan ringkas pasca revisi jika tabel diagnostik memicu perbaikan model (Montgomery et al., 2021, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan tabel sebelum dan sesudah perbaikan</li>
    <li>Tandai perubahan status tiap baris</li>
    <li>Konfirmasi tidak muncul bendera merah baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menempatkan tabel diagnostik awal dan revisi berdampingan membuktikan secara objektif bahwa langkah perbaikan benar-benar meningkatkan kesehatan model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sorot hanya baris yang berubah status agar peninjau cepat menangkap manfaat revisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal baris ragam berubah dari 'Perlu Perbaikan (corong)' menjadi 'Aman (pita seragam)' setelah transformasi ln(Y), sementara baris linearitas tetap 'Aman'. Latihan: mengapa versi sebelum perbaikan tetap berguna disimpan dalam lampiran? (Kunci: sebagai bukti audit ilmiah bahwa perbaikan didasarkan pada diagnosis nyata.)</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi revisi ke dalam dokumentasi tabel diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk kajian kasus penuh Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa tabel diagnostik awal tanpa jejak perbandingan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus model hasil produksi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan kajian kasus penuh model regresi linier sederhana dari pembacaan data, diagnosis menyeluruh, kesimpulan, hingga laporan siap pakai.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan memeriksa ringkasan awal dataset hasil produksi pabrik terhadap dosis katalis (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil contoh: n = 16 batch berurutan</li>
    <li>Peubah X = dosis katalis (kg), Y = hasil produksi (ton)</li>
    <li>Statistik dasar: x_bar, y_bar, S_xx, SST, rentang X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus ini menggunakan 16 pengamatan produksi berurutan (batch 1 sampai 16). Rentang dosis katalis adalah X = 2 sampai 10 kg (x&#772; = 6,0 kg; S<sub>xx</sub> = 80,0). Total variasi hasil produksi SST = 520,0 ton<sup>2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi konteks, satuan, rentang X yang sah untuk interpolasi, dan apakah urutan batch berpotensi menunjukkan pergeseran waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil taksiran memberi b<sub>0</sub> = 12,0 ton dan b<sub>1</sub> = 2,25 ton/kg, maka SSR = b<sub>1</sub><sup>2</sup> &middot; S<sub>xx</sub> = 5,0625 &times; 80 = 405,0 ton<sup>2</sup>, sehingga SSE = 520,0 - 405,0 = 115,0 ton<sup>2</sup>. Latihan: hitung derajat bebas galat untuk 16 batch. (Kunci: df = 16 - 2 = 14.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap awal kajian kasus terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua teknik dari Bab 1 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai analisis tanpa mencatat rentang dosis yang benar-benar diuji [2; 10] kg.</p>
  </details>

  <details>
  <summary><h3>B. Mendiagnosis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan seluruh perhitungan inferensi (SE, t, SK, F, R-kuadrat, s) dan pemeriksaan sisaan pada kasus hasil produksi (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung MSE, s, SE(b_1), t, SK 95%, F, dan R^2</li>
    <li>Uji silang F = t^2</li>
    <li>Mengisi pemeriksaan sisaan (linearitas, ragam, normalitas, waktu, pencilan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari SSE = 115,0 dan df = 14: MSE = 8,2143; s = 2,8661 ton; SE(b<sub>1</sub>) = 2,8661 / &radic;80 = 0,3204 ton/kg. Statistik uji t = 2,25 / 0,3204 = 7,022 (df = 14; p &lt; 0,001). F = 405,0 / 8,2143 = 49,30 (cocok dengan t<sup>2</sup> = 49,31 karena pembulatan). R<sup>2</sup> = 405 / 520 = 77,88%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau seluruh plot sisaan bersama angka di atas sebelum menyusun kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan t<sub>0,025;14</sub> = 2,145, SK 95% bagi &beta;<sub>1</sub> adalah 2,25 &plusmn; 2,145 &times; 0,3204 = [1,56; 2,94] ton/kg. Plot sisaan terhadap nilai pas acak, lebar pita seragam, Q-Q plot lurus, plot waktu tidak bergelombang, dan |e/s| maksimum = 1,9. Latihan: apakah model layak dilanjutkan untuk ramalan dalam rentang [2; 10] kg? (Kunci: ya, seluruh indikator inferensi dan diagnostik mendukung.)</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis menyeluruh kasus hasil produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tabel diagnostik Bab 17 secara nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan cek silang F = t<sup>2</sup> ketika melaporkan tabel ANOVA dan tabel koefisien.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kesimpulan statistik dan operasional serta menghitung selang ramalan untuk dosis operasional baru x_0 = 8 kg (Kutner et al., 2005, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menafsirkan b_1 dan SK 95% dalam satuan ton/kg</li>
    <li>Menghitung SK 95% rata-rata dan SR 95% individu pada x_0 = 8 kg</li>
    <li>Menetapkan batas interpolasi [2; 10] kg</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada x<sub>0</sub> = 8 kg (interpolasi dalam [2; 10]): &ycirc;<sub>0</sub> = 12,0 + 2,25(8) = 30,0 ton. Posisi h<sub>0</sub> = 1/16 + (8 - 6)<sup>2</sup>/80 = 0,0625 + 0,05 = 0,1125. Galat batas SK rata-rata = 2,145 &times; 2,8661 &times; &radic;0,1125 = 2,06 ton, sehingga SK 95% rata-rata [27,94; 32,06] ton. Galat batas SR individu = 2,145 &times; 2,8661 &times; &radic;1,1125 = 6,49 ton, sehingga SR 95% individu [23,51; 36,49] ton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan dengan tegas antara rata-rata banyak batch dan satu batch berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesimpulan: setiap tambahan 1 kg katalis dalam rentang 2 sampai 10 kg berkaitan dengan kenaikan rata-rata hasil produksi sekitar 2,25 ton (SK 95%: 1,56 hingga 2,94 ton/kg). Untuk satu batch baru dengan 8 kg katalis, perkirakan hasil 23,5 sampai 36,5 ton. Latihan: bila manajemen ingin menaikkan dosis ke 15 kg, apakah model ini boleh dipakai langsung? (Kunci: tidak, karena 15 kg merupakan ekstrapolasi jauh di luar rentang uji [2; 10] kg.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan dan proyeksi kasus produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 4, Bab 11, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan satu batch baru pada x = 8 kg akan selalu berada di rentang [27,94; 32,06] ton.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur laporan satu halaman siap kirim untuk manajemen operasional (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan eksekutif 3 kalimat</li>
    <li>Tabel parameter, ANOVA, dan ringkasan diagnostik</li>
    <li>Rekomendasi praktis dan batas pemakaian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan akhir yang efektif menempatkan kesimpulan keputusan di awal, menyajikan tabel angka ringkas beserta bukti diagnostik di tengah, dan menutup dengan batasan model serta langkah pemantauan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari jargon teknis berlebihan di ringkasan eksekutif; simpan detail t, F, dan Q-Q plot di bagian ringkasan teknis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Struktur laporan: (1) Ringkasan Keputusan (kenaikan 2,25 ton/kg; SR 1 batch di 8 kg = 23,5 sampai 36,5 ton), (2) Ringkasan Model &amp; Uji (b<sub>0</sub>, b<sub>1</sub>, R<sup>2</sup> = 77,9%, s = 2,87 ton), (3) Tabel Diagnostik (semua Aman), (4) Batasan &amp; Rekomendasi (hanya sah untuk 2 sampai 10 kg; lakukan uji lanjut bila butuh &gt; 10 kg). Latihan: mengapa batasan 2 sampai 10 kg perlu diletakkan di laporan manajemen? (Kunci: mencegah keputusan dosis tinggi di luar jangkauan bukti data.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penyajian laporan inferensi dan diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup keterampilan praktis seluruh Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan keluaran angka mentah berlembar-lembar tanpa ringkasan eksekutif dan batasan pemakaian.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan arsip lengkap model produksi beserta jembatan transisi ke regresi berganda pada Buku 21 (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist arsip: dataset, parameter, tabel diagnostik, tanggal</li>
    <li>Mencatat potensi peubah tambahan (misal suhu reaktor)</li>
    <li>Menyiapkan transisi ke Buku 21</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun model satu peubah ini layak dan sehat secara diagnostik, masih tersisa sekitar 22,1% keragaman hasil produksi yang belum terjelaskan (1 - 0,7788). Untuk mempersempit selang ramalan individu dari &plusmn;6,5 ton, langkah alamiah berikutnya adalah memodelkan beberapa peubah penjelas sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat dua atau tiga kandidat peubah penjelas tambahan yang perlu dikumpulkan pada periode produksi berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan arsip: Model Produksi v1.0 | n = 16 | &ycirc; = 12,0 + 2,25x | R<sup>2</sup> = 77,9% | s = 2,87 ton | Status: Layak [2; 10] kg. Peluang pengembangan: tambahkan suhu reaktor dan lama pemanasan menggunakan regresi linier berganda (Buku 21). Latihan: apakah menambah peubah relevan baru bertujuan menurunkan R<sup>2</sup> atau menurunkan s? (Kunci: menurunkan galat sisaan s dan meningkatkan daya jelas model.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengarsipan akhir dan jembatan ke Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 20 dan membuka jalan ke Regresi Linier Berganda di Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada model satu peubah tanpa mendokumentasikan sisa variasi yang masih dapat dijelaskan oleh peubah lain.</p>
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
