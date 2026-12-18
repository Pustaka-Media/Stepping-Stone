<h1>Tingkat Diskon, Diskon Tunai, dan Force of Interest</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> tingkat diskon efektif d, diskon tunai dan wesel/treasury bill, tingkat diskon nominal konversibel m-kali per tahun d^{(m)}, kesetaraan antara i, i^{(m)}, d, d^{(m)}, serta daya bunga (force of interest) konstan δ dan variabel δ_t beserta integral akumulasinya; fondasi nilai sekarang/akhir umum menjadi milik Buku 01, bunga sederhana dan diskonto tunggal dasar menjadi milik Buku 02, bunga majemuk serta konversi tingkat bunga i dan i^{(m)} menjadi milik Buku 03, inflasi dan suku bunga real menjadi milik Buku 05, anuitas dengan daya bunga variabel menjadi milik Buku 06-08, serta teori kalkulus integral formal menjadi milik cabang Calculus.</p>

<details>
<summary><h2>Bab 1: Pengantar Diskon Efektif Tahunan d dan Makna Bunga di Muka</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi bunga yang dipotong di awal periode (bunga di muka) dibandingkan bunga yang dibayarkan di akhir periode, sebagai dasar teori tingkat diskon efektif.</p>
  <details>
  <summary><h3>A. Konsep pembayaran bunga di muka vs di akhir periode</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua mekanisme waktu pembayaran biaya modal antara bunga i dan diskon d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan arus kas pinjaman dengan bunga dibayar di akhir periode dan bunga dipotong di muka.</p>
  <h4>Poin bahasan</h4><p>Skema pinjaman bernilai nominal 1; pemotongan biaya bunga di t = 0 sebesar d dan pelunasan 1 di t = 1; perbandingan likuiditas awal antara skema bunga dan skema diskon.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat diskon efektif tahunan d adalah rasio jumlah bunga yang diperoleh dalam satu tahun terhadap nilai akhir investasi pada akhir tahun tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = [A(1) - A(0)] / A(1) = I_1 / A(1). Rujukan: Kellison (2009) §1.7; Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Pinjaman bernilai pelunasan Rp10.000.000 setahun lagi mencairkan Rp9.200.000 hari ini. Bunga sebesar Rp800.000 setara dengan d = 800.000 / 10.000.000 = 8%. Latihan: tentukan d jika nilai awal Rp4.500.000 tumbuh menjadi Rp5.000.000 dalam 1 tahun.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi satu periode pertama; pemajemukan multiperiode dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan konseptual bagi definisi tingkat bunga efektif i yang sudah dibahas di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Membagi bunga Rp800.000 dengan nilai awal Rp9.200.000 (itu menghasilkan i = 8,6957%, bukan d = 8%).</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal tingkat diskon efektif pada periode ke-n</h3></summary>
  <p><strong>Catatan:</strong> Memperluas definisi diskon dari tahun pertama ke sembarang interval waktu [n-1, n].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tingkat diskon efektif d_n dari fungsi akumulasi a(t) atau nilai saldo A(t).</p>
  <h4>Poin bahasan</h4><p>Notasi d_n; bentuk pecahan menggunakan saldo awal dan akhir periode ke-n; hubungan dengan jumlah bunga I_n = A(n) - A(n-1).</p>
  <h4>Definisi &amp; notasi</h4><p>d_n = [A(n) - A(n-1)] / A(n) = [a(n) - a(n-1)] / a(n) untuk n = 1, 2, 3, ...</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung I_n = A(n) - A(n-1), lalu bagi dengan saldo akhir periode A(n). Rujukan: Kellison (2009) §1.7; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika saldo pada t = 0, 1, 2 berturut-turut Rp100, Rp105, Rp112, maka d_1 = 5/105 = 4,7619% dan d_2 = 7/112 = 6,25%. Latihan: hitung d_1, d_2, d_3 untuk a(t) = 1 + 0,04t^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diskon tunggal pada bunga sederhana yang sudah dibahas di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan definisi i_n = I_n / A(n-1) sehingga keduanya dapat dibandingkan langsung.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menggunakan penyebut A(n-1) ketika diminta menghitung d_n.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi d sebagai nilai sekarang dari bunga satu periode</h3></summary>
  <p><strong>Catatan:</strong> Memahami identitas d = i·v sebagai biaya bunga di akhir periode yang didiskontokan ke awal periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menafsirkan makna finansial identitas d = i·v.</p>
  <h4>Poin bahasan</h4><p>Diagram garis waktu bunga i di t = 1 yang ditarik ke t = 0; pembuktian aljabar dari d = i/(1+i); interpretasi sebagai imbal hasil pada nilai jatuh tempo.</p>
  <h4>Definisi &amp; notasi</h4><p>v = 1/(1 + i) adalah faktor diskonto satu tahun; i·v adalah nilai sekarang dari bunga i.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = i / (1 + i) = i·v. Rujukan: Kellison (2009) §1.7; Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika i = 10%, maka bunga atas pokok 1 di akhir tahun adalah 0,10. Nilai sekarang bunga itu di t = 0 adalah 0,10 / 1,10 = 0,090909 = 9,0909%, yang persis sama dengan d. Latihan: buktikan bahwa jika d = 12%, maka i·v = 0,12.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk konvensi suku bunga konstan satu periode; kasus variabel dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan aljabar menuju konversi lengkap di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira d = i - i^2 adalah rumus eksak, padahal itu hanya aproksimasi deret Taylor dua suku pertama.</p>
  </details>
  <details>
  <summary><h3>D. Faktor diskonto v dalam bentuk tingkat diskon d</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hubungan linear langsung v = 1 - d sebagai dasar diskonto berbasis nilai jatuh tempo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti v dengan (1 - d) pada perhitungan nilai sekarang satu periode.</p>
  <h4>Poin bahasan</h4><p>Bukti v = 1 - d dari definisi d = 1 - a(0)/a(1); arti 1 - d sebagai uang bersih yang diterima per Rp1 jatuh tempo.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap 1 satuan uang yang jatuh tempo 1 tahun mendatang, nilai sekarangnya adalah v = 1 - d.</p>
  <h4>Rumus &amp; prosedur</h4><p>v = 1 - d, sehingga PV = FV·(1 - d). Rujukan: Broverman (2017) §1.4; Kellison (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan d = 7,5%, wesel bernilai jatuh tempo Rp20.000.000 setahun lagi bernilai sekarang 20.000.000 × (1 - 0,075) = Rp18.500.000. Latihan: hitung PV dari Rp15.000.000 setahun lagi jika d = 6%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan untuk horizon n tahun diperdalam di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Mempercepat perhitungan nilai sekarang instrumen pasar uang di Bab 4 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung PV dengan rumus FV / (1 + d), mencampuradukkan tingkat diskon dengan tingkat bunga.</p>
  </details>
  <details>
  <summary><h3>E. Rentang nilai yang valid secara finansial untuk d</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca memahami mengapa d harus memenuhi 0 ≤ d kurang dari 1 untuk tingkat bunga positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis batas matematis dan ekonomi dari parameter d.</p>
  <h4>Poin bahasan</h4><p>Analisis perilaku i = d/(1-d) saat d mendekati 1; kondisi d = 0 (tanpa bunga); kasus negatif (suku bunga negatif/deflasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain normal tingkat diskon efektif positif: 0 kurang dari d kurang dari 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat d → 1^-, i = d/(1-d) → +∞; saat d = 0, i = 0. Rujukan: Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada d = 50%, tingkat bunga ekuivalen adalah i = 0,5 / 0,5 = 100%. Pada d = 90%, i = 0,9 / 0,1 = 900%. Nilai d = 100% membuat penerima pinjaman tidak memperoleh uang sama sekali di t = 0. Latihan: tentukan i untuk d = 25%, 50%, dan 80%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas suku bunga negatif makroekonomi secara empiris.</p>
  <h4>Keterkaitan</h4><p>Menjadi uji kewajaran (sanity check) saat menyelesaikan persamaan nilai di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan d ≥ 1 sebagai solusi valid dari persamaan kuadrat tingkat diskon.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan besar numerik antara d dan i untuk nilai ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa tingkat diskon efektif d selalu lebih kecil daripada tingkat bunga efektif i yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketaksamaan d kurang dari i dan menghitung selisih i - d = i·d.</p>
  <h4>Poin bahasan</h4><p>Selisih i - d = i·d; interpretasi sebagai bunga atas diskon; tren pembesaran selisih pada suku bunga tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i positif, berlaku ketaksamaan tegas d kurang dari i.</p>
  <h4>Rumus &amp; prosedur</h4><p>i - d = i - i/(1+i) = i^2/(1+i) = i·d. Rujukan: Kellison (2009) §1.7; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika i = 10%, maka d = 9,0909%, selisihnya 0,9091% = 0,10 × 0,090909 = i·d. Pada i = 2%, selisihnya hanya 0,0392%. Latihan: jika i - d = 0,0048 dan d = 6%, tentukan i.</p>
  <h4>Batas Cakupan</h4><p>Khusus pasangan (i, d); rantai lengkap bersama m dan δ dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi intuisi pemeriksaan hasil di seluruh sisa buku.</p>
  <h4>Kesalahan umum</h4><p>Menganggap i - d selalu dapat diabaikan pada suku bunga 10%-15%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Hubungan Aljabar antara d, i, dan Faktor Diskonto v</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh identitas aljabar dua arah yang menghubungkan i, d, dan v serta teknik manipulasi persamaan tanpa kebingungan.</p>
  <details>
  <summary><h3>A. Menyatakan i dalam bentuk d dan d dalam bentuk i</h3></summary>
  <p><strong>Catatan:</strong> Menghafal dan menurunkan konversi bolak-balik paling dasar dalam teori bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi i ke d dan d ke i secara cepat dan akurat.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari (1 + i)(1 - d) = 1; bentuk pecahan i = d/(1-d) dan d = i/(1+i); verifikasi bolak-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan konversi primer: d = i/(1+i) dan i = d/(1-d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari (1+i)(1-d) = 1 diperoleh i = d/(1-d) dan d = i/(1+i). Rujukan: Kellison (2009) §1.7; Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika d = 5%, maka i = 0,05 / 0,95 = 5,263158%. Uji balik: 0,05263158 / 1,05263158 = 0,05 = 5%. Latihan: konversikan i = 12% ke d, dan d = 9% ke i.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan frekuensi konversi m atau daya bunga δ.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang kali pada Bab 3 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penyebut (1+d) saat mengonversi d ke i.</p>
  </details>
  <details>
  <summary><h3>B. Identitas fundamental i - d = i·d dan turunannya</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan identitas selisih-hasil kali untuk menyederhanakan soal aljabar keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal dengan informasi campuran i, d, dan selisihnya menggunakan identitas i - d = i·d.</p>
  <h4>Poin bahasan</h4><p>Bukti 3 baris identitas i - d = i·d; bentuk ekivalen 1/d - 1/i = 1; penerapan pada soal terbalik mencari i atau d.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas dualitas: i - d = i·d setara dengan 1/d - 1/i = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi i - d = i·d dengan i·d untuk memperoleh 1/d - 1/i = 1. Rujukan: Kellison (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui 1/d + 1/i = 25. Bersama 1/d - 1/i = 1, diperoleh 2/d = 26 sehingga d = 1/13 = 7,6923%, dan 1/i = 12 sehingga i = 8,3333%. Latihan: jika i·d = 0,006 dan i = 0,08, cari d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas identitas anuitas seperti ä - a.</p>
  <h4>Keterkaitan</h4><p>Sering muncul pada ujian profesi aktuaria FM/CM1 dan soal seleksi kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor pengali i·d saat mengurangkan i dan d.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi deret pangkat untuk i(d) dan d(i)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan i dan d lewat deret geometri tak hingga untuk estimasi mental cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaproksimasi i dari d (dan sebaliknya) menggunakan dua atau tiga suku pertama deret.</p>
  <h4>Poin bahasan</h4><p>Deret d = i - i^2 + i^3 - ... dan i = d + d^2 + d^3 + ...; syarat konvergensi mutlak (kurang dari 1); galat pemotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 0 kurang dari d kurang dari 1, i = d + d^2 + d^3 + ... merupakan deret geometri dengan rasio d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aproksimasi i ≈ d + d^2 untuk estimasi mental cepat pada d kecil. Rujukan: Vaaler &amp; Daniel (2009) §1.8; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 5%, deret 3 suku memberi i ≈ 0,05 + 0,0025 + 0,000125 = 5,2625%, hanya meleset 0,00066 poin persen dari nilai eksak 5,26316%. Latihan: estimasi d untuk i = 4% memakai 3 suku.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji konvergensi deret secara formal (milik cabang Calculus).</p>
  <h4>Keterkaitan</h4><p>Membantu verifikasi kewajaran jawaban sebelum menggunakan kalkulator.</p>
  <h4>Kesalahan umum</h4><p>Memakai deret dengan tanda positif semua untuk menghitung d dari i.</p>
  </details>
  <details>
  <summary><h3>D. Tabel referensi silang v, i, dan d</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hubungan langsung keenam pasangan konversi antar tiga variabel utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menyatakan salah satu variabel (i, d, atau v) dari variabel lain mana pun.</p>
  <h4>Poin bahasan</h4><p>Enam rumus: v(i), v(d), i(v), i(d), d(v), d(i); strategi memilih variabel jangkar tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga besaran saling terkait tunggal: v = 1 - d = 1/(1+i), d = 1 - v = i/(1+i), i = (1/v) - 1 = d/(1-d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun masalah dalam v terlebih dahulu bila kedua sisi persamaan memuat kombinasi i dan d. Rujukan: Kellison (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diketahui v = 0,925926, maka d = 1 - 0,925926 = 7,4074% dan i = (1/0,925926) - 1 = 8,0000%. Latihan: lengkapi tabel (i, d, v) untuk v = 0,90 dan v = 0,95.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup tiga parameter efektif tahunan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola yang nanti diperluas dengan menambahkan δ, i^{(m)}, dan d^{(m)} di Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung i = 1 - 1/v (tanda terbalik sehingga menghasilkan angka negatif).</p>
  </details>
  <details>
  <summary><h3>E. Penyelesaian persamaan campuran i dan d</h3></summary>
  <p><strong>Catatan:</strong> Melatih teknik substitusi agar persamaan yang memuat i dan d sekaligus dapat diselesaikan satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah seluruh suku ke dalam satu variabel (i, d, atau v) untuk menemukan nilai parameter yang hilang.</p>
  <h4>Poin bahasan</h4><p>Strategi eliminasi variabel; studi kasus persamaan kuadrat dalam d atau v; pemeriksaan akar finansial yang masuk akal.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan campuran f(i, d) = 0 disederhanakan lewat substitusi i = (1-v)/v dan d = 1 - v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Ubah semua ke v; (2) Kalikan untuk menghilangkan penyebut; (3) Selesaikan akar positif dengan v antara 0 dan 1; (4) Konversi balik ke i atau d. Rujukan: Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 2i + 3d = 0,46, substitusi i = d/(1-d) menghasilkan 2d + 3d(1-d) = 0,46(1-d), yaitu 3d^2 - 5,46d + 0,46 = 0. Akar valid adalah d = 0,088558 (8,8558%), memberi i = 9,7163%. Cek: 2(0,097163) + 3(0,088558) = 0,46. Latihan: selesaikan i + d = 0,15.</p>
  <h4>Batas Cakupan</h4><p>Persamaan polynomial derajat tinggi diselesaikan secara numerik di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan identitas Bab 2 sebelum masuk ke pemajemukan multiperiode di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerima akar persamaan kuadrat yang menghasilkan d lebih besar dari 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Akumulasi dan Diskonto pada Tingkat Diskon Efektif Konstan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas diskon efektif dari satu tahun ke horizon t tahun (bulat maupun pecahan) dengan fungsi akumulasi (1 - d)^{-t}.</p>
  <details>
  <summary><h3>A. Fungsi akumulasi a(t) = (1 - d)^{-t} dan faktor diskonto (1 - d)^t</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk eksponensial pertumbuhan uang jika dinyatakan lewat d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai akhir dan nilai sekarang multiperiode langsung dari d.</p>
  <h4>Poin bahasan</h4><p>Rekursi saldo mundur dari t ke 0; fungsi akumulasi a(t) = (1 - d)^{-t}; kesetaraan dengan (1 + i)^t dan v^t.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tingkat diskon efektif konstan d: PV = FV·(1 - d)^t dan FV = PV·(1 - d)^{-t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi v = 1 - d ke PV = FV·v^t memberi PV = FV·(1 - d)^t. Rujukan: Kellison (2009) §1.7; Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai Rp100.000.000 yang jatuh tempo 4 tahun lagi pada d = 6% bernilai sekarang 100.000.000 × (0,94)^4 = Rp78.074.896. Sebaliknya, Rp10.000.000 hari ini tumbuh menjadi 10.000.000 × (0,94)^{-4} = Rp12.808.214. Latihan: hitung PV dan FV untuk t = 3 tahun pada d = 7%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus kas periodik/anuitas (milik Buku 06-08).</p>
  <h4>Keterkaitan</h4><p>Menjadi padanan langsung fungsi akumulasi bunga majemuk Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda eksponen sehingga menulis FV = PV·(1 - d)^t.</p>
  </details>
  <details>
  <summary><h3>B. Mencari lama waktu t dari data nilai awal, akhir, dan d</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan logaritma untuk memecahkan durasi investasi pada model diskon majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu t secara tepat dengan logaritma natural.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari FV/PV = (1 - d)^{-t}; pembuktian mengapa ln(1 - d) bernilai negatif sehingga hasil t tetap positif.</p>
  <h4>Definisi &amp; notasi</h4><p>t = ln(PV / FV) / ln(1 - d) = -ln(FV / PV) / ln(1 - d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil logaritma natural kedua sisi dari PV/FV = (1 - d)^t. Rujukan: Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Berapa lama uang Rp50.000.000 berlipat ganda menjadi Rp100.000.000 pada d = 8%? t = ln(0,5) / ln(0,92) = (-0,693147) / (-0,083382) = 8,3129 tahun. Latihan: hitung waktu agar uang tumbuh 50% pada d = 5%.</p>
  <h4>Batas Cakupan</h4><p>Solusi kasus bunga majemuk i dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk menentukan tenor minimum instrumen diskonto.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda minus sehingga mendapatkan nilai t negatif.</p>
  </details>
  <details>
  <summary><h3>C. Mencari tingkat diskon efektif d dari FV, PV, dan t</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan parameter d dengan akar pangkat t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tingkat diskon efektif implisit suatu investasi multiperiode.</p>
  <h4>Poin bahasan</h4><p>Penurunan d = 1 - (PV/FV)^{1/t}; interpretasi sebagai rata-rata geometrik pemotongan nilai per tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>d = 1 - (PV / FV)^{1/t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik akar pangkat t dari kedua sisi persamaan (1 - d)^t = PV/FV. Rujukan: Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Investasi Rp75.000.000 menghasilkan Rp100.000.000 dalam 5 tahun. Maka d = 1 - (0,75)^{1/5} = 1 - 0,944088 = 5,5912% per tahun. Latihan: cari d jika Rp60.000.000 menjadi Rp90.000.000 dalam 4 tahun.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu pasang arus kas tunggal.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke instrumen pasar uang di Bab 4 dan persamaan multi-arus kas di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung d = (FV/PV)^{1/t} - 1 (itu rumus tingkat bunga i, bukan d).</p>
  </details>
  <details>
  <summary><h3>D. Waktu pecahan: perbandingan diskon teoretis vs diskon sederhana praktis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan hasil ketika t = n + f memiliki sisa pecahan f di antara 0 dan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan nilai sekarang menggunakan (1 - d)^{n+f} terhadap pendekatan praktis (1 - d)^n · (1 - f·d).</p>
  <h4>Poin bahasan</h4><p>Model teoretis vs pendekatan praktis; bukti bahwa untuk 0 kurang dari f kurang dari 1 selalu berlaku (1 - d)^f lebih besar dari 1 - f·d.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada waktu pecahan: PV_teoretis = FV·(1 - d)^{n+f}; PV_praktis = FV·(1 - d)^n · (1 - f·d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketaksamaan Bernoulli untuk pangkat pecahan f di antara 0 dan 1. Rujukan: Kellison (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk FV = Rp100.000.000, d = 8%, t = 2,5 tahun: PV_teoretis = 100.000.000 × (0,92)^{2,5} = Rp81.183.836; PV_praktis = 100.000.000 × (0,92)^2 × (1 - 0,04) = Rp81.254.400. Latihan: hitung selisih keduanya pada d = 10%, t = 1,25 tahun.</p>
  <h4>Batas Cakupan</h4><p>Konvensi jumlah hari ACT/360 dibahas rinci di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan perbandingan metode praktis dan teoretis bunga majemuk di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode praktis diskon selalu lebih kecil daripada metode teoretis.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan kurva diskonto majemuk (1 - d)^t vs diskonto sederhana 1 - d·t</h3></summary>
  <p><strong>Catatan:</strong> Melihat kapan diskonto majemuk menghasilkan nilai sekarang lebih besar atau lebih kecil dari diskonto sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis grafik dan batas kelayakan (1 - d)^t dibandingkan 1 - d·t.</p>
  <h4>Poin bahasan</h4><p>Titik potong di t = 0 dan t = 1; analisis kekonveksan (1 - d)^t; kasus kegagalan diskonto sederhana saat d·t ≥ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ_d(t) = (1 - d)^t - (1 - d·t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi Δ_d(t): negatif untuk 0 kurang dari t kurang dari 1, nol pada t = 0 dan t = 1, serta positif untuk t lebih dari 1. Rujukan: Kellison (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 10%: pada t = 0,5 tahun, (0,9)^0,5 = 0,948683 kurang dari 1 - 0,05 = 0,95. Pada t = 3 tahun, (0,9)^3 = 0,729 lebih besar dari 1 - 0,30 = 0,70. Latihan: tentukan nilai t saat 1 - d·t = 0 untuk d = 12,5%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi matematis diskonto.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan kurva bunga majemuk dan sederhana di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pola tanda selisih pada diskonto dengan pola tanda selisih pada akumulasi bunga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Diskon Tunai, Wesel, dan Instrumen Pasar Uang Jangka Pendek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan konsep diskon dengan praktik pasar uang nyata seperti Treasury Bills (T-Bills), wesel bayar (promissory notes), dan diskon tunai perdagangan.</p>
  <details>
  <summary><h3>A. Beda tingkat diskon bank (bank discount rate) dan tingkat bunga efektif</h3></summary>
  <p><strong>Catatan:</strong> Memahami kuotasi standar pasar uang (bank discount basis) yang berbasis 360 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung harga beli T-Bill dan mengonversinya menjadi imbal hasil efektif tahunan.</p>
  <h4>Poin bahasan</h4><p>Konvensi hari ACT/360; harga beli P = F·(1 - d_bank·t/360); perbandingan dengan yield tahunan berbasis 365 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskon bank (d_bank): P = F·[1 - d_bank · (t/360)], di mana F nilai nominal jatuh tempo dan t jumlah hari tersisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung P; (2) Hitung rasio pengembalian F/P; (3) Tahunkan dengan eksponen 365/t untuk memperoleh i efektif. Rujukan: Broverman (2017) §1.4; Kellison (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>T-Bill 91 hari bernilai nominal Rp100.000.000 dikutip pada bank discount 6%. Harga beli P = 100.000.000 × (1 - 0,06 × 91/360) = Rp98.483.333. Imbal hasil efektif tahunan adalah (100.000.000/98.483.333)^{365/91} - 1 = 6,3217%. Latihan: hitung P dan i efektif untuk T-Bill 182 hari dengan d_bank = 5,4%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pajak kupon atau aturan lelang spesifik bank sentral.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 1 dan Bab 3 pada instrumen keuangan riil.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kuotasi bank discount 6% langsung sebagai imbal hasil efektif 6%.</p>
  </details>
  <details>
  <summary><h3>B. Imbal hasil setara obligasi (bond equivalent yield / investment yield)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konversi dari bank discount yield ke kuotasi standar pasar obligasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tingkat bunga tahunan sederhana berbasis 365 hari dari harga T-Bill.</p>
  <h4>Poin bahasan</h4><p>Definisi bond equivalent yield (BEY) untuk tenor ≤ 182 hari; rumus langsung dari d_bank; perbedaan BEY dengan i efektif majemuk.</p>
  <h4>Definisi &amp; notasi</h4><p>BEY = [(F - P) / P] × (365 / t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi P = F·(1 - d_bank·t/360) untuk memperoleh hubungan langsung BEY dan d_bank. Rujukan: Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan T-Bill 91 hari, d_bank = 6%, P = Rp98.483.333: BEY = (1.516.667 / 98.483.333) × (365 / 91) = 6,1770%. Perhatikan urutan: d_bank (6,00%) kurang dari BEY (6,18%) kurang dari i efektif (6,33%). Latihan: hitung BEY untuk T-Bill 120 hari pada d_bank = 5%.</p>
  <h4>Batas Cakupan</h4><p>Rumus BEY untuk tenor di atas 182 hari (dengan penyesuaian semi-tahunan) dibahas pada cabang obligasi.</p>
  <h4>Keterkaitan</h4><p>Membantu membandingkan instrumen pasar uang dengan deposito berjangka.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagi 360 pada rumus BEY sehingga angkanya menjadi lebih kecil.</p>
  </details>
  <details>
  <summary><h3>C. Diskon tunai perdagangan (trade cash discount, syarat 2/10 net 30)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi biaya implisit jika perusahaan melewatkan potongan pembayaran cepat faktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya bunga tahunan implisit dari faktur dengan syarat diskon tunai.</p>
  <h4>Poin bahasan</h4><p>Struktur termin a/b net c; jangka waktu pembiayaan tambahan (c - b) hari; konversi diskon faktur ke i efektif tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat a/b net c berarti diskon sebesar a% jika dibayar dalam b hari, atau bayar penuh pada hari ke-c.</p>
  <h4>Rumus &amp; prosedur</h4><p>i efektif tahunan = [1 / (1 - a)]^{365 / (c - b)} - 1. Rujukan: Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Faktur Rp50.000.000 bersyarat 2/10 net 30. Melewatkan diskon berarti membayar bunga Rp1.000.000 untuk meminjam Rp49.000.000 selama 20 hari. Maka i efektif = (50/49)^{365/20} - 1 = 44,59%. Latihan: hitung biaya tahunan efektif untuk syarat 1/15 net 45.</p>
  <h4>Batas Cakupan</h4><p>Analisis modal kerja dan manajemen utang dagang menyeluruh dibahas pada cabang keuangan korporasi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan betapa mahalnya mengabaikan diskon tunai kecil dalam horizon pendek.</p>
  <h4>Kesalahan umum</h4><p>Menulis eksponen 365/30 alih-alih 365/(30-10) = 365/20.</p>
  </details>
  <details>
  <summary><h3>D. Pendiskontoan wesel bayar sebelum jatuh tempo</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hasil bersih (proceeds) saat bank membeli wesel berbunga atau tanpa bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal dua tahap: hitung nilai jatuh tempo wesel, lalu diskontokan ke tanggal penjualan.</p>
  <h4>Poin bahasan</h4><p>Wesel tanpa bunga vs wesel berbunga sederhana; tanggal jatuh tempo dan sisa hari; potongan diskon oleh bank.</p>
  <h4>Definisi &amp; notasi</h4><p>Proceeds = MV × (1 - d_bank × sisa_hari / 360), dengan MV nilai jatuh tempo wesel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tentukan nilai jatuh tempo MV; (2) Hitung sisa hari sampai jatuh tempo; (3) Terapkan rumus diskon bank. Rujukan: Kellison (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Wesel 90 hari nominal Rp40.000.000 berbunga sederhana 8% (ACT/360) memiliki MV = 40.000.000 × (1 + 0,08 × 90/360) = Rp40.800.000. Jika didiskontokan 30 hari sebelum jatuh tempo pada d_bank = 9%, proceeds = 40.800.000 × (1 - 0,09 × 30/360) = Rp40.494.000. Latihan: cari proceeds jika didiskontokan 45 hari sebelum jatuh tempo.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup wesel dengan pembayaran kupon berulang.</p>
  <h4>Keterkaitan</h4><p>Memadukan pengetahuan bunga sederhana (Buku 02) dan diskon (Buku 04).</p>
  <h4>Kesalahan umum</h4><p>Mendiskontokan nilai pokok awal Rp40.000.000 alih-alih nilai jatuh tempo MV Rp40.800.000.</p>
  </details>
  <details>
  <summary><h3>E. Nilai wajar dan selisih kuotasi pada transaksi commercial paper</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan diskon bank untuk memperkirakan selisih harga beli dan harga jual kembali instrumen pasar uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung imbal hasil holding period ketika surat berharga dijual sebelum jatuh tempo.</p>
  <h4>Poin bahasan</h4><p>Holding period return (HPR); risiko kenaikan tingkat diskon saat dijual lebih awal; konversi ke annualized yield.</p>
  <h4>Definisi &amp; notasi</h4><p>HPR = (P_jual - P_beli) / P_beli; i efektif = (P_jual / P_beli)^{365 / lama_pegang} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P_beli dari d_beli dan sisa tenor awal; hitung P_jual dari d_jual dan sisa tenor saat dijual. Rujukan: Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Commercial paper nominal Rp100.000.000 sisa 90 hari dibeli pada d = 6% (P_beli = Rp98.500.000). Setelah 30 hari dijual (sisa 60 hari) pada d = 5,5% (P_jual = Rp99.083.333). HPR 30 hari = 0,5922%, setara i efektif tahunan 7,45%. Latihan: hitung HPR jika saat dijual d naik menjadi 6,5%.</p>
  <h4>Batas Cakupan</h4><p>Konsep durasi dan konveksitas obligasi panjang dibahas pada cabang tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menutup diskusi pasar uang jangka pendek sebelum masuk ke diskon nominal d^{(m)}.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan d_bank saat dijual merugikan pemegang surat berharga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Tingkat Diskon Nominal Konversibel m-Kali per Tahun d^(m)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun konsep pemotongan diskon majemuk yang dilakukan m kali dalam setahun dengan notasi aktuaria standar d^{(m)}.</p>
  <details>
  <summary><h3>A. Definisi dan arti tingkat diskon nominal d^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa d^{(m)} adalah m kali tingkat diskon efektif per subperiode 1/m tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tingkat diskon nominal tahunan d^{(m)} dan tingkat diskon efektif subperiode d^{(m)}/m.</p>
  <h4>Poin bahasan</h4><p>Notasi d^{(m)}; tingkat subperiode = d^{(m)}/m; perbandingan langsung dengan i^{(m)} dari Buku 03.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d^{(m)} adalah tingkat diskon nominal tahunan yang dikonversi m kali per tahun, maka diskon efektif per 1/m tahun adalah d^{(m)}/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor diskonto untuk satu subperiode 1/m tahun adalah [1 - d^{(m)}/m]. Rujukan: Kellison (2009) §1.8; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Kuotasi d^{(4)} = 8% berarti pemotongan diskon 2% setiap triwulan (bukan 8% sekali setahun). Dalam satu triwulan, Rp100 jatuh tempo menjadi Rp98 hari ini. Latihan: sebutkan tingkat diskon efektif per bulan jika d^{(12)} = 9%.</p>
  <h4>Batas Cakupan</h4><p>Kasus batas m → ∞ (daya bunga δ) dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan bab tingkat bunga nominal i^{(m)} pada Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan d^{(4)} = 0,08 langsung sebagai diskon per triwulan alih-alih 0,02.</p>
  </details>
  <details>
  <summary><h3>B. Rumus kesetaraan antara d^{(m)} dan tingkat diskon efektif tahunan d</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan eksak satu tahun (1 - d) = (1 - d^{(m)}/m)^m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi bolak-balik antara d dan d^{(m)} untuk sembarang frekuensi m.</p>
  <h4>Poin bahasan</h4><p>Persamaan nilai satu tahun; rumus d(d^{(m)}) dan d^{(m)}(d); uji verifikasi dua arah.</p>
  <h4>Definisi &amp; notasi</h4><p>1 - d = [1 - d^{(m)} / m]^m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari persamaan satu tahun diperoleh d = 1 - (1 - d^{(m)}/m)^m dan d^{(m)} = m·[1 - (1 - d)^{1/m}]. Rujukan: Kellison (2009) §1.8; Vaaler &amp; Daniel (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika d^{(12)} = 6%, maka diskon efektif bulanan = 0,5%. Maka d = 1 - (0,995)^{12} = 5,8380%. Sebaliknya, jika d = 5,8377%, maka d^{(12)} = 12·[1 - (0,94162)^{1/12}] = 6,0000%. Latihan: cari d^{(4)} yang setara dengan d = 7%.</p>
  <h4>Batas Cakupan</h4><p>Konversi lintas i^{(p)} dan d^{(m)} dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian utama rantai ketaksamaan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus d = (1 + d^{(m)}/m)^m - 1 (terbalik tanda dan bentuk).</p>
  </details>
  <details>
  <summary><h3>C. Akumulasi dan diskonto multiperiode dengan d^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan d^{(m)} pada horizon t tahun (m·t subperiode).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV dan FV langsung dari tingkat diskon nominal d^{(m)} tanpa perlu mengonversi ke d dulu.</p>
  <h4>Poin bahasan</h4><p>Jumlah total periode konversi = m·t; PV = FV·[1 - d^{(m)}/m]^{m·t}; FV = PV·[1 - d^{(m)}/m]^{-m·t}.</p>
  <h4>Definisi &amp; notasi</h4><p>a(t) = [1 - d^{(m)} / m]^{-m·t}, v^t = [1 - d^{(m)} / m]^{m·t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan lama tahun t dengan frekuensi m untuk memperoleh total periode konversi. Rujukan: Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai sekarang dari Rp50.000.000 yang jatuh tempo 3 tahun lagi pada d^{(4)} = 8% adalah 50.000.000 × (1 - 0,02)^{12} = 50.000.000 × (0,98)^{12} = Rp39.235.836. Latihan: hitung FV dari Rp25.000.000 selama 2 tahun pada d^{(12)} = 6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus kas berulang per subperiode (milik Buku 06-08).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam soal persamaan nilai di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan t dengan m pada eksponen sehingga hanya memangkatkan t.</p>
  </details>
  <details>
  <summary><h3>D. Urutan monotonik d^{(m)} untuk satu nilai d efektif tetap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa d^{(m)} semakin besar ketika m bertambah untuk d yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi dan menjelaskan urutan d = d^{(1)} kurang dari d^{(2)} kurang dari d^{(4)} kurang dari d^{(12)}.</p>
  <h4>Poin bahasan</h4><p>Intuisi ekonomi: memotong diskon lebih sering pada laju nominal sama menghasilkan diskon efektif lebih kecil, sehingga d^{(m)} harus lebih besar untuk mengimbangi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk d positif tetap: d = d^{(1)} kurang dari d^{(2)} kurang dari d^{(4)} kurang dari d^{(12)} kurang dari d^{(365)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai d^{(m)} untuk m = 1, 2, 4, 12, 365 pada d = 6% tetap. Rujukan: Kellison (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 6% tetap: d^{(1)} = 6,0000%, d^{(2)} = 6,0928%, d^{(4)} = 6,1399%, d^{(12)} = 6,1716%, d^{(365)} = 6,1870%. Terlihat monoton naik mendekati δ = -ln(0,94) = 6,1875%. Latihan: hitung urutan serupa untuk d = 10%.</p>
  <h4>Batas Cakupan</h4><p>Batas tak hingga ke δ dibahas formal di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Berkebalikan arah dengan i^{(m)} yang justru menurun saat m bertambah.</p>
  <h4>Kesalahan umum</h4><p>Menyusun urutan d^{(12)} kurang dari d^{(4)} kurang dari d karena menyamakannya dengan perilaku i^{(m)}.</p>
  </details>
  <details>
  <summary><h3>E. Diskon nominal untuk periode konversi lebih dari satu tahun (m kurang dari 1)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus d^{(m)} pada kasus m = 1/2 (dua tahunan) atau m = 1/3 (tiga tahunan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus kesetaraan pada periode konversi multi-tahun.</p>
  <h4>Poin bahasan</h4><p>Substitusi m = 1/k; makna tingkat diskon per k tahun = k·d^{(1/k)}; uji nilai satu periode penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk konversi tiap k tahun (m = 1/k): 1 - d = (1 - k·d^{(1/k)})^{1/k}, sehingga (1 - d)^k = 1 - k·d^{(1/k)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tingkat efektif per k tahun terlebih dahulu, lalu bagi dengan k untuk memperoleh d^{(1/k)}. Rujukan: Vaaler &amp; Daniel (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika d = 5%, maka tingkat diskon efektif 2 tahunan adalah 1 - (0,95)^2 = 9,75%. Oleh karena itu d^{(1/2)} = 0,0975 / 2 = 4,875%. Cek: d^{(1/2)} kurang dari d = 5%. Latihan: hitung d^{(1/3)} yang setara dengan d = 6%.</p>
  <h4>Batas Cakupan</h4><p>Lebih sering muncul sebagai kasus khusus teoritis dan ujian profesi.</p>
  <h4>Keterkaitan</h4><p>Menggenapkan domain frekuensi m menjadi seluruh bilangan rasional positif.</p>
  <h4>Kesalahan umum</h4><p>Membagi 9,75% dengan 1/2 alih-alih mengalikannya dengan 1/2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Jembatan Kesetaraan antara i, i^(m), d, dan d^(m)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan empat keluarga tingkat diskret dalam satu persamaan jangkar sehingga konversi lintas jenis menjadi sistematis.</p>
  <details>
  <summary><h3>A. Persamaan jangkar universal kesetaraan satu tahun</h3></summary>
  <p><strong>Catatan:</strong> Menyusun seluruh empat besaran efektif dan nominal pada satu baris persamaan nilai satu tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menggunakan rantai kesetaraan (1+i) = (1+i^{(p)}/p)^p = (1-d)^{-1} = (1-d^{(m)}/m)^{-m}.</p>
  <h4>Poin bahasan</h4><p>Jembatan melalui (1+i) atau melalui v = 1/(1+i); pemilihan arah eksponen agar tidak terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>1 + i = [1 + i^{(p)}/p]^p = [1 - d]^{-1} = [1 - d^{(m)}/m]^{-m}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil ruas yang diketahui dan ruas yang dicari, lalu selesaikan satu variabel. Rujukan: Kellison (2009) §1.8; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari d^{(12)} yang setara dengan i^{(2)} = 10%. (1 - d^{(12)}/12)^{-12} = (1,05)^2, sehingga 1 - d^{(12)}/12 = (1,05)^{-1/6} = 0,991869, memberi d^{(12)} = 9,7185%. Latihan: cari i^{(4)} yang setara dengan d^{(2)} = 8%.</p>
  <h4>Batas Cakupan</h4><p>Suku e^δ ditambahkan pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Merupakan rumus kerja terpenting dalam seluruh Matematika Keuangan dasar.</p>
  <h4>Kesalahan umum</h4><p>Menulis eksponen positif m pada (1 - d^{(m)}/m) saat disamakan dengan (1 + i^{(p)}/p)^p.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan istimewa ketika frekuensi sama (m = p)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan konversi antara i^{(m)} dan d^{(m)} ketika keduanya memakai frekuensi m yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan memakai identitas i^{(m)} - d^{(m)} = i^{(m)}·d^{(m)} / m.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari (1 + i^{(m)}/m)(1 - d^{(m)}/m) = 1; kesamaan pola dengan i - d = i·d.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk frekuensi m yang sama: d^{(m)}/m = [i^{(m)}/m] / [1 + i^{(m)}/m], dan i^{(m)} - d^{(m)} = [i^{(m)}·d^{(m)}] / m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi persamaan oleh m untuk mengembalikan ke pasangan (i_sub, d_sub) per subperiode. Rujukan: Kellison (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika i^{(12)} = 9% (0,75% per bulan), maka d^{(12)}/12 = 0,0075/1,0075 = 0,00744417, sehingga d^{(12)} = 8,9330%. Cek: 0,09 - 0,089330 = 0,000670 = (0,09 × 0,089330)/12. Latihan: jika d^{(4)} = 6%, cari i^{(4)}.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku saat frekuensi kedua sisi persis sama (m = p).</p>
  <h4>Keterkaitan</h4><p>Memangkas jumlah langkah kalkulator pada soal anuitas nominal.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil kali i^{(m)}·d^{(m)} dengan m.</p>
  </details>
  <details>
  <summary><h3>C. Strategi dua langkah melalui tingkat jangkar v atau i</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan eksponen dengan selalu melewati jangkar tunggal i efektif atau v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi tingkat apa pun ke tingkat lain dengan alur dua langkah yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Pola: Sumber → (1+i) atau v → Target; penyimpanan presisi penuh di memori kalkulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menghindari kesalahan pembulatan antara, simpan nilai v atau (1+i) dalam memori kalkulator tanpa pembulatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung (1+i) dari sumber. Langkah 2: Hitung target dari (1+i). Rujukan: Vaaler &amp; Daniel (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari d^{(4)} = 7,6% ke i^{(12)}: Langkah 1, 1+i = (1 - 0,019)^{-4} = 1,079789. Langkah 2, i^{(12)} = 12·[(1,079789)^{1/12} - 1] = 7,6995%. Latihan: konversikan d^{(2)} = 8% ke i^{(365)}.</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna ketika menyelesaikan soal ujian di bawah tekanan waktu.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa untuk penambahan δ di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan i di Langkah 1 ke 2 desimal (mis. 8,0%) sehingga hasil Langkah 2 meleset puluhan basis poin.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan penawaran kontrak dengan kombinasi kuotasi i^{(p)} dan d^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mana yang lebih menguntungkan bagi peminjam maupun investor saat termin kuotasi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan pilihan terbaik secara objektif setelah menyamakan semua tawaran ke satu basis i efektif.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang investor (pilih i efektif terbesar) vs sudut pandang peminjam (pilih i efektif terkecil).</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan semua penawaran menggunakan satu tolok ukur seragam: i efektif tahunan (atau v satu tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan setiap tawaran ke i efektif, lalu urutkan sesuai posisi (investor vs peminjam). Rujukan: Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga opsi investasi: Bank A i^{(12)} = 6,00% (i = 6,1678%), Bank B d^{(4)} = 5,85% (i = 6,0703%), Bank C d = 5,80% (i = 6,1571%). Investor memilih Bank A karena i efektif tertinggi. Latihan: tentukan opsi terbaik bagi peminjam dari ketiga tawaran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya admin atau risiko gagal bayar penerbit.</p>
  <h4>Keterkaitan</h4><p>Aplikasi komparatif nyata dari Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih angka nominal terbesar tanpa mengonversi basis diskon ke bunga.</p>
  </details>
  <details>
  <summary><h3>E. Latihan terpadu konversi matriks 4 jenis tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menguji kelancaran menyusun tabel kesetaraan penuh lintas i, d, i^{(m)}, dan d^{(m)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi matriks konversi lengkap untuk satu jangkar suku bunga tanpa galat lebih dari 0,0001%.</p>
  <h4>Poin bahasan</h4><p>Format tabel 4 kolom utama (m, i^{(m)}, d^{(m)}, selisih); verifikasi dua arah bolak-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek kualitas matriks: setiap baris m harus mengembalikan angka (1 + i) yang identik hingga minimal 6 desimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan jangkar untuk mengisi kolom i^{(m)} dan d^{(m)}, lalu uji silang memakai identitas i^{(m)} - d^{(m)} = i^{(m)}·d^{(m)}/m. Rujukan: Vaaler &amp; Daniel (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk i = 8% tetap: m = 1 memberi i^{(1)} = 8,0000% dan d^{(1)} = 7,4074%; m = 2 memberi i^{(2)} = 7,8461% dan d^{(2)} = 7,5499%; m = 4 memberi i^{(4)} = 7,7706% dan d^{(4)} = 7,6225%; m = 12 memberi i^{(12)} = 7,7208% dan d^{(12)} = 7,6715%. Latihan: buat matriks serupa untuk i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Baris limit m → ∞ (δ) akan ditambahkan setelah Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi checkpoint penutup paruh pertama buku (diskon diskret).</p>
  <h4>Kesalahan umum</h4><p>Salah menyusun baris karena menggunakan rumus i^{(m)} pada kolom d^{(m)}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengantar Force of Interest (δ) dari Batas Pemajemukan Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan daya bunga (force of interest) sebagai batas ketika frekuensi pemajemukan m maupun frekuensi diskon m menuju tak hingga.</p>
  <details>
  <summary><h3>A. Limit pemajemukan bunga nominal (1 + i^{(m)}/m)^m menuju e^δ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi eksponensial e^δ dari pemajemukan yang semakin rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menjelaskan mengapa limit i^{(m)} saat m menuju tak hingga menghasilkan konstanta δ = ln(1 + i).</p>
  <h4>Poin bahasan</h4><p>Sifat limit e = lim (1 + 1/k)^k; substitusi k = m/δ; kesetaraan 1 + i = e^δ; arti finansial pemajemukan setiap detik tanpa jeda.</p>
  <h4>Definisi &amp; notasi</h4><p>δ = ln(1 + i) disebut daya bunga (force of interest) tahunan konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>lim_{m→∞} (1 + r/m)^m = e^r; disamakan dengan (1 + i) sehingga e^δ = 1 + i. Rujukan: Kellison (2009) §1.9; Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 8% tetap, pemajemukan m = 1 memberi 8,0000%, m = 12 memberi 8,3000%, m = 365 memberi 8,3278%, dan limit kontinu e^{0,08} - 1 = 8,3287%. Latihan: hitung nilai limit kontinu untuk r = 6%.</p>
  <h4>Batas Cakupan</h4><p>Bukti formal eksistensi limit e menjadi milik cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 Buku 03 dengan dunia bunga kontinu di Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mengira e^δ tumbuh menjadi tak hingga ketika m → ∞.</p>
  </details>
  <details>
  <summary><h3>B. Limit pemotongan diskon nominal (1 - d^{(m)}/m)^{-m} menuju e^δ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa diskon kontinu dan bunga kontinu bertemu di nilai δ yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesetaraan lim_{m→∞} d^{(m)} = δ = -ln(1 - d).</p>
  <h4>Poin bahasan</h4><p>Penurunan dari limit (1 - δ/m)^{-m} = e^δ; identitas ln(1 + i) = -ln(1 - d); simetri antara bunga di muka dan di belakang pada limit kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada limit kontinu, bunga dan diskon tidak lagi berbeda: δ = ln(1 + i) = -ln(1 - d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari 1 - d = e^{-δ} diperoleh δ = -ln(1 - d) dan d = 1 - e^{-δ}. Rujukan: Kellison (2009) §1.9; Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika d = 7,4074% (setara i = 8%), maka δ = -ln(1 - 0,074074) = -ln(0,925926) = 7,6961%. Nilai ini persis sama dengan ln(1,08) = 7,6961%. Latihan: verifikasi bahwa ln(1+i) = -ln(1-d) untuk i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk parameter konstan; kasus variabel dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi simpul utama rantai ketaksamaan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menulis δ = ln(1 - d) tanpa tanda minus di depan logaritma sehingga menghasilkan nilai negatif.</p>
  </details>
  <details>
  <summary><h3>C. Makna ekonomi dan fisik δ sebagai laju pertumbuhan relatif sesaat</h3></summary>
  <p><strong>Catatan:</strong> Memberi intuisi yang hidup tentang δ = A'(t) / A(t) sebagai kecepatan pertumbuhan modal relatif terhadap ukurannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan δ sebagai rasio turunan saldo terhadap saldo itu sendiri pada saat t.</p>
  <h4>Poin bahasan</h4><p>Analogi laju pertumbuhan populasi dan peluruhan radioaktif; satuan δ (per tahun); perbandingan dengan laju tahunan diskret.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara kalkulus, δ = a'(t) / a(t) = d/dt [ln a(t)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan turunan logaritmik untuk menguji apakah suatu model pertumbuhan memiliki δ konstan. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a(t) = e^{0,05t}, a'(t) = 0,05·e^{0,05t}, sehingga a'(t)/a(t) = 0,05 (konstan 5% per tahun). Jika saldo Rp100 juta, pada detik ini saldo bertambah dengan laju sesaat Rp5 juta per tahun. Latihan: hitung a'(t)/a(t) untuk a(t) = 1 + 0,05t.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi; fungsi variabel δ_t dieksplorasi penuh mulai Bab 10.</p>
  <h4>Keterkaitan</h4><p>Membuka pintu pemodelan kontinu pada obligasi dan derivatif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap δ = A'(t) saja tanpa dibagi oleh saldo saat ini A(t).</p>
  </details>
  <details>
  <summary><h3>D. Konversi dua arah antara δ, i, d, dan v</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran konversi antara dunia kontinu (δ) dan dunia diskret (i, d, v).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi satu variabel ke variabel lainnya dengan fungsi exp() dan ln().</p>
  <h4>Poin bahasan</h4><p>Tabel rumus: e^δ = 1+i, e^{-δ} = 1-d = v, δ = ln(1+i) = -ln(1-d) = -ln(v).</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci konversi kontinu-diskret: i = e^δ - 1, d = 1 - e^{-δ}, v = e^{-δ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tombol e^x dan ln pada kalkulator ilmiah dengan presisi minimal 6 desimal. Rujukan: Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ = 6%, maka i = e^{0,06} - 1 = 6,1837%, d = 1 - e^{-0,06} = 5,8235%, dan v = e^{-0,06} = 0,941765. Uji balik: ln(1,061837) = 0,060000. Latihan: cari i, d, dan v untuk δ = 9%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aproksimasi numerik fungsi eksponensial.</p>
  <h4>Keterkaitan</h4><p>Digunakan di seluruh sisa buku untuk menyamakan kuotasi.</p>
  <h4>Kesalahan umum</h4><p>Salah menekan exp() dan ln() sehingga menghasilkan angka ribuan atau negatif.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan antara δ dan rata-rata i serta d (pendekatan cepat)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa δ selalu terletak dekat dengan rata-rata aritmetika (i + d)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kewajaran nilai δ tanpa kalkulator lewat rata-rata i dan d.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor δ ≈ i - i^2/2 + i^3/3 dan δ ≈ d + d^2/2 + d^3/3; perbandingan dengan (i+d)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk suku bunga wajar, δ sangat dekat dengan (i + d)/2 (sedikit di bawahnya).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung (i+d)/2 sebagai uji cepat; δ harus selalu sedikit lebih besar dari d dan lebih kecil dari i. Rujukan: Kellison (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk i = 8% dan d = 7,4074%, rata-rata (i+d)/2 = 7,7037%, sedangkan δ eksak = 7,6961% (selisih hanya 0,76 basis poin!). Latihan: bandingkan δ eksak dengan (i+d)/2 pada i = 12%.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan cepat tidak menggantikan perhitungan eksak pada pelaporan keuangan.</p>
  <h4>Keterkaitan</h4><p>Memberi insting pemeriksaan kesalahan yang tajam saat ujian.</p>
  <h4>Kesalahan umum</h4><p>Menganggap δ persis sama dengan (i+d)/2 untuk semua tingkat suku bunga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Force of Interest Konstan dan Akumulasi Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan δ konstan untuk menggeser arus kas tunggal ke masa depan maupun masa lalu dalam horizon waktu kontinu.</p>
  <details>
  <summary><h3>A. Fungsi akumulasi a(t) = e^{δt} dan sifat aditivitas eksponen</h3></summary>
  <p><strong>Catatan:</strong> Memahami kemudahan aljabar perkalian e^{δt_1} · e^{δt_2} = e^{δ(t_1+t_2)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung FV dari PV menggunakan fungsi akumulasi kontinu untuk sembarang t ≥ 0.</p>
  <h4>Poin bahasan</h4><p>Sifat mulus dan terdiferensialkan; tidak ada lompatan periode pecahan; kesamaan langsung antara metode teoretis dan praktis pada bunga kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>FV = PV · e^{δt}, di mana δ dalam satuan per tahun dan t dalam tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satuan waktu δ dan t selaras (misalnya sama-sama tahunan). Rujukan: Vaaler &amp; Daniel (2009) §1.10; Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Deposit Rp25.000.000 ditempatkan selama 3,5 tahun pada δ = 6% per tahun. FV = 25.000.000 × e^{0,06 × 3,5} = 25.000.000 × e^{0,21} = Rp30.841.951. Latihan: hitung FV dari Rp15.000.000 selama 4 tahun 3 bulan pada δ = 5%.</p>
  <h4>Batas Cakupan</h4><p>Arus kas berkelanjutan (continuous annuities) dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi model standar pada penetapan harga opsi Black-Scholes dan obligasi kontinu.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan t dalam bulan sementara δ tahunan tanpa membagi t dengan 12.</p>
  </details>
  <details>
  <summary><h3>B. Diskonto kontinu PV = FV · e^{-δt} dan pergeseran ke tanggal sembarang</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan akumulasi dan diskonto dalam satu rumus pangkat e^{δ(t - s)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan arus kas tunggal dari waktu s ke waktu t pada daya bunga konstan δ.</p>
  <h4>Poin bahasan</h4><p>Faktor diskonto kontinu v^t = e^{-δt}; rumus pergeseran C·e^{δ(t-s)} untuk t lebih dari s maupun t kurang dari s.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai di waktu t dari arus kas C pada waktu s adalah C · e^{δ(t - s)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih (t - s): positif berarti maju (akumulasi), negatif berarti mundur (diskonto). Rujukan: Kellison (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran Rp80.000.000 di t = 5 pada δ = 7% bernilai di t = 2 sebesar 80.000.000 × e^{-0,07 × 3} = 80.000.000 × e^{-0,21} = Rp64.846.740. Latihan: geser Rp40.000.000 dari t = 3 ke t = 0 dan t = 6 pada δ = 8%.</p>
  <h4>Batas Cakupan</h4><p>Untuk δ berubah terhadap waktu, pergeseran memakai integral (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan persamaan nilai pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda eksponen ketika menarik pembayaran mundur.</p>
  </details>
  <details>
  <summary><h3>C. Mencari waktu penggandaan (Rule of 69.3) dan target saldo</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak t = ln(FV/PV)/δ dan aturan praktis 69,3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu yang diperlukan agar investasi mencapai kelipatan tertentu pada pemajemukan kontinu.</p>
  <h4>Poin bahasan</h4><p>Rumus t = ln(k)/δ untuk kelipatan k; asal-usul Rule of 69.3 (ln 2 ≈ 0,693147); perbandingan dengan Rule of 72.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu penggandaan uang pada δ konstan adalah t_2 = ln(2) / δ ≈ 0,693147 / δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi FV/PV = k ke FV = PV·e^{δt}, lalu ambil logaritma natural. Rujukan: Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada δ = 7%, waktu penggandaan eksak adalah 0,693147 / 0,07 = 9,9021 tahun. Jika menggunakan Rule of 69.3: 69,3 / 7 = 9,90 tahun. Latihan: hitung waktu agar uang berlipat tiga kali pada δ = 6%.</p>
  <h4>Batas Cakupan</h4><p>Rule of 69.3 khusus pemajemukan kontinu; untuk i tahunan digunakan Rule of 72 (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan kesederhanaan model kontinu untuk analisis mental cepat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 (log) alih-alih logaritma natural (ln).</p>
  </details>
  <details>
  <summary><h3>D. Mencari δ konstan implisit dari data PV, FV, dan t</h3></summary>
  <p><strong>Catatan:</strong> Menghitung log return tahunan (continuous compounding yield) dari pasangan harga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan δ = ln(FV/PV) / t sebagai ukuran return yang aditif terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>Definisi continuously compounded return; sifat aditivitas log return lintas subperiode; perbandingan dengan CAGR diskret.</p>
  <h4>Definisi &amp; notasi</h4><p>δ = [ln(FV / PV)] / t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi logaritma natural rasio nilai akhir terhadap awal dengan durasi tahun t. Rujukan: Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Saham tanpa dividen naik dari Rp1.000 menjadi Rp1.350 dalam 2,5 tahun. Log return tahunannya δ = ln(1,35) / 2,5 = 0,300105 / 2,5 = 12,0042%. Latihan: hitung δ implisit jika saldo tumbuh dari Rp50 juta menjadi Rp72 juta dalam 3 tahun.</p>
  <h4>Batas Cakupan</h4><p>Risiko volatilitas harga saham dibahas pada cabang statistika keuangan.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan imbal hasil logaritmik pada analisis portofolio kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Membagi ln(FV/PV) dengan t - 1 alih-alih t.</p>
  </details>
  <details>
  <summary><h3>E. Efek penambahan dana berkali-kali pada satu rekening kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menangani beberapa setoran dan penarikan terpisah dengan prinsip superposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung saldo akhir rekening kontinu dengan arus kas tidak seragam.</p>
  <h4>Poin bahasan</h4><p>Prinsip aditivitas nilai; pemindahan tiap setoran/penarikan secara mandiri ke tanggal akhir; penyusunan garis waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Saldo akhir di t_f = Σ C_j · e^{δ(t_f - s_j)} (setoran positif, penarikan negatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindahkan setiap arus kas C_j menggunakan jarak waktu (t_f - s_j) masing-masing. Rujukan: Kellison (2009) §2.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp10 juta di t = 0, setoran Rp15 juta di t = 1, penarikan Rp8 juta di t = 2 pada δ = 6%. Saldo di t = 3 adalah 10e^{0,18} + 15e^{0,12} - 8e^{0,06} = 11,9722 + 16,9125 - 8,4947 = Rp20,3900 juta. Latihan: hitung saldo jika ada tambahan setoran Rp5 juta di t = 2,5.</p>
  <h4>Batas Cakupan</h4><p>Jumlah arus kas masih terbatas (diskret); arus kas kontinu penuh dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju persamaan nilai di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan semua setoran di t = 0 sebelum dikalikan e^{δ·t_f}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rantai Ketaksamaan Lengkap: d ≤ d^(2) ≤ ... ≤ δ ≤ ... ≤ i^(2) ≤ i</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh parameter suku bunga dan diskon ke dalam satu garis urutan monoton yang menjadi kompas diagnostik kesalahan.</p>
  <details>
  <summary><h3>A. Bukti formal urutan d kurang dari d^{(m)} kurang dari δ kurang dari i^{(p)} kurang dari i</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ketaksamaan fundamental di antara semua tingkat konstan yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan mengingat arah ketaksamaan lengkap untuk semua m, p ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Bukti melalui turunan f(x) = x(a^{1/x} - 1) dan g(x) = x(1 - a^{-1/x}) terhadap x; evaluasi limit di x = 1 dan x → ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i positif tetap: d = d^{(1)} kurang dari d^{(2)} kurang dari d^{(4)} kurang dari d^{(12)} kurang dari δ kurang dari i^{(12)} kurang dari i^{(4)} kurang dari i^{(2)} kurang dari i^{(1)} = i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan δ sebagai titik tengah pemisah antara keluarga diskon (kiri) dan keluarga bunga (kanan). Rujukan: Kellison (2009) §1.9; Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 10% tetap: d = 9,0909%, d^{(2)} = 9,3075%, d^{(4)} = 9,4184%, d^{(12)} = 9,4933%, δ = 9,5310%, i^{(12)} = 9,5690%, i^{(4)} = 9,6455%, i^{(2)} = 9,7618%, i = 10,0000%. Latihan: susun tabel serupa untuk i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Jika i = 0, seluruh besaran bernilai nol (kesamaan).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi tercepat untuk setiap soal konversi di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Menaruh i^{(m)} di sebelah kiri δ atau d^{(m)} di sebelah kanan δ.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi selisih antara ujung kiri (d) dan ujung kanan (i)</h3></summary>
  <p><strong>Catatan:</strong> Melihat seberapa lebar rentang seluruh tingkat yang ekuivalen saat suku bunga naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lebar rentang i - d = i·d dan memprediksi kapan selisih antar frekuensi menjadi material.</p>
  <h4>Poin bahasan</h4><p>Lebar rentang pada i = 1%, 5%, 10%, 20%; perilaku kuadratik ~ i^2; implikasi pada pelaporan kuotasi perbankan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar maksimum rantai adalah i - d = i^2 / (1 + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai i^2/(1+i) untuk berbagai skala i guna menilai sensitivitas kuotasi. Rujukan: Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 2%, lebar rentang hanya 0,0392% (3,9 bps). Pada i = 10%, lebarnya 0,9091% (90,9 bps). Pada i = 20%, lebarnya melebar tajam menjadi 3,3333% (333 bps). Latihan: hitung lebar rentang i - d untuk i = 15%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur sebaran parameter konstan yang ekuivalen.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa suku bunga tinggi menuntut konversi eksak bukan aproksimasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan d^{(12)} dan i^{(12)} selalu diabaikan pada suku bunga 15%-20%.</p>
  </details>
  <details>
  <summary><h3>C. Diagnostik kesalahan konversi memakai kompas rantai ketaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan tanda atau rumus sebelum menuliskan jawaban akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kesalahan hitungan konversi hanya dengan mengecek posisi angka pada rantai.</p>
  <h4>Poin bahasan</h4><p>Tiga cek cepat: arah posisi terhadap δ, arah monoton m, dan simetri sekitar δ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika jawaban konversi melanggar urutan d kurang dari d^{(m)} kurang dari δ kurang dari i^{(p)} kurang dari i, maka dipastikan terjadi kesalahan hitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan angka input dan output terhadap rantai ketaksamaan setiap kali selesai menghitung. Rujukan: Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Seseorang mengonversi i^{(4)} = 8% menjadi d^{(12)} dan memperoleh 8,15%. Langsung terdeteksi salah karena seharusnya d^{(12)} kurang dari i^{(4)} (nilai benar: 7,8950%). Latihan: diagnosis kesalahan bila d^{(2)} = 6% dikonversi menjadi δ = 5,91%.</p>
  <h4>Batas Cakupan</h4><p>Uji kewajaran ini menangkap kesalahan arah, bukan kesalahan pembulatan kecil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi protokol cek dua arah A → B → A.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek kewajaran sehingga langsung menerima angka yang melanggar rantai.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan jangkar universal 5 ruas (menggabungkan semua tipe tingkat)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh rumus tingkat bunga dan diskon konstan ke dalam satu baris master.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghafal dan mengaplikasikan persamaan master 5 ruas tanpa ragu.</p>
  <h4>Poin bahasan</h4><p>Ruas: (1+i), (1+i^{(p)}/p)^p, e^δ, (1-d)^{-1}, (1-d^{(m)}/m)^{-m}.</p>
  <h4>Definisi &amp; notasi</h4><p>1 + i = [1 + i^{(p)}/p]^p = e^δ = [1 - d]^{-1} = [1 - d^{(m)}/m]^{-m}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih dua ruas yang relevan, samakan, lalu isolasi variabel target. Rujukan: Kellison (2009) §1.9; Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari d^{(4)} jika δ = 8%. Dari (1 - d^{(4)}/4)^{-4} = e^{0,08}, diperoleh 1 - d^{(4)}/4 = e^{-0,02} = 0,980199, sehingga d^{(4)} = 4(1 - 0,980199) = 7,9205%. Cek rantai: 7,9205% kurang dari δ = 8%. Latihan: cari i^{(12)} jika δ = 8%.</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya ketika semua suku merujuk pada tingkat konstan satu tahun.</p>
  <h4>Keterkaitan</h4><p>Merupakan puncak dari paruh teori tingkat konstan (Bab 1-9).</p>
  <h4>Kesalahan umum</h4><p>Menulis eksponen +0,02 alih-alih -0,02 saat menghitung d^{(4)} dari δ.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan kuotasi tingkat bunga dalam dokumen keuangan dan aktuaria</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pasar obligasi, bank, dan aktuaria mengutip tingkat yang berbeda untuk arus kas sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kuotasi bahasa pasar menjadi simbol matematis yang tepat.</p>
  <h4>Poin bahasan</h4><p>APR vs APY; nominal convertible semi-annually (obligasi); bank discount basis (T-Bills); continuous yield (derivatif); force of interest (aktuaria).</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci penerjemahan: kenali apakah kuotasi mengacu pada bunga akhir (i), bunga di muka (d), atau kontinu (δ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Identifikasi basis waktu; (2) Identifikasi tipe (bunga/diskon/kontinu); (3) Masukkan ke persamaan master 5 ruas. Rujukan: Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Obligasi AS berkuotasi yield 6% semiannual berarti i^{(2)} = 6% (i efektif = 6,09%, δ = 5,9118%). Sementara opsi berkuotasi r = 6% kontinu berarti δ = 6% (i efektif = 6,1837%). Latihan: terjemahkan kuotasi deposito 5,4% majemuk bulanan ke δ dan d^{(4)}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi pengungkapan bunga lokal secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca beralih dari δ konstan (Bab 1-9) ke δ variabel (Bab 10-15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap istilah yield atau rate selalu bermakna i efektif tahunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Force of Interest Variabel δ_t sebagai Laju Pertumbuhan Sesaat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka bagian kedua buku: ketika suku bunga berubah terus-menerus terhadap waktu t sehingga dimodelkan oleh fungsi δ_t.</p>
  <details>
  <summary><h3>A. Definisi formal δ_t = A'(t)/A(t) = a'(t)/a(t)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas definisi δ dari konstanta menjadi fungsi waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fungsi daya bunga δ_t jika diberikan fungsi akumulasi a(t) yang terdiferensialkan.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari laju relatif ΔA/(A·Δt) saat Δt → 0; sifat independensi terhadap modal awal K; bentuk turunan logaritmik d/dt[ln a(t)].</p>
  <h4>Definisi &amp; notasi</h4><p>δ_t = A'(t) / A(t) = a'(t) / a(t) = d/dt [ln a(t)] untuk t ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan a(t) terhadap t, lalu bagi hasilnya dengan a(t) itu sendiri (atau turunkan langsung ln a(t)). Rujukan: Kellison (2009) §1.10; Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a(t) = 1 + 0,04t^2, a'(t) = 0,08t, sehingga δ_t = 0,08t / (1 + 0,04t^2). Di t = 2, δ_2 = 0,16 / 1,16 = 13,7931%. Latihan: cari δ_t untuk a(t) = (1 + 0,05t)^2.</p>
  <h4>Batas Cakupan</h4><p>Teori eksistensi turunan formal menjadi milik cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Menjadi konsep dasar Bab 11 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagi a(t) dan mengira δ_t = a'(t).</p>
  </details>
  <details>
  <summary><h3>B. Force of interest untuk bunga sederhana: mengapa δ_t terus menurun</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil δ_t untuk fungsi akumulasi linear a(t) = 1 + i·t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menjelaskan fenomena penurunan laju efektif bunga sederhana seiring waktu.</p>
  <h4>Poin bahasan</h4><p>Hitung δ_t = i / (1 + i·t); grafik hiperbolik menurun terhadap t; interpretasi mengapa bunga sederhana makin tidak menarik dalam jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bunga sederhana a(t) = 1 + i·t, berlaku δ_t = i / (1 + i·t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi turunan a'(t) = i, lalu bagi dengan saldo a(t) = 1 + i·t. Rujukan: Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bunga sederhana i = 10%, pada t = 0: δ_0 = 10%; pada t = 5: δ_5 = 0,10/1,5 = 6,67%; pada t = 10: δ_10 = 0,10/2,0 = 5%. Latihan: hitung nilai t ketika δ_t bunga sederhana 8% turun menjadi setengahnya (4%).</p>
  <h4>Batas Cakupan</h4><p>Detail hukum bunga sederhana dibahas di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Memberi alasan matematis tegas mengapa investasi jangka panjang memakai bunga majemuk.</p>
  <h4>Kesalahan umum</h4><p>Mengira bunga sederhana memiliki δ_t konstan sama dengan i.</p>
  </details>
  <details>
  <summary><h3>C. Force of interest untuk bunga majemuk konstan dan diskon sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan profil δ_t dari tiga model klasik: sederhana, majemuk, dan diskon sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan δ_t untuk a(t) = (1+i)^t dan a(t) = (1 - d·t)^{-1}.</p>
  <h4>Poin bahasan</h4><p>Majemuk: δ_t = ln(1+i) (konstan); Diskon sederhana: δ_t = d / (1 - d·t) (meningkat tajam mendekati asimtot t = 1/d).</p>
  <h4>Definisi &amp; notasi</h4><p>Diskon sederhana memiliki a(t) = (1 - d·t)^{-1} sehingga δ_t = d / (1 - d·t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan ln a(t) untuk masing-masing model dan bandingkan monotonisitasnya. Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diskon sederhana d = 10%: δ_0 = 10%, δ_5 = 0,10/0,5 = 20%, δ_9 = 0,10/0,1 = 100%. Daya bunga meledak saat t mendekati 10 tahun. Latihan: buktikan secara aljabar bahwa δ_t untuk a(t) = (1-d)^{-t} adalah konstan -ln(1-d).</p>
  <h4>Batas Cakupan</h4><p>Diskon sederhana tidak dipakai untuk tenor panjang karena singularitas di t = 1/d.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan δ_t sebagai alat diagnostik perilaku kurva akumulasi.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda rantai saat menurunkan ln(1 - d·t)^{-1} sehingga memperoleh δ_t negatif.</p>
  </details>
  <details>
  <summary><h3>D. Syarat fungsi δ_t yang sah secara finansial</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kriteria matematis agar suatu fungsi δ_t dapat membentuk model pertumbuhan uang yang masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa validitas domain, kontinuitas potongan, dan tanda dari fungsi δ_t.</p>
  <h4>Poin bahasan</h4><p>Syarat δ_t ≥ 0 (untuk akumulasi non-menurun); terintegralkan (piecewise continuous) pada [0, t]; kasus teoretis δ_t negatif sementara (deflasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi δ_t terintegralkan secara Riemann pada setiap interval tertutup [0, T] menjamin a(t) terdefinisi dan kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah ada singularitas/pembagian dengan nol di interval evaluasi [t_1, t_2]. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi δ_t = 0,04 / (1 - 0,2t) valid di [0, 4] tetapi memiliki singularitas di t = 5 sehingga tidak boleh digunakan untuk horizon melampaui t = 5. Latihan: periksa apakah δ_t = 0,02t + 0,03 selalu non-negatif untuk t ≥ 0.</p>
  <h4>Batas Cakupan</h4><p>Pendalaman teori integral Riemann/Lebesgue menjadi milik cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Mencegah jebakan integral tak wajar pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan fungsi δ_t melewati titik asimtot vertikalnya.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan δ_t sebagai fungsi waktu vs tingkat yang bergantung pada tanggal setoran</h3></summary>
  <p><strong>Catatan:</strong> Membedakan model dana bersama (investment year/new money) dan model portofolio (portfolio rate).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan fungsi akumulasi ditulis a(t) vs a(s, t) dua variabel.</p>
  <h4>Poin bahasan</h4><p>Model satu variabel a(t) (semua uang ikut laju pasar hari ini); model dua variabel a(s, t) (tergantung tanggal masuk s).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika berlaku hanya δ_t satu variabel, maka faktor akumulasi dari s ke t memenuhi a(s, t) = a(t) / a(s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan konteks soal menyatakan apakah δ_t hanya bergantung pada waktu kalender t atau usia investasi (t - s). Rujukan: Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika setoran baru selalu mendapat δ(r) = 0,02r (usia investasi r = t - s), maka setoran di s = 2 yang disimpan sampai t = 5 memakai integral 0 sampai 3, bukan 2 sampai 5! Latihan: bedakan integral untuk usia investasi r vs waktu kalender t pada [2, 5].</p>
  <h4>Batas Cakupan</h4><p>Tabel investment year method lengkap untuk asuransi jiwa dibahas pada cabang aktuaria lanjut.</p>
  <h4>Keterkaitan</h4><p>Kesalahan paling umum pada soal δ_t berasal dari bingung membedakan waktu kalender t dan durasi t - s.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas integral [s, t] padahal soal menyatakan fungsi δ bergantung pada waktu sejak penyetoran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Fungsi Akumulasi dari Integral δ_t (Eksponensial Integral)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik proses Bab 10: menemukan kembali fungsi akumulasi a(t) dan faktor pertumbuhan ketika fungsi δ_t yang diberikan.</p>
  <details>
  <summary><h3>A. Penurunan rumus a(t) = exp(∫_0^t δ_r dr)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi persamaan diferensial a'(t)/a(t) = δ_t dengan syarat awal a(0) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan mengaplikasikan rumus eksponensial integral untuk menemukan a(t).</p>
  <h4>Poin bahasan</h4><p>Integrasi kedua sisi dari 0 hingga t; substitusi syarat awal ln a(0) = ln 1 = 0; eksponensialisasi kedua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>a(t) = exp( ∫_0^t δ_r dr ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung antiturunan F(r) dari δ_r; (2) Evaluasi F(t) - F(0); (3) Hitung e^{F(t) - F(0)}. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ_t = 0,04 + 0,01t, maka ∫_0^t (0,04 + 0,01r) dr = 0,04t + 0,005t^2. Jadi a(t) = e^{0,04t + 0,005t^2}. Pada t = 4, a(4) = e^{0,16 + 0,08} = e^{0,24} = 1,271249. Latihan: cari a(t) untuk δ_t = 0,03 + 0,02t.</p>
  <h4>Batas Cakupan</h4><p>Teknik integrasi lanjut (pecahan parsial, substitusi trigonometri) milik cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Rumus inti untuk Bab 12 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengeksponensialkan hasil integral sehingga menulis a(t) = ∫_0^t δ_r dr.</p>
  </details>
  <details>
  <summary><h3>B. Faktor akumulasi antara dua tanggal sembarang: A(t)/A(s) = exp(∫_s^t δ_r dr)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pertumbuhan investasi yang masuk di t = s (bukan t = 0) dan berakhir di t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan batas integral [s, t] secara akurat tanpa kembali menghitung dari 0.</p>
  <h4>Poin bahasan</h4><p>Bukti dari a(t)/a(s) = exp(∫_0^t - ∫_0^s) = exp(∫_s^t); sifat transitivitas perkalian faktor antar subinterval.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai akhir di t untuk setoran K di s (s ≤ t) adalah A(t) = K · exp( ∫_s^t δ_r dr ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan δ_r hanya pada rentang di mana uang berada di dalam rekening, yaitu dari s ke t. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ_t = 0,04 + 0,01t, uang Rp10.000.000 disetor di s = 2 dan ditarik di t = 5. Integral = [0,04r + 0,005r^2]_2^5 = (0,20+0,125) - (0,08+0,02) = 0,225. Maka A(5) = 10.000.000 × e^{0,225} = Rp12.523.227. Latihan: hitung pertumbuhan Rp20.000.000 dari s = 1 ke t = 4.</p>
  <h4>Batas Cakupan</h4><p>Untuk arus kas mundur (diskonto), dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk menjumlahkan banyak setoran pada waktu berbeda.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas integral [0, t - s] padahal δ_r bergantung pada waktu kalender r.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali bentuk δ_t yang menghasilkan fungsi rasional/polinomial sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pola δ_t = f'(t)/f(t) yang eksponensial integralnya langsung menyederhanakan e^{ln(...)} menjadi bentuk aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan exp(∫ k/(a+bt) dt) tanpa kalkulator eksponensial rumit.</p>
  <h4>Poin bahasan</h4><p>Pola integral ∫ u'(r)/u(r) dr = ln|u(r)|; penyederhanaan e^{ln(u(t)/u(s))} = u(t)/u(s).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika δ_t = f'(t) / f(t) dengan f(t) positif, maka a(t) = f(t) / f(0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah pembilang merupakan kelipatan turunan penyebut sebelum mengintegralkan. Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ_t = 2t / (1 + t^2), karena turunan (1+t^2) adalah 2t, integral 0 sampai t adalah ln(1+t^2). Maka a(t) = e^{ln(1+t^2)} = 1 + t^2. Pada t = 3, a(3) = 10! Latihan: cari a(t) jika δ_t = 0,05 / (1 + 0,05t).</p>
  <h4>Batas Cakupan</h4><p>Sangat sering muncul sebagai trik elegan dalam soal ujian aktuaria FM.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke fungsi akumulasi bunga sederhana pada Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil dengan f(0) ketika f(0) tidak sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah bunga yang diperoleh dalam interval [s, t] lewat integral</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nominal bunga I = A(t) - A(s) maupun bentuk integral I = ∫_s^t A(r)·δ_r dr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bunga nominal menggunakan kedua pendekatan ekuivalen tersebut.</p>
  <h4>Poin bahasan</h4><p>Teorema Dasar Kalkulus: A'(r) = A(r)·δ_r; interpretasi bunga total sebagai luas di bawah kurva A(r)·δ_r.</p>
  <h4>Definisi &amp; notasi</h4><p>I_{[s,t]} = A(t) - A(s) = ∫_s^t A(r) · δ_r dr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih cara termudah: biasanya selisih A(t) - A(s) lebih cepat, tetapi bentuk integral berguna saat A(r)·δ_r diberikan langsung. Rujukan: Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika A(t) = 100(1 + 0,05t^2), maka bunga antara t = 1 dan t = 3 adalah A(3) - A(1) = 145 - 105 = Rp40. Sama dengan ∫_1^3 100(1+0,05r^2)·[0,1r/(1+0,05r^2)] dr = ∫_1^3 10r dr = 5(9-1) = Rp40. Latihan: hitung bunga dari t = 0 ke t = 2 untuk A(t) = 500·e^{0,04t}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus kas masuk/keluar di tengah interval [s, t].</p>
  <h4>Keterkaitan</h4><p>Dasar bagi pemodelan pembayaran dividen dan bunga kontinu di Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan δ_r saja tanpa mengalikannya dengan saldo A(r) saat mencari bunga nominal.</p>
  </details>
  <details>
  <summary><h3>E. Daya bunga rata-rata (average force of interest) pada interval [s, t]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung satu konstanta δ̄ yang memberi hasil akumulasi sama persis dengan δ_t variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rata-rata daya bunga δ̄ = [1/(t-s)] ∫_s^t δ_r dr.</p>
  <h4>Poin bahasan</h4><p>Definisi rata-rata integral; kesetaraan a(t)/a(s) = e^{δ̄(t-s)}; konversi ke tingkat bunga efektif rata-rata tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>δ̄_{[s,t]} = [ 1 / (t - s) ] · ∫_s^t δ_r dr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total integral pada [s, t], lalu bagi dengan panjang interval (t - s). Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ_t = 0,04 + 0,01t pada [2, 5] (panjang 3 tahun), total integral = 0,225. Maka δ̄ = 0,225 / 3 = 7,5% per tahun. Setara dengan i efektif rata-rata e^{0,075} - 1 = 7,7884%. Latihan: hitung δ̄ pada [0, 4] untuk δ_t = 0,03 + 0,02t.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari rata-rata geometrik tingkat diskret sederhana jika interval tidak seragam.</p>
  <h4>Keterkaitan</h4><p>Konsep kembar dengan zero-coupon forward yield pada struktur jangka suku bunga.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata nilai δ_s dan δ_t saja (yang hanya benar bila δ_t berbentuk linear).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Faktor Diskonto dan Pergeseran Arus Kas dengan δ_t</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan teknik menarik uang dari masa depan ke masa kini (atau tanggal pembanding mana pun) ketika daya bunga berubah terhadap waktu.</p>
  <details>
  <summary><h3>A. Fungsi diskonto v(t) = 1/a(t) = exp(-∫_0^t δ_r dr)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus nilai sekarang Rp1 yang jatuh tempo di waktu t pada daya bunga variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor diskonto v(t) dari sembarang fungsi δ_t terintegralkan.</p>
  <h4>Poin bahasan</h4><p>Definisi v(t) = 1/a(t); tanda minus di depan integral; verifikasi v(0) = 1 dan v(t) monoton turun untuk δ_t positif.</p>
  <h4>Definisi &amp; notasi</h4><p>v(t) = 1 / a(t) = exp( -∫_0^t δ_r dr ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total integral akumulasi pada [0, t], lalu beri tanda minus sebelum eksponensialisasi. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ_t = 0,05 + 0,004t^2, maka ∫_0^3 δ_r dr = 0,15 + 0,004(9) = 0,186. Jadi v(3) = e^{-0,186} = 0,830274. Nilai sekarang Rp100.000.000 di t = 3 adalah Rp83.027.361. Latihan: hitung v(2) dan PV dari Rp50.000.000 untuk δ_t = 0,04 + 0,01t.</p>
  <h4>Batas Cakupan</h4><p>Arus kas berkelanjutan didiskontokan di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan harga obligasi nol-kupon (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menghitung ∫_t^0 tanpa membalik tanda dengan konsisten.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran arus kas mundur dari t ke s (s kurang dari t)</h3></summary>
  <p><strong>Catatan:</strong> Menarik uang dari masa depan t ke tanggal tengah s (tidak harus t = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai di tanggal s dari pembayaran C yang jatuh tempo di t.</p>
  <h4>Poin bahasan</h4><p>Rumus C · exp(-∫_s^t δ_r dr) = C · a(s)/a(t); interpretasi ekonomi sebagai nilai saldo yang dibutuhkan di s.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai di waktu s dari C pada t (s ≤ t) = C · exp( -∫_s^t δ_r dr ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan δ_r dari tanggal tujuan s sampai tanggal asal t, lalu negasikan. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ_t = 0,04 + 0,01t, kewajiban Rp50.000.000 di t = 5 bernilai di t = 2 sebesar 50.000.000 × e^{-∫_2^5 (0,04+0,01r)dr} = 50.000.000 × e^{-0,225} = Rp39.925.811. Latihan: hitung nilainya di t = 3.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk arus kas tunggal.</p>
  <h4>Keterkaitan</h4><p>Dapat disusun berulang untuk banyak arus kas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor diskonto dari t = 5 ke t = 2 sama dengan v(5 - 2) = v(3).</p>
  </details>
  <details>
  <summary><h3>C. Nilai sekarang dari beberapa arus kas pada tanggal berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan nilai sekarang masing-masing arus kas dengan batas integralnya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun PV total untuk kumpulan arus kas {(C_j, t_j)} di bawah δ_t variabel.</p>
  <h4>Poin bahasan</h4><p>Prinsip aditivitas nilai sekarang; efisiensi menghitung antiturunan F(t) satu kali lalu mengevaluasinya di tiap t_j.</p>
  <h4>Definisi &amp; notasi</h4><p>PV = Σ C_j · exp( -∫_0^{t_j} δ_r dr ) = Σ C_j · v(t_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Cari antiturunan F(t) dengan F(0) = 0; (2) Evaluasi v(t_j) = e^{-F(t_j)} untuk tiap t_j; (3) Jumlahkan C_j · v(t_j). Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ_t = 0,02 + 0,02t, maka F(t) = 0,02t + 0,01t^2. Arus kas Rp10 juta di t = 1 dan Rp20 juta di t = 3 memberi PV = 10·e^{-0,03} + 20·e^{-0,15} = 9,7045 + 17,2142 = Rp26,9186 juta. Latihan: tambahkan arus kas Rp15 juta di t = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan rumus anuitas tertutup karena δ_t variabel.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk menentukan nilai tukar wajar kontrak pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi integral berbeda secara terpisah padahal cukup satu antiturunan F(t).</p>
  </details>
  <details>
  <summary><h3>D. Menentukan hubungan PV dengan FV di tanggal pembanding sembarang t_f</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan independensi tanggal pembanding (focal date) pada model δ_t variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa jika dua rangkaian arus kas ekuivalen di t = 0, maka keduanya juga ekuivalen di t_f mana pun.</p>
  <h4>Poin bahasan</h4><p>Bukti perkalian kedua sisi dengan a(t_f); implikasi praktis memilih focal date yang meminimalkan hitungan integral.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena a(t_f) positif untuk semua t_f, persamaan PV_A = PV_B ekuivalen dengan PV_A·a(t_f) = PV_B·a(t_f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tanggal pembanding di titik transisi atau di t = 0 agar integralnya paling sederhana. Rujukan: Kellison (2009) §2.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua utang bernilai sama di t = 0 (Rp26,9186 juta) dengan δ_t = 0,02 + 0,02t. Di t = 4 (a(4) = e^{0,24} = 1,271249), keduanya bernilai identik Rp34,2203 juta. Latihan: verifikasi kesetaraan di t = 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila model δ_t yang digunakan konsisten (satu kurva tanpa arbitrase).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebebasan pemilihan focal date pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan focal date pada δ_t variabel bisa mengubah hasil penyelesaian.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas nilai sekarang terhadap pergeseran paralel daya bunga (durasi kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Memberi pengantar intuisi bagaimana perubahan kecil c pada δ_t → δ_t + c memengaruhi nilai sekarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek pergeseran paralel c terhadap PV portofolio arus kas.</p>
  <h4>Poin bahasan</h4><p>Faktor perubahan exp(-c·t_j); hubungan dengan turunan pertama -dPV/dc dibagi PV (durasi Macaulay).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika δ_t bergeser paralel menjadi δ_t + c, maka setiap arus kas di t_j dikalikan faktor e^{-c·t_j}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aproksimasi ΔPV / PV ≈ -D · c untuk pergeseran paralel kecil c. Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembayaran tunggal Rp100 juta di t = 5 pada δ = 6% bernilai PV = Rp74.081.822. Jika δ bergeser +0,5% (+50 bps), nilai eksak baru adalah 100·e^{-0,325} = Rp72.252.735 (turun 2,469%). Estimasi durasi D=5 memberi -5 × 0,005 = -2,50%. Latihan: hitung perubahan eksak jika δ turun 25 bps.</p>
  <h4>Batas Cakupan</h4><p>Konveksitas dan imunisasi portofolio obligasi lengkap dibahas pada cabang obligasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 04 dengan manajemen risiko suku bunga tingkat lanjut.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif saat suku bunga naik (PV selalu turun jika bunga naik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fungsi δ_t Bertingkat (Piecewise-Constant) dan Transisi Kontrak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengolah skenario praktis ketika daya bunga berubah pada tanggal-tanggal tertentu (misalnya akibat kebijakan bank sentral atau tahapan kontrak deposito).</p>
  <details>
  <summary><h3>A. Memecah integral pada titik perubahan (knot points)</h3></summary>
  <p><strong>Catatan:</strong> Menulis a(t) sebagai hasil kali faktor eksponensial pada tiap blok waktu konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor akumulasi dan diskonto untuk fungsi δ_t bertingkat 2 atau 3 blok.</p>
  <h4>Poin bahasan</h4><p>Notasi fungsi sepotong-sepotong (piecewise); penjumlahan luas persegi panjang pada grafik δ_t; kesinambungan a(t) meski δ_t melompat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk δ_t = δ_1 pada [0, t_1) dan δ_2 pada [t_1, t_2]: a(t_2) = e^{δ_1·t_1 + δ_2·(t_2 - t_1)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi interval [s, t] di setiap titik batas blok, hitung δ_k × panjang_blok_k, lalu jumlahkan di eksponen. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>δ_t = 5% untuk 0 ≤ t kurang dari 2, dan δ_t = 7% untuk t ≥ 2. Maka a(5) = e^{0,05×2 + 0,07×3} = e^{0,31} = 1,363425. Latihan: hitung a(4) jika δ_t = 4% di [0, 1), 6% di [1, 3), dan 8% di [3, ∞).</p>
  <h4>Batas Cakupan</h4><p>Model stokastik perpindahan suku bunga tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Sangat umum dalam soal pembiayaan bertahap dan obligasi step-up.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan δ_2 dengan t_2 penuh alih-alih panjang blok (t_2 - t_1).</p>
  </details>
  <details>
  <summary><h3>B. Pencampuran blok diskret (i atau d) dan blok kontinu (δ)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus nyata ketika dua tahun pertama memakai bunga efektif i dan tahun berikutnya memakai δ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan faktor pertumbuhan campuran secara konsisten pada garis waktu.</p>
  <h4>Poin bahasan</h4><p>Faktor akumulasi campuran a(t) = (1+i_1)^{t_1} · (1-d_2)^{-t_2} · e^{δ_3·t_3}; konversi blok bila diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selama konstan per blok, kalikan langsung faktor akumulasi tiap blok sesuai jenis parameternya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Gambar garis waktu dengan semua titik transisi; (2) Tentukan faktor masing-masing blok; (3) Kalikan berurutan. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Rp10.000.000 tumbuh 2 tahun pada i = 6%, lalu 1 tahun pada d = 5%, lalu 2 tahun pada δ = 7%. Saldo akhir = 10.000.000 × (1,06)^2 × (0,95)^{-1} × e^{0,14} = Rp13.604.712. Latihan: hitung nilai sekarang dari Rp50.000.000 pada skema yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran arus kas tunggal.</p>
  <h4>Keterkaitan</h4><p>Melatih fleksibilitas membaca kontrak keuangan hibrida.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi secara salah antara faktor (1-d)^{-1} dan (1-d) saat menggabungkan blok.</p>
  </details>
  <details>
  <summary><h3>C. Pencarian waktu t ketika target saldo melintasi beberapa blok</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapan suatu saldo tercapai jika prosesnya melompati titik transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan blok mana yang memuat target saldo, lalu menyelesaikan sisa waktu t di blok tersebut.</p>
  <h4>Poin bahasan</h4><p>Evaluasi saldo di tiap titik transisi; isolasi blok target; rumus logaritma untuk sisa waktu Δt.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A(t_1) kurang dari FV dan A(t_2) lebih dari FV, maka waktu tepat t = t_1 + ln(FV / A(t_1)) / δ_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung saldo di tiap batas blok; (2) Temukan blok tempat FV berada; (3) Hitung sisa waktu di dalam blok itu. Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ_t = 5% di [0, 2) dan 8% di [2, ∞), kapan Rp100 juta menjadi Rp125 juta? Di t = 2: A(2) = 100·e^{0,10} = Rp110,517 juta (kurang dari 125). Sisa waktu di blok 2: ln(125 / 110,517) / 0,08 = 1,5393 tahun. Total t = 3,5393 tahun. Latihan: hitung t untuk target Rp140 juta.</p>
  <h4>Batas Cakupan</h4><p>Untuk fungsi δ_t non-linear, sering diperlukan metode numerik (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan besar ketika memakai rumus satu blok untuk masalah multi-blok.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggunakan rumus blok pertama tanpa mengecek apakah saldo di titik transisi sudah melampaui target.</p>
  </details>
  <details>
  <summary><h3>D. Transisi mulus vs lompatan diskontinu pada kurva a(t)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa saldo rekening A(t) tetap kontinu meski δ_t melompat di t = t_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan sifat kontinu-tetapi-tidak-terdiferensialkan di titik sambung t_1.</p>
  <h4>Poin bahasan</h4><p>Limit kiri vs limit kanan A(t) di t_1; sudut patah (kink) pada grafik A(t); perbandingan dengan lonjakan biaya/penalti kontrak.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi akumulasi dari integral δ_t bertingkat selalu kontinu di setiap titik transisi t_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesamaan batas kiri a(t_1^-) dan batas kanan a(t_1^+). Rujukan: Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada δ_t = 5% di [0, 2) dan 7% di [2, ∞), saldo di t = 2^- adalah e^{0,10} = 1,105171, dan di t = 2^+ adalah e^{0,10 + 0,07(0)} = 1,105171 (tetap kontinu, hanya kemiringannya yang naik). Latihan: gambarkan sketsa kemiringan A'(t) di sekitar t = 2.</p>
  <h4>Batas Cakupan</h4><p>Kasus saldo melompat karena penalti penarikan dini dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Memperjelas makna fisis integral dalam keuangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai saldo ikut melompat saat suku bunga kontrak berubah.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan δ_k yang hilang agar target akumulasi akhir tercapai</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah desain produk tabungan bertingkat untuk mencapai imbal hasil rata-rata tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju daya bunga blok terakhir agar total akumulasi sama dengan tolok ukur pasar.</p>
  <h4>Poin bahasan</h4><p>Persamaan δ_1·t_1 + δ_2·t_2 = ln(a_target); penyesuaian tingkat insentif pada blok akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>δ_2 = [ ln(a_target) - δ_1·t_1 ] / t_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil logaritma target total, kurangi kontribusi integral blok sebelumnya, lalu bagi durasi blok yang dicari. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Bank menjanjikan hasil total 3 tahun setara i = 6% efektif (ln(1,06^3) = 0,174807). Jika tahun 1 diberikan δ_1 = 4%, maka untuk 2 tahun sisanya diperlukan δ_2 = (0,174807 - 0,04) / 2 = 6,7403%. Latihan: hitung δ_2 jika tahun 1 diberikan δ_1 = 5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas risiko reinvestment saat suku bunga pasar turun.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman struktur bonus bunga pada deposito berjangka.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata aritmetika biasa (4% + δ_2)/2 = 6% tanpa bobot waktu dan konversi logaritma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Fungsi δ_t Linear, Polinomial, dan Eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kelas fungsi δ_t halus yang paling sering digunakan dalam pemodelan kurva imbal hasil serta latihan teoretis.</p>
  <details>
  <summary><h3>A. Model daya bunga linear δ_t = α + βt</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus δ_t berubah dengan laju konstan β per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung a(t), v(t), dan nilai sekarang untuk model linear α + βt.</p>
  <h4>Poin bahasan</h4><p>Antiturunan αt + (β/2)t^2; arti α (laju awal) dan β (gradien tahunan); kasus β positif (kurva menanjak) dan β negatif (kurva menurun dengan batas α + βt ≥ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika δ_t = α + βt, maka a(t) = exp(αt + 0,5·β·t^2) dan v(t) = exp(-αt - 0,5·β·t^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral dari s ke t: [α(t - s) + 0,5·β·(t^2 - s^2)]. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk δ_t = 0,03 + 0,008t: integral dari 0 ke 5 adalah 0,03(5) + 0,004(25) = 0,25. Maka a(5) = e^{0,25} = 1,284025 dan v(5) = e^{-0,25} = 0,778801. Latihan: hitung faktor akumulasi dari t = 2 ke t = 6.</p>
  <h4>Batas Cakupan</h4><p>Model linear yang terus menurun harus dibatasi sebelum t = -α/β agar δ_t tetap non-negatif.</p>
  <h4>Keterkaitan</h4><p>Model δ_t variabel yang paling sering dijumpai di praktik dan ujian.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi koefisien β dengan 2 saat mengintegralkan β·t.</p>
  </details>
  <details>
  <summary><h3>B. Model daya bunga polinomial derajat dua δ_t = a + bt + ct^2</h3></summary>
  <p><strong>Catatan:</strong> Menangani kurva bunga melengkung (punuk/lembah) dalam horizon menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor akumulasi dan diskonto dari fungsi kuadratik.</p>
  <h4>Poin bahasan</h4><p>Integral at + (b/2)t^2 + (c/3)t^3; identifikasi titik puncak/lembah t* = -b/(2c).</p>
  <h4>Definisi &amp; notasi</h4><p>∫_0^t (a + br + cr^2) dr = a·t + (b/2)·t^2 + (c/3)·t^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan suku demi suku dengan teliti, terutama penyebut 2 dan 3. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk δ_t = 0,04 + 0,01t - 0,0015t^2, integral pada [0, 4] adalah 0,16 + 0,08 - 0,032 = 0,208. Maka a(4) = e^{0,208} = 1,231213. Latihan: cari titik puncak daya bunga pada model tersebut.</p>
  <h4>Batas Cakupan</h4><p>Polinomial derajat tinggi umumnya tidak digunakan karena risiko ekstrapolasi liar.</p>
  <h4>Keterkaitan</h4><p>Mendekati bentuk lengkungan kurva imbal hasil obligasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung batas atas c·t^3/3 dengan lupa memangkatkan t tiga kali.</p>
  </details>
  <details>
  <summary><h3>C. Model daya bunga eksponensial meluruh δ_t = δ_∞ + (δ_0 - δ_∞)e^{-kt}</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan fenomena suku bunga yang bergerak bertahap dari kondisi awal δ_0 menuju keseimbangan jangka panjang δ_∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegralkan fungsi eksponensial meluruh dan menafsirkan parameter kecepatan k.</p>
  <h4>Poin bahasan</h4><p>Arti δ_0 (saat ini), δ_∞ (jangka panjang), k (kecepatan kembali ke rata-rata); integral eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>∫_0^t [δ_∞ + (δ_0 - δ_∞)e^{-kr}] dr = δ_∞·t + [(δ_0 - δ_∞)/k]·(1 - e^{-kt}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan suku konstan dan suku eksponensial saat mengintegralkan. Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ_0 = 8%, δ_∞ = 4%, k = 0,5 per tahun, maka pada t = 2: integral = 0,04(2) + (0,04/0,5)(1 - e^{-1}) = 0,08 + 0,08(0,632121) = 0,130570. Maka a(2) = e^{0,130570} = 1,139477. Latihan: hitung integral untuk t = 4.</p>
  <h4>Batas Cakupan</h4><p>Ini adalah versi deterministik dari intuisi model Vasicek (versi stokastik berada di cabang keuangan kuantitatif).</p>
  <h4>Keterkaitan</h4><p>Sangat realistis untuk menggambarkan transisi kebijakan moneter dari ketat ke netral.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda sehingga menulis (e^{-kt} - 1) bukannya (1 - e^{-kt}) saat δ_0 lebih besar dari δ_∞.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan model δ_t berbeda yang memiliki integral sama di [0, T]</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dua jalur bunga berbeda dapat memberi nilai akhir identik di T tetapi berbeda di tengah perjalanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis perbedaan profil nilai saldo menengah (t di antara 0 dan T) antara dua kurva δ_t.</p>
  <h4>Poin bahasan</h4><p>Kasus kurva menanjak vs menurun vs konstan dengan rata-rata δ̄ sama; perbandingan PV arus kas menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua model δ_t dengan ∫_0^T δ_1(r)dr = ∫_0^T δ_2(r)dr memberi a_1(T) = a_2(T), namun umumnya a_1(t) ≠ a_2(t) untuk t di dalam (0, T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan integral parsial [0, t] pada titik tengah t = T/2. Rujukan: Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan Model A konstan δ = 6% vs Model B linear δ_t = 0,04 + 0,008t di [0, 5]. Keduanya punya ∫_0^5 = 0,30 sehingga a(5) = e^{0,30}. Tetapi di t = 2, Model A memberi a(2) = e^{0,12} = 1,1275, sedangkan Model B memberi a(2) = e^{0,096} = 1,1008. Latihan: bandingkan v(2) kedua model.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan struktur waktu deterministik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa pemilihan bentuk kurva sangat memengaruhi harga arus kas kupon menengah.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa rata-rata bunga sama berarti harga semua arus kas menengah pasti sama.</p>
  </details>
  <details>
  <summary><h3>E. Aproksimasi numerik integral δ_t dengan aturan trapesium</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metode hitung praktis ketika data daya bunga diberikan dalam bentuk tabel titik diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi nilai ∫_s^t δ_r dr dari data titik observasi tahunan atau semesteran.</p>
  <h4>Poin bahasan</h4><p>Aturan trapesium majemuk; estimasi a(t) = exp(T_n); evaluasi galat terhadap solusi analitis.</p>
  <h4>Definisi &amp; notasi</h4><p>∫_a^b δ_r dr ≈ (Δt / 2)·[δ(t_0) + 2δ(t_1) + ... + 2δ(t_{n-1}) + δ(t_n)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel titik t_k dan δ(t_k), kalikan bobot trapesium, lalu eksponensialkan hasilnya. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui titik observasi tahunan (t, δ_t): (0, 4%), (1, 5%), (2, 7%), (3, 6%). Dengan Δt = 1: integral ≈ 0,5·(0,04 + 2·0,05 + 2·0,07 + 0,06) = 0,170. Estimasi a(3) = e^{0,170} = 1,185305. Latihan: ulangi dengan dua subinterval jika ada data di t = 1,5.</p>
  <h4>Batas Cakupan</h4><p>Aturan Simpson dan spline kubik dibahas lebih rinci pada cabang analisis numerik.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori kalkulus murni dengan data pasar yang selalu berbentuk diskret.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 2 pada suku awal dan suku akhir dalam rumus trapesium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tingkat Bunga Efektif Periodik yang Diimplikasikan oleh δ_t</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan model kontinu variabel δ_t kembali ke angka tingkat bunga efektif i_n dan tingkat diskon efektif d_n per tahun.</p>
  <details>
  <summary><h3>A. Menghitung tingkat bunga efektif tahun ke-n (i_n) dari integral δ_t</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak suku bunga tahunan diskret dari fungsi daya bunga kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung i_n = exp(∫_{n-1}^n δ_r dr) - 1 untuk sembarang tahun ke-n.</p>
  <h4>Poin bahasan</h4><p>Hubungan a(n)/a(n-1) = 1 + i_n; evaluasi integral pada blok satu tahun [n-1, n]; interpretasi sebagai forward rate tahun ke-n.</p>
  <h4>Definisi &amp; notasi</h4><p>1 + i_n = a(n) / a(n-1) = exp( ∫_{n-1}^n δ_r dr ), sehingga i_n = exp( ∫_{n-1}^n δ_r dr ) - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan δ_r khusus pada interval [n-1, n], eksponensialkan, lalu kurangi 1. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ_t = 0,04 + 0,01t, untuk tahun ke-3 (interval [2, 3]): integral = [0,04r + 0,005r^2]_2^3 = 0,165 - 0,100 = 0,065. Maka i_3 = e^{0,065} - 1 = 6,7159%. Latihan: hitung i_1 dan i_2 pada model yang sama.</p>
  <h4>Batas Cakupan</h4><p>Konsep kurva forward rate penuh dibahas pada cabang obligasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dunia variabel Buku 04 kembali ke definisi i_n di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan dari [0, n] alih-alih [n-1, n] saat diminta i_n.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung tingkat diskon efektif tahun ke-n (d_n) dari integral δ_t</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan versi diskon dari forward rate tahun ke-n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung d_n = 1 - exp(-∫_{n-1}^n δ_r dr) dan memeriksa kesetaraannya dengan i_n.</p>
  <h4>Poin bahasan</h4><p>Hubungan 1 - d_n = a(n-1)/a(n) = exp(-∫_{n-1}^n δ_r dr); verifikasi d_n = i_n/(1+i_n).</p>
  <h4>Definisi &amp; notasi</h4><p>d_n = 1 - exp( -∫_{n-1}^n δ_r dr ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan integral [n-1, n] yang sama dengan 15A, negasikan, eksponensialkan, lalu kurangkan dari 1. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan δ_t = 0,04 + 0,01t pada tahun ke-3 (integral = 0,065): d_3 = 1 - e^{-0,065} = 6,2932%. Cek: 0,067159 / 1,067159 = 0,062932. Latihan: hitung d_1 dan d_2 dan cek hubungannya dengan i_1 dan i_2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada periode 1 tahun.</p>
  <h4>Keterkaitan</h4><p>Melengkapi simetri antara i_n dan d_n untuk model variabel.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif di eksponen sehingga memperoleh nilai d_n negatif.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan hubungan a(n) = (1+i_1)(1+i_2)...(1+i_n)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsistensi penuh antara produk tingkat efektif diskret dan eksponensial integral kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah rantai tingkat efektif tahunan i_1, ..., i_n kembali ke a(n) maupun rata-rata daya bunga δ̄.</p>
  <h4>Poin bahasan</h4><p>Sifat teleskopik hasil kali a(1)/a(0) · a(2)/a(1) · ... · a(n)/a(n-1); konversi dari produk ke jumlah logaritma.</p>
  <h4>Definisi &amp; notasi</h4><p>a(n) = Π_{k=1}^n (1 + i_k) = exp( Σ_{k=1}^n ln(1 + i_k) ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan (1 + i_k) untuk seluruh tahun, atau jumlahkan ln(1 + i_k) untuk memperoleh total integral δ_t. Rujukan: Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika i_1 = 5%, i_2 = 6%, i_3 = 8%, maka a(3) = 1,05 × 1,06 × 1,08 = 1,202040. Rata-rata daya bunga δ̄ = ln(1,202040)/3 = 6,1338%. Latihan: hitung i efektif tahunan rata-rata geometrik dari ketiga angka tersebut.</p>
  <h4>Batas Cakupan</h4><p>Rata-rata geometrik ini berbeda dari IRR bila ada arus kas di tengah tahun.</p>
  <h4>Keterkaitan</h4><p>Menutup jembatan konseptual antara Bab 11 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan (i_1 + i_2 + i_3) secara linear alih-alih mengalikan (1 + i_k).</p>
  </details>
  <details>
  <summary><h3>D. Mengekstrak i^{(m)} efektif implisit pada subperiode tertentu</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat bunga nominal konversibel m-kali yang setara untuk satu blok kecil [t_0, t_0 + 1/m].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kuotasi i^{(m)} dan d^{(m)} implisit untuk semesteran atau triwulanan tertentu.</p>
  <h4>Poin bahasan</h4><p>Integral pada interval sepanjang 1/m tahun; pengalian dengan m untuk mendapatkan nilai tahunan nominal.</p>
  <h4>Definisi &amp; notasi</h4><p>i^{(m)} implisit pada [t_0, t_0 + 1/m] = m · [exp(∫_{t_0}^{t_0+1/m} δ_r dr) - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung integral di rentang 1/m tahun, hitung tingkat efektif subperiode, lalu kalikan m. Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada δ_t = 0,04 + 0,01t, untuk kuartal pertama tahun kedua ([1,0; 1,25]): integral = 0,04(0,25) + 0,005(1,5625 - 1) = 0,0128125. Tingkat efektif kuartalan = e^{0,0128125} - 1 = 1,2895%, setara i^{(4)} = 5,1580%. Latihan: hitung d^{(4)} implisit pada kuartal yang sama.</p>
  <h4>Batas Cakupan</h4><p>Umumnya dipakai untuk analisis pasar uang dan swap suku bunga.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep Bab 5 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan hasil subperiode dengan m = 4.</p>
  </details>
  <details>
  <summary><h3>E. Mengonversi data suku bunga tahunan ke dalam estimasi fungsi δ_t</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model δ_t sederhana dari dua atau tiga observasi tingkat bunga efektif tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfitting fungsi δ_t linear α + βt agar cocok dengan nilai i_1 dan i_2 yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Sistem dua persamaan linear dari ∫_0^1 δ_r dr = ln(1+i_1) dan ∫_1^2 δ_r dr = ln(1+i_2).</p>
  <h4>Definisi &amp; notasi</h4><p>α + 0,5β = ln(1 + i_1); α + 1,5β = ln(1 + i_2), sehingga β = ln[(1+i_2)/(1+i_1)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan persamaan pertama dari kedua untuk memperoleh β, lalu substitusi balik untuk α. Rujukan: Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui i_1 = 5% (ln 1,05 = 0,048790) dan i_2 = 6% (ln 1,06 = 0,058269). Maka β = 0,009479 dan α = 0,048790 - 0,004739 = 0,044051. Model linear: δ_t = 0,044051 + 0,009479t. Latihan: prediksi i_3 menurut model tersebut.</p>
  <h4>Batas Cakupan</h4><p>Metode kalibrasi kurva yield penuh (Nelson-Siegel, spline) berada di cabang pasar obligasi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa pemodelan kontinu dapat dimulai langsung dari data diskret sederhana.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan i_1 dan i_2 langsung tanpa mengubahnya menjadi ln(1+i_1) dan ln(1+i_2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Persamaan Nilai dengan Diskon dan Force of Interest</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alat Buku 04 untuk menyelesaikan masalah keuangan multi-arus kas (restrukturisasi utang, tanggal pembayaran rata-rata, dan pencarian parameter).</p>
  <details>
  <summary><h3>A. Menyusun persamaan nilai pada basis diskon d dan d^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan persamaan kesetaraan antara kewajiban lama dan pembayaran baru langsung dalam (1-d) atau (1-d^{(m)}/m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pembayaran pengganti tunggal maupun cicilan menggunakan faktor (1 - d)^t.</p>
  <h4>Poin bahasan</h4><p>Pemilihan focal date; pergeseran maju dengan (1-d)^{-Δt} dan mundur dengan (1-d)^{Δt}; verifikasi jawaban lewat konversi ke i.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada focal date t_f: Σ L_j · (1 - d)^{t_j - t_f} = Σ P_k · (1 - d)^{s_k - t_f}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arus kas yang lebih besar dari t_f (masa depan) mendapat pangkat positif, dan yang di masa lalu mendapat pangkat negatif. Rujukan: Kellison (2009) §2.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Utang Rp20 juta di t = 1 dan Rp30 juta di t = 3 akan dilunasi satu kali di t = 2 pada d = 6%. Di t_f = 2: X = 20·(0,94)^{-1} + 30·(0,94)^1 = 21,2766 + 28,2000 = Rp49,4766 juta. Latihan: hitung X jika pelunasan dilakukan di t = 4.</p>
  <h4>Batas Cakupan</h4><p>Khusus jumlah pembayaran berhingga; anuitas dipelajari di Buku 06-08.</p>
  <h4>Keterkaitan</h4><p>Padanan persamaan nilai bunga majemuk di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda pangkat pada (1-d) karena terbiasa dengan (1+i).</p>
  </details>
  <details>
  <summary><h3>B. Menyusun persamaan nilai pada force of interest konstan δ</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat aljabar eksponen e^{δt} yang rapi untuk menyelesaikan besaran pembayaran maupun waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan X dan t pada persamaan nilai kontinu.</p>
  <h4>Poin bahasan</h4><p>Pergeseran arus kas dengan e^{δ(t_f - s)}; pemfaktoran keluar X; penggunaan ln() untuk mencari waktu pembayaran tunggal t.</p>
  <h4>Definisi &amp; notasi</h4><p>X = [ Σ L_j · e^{δ(t_f - t_j)} ] / [ Σ w_k · e^{δ(t_f - s_k)} ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan semua suku yang memuat variabel X di ruas kiri dan suku konstanta di ruas kanan. Rujukan: Broverman (2017) §2.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Utang Rp15 juta di t = 1 dan Rp25 juta di t = 3 diganti dua pembayaran sama besar X di t = 2 dan t = 4 pada δ = 6%. Di t_f = 0: X(e^{-0,12} + e^{-0,24}) = 15e^{-0,06} + 25e^{-0,18} → X(1,673548) = 35,0067 → X = Rp20,9186 juta. Latihan: cari pembayaran tunggal pengganti di t = 2.</p>
  <h4>Batas Cakupan</h4><p>Persamaan nilai yang memunculkan δ tak diketahui dibahas pada 16D.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan premi tunggal bersih pada asuransi jiwa.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa kedua pembayaran X berada di waktu berbeda sehingga harus didiskontokan terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan nilai pada force of interest variabel δ_t</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan fungsi daya bunga variabel untuk menyamakan arus kas multiperiode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan nilai pembayaran X di bawah kurva δ_t linear atau bertingkat.</p>
  <h4>Poin bahasan</h4><p>Evaluasi fungsi v(t) atau a(t) pada seluruh titik waktu arus kas; pemilihan t_f = 0 agar semua cukup memakai v(t).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan focal date t = 0: Σ L_j · v(t_j) = Σ P_k · v(s_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung F(t) = ∫_0^t δ_r dr satu kali, evaluasi v(t) = e^{-F(t)} untuk semua tanggal, lalu selesaikan X. Rujukan: Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ_t = 0,04 + 0,01t (F(t) = 0,04t + 0,005t^2), utang Rp100 juta di t = 4 dilunasi dengan pembayaran X di t = 2 dan X di t = 5. Di t_f = 0: X(e^{-0,10} + e^{-0,325}) = 100·e^{-0,24} → X(1,627423) = 78,6628 → X = Rp48,3375 juta. Latihan: uji jawaban dengan focal date t = 4.</p>
  <h4>Batas Cakupan</h4><p>Untuk kurva yang sangat kompleks, evaluasi F(t) dapat dilakukan numerik (Bab 14E).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa metode t_f = 0 memangkas jumlah integral yang harus dihitung.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung F(t) di salah satu titik waktu arus kas.</p>
  </details>
  <details>
  <summary><h3>D. Mencari parameter tak diketahui (d atau δ) dari persamaan nilai</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan polinomial atau eksponensial untuk mendapatkan imbal hasil kontinu implisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari δ konstan menggunakan substitusi u = e^{-δ} atau iterasi Newton-Raphson.</p>
  <h4>Poin bahasan</h4><p>Substitusi u = e^{-δ} pada kelipatan waktu bulat; syarat u di antara 0 dan 1; metode iterasi untuk waktu non-kelipatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi u = e^{-δ} mengubah persamaan eksponensial menjadi persamaan aljabar dalam u, lalu δ = -ln(u).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan u positif yang memenuhi 0 kurang dari u kurang dari 1, lalu hitung δ = -ln(u). Rujukan: Kellison (2009) §2.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Investasi Rp100 juta mengembalikan Rp60 juta di t = 1 dan Rp60 juta di t = 2. Dengan u = e^{-δ}: 60u^2 + 60u - 100 = 0 → 3u^2 + 3u - 5 = 0 → u = (-3 + √69)/6 = 0,884437. Jadi δ = -ln(0,884437) = 12,2803%. Latihan: cari i efektif yang setara dan bandingkan dengan δ.</p>
  <h4>Batas Cakupan</h4><p>Kasus multiple IRR dengan tanda arus kas berganti-ganti dibahas pada cabang analisis arus kas proyek.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 04 langsung ke konsep IRR/yield rate.</p>
  <h4>Kesalahan umum</h4><p>Menerima akar kuadrat negatif u atau menulis δ = ln(u) tanpa tanda minus.</p>
  </details>
  <details>
  <summary><h3>E. Tanggal jatuh tempo rata-rata (equated time) pada basis kontinu δ</h3></summary>
  <p><strong>Catatan:</strong> Menemukan satu tanggal tunggal t* yang menyamakan pembayaran sekaligus sebesar total nominal dengan beberapa kewajiban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung t* eksak pada δ konstan dan membuktikannya selalu lebih kecil dari rata-rata tertimbang waktu.</p>
  <h4>Poin bahasan</h4><p>Rumus t* = -[ln(Σ K_j e^{-δt_j} / Σ K_j)] / δ; ketaksamaan Jensen terhadap rata-rata waktu t_approx = Σ K_j t_j / Σ K_j.</p>
  <h4>Definisi &amp; notasi</h4><p>t* = (1 / δ) · ln[ (Σ K_j) / (Σ K_j · e^{-δ·t_j}) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung PV total dan total nominal, ambil rasio Nominal/PV, logaritmakan, lalu bagi δ. Rujukan: Kellison (2009) §2.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua utang: Rp40 juta di t = 1 dan Rp60 juta di t = 4 pada δ = 6%. Total nominal = Rp100 juta. PV = 40e^{-0,06} + 60e^{-0,24} = 84,8692. Maka t* = ln(100/84,8692)/0,06 = 2,7345 tahun (lebih awal dari rata-rata sederhana 2,80 tahun). Latihan: uji untuk δ = 10%.</p>
  <h4>Batas Cakupan</h4><p>Equated time untuk tingkat bunga berubah-ubah memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis dalam konsolidasi dan perpanjangan tagihan korporasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rata-rata tertimbang 2,80 tahun selalu sama persis dengan t*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Praktis: Diskonto Bank, T-Bills, Sertifikat, dan Harga Obligasi Nol-Kupon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan penggunaan langsung seluruh konsep diskon dan daya bunga pada empat instrumen keuangan nyata.</p>
  <details>
  <summary><h3>A. Penetapan harga dan lelang Treasury Bills / Surat Perbendaharaan Negara</h3></summary>
  <p><strong>Catatan:</strong> Menghitung harga bersih, imbal hasil, dan efek perubahan kuotasi basis poin pada surat utang jangka pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis penawaran lelang T-Bills dengan berbagai tenor (91, 182, 364 hari).</p>
  <h4>Poin bahasan</h4><p>Mekanisme penawaran kompetitif; konversi harga per Rp100 ke bank discount dan ke yield efektif tahunan; risiko suku bunga jangka pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Harga = 100 · [1 - d_bank · (t / 360)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah harga lelang ke d_bank untuk pelaporan pasar uang, lalu ke i efektif untuk perbandingan antar aset. Rujukan: Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Sertifikat 182 hari dilelang pada harga 97,25 per 100 nominal. Maka d_bank = (2,75/100) × (360/182) = 5,4396%, sementara i efektif tahunan = (100/97,25)^{365/182} - 1 = 5,7517%. Latihan: hitung harga jika yield yang diminta turun 25 bps.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kupon periodik obligasi pemerintah jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 4 dengan kasus harga lelang riil.</p>
  <h4>Kesalahan umum</h4><p>Salah membagi dengan 97,25 saat menghitung bank discount rate.</p>
  </details>
  <details>
  <summary><h3>B. Obligasi nol-kupon (zero-coupon bond) pada diskonto majemuk dan δ</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana harga zero-coupon bond membentuk kurva imbal hasil spot s_t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung harga wajar dan spot yield dari zero-coupon bond di berbagai tenor.</p>
  <h4>Poin bahasan</h4><p>Hubungan P(t) = F·(1 + s_t)^{-t} = F·e^{-δ_spot·t}; interpretasi invers kurva diskonto v(t) = P(t)/F.</p>
  <h4>Definisi &amp; notasi</h4><p>P(t) = F · v(t) = F · e^{-y_cont · t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak spot yield kontinu dengan y_cont = [ln(F / P(t))] / t. Rujukan: Kellison (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Zero-coupon bond 5 tahun nominal Rp1.000.000 dijual seharga Rp740.818. Yield kontinu spotnya adalah ln(1.000.000/740.818)/5 = 6,0000%, setara yield efektif tahunan e^{0,06} - 1 = 6,1837%. Latihan: hitung harga obligasi 10 tahun pada yield kontinu 6,5%.</p>
  <h4>Batas Cakupan</h4><p>Obligasi berkupon penuh dibahas di buku khusus valuasi obligasi.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi penyusunan kurva spot dan forward rate.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan yield kontinu 1% selalu menurunkan harga obligasi 1% (padahal mendekati -t%).</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi forward rate kontinu dari dua harga zero-coupon bond</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kembali harga pasar obligasi nol-kupon dengan integral daya bunga variabel Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju forward kontinu rata-rata antara waktu t_1 dan t_2 dari harga dua obligasi.</p>
  <h4>Poin bahasan</h4><p>Identitas tanpa arbitrase P(t_2)/P(t_1) = exp(-∫_{t_1}^{t_2} f_r dr); rumus f̄(t_1, t_2).</p>
  <h4>Definisi &amp; notasi</h4><p>f̄(t_1, t_2) = [ ln(P(t_1) / P(t_2)) ] / (t_2 - t_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung logaritma rasio harga obligasi pendek terhadap panjang, lalu bagi selisih tenornya. Rujukan: Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Harga zero-coupon bond 1 tahun = 0,951229 dan 2 tahun = 0,886920 (per 1 nominal). Laju forward kontinu tahun ke-2 adalah ln(0,951229/0,886920)/1 = 7,0000%. Latihan: hitung forward rate tahun ke-3 jika P(3) = 0,818731.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekstraksi deterministik tanpa premi risiko likuiditas.</p>
  <h4>Keterkaitan</h4><p>Membuktikan relevansi langsung konsep integral δ_t pada data pasar modal nyata.</p>
  <h4>Kesalahan umum</h4><p>Terbalik membagi P(t_2)/P(t_1) sehingga memperoleh forward rate negatif.</p>
  </details>
  <details>
  <summary><h3>D. Sertifikat deposito dengan pemotongan bunga di muka (discounted CD)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan produk bank yang memotong bunga di muka dengan deposito konvensional berbunga di akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah deposito diskon menghasilkan keuntungan riil lebih tinggi dibanding deposito biasa.</p>
  <h4>Poin bahasan</h4><p>Perhitungan uang keluar awal bersih; imbal hasil efektif atas modal yang benar-benar tertahan; perbandingan dengan kuotasi deposito normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Modal tertahan = F·(1 - d_kontrak · t); pengembalian akhir = F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio F / Modal_tertahan lalu tahunkan sesuai tenor t. Rujukan: Vaaler &amp; Daniel (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Sertifikat 6 bulan nominal Rp100 juta memotong bunga di muka 6% p.a. (Rp3 juta), sehingga investor hanya menyetor Rp97 juta. Imbal hasil efektif tahunan = (100/97)^2 - 1 = 6,2812%, lebih tinggi dibanding deposito biasa 6% p.a. (6,09%). Latihan: bandingkan jika tenor 1 tahun penuh.</p>
  <h4>Batas Cakupan</h4><p>Belum memotong pajak final atas bunga deposito.</p>
  <h4>Keterkaitan</h4><p>Contoh pengambilan keputusan keuangan pribadi berbasis Bab 1 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua produk memberi hasil sama karena angka kuotasinya sama-sama 6%.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar diskon kontinu pada penetapan harga kontrak forward sederhana</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana daya bunga δ dipakai langsung dalam rumus paritas forward F_0 = S_0·e^{δT}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung harga forward tanpa dividen menggunakan δ dan memahami logika tanpa arbitrase.</p>
  <h4>Poin bahasan</h4><p>Logika cash-and-carry: pinjam S_0 hari ini pada δ, beli aset, lunasi S_0·e^{δT} di T; hubungan dengan nilai sekarang e^{-δT}.</p>
  <h4>Definisi &amp; notasi</h4><p>F_0 = S_0 · e^{δ·T}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan harga spot S_0 dengan faktor akumulasi kontinu e^{δT} hingga tanggal jatuh tempo T. Rujukan: Kellison (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Aset tanpa dividen berharga spot S_0 = Rp500.000. Dengan δ = 5% per tahun dan T = 0,5 tahun, harga forward wajarnya adalah 500.000 × e^{0,025} = Rp512.658. Latihan: hitung F_0 jika tenor diperpanjang menjadi 1 tahun.</p>
  <h4>Batas Cakupan</h4><p>Biaya penyimpanan dan dividen kontinu dibahas pada buku derivatif.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa pasar derivatif menyukai δ dibanding i.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus S_0·(1 - δT) alih-alih S_0·e^{δT}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Strategi Pemilihan Model, Diagnostik Galat, dan Sintesis Kurva Bunga</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka keputusan memilih model (d, d^{(m)}, δ konstan, atau δ_t variabel), audit kualitas hitungan, dan jembatan menuju buku berikutnya.</p>
  <details>
  <summary><h3>A. Matriks keputusan pemilihan notasi dan model</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca segera menentukan alat matematis yang paling efisien dari bunyi soal atau kontrak nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih model tepat antara diskon tunggal, diskon majemuk, δ konstan, dan δ_t variabel.</p>
  <h4>Poin bahasan</h4><p>Pemetaan kondisi kontrak → model → fungsi akumulasi → rumus pergeseran.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan δ_t variabel hanya bila laju pertumbuhan berubah kontinu terhadap waktu; gunakan d_bank untuk instrumen pasar uang di bawah 1 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Cek tenor (kurang dari 1 tahun vs multi-tahun); (2) Cek sifat bunga (konstan vs berubah); (3) Cek basis (bunga akhir, di muka, atau kontinu). Rujukan: Kellison (2009) §1.9-§1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontrak T-Bill 91 hari memakai d_bank; evaluasi obligasi nol-kupon 5 tahun memakai δ konstan atau i efektif; proyeksi portofolio dengan suku bunga melandai memakai δ_t variabel. Latihan: klasifikasikan 5 skenario kontrak berbeda ke dalam matriks.</p>
  <h4>Batas Cakupan</h4><p>Keputusan terkait inflasi dipelajari di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh isi Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai model δ_t integral rumit pada soal yang sebenarnya cukup memakai d konstan.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa diagnostik 6 titik sebelum menutup perhitungan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur jaminan mutu agar hasil akhir bebas dari kesalahan tanda, satuan, maupun rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit hasil hitungan sendiri secara cepat menggunakan enam kriteria wajib.</p>
  <h4>Poin bahasan</h4><p>Enam cek: (1) Satuan waktu konsisten; (2) Tanda eksponen tepat; (3) Domain valid (0 kurang dari d kurang dari 1); (4) Rantai ketaksamaan terpenuhi; (5) Uji bolak-balik A→B→A; (6) Pembulatan hanya di langkah akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih uji bolak-balik tidak boleh melampaui 10^{-5} bila presisi penuh dipakai pada langkah antara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan keenam cek berurutan setelah menyelesaikan setiap masalah kompleks. Rujukan: Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konversi d^{(4)} = 8% → δ → i^{(2)} → d^{(4)}: diperoleh δ = 8,0811%, i^{(2)} = 8,2471%, kembali ke d^{(4)} = 8,0000%. Semua titik cek lolos. Latihan: audit perhitungan yang sengaja diberi satu kesalahan tanda eksponen.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi matematis internal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kebiasaan kerja analitis dari Buku 01-03.</p>
  <h4>Kesalahan umum</h4><p>Langsung melaporkan angka hasil kalkulator tanpa memverifikasi rantai ketaksamaan.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan 10 kesalahan paling fatal pada topik diskon dan daya bunga</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan seluruh miskonsepsi yang berulang agar pembaca tetap waspada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan memperbaiki 10 kesalahan umum secara spontan.</p>
  <h4>Poin bahasan</h4><p>Tertukar i vs d; d_bank vs BEY; lupa tanda minus pada δ = -ln(1-d); lupa m pada d^{(m)}; urutan terbalik rantai ketaksamaan; mengintegralkan δ_r tanpa eksponensial; batas integral salah [0, t-s] vs [s, t]; memakai focal date tanpa konversi; membagi salah di aturan trapesium; pembulatan dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kesalahan memiliki tanda bahaya numerik yang dapat dideteksi dari besar dan arah angka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan pola kesalahan dengan daftar rantai ketaksamaan dan uji dimensi waktu. Rujukan: Broverman (2017) §1.4-§1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengira d = 10% memiliki δ = ln(0,9) = -10,54% (tanda negatif adalah alarm instan!). Nilai benar adalah δ = -ln(0,9) = +10,54%. Latihan: identifikasi penyebab alarm pada tiga contoh jawaban salah.</p>
  <h4>Batas Cakupan</h4><p>Dihususkan pada topik Buku 04.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai lembar contekan revisi cepat sebelum ujian.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesalahan tanda hanya masalah kecil padahal membalik PV dan FV.</p>
  </details>
  <details>
  <summary><h3>D. Paket latihan sintesis terpadu: dari T-Bills hingga δ_t variabel</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket soal berjenjang yang memadukan seluruh keterampilan Buku 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan paket masalah komprehensif lintas instrumen dengan galat kurang dari 10^{-5}.</p>
  <h4>Poin bahasan</h4><p>Soal 1: konversi matriks 5 ruas; Soal 2: lelang T-Bills &amp; BEY; Soal 3: persamaan nilai d^{(4)} dan δ; Soal 4: δ_t bertingkat; Soal 5: ekstraksi forward rate zero-coupon bond.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kelulusan mandiri: semua 5 soal lolos uji cek dua arah dan rantai ketaksamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan berurutan dengan menyimpan presisi penuh, lalu verifikasi silang memakai spreadsheet atau kalkulator. Rujukan: Kellison (2009) §1.11; Broverman (2017) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Soal 1 dengan jangkar d^{(12)} = 7,2%: i = 7,4888%, i^{(4)} = 7,2873%, δ = 7,2217%, d = 6,9671%. Cek rantai: 6,9671% kurang dari 7,2000% kurang dari 7,2217% kurang dari 7,2873% kurang dari 7,4888%. Lolos. Latihan: ulangi paket 5 soal untuk jangkar δ = 6,5%.</p>
  <h4>Batas Cakupan</h4><p>Kunci lengkap dengan pembahasan langkah per langkah disusun pada lampiran akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional sebelum melangkah ke Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Melompati tahap verifikasi silang pada soal sintesis.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 05 (Inflasi dan Suku Bunga Real) serta Buku 06-08 (Anuitas)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh alat diskon dan daya bunga ini dipakai langsung pada tahap berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami peran Buku 04 dalam peta besar cabang Matematika Keuangan.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara δ nominal, δ inflasi, dan δ real (persamaan Fisher kontinu: δ_real = δ_nom - r_inf); perluasan v(t) ke nilai sekarang anuitas ∫_0^n v(t)dt.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pemajemukan kontinu, persamaan Fisher menjadi linear persis: δ_real = δ_nominal - δ_inflasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasikan sifat aditivitas eksponen e^{δ_nom·t} / e^{δ_inf·t} = e^{(δ_nom - δ_inf)t}. Rujukan: Kellison (2009) §1.11; Vaaler &amp; Daniel (2009) §1.12.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika investasi menghasilkan δ_nominal = 8% sementara inflasi kontinu 3%, maka daya bunga real persis 5% (i_real = e^{0,05} - 1 = 5,1271%). Latihan: bandingkan dengan rumus Fisher diskret (1+i)/(1+r) - 1 pada i = 8,3287% dan r = 3,0455%.</p>
  <h4>Batas Cakupan</h4><p>Penjabaran mendalam tentang indeks harga dan pajak atas bunga real menjadi milik Buku 05.</p>
  <h4>Keterkaitan</h4><p>Mengunci kesinambungan kurikulum Rumpun 01 Matematika Keuangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus Fisher linear (i_real = i - r) juga eksak pada bunga diskret (padahal hanya eksak pada δ kontinu).</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Broverman, Samuel A. (2017).</strong> <em>Mathematics of Investment and Credit</em> (Ed. 7). New Hartford, CT: ACTEX Learning. ISBN 978-1-63588-221-6. (Bab 1: <em>Interest Rate Measurement</em>, khususnya diskon efektif, diskon nominal, dan force of interest).</li>
<li><strong>Kellison, Stephen G. (2009).</strong> <em>The Theory of Interest</em> (Ed. 3). Boston: McGraw-Hill/Irwin. (Bab 1: <em>The Measurement of Interest</em> §1.7-§1.11; Bab 2: <em>Solution of Problems in Interest</em>; Bab 4: <em>More General Annuities</em> sebagai rujukan transisi).</li>
<li><strong>Vaaler, Leslie Jane Federer, &amp; Daniel, James W. (2009).</strong> <em>Mathematical Interest Theory</em> (Ed. 2). Washington, DC: Mathematical Association of America (edisi 3, 2019). (Bab 1: <em>The Growth of Money</em> §1.8-§1.17; Bab 2: <em>Equations of Value and Yield Rates</em>; Bab 4: <em>Annuities with Different Payment and Conversion Periods</em>).</li>
</ul>
