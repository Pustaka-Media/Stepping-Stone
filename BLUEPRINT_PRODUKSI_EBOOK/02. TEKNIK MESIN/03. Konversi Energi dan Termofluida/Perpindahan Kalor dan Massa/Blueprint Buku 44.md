<h1>Perpindahan Massa: Difusi dan Konveksi Massa</h1>

<h2>Daftar Bab Buku 44</h2>

<p><strong>Batas Cakupan:</strong> Perpindahan massa: difusi molekuler (hukum Fick); difusivitas massa (gas, cair, padat); perpindahan massa konvektif — bilangan Sherwood, Schmidt, Lewis; analogi perpindahan kalor dan massa (Chilton–Colburn); penguapan dan absorption; evaporasi dan humidifikasi (lengkapnya di Buku 53 — Udara yang Nyaman: Psikrometri untuk Tata Udara (Konversi Energi dan Termofluida)); aplikasi pada pengeringan dan penyaringan pengantar; mass transfer pada stack dan gas buangan. TIDAK membahas termodinamika larutan kimia (milik rumpun Termodinamika Teknik), tidak membahas teknologi desiccant dan adsorption penuh (di luar cakupan seri ini), dan tidak membahas kinetika reaksi kimia penuh (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Fondasi Perpindahan Massa dalam Sistem Teknik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mengenali gaya penggerak perpindahan massa dan membedakan difusi dari pengangkutan oleh aliran fluida. Konsep dasar ini menjadi landasan untuk membaca fluks, menyusun neraca, dan memahami cakupan pembahasan buku.</p>

  <details>
  <summary><h3>A. Pengertian gaya penggerak konsentrasi dan fraksi mol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini memperkenalkan besaran yang digunakan untuk menyatakan komposisi campuran dan menunjukkan bagaimana perbedaan komposisi dapat mendorong perpindahan suatu spesies. Pembaca diharapkan mampu membedakan konsentrasi molar, fraksi mol, dan tekanan parsial sebelum memilih bentuk yang sesuai untuk suatu sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsentrasi molar spesies A, c_A, menyatakan jumlah mol A per volume campuran.</li>
    <li>Fraksi mol gas y_A dan fraksi mol cair x_A menyatakan perbandingan mol A terhadap jumlah mol campuran pada fasenya.</li>
    <li>Tekanan parsial p_A menghubungkan komposisi gas dengan tekanan total pada campuran gas ideal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus notasi subbab ini mencakup konsentrasi molar <em>c<sub>A</sub></em> (mol/m³), fraksi mol fase gas <em>y<sub>A</sub></em> dan cair <em>x<sub>A</sub></em>, serta tekanan parsial <em>p<sub>A</sub></em> (Pa) sebagai gaya penggerak difusi satu dimensi. Dalam uraian ini, gradien merupakan perubahan suatu besaran komposisi terhadap posisi. Untuk gas ideal, y_A adalah fraksi mol fase gas, sedangkan x_A lazim dipakai untuk fase cair.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk campuran gas ideal, gunakan p_A = y_A P, dengan P tekanan total. Jika y_A berubah dari 0,10 menjadi 0,04 sepanjang 0,02 m, gradien rata-ratanya adalah (0,04 − 0,10)/0,02 = −3,0 m⁻¹. Tanda negatif menunjukkan penurunan ke arah koordinat positif; tanda ini menyatakan arah perubahan, bukan dengan sendirinya besar fluks. Pilih besaran komposisi yang diketahui, tentukan jarak pengamatan, lalu hitung perubahannya per jarak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Campuran gas bertekanan 200 kPa memiliki y_A = 0,15. Tekanan parsial A ialah p_A = 0,15 × 200 = 30 kPa. Bila diminta membandingkan dua lokasi, hitung p_A di masing-masing lokasi sebelum menilai arah perubahan. Jawaban contoh ini adalah 30 kPa.</p>

  <h4>Batas Cakupan</h4>
  <p>Perubahan komposisi dipakai sebagai petunjuk gaya penggerak, bukan pembahasan lengkap hubungan kesetimbangan atau aktivitas dalam larutan nyata. Termodinamika larutan secara mendalam, adsorpsi penuh, dan kinetika reaksi kimia berada di luar batas buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Besaran komposisi yang diperkenalkan di sini diperlukan saat membedakan difusi dari konveksi pada subbab B dan saat menguraikan fluks di subbab C. Penyajian gaya penggerak merujuk pada Welty 7e [S3].</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menyamakan fraksi mol dengan konsentrasi molar. Fraksi mol tidak memiliki satuan, sedangkan c_A memiliki satuan jumlah mol per volume; keduanya tidak dapat dipertukarkan tanpa informasi keadaan campuran.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan difusi molekuler dan perpindahan massa konvektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini menguraikan dua mekanisme yang dapat memindahkan spesies di dalam sistem teknik. Pembeda utamanya adalah gerak molekul relatif terhadap fluida setempat dibandingkan dengan gerak ruah fluida itu sendiri. Pembedaan tersebut membantu pembaca menjelaskan proses tanpa mencampuradukkan penyebab perpindahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Difusi molekuler berlangsung akibat gerak acak molekul dan dapat terjadi meskipun fluida secara keseluruhan diam.</li>
    <li>Konveksi massa mengangkut spesies bersama gerak ruah fluida.</li>
    <li>Kedua mekanisme dapat hadir bersamaan, misalnya ketika fluida mengalir sambil komposisinya berubah melintang terhadap aliran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Difusi molekuler adalah perpindahan relatif spesies akibat gerak acak molekul, yang secara makroskopis dikaitkan dengan gradien komposisi. Konveksi adalah pengangkutan komponen karena gerak rata-rata fluida. Untuk contoh satu dimensi, z menyatakan posisi dan u menyatakan kecepatan ruah pada arah z. Uraian ini mengikuti pembedaan dasar pada Cussler 3e [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Hukum Fick satu dimensi, J_A,z = −D_AB(dc_A/dz), untuk menggambarkan fluks difusif dalam bentuk sederhana. Untuk mengidentifikasi konveksi, periksa apakah u tidak nol; kontribusi pengangkutan ruah terkait dengan kecepatan tersebut. Langkah analisisnya: tentukan arah koordinat, ukur perubahan c_A terhadap z, tetapkan tanda gradien, lalu nyatakan apakah fluida juga bergerak. Persamaan Fick di sini berlaku sebagai pengantar, bukan model bagi semua campuran dan kondisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil D_AB = 2 × 10⁻⁵ m²/s dan gradien c_A sebesar −10 mol/m⁴. Maka J_A,z = −(2 × 10⁻⁵)(−10) = 2 × 10⁻⁴ mol/(m²·s), menuju z positif. Jika fluida diam, hasil tersebut adalah difusi tanpa kontribusi konvektif ruah. Jawaban: fluks difusif bernilai positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini tidak merinci korelasi koefisien difusi maupun perhitungan aliran turbulen. Tujuannya hanya mengenali mekanisme, bukan merancang seluruh model perpindahan untuk suatu peralatan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan besaran komposisi yang membentuk gradien, sedangkan subbab C menjelaskan cara memisahkan fluks difusif dari fluks total pada koordinat tetap. Perbedaan mekanisme ini penting ketika menyusun persamaan neraca.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyebut semua perpindahan dalam fluida bergerak sebagai difusi. Adveksi atau konveksi mengangkut spesies bersama kecepatan ruah, sedangkan difusi menggambarkan perpindahan relatif terhadap gerak rata-rata campuran.</p>

  </details>

  <details>
  <summary><h3>C. Besaran fluks molar dan fluks massa pada koordinat tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membedakan laju perpindahan yang dihitung berdasarkan jumlah mol dari laju yang dihitung berdasarkan massa. Pembaca juga akan mengenali bahwa fluks total pada koordinat tetap mencakup gerak difusif dan pengangkutan karena gerak ruah. Keduanya perlu dipisahkan agar pernyataan fluks memiliki makna yang jelas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluks menyatakan laju perpindahan melalui luas tertentu, dengan satuan yang bergantung pada dasar molar atau massa.</li>
    <li>N_A menyatakan fluks molar A pada koordinat tetap, sedangkan n_A menyatakan fluks massa A pada koordinat tetap.</li>
    <li>J_A adalah komponen fluks difusif; komponen konvektif ruah ditambahkan untuk memperoleh fluks total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam notasi yang digunakan di sini, hubungan fluks massa dan fluks molar adalah N_A = n_A/M_A, dengan M_A massa molar A. Fluks molar total N_A berbeda dari J_A, yakni komponen difusif. Untuk campuran dengan kecepatan molar rata-rata ū, hubungan satu dimensi dapat ditulis N_A = J_A + c_Aū. Penulisan ini mengikuti pembahasan besaran fluks pada Treybal 3e [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan dahulu dasar satuan sebelum menggabungkan komponen. Jika menggunakan satuan molar, hitung kontribusi ruah c_Aū lalu tambahkan J_A. Jika tersedia fluks massa, konversikan dengan rumus yang ditetapkan pada fakta bab, N_A = n_A/M_A. Periksa satuan: n_A dalam kg/(m²·s) dibagi M_A dalam kg/mol menghasilkan mol/(m²·s). Jangan mencampurkan fluks massa dengan fluks molar dalam satu penjumlahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan n_A = 0,006 kg/(m²·s) dan M_A = 0,030 kg/mol. Maka N_A = 0,006/0,030 = 0,20 mol/(m²·s). Jika J_A = 0,05 mol/(m²·s), komponen ruah yang tersisa ialah 0,20 − 0,05 = 0,15 mol/(m²·s). Jawaban: fluks total molar 0,20 dan komponen ruah 0,15 mol/(m²·s).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan ini tidak menentukan nilai koefisien difusi atau medan kecepatan. Nilai tersebut harus diperoleh dari informasi tambahan atau model yang sesuai dengan kondisi sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Pemahaman fluks menjadi penghubung antara gaya penggerak di subbab A dan neraca pada subbab D. Rumus konversi serta pemisahan komponen merujuk pada Treybal 3e [S1].</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khusus yang perlu dihindari adalah memakai M_A dengan satuan g/mol ketika n_A dinyatakan dalam kg/(m²·s), tanpa konversi. Ketidakselarasan satuan menghasilkan nilai numerik yang keliru meskipun bentuk persamaannya tampak benar.</p>

  </details>

  <details>
  <summary><h3>D. Kesetaraan dan perbedaan neraca massa terhadap neraca energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini menggunakan kemiripan antara perpindahan massa dan energi untuk membantu pembaca memahami bentuk umum hukum fluks. Analogi tersebut berguna sebagai alat konseptual, tetapi tidak menghapus perbedaan fisik di antara keduanya. Perhatian khusus diberikan pada aliran ruah yang dapat menyertai perpindahan massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Fourier mengaitkan fluks kalor konduktif dengan gradien suhu.</li>
    <li>Hukum Fick dalam bentuk sederhana mengaitkan fluks difusif dengan gradien konsentrasi.</li>
    <li>Perpindahan massa dapat mencakup aliran ruah Stefan, yang tidak boleh diabaikan hanya karena fluks difusif telah dihitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluks kalor konduktif q_z dan fluks massa difusif J_A sama-sama dapat ditulis sebagai koefisien transport dikalikan gradien dengan tanda negatif. Tanda tersebut menunjukkan bahwa transport difusif atau konduktif berlangsung berlawanan arah terhadap kenaikan besaran penggerak. Dalam perpindahan massa, gerak ruah akibat penambahan atau pengurangan spesies dapat menghasilkan kontribusi aliran Stefan. Analogi neraca massa-energi dibahas pada Welty 7e [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk Fourier satu dimensi ialah q_z = −k(dT/dz), sedangkan bentuk Fick sederhana ialah J_A,z = −D_AB(dc_A/dz). Untuk analisis massa, tentukan dahulu apakah fluks yang diminta bersifat difusif atau total. Jika ada gerak ruah, jangan berhenti pada J_A; identifikasi pula kontribusi konvektif. Bandingkan struktur persamaan, lalu periksa jenis fluks dan satuan masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika k = 0,6 W/(m·K) dan dT/dz = −5 K/m, Fourier memberikan q_z = −0,6(−5) = 3 W/m². Untuk massa, ambil D_AB = 1 × 10⁻⁵ m²/s dan dc_A/dz = −20 mol/m⁴; Fick memberikan J_A,z = 2 × 10⁻⁴ mol/(m²·s). Kedua fluks positif ke arah z, tetapi satuannya berbeda. Jawaban: 3 W/m² dan 2 × 10⁻⁴ mol/(m²·s).</p>

  <h4>Batas Cakupan</h4>
  <p>Analogi ini tidak menyatakan bahwa perpindahan kalor dan massa identik. Secara khusus, pembahasan efek Stefan di sini bersifat pengenalan, bukan penyelesaian rinci untuk setiap sistem multikomponen.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab C menjelaskan pemisahan fluks total dan difusif yang diperlukan untuk memahami efek aliran ruah. Kerangka kesetaraan dan perbedaan neraca merujuk pada Welty 7e [S3].</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan bahwa kesamaan bentuk persamaan membuat q_z dan J_A dapat dipertukarkan. Keduanya memiliki besaran penggerak, koefisien, dan dimensi berbeda; analogi hanya membantu memahami pola hubungan fluks-gradien.</p>

  </details>

  <details>
  <summary><h3>E. Peta cakupan buku dan batas keilmuan perpindahan massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab penutup ini memetakan materi yang menjadi fokus buku dan membedakannya dari bidang terkait yang memerlukan pembahasan tersendiri. Batas yang jelas membantu pembaca menilai kapan konsep dasar difusi dan konveksi memadai serta kapan diperlukan rujukan tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus utama buku ialah dasar difusi, konveksi massa, fluks, dan penerapan neraca perpindahan massa.</li>
    <li>Termodinamika larutan secara penuh memerlukan perlakuan lebih luas terhadap kesetimbangan dan sifat campuran.</li>
    <li>Adsorpsi penuh dan kinetika reaksi kimia bukan cakupan utama pembahasan dasar ini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan keilmuan berarti kumpulan pertanyaan dan model yang dibahas secara memadai dalam suatu buku. Di sini, model transport menguraikan bagaimana spesies berpindah melalui difusi molekuler dan konveksi. Batas buku ini adalah bukan termodinamika larutan, adsorpsi penuh, atau kinetika reaksi. Pembatasan tersebut tidak menyatakan bahwa bidang-bidang itu tidak berhubungan; artinya, uraian lengkapnya memerlukan sumber dan kerangka tersendiri. Pemetaan ini sejalan dengan pengantar Treybal 3e [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memutuskan apakah sebuah persoalan berada dalam cakupan, ajukan tiga pertanyaan berurutan: apakah yang dicari ialah laju atau fluks perpindahan; apakah mekanisme utamanya difusi atau aliran ruah; dan apakah data komposisi serta kondisi batas telah tersedia. Jika persoalan meminta kesetimbangan larutan rinci, kapasitas adsorpsi lengkap, atau laju reaksi intrinsik, tandai kebutuhan teori tambahan sebelum menyusun neraca transport.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal meminta laju difusi A melalui film gas dengan D_AB, ketebalan film, dan konsentrasi pada kedua sisi telah diketahui. Ini termasuk cakupan dasar: gunakan gradien konsentrasi dan hubungan fluks difusif. Sebaliknya, jika soal meminta laju reaksi permukaan dari mekanisme elementer yang belum diberikan, informasi transport saja tidak cukup. Jawaban klasifikasi: kasus pertama termasuk; kasus kedua memerlukan kajian kinetika.</p>

  <h4>Batas Cakupan</h4>
  <p>Perpindahan massa tetap dapat berinteraksi dengan kesetimbangan, adsorpsi, dan reaksi. Buku ini membatasi kedalaman bahasan bidang tersebut agar perhatian utama tetap pada prinsip transport dan neraca dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Peta ini merangkum konsep subbab A–D: komposisi, mekanisme, besaran fluks, dan neraca. Pembaca dapat menggunakannya untuk menentukan kapan analisis transport perlu dilengkapi teori dari bidang lain.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap semua soal yang melibatkan perubahan konsentrasi otomatis hanya soal difusi. Perubahan itu dapat disebabkan oleh aliran, reaksi, atau kesetimbangan; kenali pertanyaan inti dan kebutuhan datanya sebelum memilih model.</p>

  </details>
</details>

<details>
<summary><h2>Bab 2: Hukum Fick Pertama dan Difusi Molekuler Tunak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan antara gradien komposisi dan fluks difusi molekuler pada campuran gas biner. Pembahasan mencakup difusi balik ekuimolar, difusi melalui gas stagnan, serta pengaruh suhu dan tekanan.</p>

<details>
<summary><h3>A. Formulasi hukum Fick pertama untuk campuran biner</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami hukum Fick pertama untuk difusi molekuler tunak satu dimensi dan membedakan fluks difusi relatif terhadap kecepatan molar rata-rata dari fluks molar total.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Campuran biner A–B dan arah koordinat z.</li>
<li>Hubungan fluks difusi dengan gradien fraksi mol A.</li>
<li>Makna tanda negatif dalam konvensi arah fluks.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>J<sub>A</sub><sup>*</sup> adalah fluks molar difusi A relatif terhadap kecepatan molar rata-rata campuran, dalam mol/(m²·s). c ialah konsentrasi molar total, x<sub>A</sub> fraksi mol A, dan D<sub>AB</sub> difusivitas molekuler A dalam B. Untuk koordinat z yang positif, konsentrasi A yang menurun ke arah z menghasilkan fluks A positif ke arah z.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hukum Fick I: J<sub>A</sub><sup>*</sup> = −c D<sub>AB</sub> d(x<sub>A</sub>)/dz. Tanda negatif menyatakan fluks difusi mengarah menuruni gradien konsentrasi, bukan melawan arah koordinat secara otomatis. Untuk keadaan tunak, c dan D<sub>AB</sub> konstan, serta jarak L, integrasi memberi J<sub>A</sub><sup>*</sup> = cD<sub>AB</sub>(x<sub>A1</sub>−x<sub>A2</sub>)/L. Prosedurnya: tetapkan arah z, identifikasi komposisi di kedua ujung, tentukan c dan D<sub>AB</sub>, lalu hitung gradien dan fluks.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil c = 40 mol/m³, D<sub>AB</sub> = 1,0×10⁻⁵ m²/s, L = 0,02 m, x<sub>A1</sub> = 0,30, dan x<sub>A2</sub> = 0,10. Maka J<sub>A</sub><sup>*</sup> = 40(1,0×10⁻⁵)(0,20/0,02) = 4,0×10⁻³ mol/(m²·s), menuju komposisi yang lebih rendah. Formulasi ini sejalan dengan Cussler 3e [S2].</p>

<h4>Batas Cakupan</h4>
<p>Persamaan tersebut menyatakan fluks difusi relatif; jika campuran bergerak secara keseluruhan, fluks total juga mencakup kontribusi konvektif.</p>

<h4>Keterkaitan</h4>
<p>Kasus khusus campuran yang bergerak tanpa fluks molar bersih dibahas pada subbab B.</p>

<h4>Kesalahan umum</h4>
<p>Menghilangkan tanda negatif lalu menyimpulkan arah fluks hanya dari urutan label 1 dan 2, tanpa terlebih dahulu menetapkan sumbu z.</p>

</details>

<details>
<summary><h3>B. Difusi balik ekuimolar (equimolar counterdiffusion)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menurunkan kondisi fluks molar berlawanan yang sama besar ketika dua gas berdifusi melalui pipa penghubung, sementara tekanan total di kedua ruang sama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Difusi A ke satu arah dan B ke arah sebaliknya.</li>
<li>Hubungan antara fluks difusi dan fluks molar total.</li>
<li>Penerapan hukum Fick pada konsentrasi total konstan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>N<sub>A</sub> dan N<sub>B</sub> menyatakan fluks molar total masing-masing komponen terhadap koordinat tetap. J<sub>A</sub><sup>*</sup> dan J<sub>B</sub><sup>*</sup> adalah fluks difusinya relatif terhadap kecepatan molar rata-rata. x<sub>i</sub> adalah fraksi mol komponen i; z positif diarahkan dari ruang kaya A menuju ruang kaya B.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Di dalam pipa, N<sub>A</sub> = J<sub>A</sub><sup>*</sup> + x<sub>A</sub>(N<sub>A</sub>+N<sub>B</sub>). Untuk difusi balik ekuimolar, jumlah fluks molar bersih N<sub>A</sub>+N<sub>B</sub> = 0, sehingga N<sub>A</sub> = J<sub>A</sub><sup>*</sup> dan N<sub>B</sub> = J<sub>B</sub><sup>*</sup>. Dengan hukum Fick, N<sub>A</sub> = −cD<sub>AB</sub> dx<sub>A</sub>/dz. Tekanan sama di kedua ruang dan tidak ada beda tekanan sepanjang pipa menghilangkan dorongan aliran molar total dalam model ini. Pada c dan D konstan, integrasi sepanjang L menghasilkan N<sub>A</sub> = cD<sub>AB</sub>(x<sub>A1</sub>−x<sub>A2</sub>)/L; karena fluks total bersih nol, N<sub>A</sub> = −N<sub>B</sub>. Penurunan ini dibahas oleh Incropera 8e [S1].</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk c = 40 mol/m³, D<sub>AB</sub> = 1,0×10⁻⁵ m²/s, L = 0,10 m, x<sub>A1</sub> = 0,60, dan x<sub>A2</sub> = 0,20, diperoleh N<sub>A</sub> = 40(1,0×10⁻⁵)(0,40/0,10) = 1,6×10⁻³ mol/(m²·s). Jadi, N<sub>B</sub> = −1,6×10⁻³ mol/(m²·s).</p>

<h4>Batas Cakupan</h4>
<p>Model mengandaikan keadaan tunak, tekanan total seragam, dan tidak ada reaksi kimia di dalam pipa.</p>

<h4>Keterkaitan</h4>
<p>Berbeda dari kondisi ini, subbab C menetapkan salah satu komponen tidak memiliki fluks molar total.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan N<sub>A</sub> = −N<sub>B</sub> dengan ketiadaan difusi. Justru masing-masing komponen berdifusi, tetapi fluks molar total keduanya saling meniadakan.</p>

</details>

<details>
<summary><h3>C. Difusi komponen A melalui komponen B stagnan (efek Stefan)</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan mengapa penguapan A ke dalam B yang stagnan menghasilkan hubungan fluks berbentuk logaritmik, bukan bentuk linear sederhana.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Arti B stagnan sebagai N<sub>B</sub> = 0.</li>
<li>Gerak molar total campuran akibat perpindahan A.</li>
<li>Faktor koreksi logaritmik pada fluks Stefan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>A adalah uap yang menguap dari permukaan cairan, sedangkan B merupakan gas yang tidak menembus antarmuka dan stagnan dalam arah z. y<sub>A</sub> adalah fraksi mol A dalam fase gas, c konsentrasi molar total, dan L panjang lintasan difusi. N<sub>A</sub> diukur positif menjauhi permukaan cairan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Fluks total A dalam campuran biner memenuhi N<sub>A</sub> = −cD<sub>AB</sub>dy<sub>A</sub>/dz + y<sub>A</sub>(N<sub>A</sub>+N<sub>B</sub>). Dengan N<sub>B</sub> = 0, suku konvektif menjadi y<sub>A</sub>N<sub>A</sub>. Menata ulang memberi N<sub>A</sub>(1−y<sub>A</sub>) = −cD<sub>AB</sub>dy<sub>A</sub>/dz. Integrasi dari permukaan, y<sub>A1</sub>, sampai ujung kolom, y<sub>A2</sub>, menghasilkan N<sub>A</sub> = (cD<sub>AB</sub>/L) ln[(1−y<sub>A2</sub>)/(1−y<sub>A1</sub>)]. Bentuk logaritmik ini merupakan koreksi Stefan terhadap difusi melalui B stagnan; tahap hitungnya ialah menentukan kedua fraksi mol, menghitung rasio komplemennya, mengambil logaritma natural, lalu mengalikan cD<sub>AB</sub>/L. Rujukan pembahasan ini ialah Treybal 3e [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk cD<sub>AB</sub>/L = 0,010 mol/(m²·s), y<sub>A1</sub> = 0,20, dan y<sub>A2</sub> = 0,05, N<sub>A</sub> = 0,010 ln(0,95/0,80) = 1,72×10⁻³ mol/(m²·s), menuju keluar dari permukaan.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan menganggap gas ideal, tekanan total dan suhu seragam, difusivitas konstan, serta keadaan tunak satu dimensi.</p>

<h4>Keterkaitan</h4>
<p>Subbab D menerapkan perhitungan fluks pada uap air yang melewati celah udara dengan komponen udara stagnan.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan N<sub>A</sub> = −N<sub>B</sub> dalam persoalan ini; pada efek Stefan, syaratnya adalah N<sub>B</sub> = 0, sehingga A menimbulkan aliran molar total.</p>

</details>

<details>
<summary><h3>D. Studi kasus difusi uap air melewati celah udara 5 cm</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan model difusi uap air melalui udara stagnan pada celah sepanjang 5 cm serta mengubah fluks molar menjadi fluks massa.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Konversi tekanan parsial menjadi konsentrasi uap air.</li>
<li>Penggunaan persamaan Stefan untuk udara stagnan.</li>
<li>Konversi N<sub>A</sub> menjadi m″ dalam satuan per jam.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Uap air adalah A dan udara diperlakukan sebagai B stagnan. T = 298,15 K, P<sub>A1</sub> = 3,17 kPa di permukaan air, P<sub>A2</sub> = 0 pada ujung celah, L = 0,05 m, dan D<sub>AB</sub> = 2,6×10⁻⁵ m²/s. Tekanan total yang digunakan ialah 101,325 kPa; R = 8,314 J/(mol·K). Nilai hasil yang dituju adalah C<sub>A1</sub> = 1,2788 mol/m³.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pertama, hukum gas ideal memberi C<sub>A1</sub> = P<sub>A1</sub>/(RT) = 3170/[8,314(298,15)] = 1,2788 mol/m³. Lalu y<sub>A1</sub> = P<sub>A1</sub>/P = 3,17/101,325, sedangkan y<sub>A2</sub> = 0. Konsentrasi total c = P/(RT). Terapkan N<sub>A</sub> = (cD<sub>AB</sub>/L) ln[(1−y<sub>A2</sub>)/(1−y<sub>A1</sub>)]; hasilnya N<sub>A</sub> = 6,756×10⁻⁴ mol/(m²·s). Untuk fluks massa, kalikan dengan massa molar air 0,018015 kg/mol dan 3600 s/jam: m″ = 0,0438 kg/(m²·jam). Kasus ini mengacu pada Incropera 8e [S1].</p>

<h4>Contoh &amp; latihan</h4>
<p>Hasil perhitungan kasus adalah C<sub>A1</sub> = 1,2788 mol/m³, N<sub>A</sub> = 6,756×10⁻⁴ mol/(m²·s), dan m″ = 0,0438 kg/(m²·jam). Periksa konsistensi dengan mengalikan kembali fluks molar dengan massa molar dan 3600.</p>

<h4>Batas Cakupan</h4>
<p>Nilai tersebut berlaku untuk data dan asumsi model yang dinyatakan; perubahan tekanan total, suhu, atau kondisi ujung dapat mengubah hasil.</p>

<h4>Keterkaitan</h4>
<p>Subbab E menguraikan cara suhu, tekanan, difusivitas, panjang celah, dan gradien tekanan parsial memengaruhi laju.</p>

<h4>Kesalahan umum</h4>
<p>Mengonversi kPa menjadi Pa pada pembilang tetapi memasukkan R dalam satuan yang tidak konsisten, sehingga konsentrasi meleset tiga orde besaran.</p>

</details>

<details>
<summary><h3>E. Pengaruh suhu dan tekanan pada difusi gas biner</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengevaluasi bagaimana suhu dan tekanan memengaruhi laju difusi gas biner melalui pengaruhnya pada difusivitas dan gradien tekanan parsial.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Ketergantungan difusivitas gas pada suhu dan tekanan.</li>
<li>Peran rasio D<sub>AB</sub>/L dalam fluks.</li>
<li>Pemisahan perubahan sifat transport dari perubahan gaya pendorong.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D<sub>AB</sub> ialah difusivitas biner, L panjang lintasan, dan ΔP<sub>A</sub> = P<sub>A1</sub>−P<sub>A2</sub> beda tekanan parsial A. P adalah tekanan total, T suhu mutlak, R konstanta gas, sedangkan N<sub>A</sub> menyatakan laju molar per satuan luas. Untuk gas ideal, konsentrasi total c = P/(RT).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan difusi dengan fluks ekuimolar, N<sub>A</sub> = (D<sub>AB</sub>/L)ΔC<sub>A</sub> = [D<sub>AB</sub>/(RTL)]ΔP<sub>A</sub>. Dengan demikian, laju bergantung pada rasio D<sub>AB</sub>/L serta gradien tekanan parsial, bukan pada D<sub>AB</sub> saja. Untuk gas biner encer pada kondisi yang sebanding, hubungan empiris yang lazim ialah D<sub>AB</sub> ∝ T<sup>3/2</sup>/P. Evaluasi perubahan dilakukan dengan menghitung D baru dari kondisi T dan P, menentukan ΔP<sub>A</sub> dan L, kemudian membandingkan N<sub>A</sub> baru terhadap nilai awal. Jika yang tetap adalah fraksi mol, kenaikan P juga menaikkan ΔP<sub>A</sub>; jika beda tekanan parsial dipertahankan, kenaikan P dapat menurunkan D<sub>AB</sub>. Pembahasan pengaruh kondisi ini merujuk Welty 7e [S3].</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada T dan ΔP<sub>A</sub> tetap, tekanan total dinaikkan dua kali dan D<sub>AB</sub> mengikuti ketergantungan 1/P. Maka D baru menjadi setengah nilai awal dan N<sub>A</sub> juga menjadi setengahnya. Jika, sebaliknya, fraksi mol dijaga tetap sehingga ΔP<sub>A</sub> ikut berlipat dua, kedua perubahan saling mengimbangi dan fluks tetap sama.</p>

<h4>Batas Cakupan</h4>
<p>Ketergantungan pangkat suhu merupakan pendekatan untuk gas biner pada rentang kondisi yang sesuai, bukan hukum universal bagi semua campuran dan tekanan.</p>

<h4>Keterkaitan</h4>
<p>Perbandingan ini menjelaskan mengapa angka pada studi kasus D harus dikaitkan dengan kondisi operasi, bukan dianggap konstanta tetap.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan bahwa kenaikan tekanan selalu menaikkan atau selalu menurunkan fluks tanpa menyatakan apakah yang dijaga tetap ialah ΔP<sub>A</sub> atau fraksi mol.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Difusivitas Massa pada Fase Gas, Cair, dan Padat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan laju difusi massa pada gas, cairan, dan padatan serta menjelaskan faktor yang memengaruhi difusivitas. Pemahaman hubungan tersebut membantu memilih model dan memperkirakan waktu perpindahan massa dalam berbagai proses.</p>

<details>
<summary><h3>A. Orde magnitudo difusivitas gas, cair, dan padat</h3></summary>

<p><strong>Brief:</strong> Membandingkan skala difusivitas tiga fase untuk menilai perbedaan laju perpindahan massa.</p>

<h4>Tujuan</h4>
<p>Setelah mempelajari bagian ini, pembaca dapat membedakan orde magnitudo difusivitas dan menggunakannya untuk membuat perkiraan awal waktu difusi. Perbandingan ini bersifat tipikal, bukan nilai universal untuk semua pasangan zat.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Difusivitas biner gas, D<sub>AB</sub>, lazimnya berorde 10<sup>−5</sup> m²/s.</li>
<li>Difusivitas zat terlarut dalam cairan lazimnya berorde 10<sup>−9</sup> m²/s.</li>
<li>Dalam padatan, nilai tipikal berada pada rentang 10<sup>−11</sup> hingga 10<sup>−14</sup> m²/s.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D<sub>AB</sub> menyatakan difusivitas spesies A dalam medium B; satuan SI-nya m²/s. Nilainya menunjukkan skala perpindahan molekuler, sedangkan jarak dan waktu proses juga menentukan hasil nyata. Pada jarak karakteristik yang sama, koefisien yang lebih kecil menandakan difusi lebih lambat. Kisaran fase gas, cair, dan padat diringkas oleh Cussler, 3e [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk perkiraan waktu difusi satu dimensi, gunakan t ≈ L²/D, dengan L sebagai jarak karakteristik dalam meter. Langkahnya: tentukan fase, pilih D representatif, ubah L ke meter, lalu hitung L²/D dalam detik. Hubungan ini merupakan estimasi skala waktu, bukan solusi lengkap untuk geometri atau kondisi batas tertentu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika L = 1 mm = 10<sup>−3</sup> m dan D<sub>AB</sub> gas = 10<sup>−5</sup> m²/s, maka t ≈ (10<sup>−3</sup>)²/10<sup>−5</sup> = 0,1 s. Untuk cairan dengan D = 10<sup>−9</sup> m²/s pada jarak sama, t ≈ 10³ s. Jadi perkiraan waktu cairan 10<sup>4</sup> kali waktu gas.</p>

<h4>Batas Cakupan</h4>
<p>Nilai orde magnitudo tidak menggantikan data spesifik pasangan komponen, suhu, tekanan, atau struktur padatan. Jangan menafsirkan kisaran padatan sebagai nilai tunggal yang berlaku untuk semua bahan.</p>

<h4>Keterkaitan</h4>
<p>Perbedaan skala ini menjadi dasar untuk bagian B dan C, yang membahas prediksi lebih terarah pada gas dan cairan, serta bagian D dan E mengenai mekanisme dan suhu pada padatan.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah membandingkan angka tanpa memeriksa satuannya atau menyimpulkan bahwa semua zat pada fase yang sama memiliki D identik. Pastikan pula bahwa perhitungan waktu memakai kuadrat jarak, bukan jarak linear.</p>

</details>

<details>
<summary><h3>B. Estimasi difusivitas gas biner menggunakan korelasi Chapman–Enskog</h3></summary>

<p><strong>Brief:</strong> Menggunakan kecenderungan suhu dan tekanan untuk memperkirakan difusivitas gas biner pada tekanan rendah hingga sedang.</p>

<h4>Tujuan</h4>
<p>Pembaca diharapkan mampu menjelaskan arah perubahan D<sub>AB</sub> saat suhu atau tekanan berubah dan melakukan estimasi rasio sederhana. Korelasi Chapman–Enskog menyediakan dasar perhitungan yang lebih lengkap ketika parameter molekuler tersedia (Welty, 7e [S3]).</p>

<h4>Poin bahasan</h4>
<ul>
<li>Untuk gas bertekanan rendah hingga sedang, D<sub>AB</sub> berbanding kira-kira dengan T<sup>3/2</sup>/P.</li>
<li>Kenaikan suhu cenderung menaikkan difusivitas gas.</li>
<li>Kenaikan tekanan cenderung menurunkan difusivitas gas pada rentang penerapan tersebut.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>T adalah suhu mutlak dalam kelvin, P tekanan absolut, dan D<sub>AB</sub> difusivitas A dalam B. Untuk komposisi dan pasangan gas yang sama, rasio nilai pada dua keadaan dapat dihitung tanpa konstanta korelasi, selama keadaan masih berada dalam rentang pendekatan. Bentuk proporsional ini bukan persamaan lengkap untuk semua kondisi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan D<sub>2</sub>/D<sub>1</sub> ≈ (T<sub>2</sub>/T<sub>1</sub>)<sup>3/2</sup>(P<sub>1</sub>/P<sub>2</sub>). Masukkan suhu dalam kelvin dan tekanan pada satuan yang sama. Hitung rasio suhu berpangkat 3/2, kalikan rasio tekanan, lalu kalikan hasilnya dengan D<sub>1</sub> untuk memperoleh D<sub>2</sub>. Kecenderungan pokoknya ialah D<sub>AB</sub> ~ T<sup>3/2</sup>/P.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan D<sub>1</sub> = 1,0 × 10<sup>−5</sup> m²/s pada T<sub>1</sub> = 300 K dan P<sub>1</sub> = 1 bar. Estimasikan pada T<sub>2</sub> = 600 K dan P<sub>2</sub> = 2 bar. Rasio suhu berpangkat ialah 2<sup>3/2</sup> ≈ 2,83; rasio tekanan 1/2. Maka D<sub>2</sub> ≈ 1,0 × 10<sup>−5</sup> × 1,415 = 1,42 × 10<sup>−5</sup> m²/s.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan rasio ini mengasumsikan pasangan gas dan parameter molekul tetap. Pendekatan tidak boleh diekstrapolasi begitu saja ke tekanan tinggi atau kondisi yang memerlukan model gas nonideal.</p>

<h4>Keterkaitan</h4>
<p>Hasil estimasi gas dapat dibandingkan dengan nilai tipikal pada bagian A. Pengaruh suhu di sini juga memberi kontras terhadap difusi padatan yang mengikuti bentuk Arrhenius pada bagian E.</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan suhu Celsius langsung ke pangkat 3/2 menghasilkan rasio yang keliru; konversikan dahulu ke kelvin. Kekeliruan lain ialah membalik rasio tekanan sehingga prediksi justru menunjukkan D meningkat saat tekanan naik.</p>

</details>

<details>
<summary><h3>C. Difusivitas dalam cairan dan persamaan Stokes–Einstein</h3></summary>

<p><strong>Brief:</strong> Menghubungkan mobilitas molekul terlarut dengan viskositas pelarut dan ukuran molekul.</p>

<h4>Tujuan</h4>
<p>Bagian ini membekali pembaca untuk menafsirkan pengaruh hambatan aliran cairan dan jari-jari molekul terhadap difusivitas. Persamaan Stokes–Einstein memberi model ideal untuk menggambarkan hubungan tersebut (Cussler, 3e [S2]).</p>

<h4>Poin bahasan</h4>
<ul>
<li>Viskositas dinamik yang lebih besar umumnya berkaitan dengan difusivitas lebih kecil.</li>
<li>Jari-jari hidrodinamik zat terlarut yang lebih besar juga menurunkan difusivitas.</li>
<li>Suhu memengaruhi D melalui energi termal dan dapat memengaruhi viskositas pelarut.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dalam bentuk Stokes–Einstein, D = k<sub>B</sub>T/(6πμr). D adalah difusivitas dalam m²/s, k<sub>B</sub> konstanta Boltzmann (1,380649 × 10<sup>−23</sup> J/K), T suhu mutlak, μ viskositas dinamik (Pa·s), dan r jari-jari hidrodinamik partikel terlarut (m). Persamaan ini mengandaikan model partikel sferis dalam medium kontinu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan dua kondisi, gunakan D<sub>2</sub>/D<sub>1</sub> = (T<sub>2</sub>/T<sub>1</sub>)(μ<sub>1</sub>/μ<sub>2</sub>)(r<sub>1</sub>/r<sub>2</sub>). Masukkan suhu dalam kelvin, viskositas dalam Pa·s, dan jari-jari dalam meter. Jika semua besaran diketahui, substitusi ke persamaan langsung menghasilkan D; periksa konsistensi satuan sebelum menafsirkan hasil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada T = 298 K, ambil μ = 1,00 × 10<sup>−3</sup> Pa·s dan r = 1,00 × 10<sup>−9</sup> m. Maka D = (1,380649 × 10<sup>−23</sup> × 298)/(6π × 1,00 × 10<sup>−3</sup> × 1,00 × 10<sup>−9</sup>) ≈ 2,18 × 10<sup>−10</sup> m²/s. Jika μ menjadi dua kali lipat pada suhu sama, model memberi D ≈ 1,09 × 10<sup>−10</sup> m²/s.</p>

<h4>Batas Cakupan</h4>
<p>Model ini merupakan pendekatan, terutama untuk molekul kecil, larutan pekat, atau sistem ketika interaksi spesifik dan struktur pelarut penting. Gunakan data eksperimen atau korelasi yang sesuai bila asumsi partikel sferis tidak memadai.</p>

<h4>Keterkaitan</h4>
<p>Bagian A menunjukkan bahwa difusivitas cairan tipikal lebih kecil daripada gas. Persamaan ini menjelaskan salah satu alasan praktisnya: gerak zat terlarut menghadapi hambatan viskos dalam pelarut.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyamakan diameter dengan jari-jari saat memakai rumus. Menggunakan diameter dua kali r akan memberi hasil D setengah dari nilai yang benar; satuan viskositas yang tidak diubah ke Pa·s juga mengacaukan skala hasil.</p>

</details>

<details>
<summary><h3>D. Mekanisme difusi dalam padatan: interstisi dan vakansi</h3></summary>

<p><strong>Brief:</strong> Menjelaskan dua mekanisme perpindahan atom dalam padatan dan kaitannya dengan transport melalui bahan polimer.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan difusi interstisi dari difusi vakansi serta mengaitkan mekanisme tersebut dengan contoh metalurgi dan membran. Mekanisme yang dominan bergantung pada ukuran spesies, struktur kisi, dan kondisi bahan (Incropera, 8e [S1]).</p>

<h4>Poin bahasan</h4>
<ul>
<li>Difusi interstisi berlangsung ketika atom kecil berpindah di antara posisi kisi utama.</li>
<li>Difusi vakansi melibatkan lompatan atom ke posisi kisi kosong yang berdekatan.</li>
<li>Permeabilitas membran polimer bergantung pada perpindahan molekul di dalam bahan polimer.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Interstisi adalah ruang antarposisi kisi yang dapat ditempati atom kecil; vakansi adalah posisi kisi utama yang kosong. Pada baja austenitik, karbon dapat berpindah melalui posisi interstisial di antara atom besi. Dalam membran polimer, permeasi mencakup pelarutan spesies ke bahan dan difusi melaluinya; sifat membran tidak dapat diringkas hanya dari difusivitas satu komponen.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperkirakan fluks dengan pendekatan Fick satu dimensi, gunakan J<sub>A</sub> = −D<sub>AB</sub>(ΔC<sub>A</sub>/L), dengan gradien konsentrasi diwakili perubahan konsentrasi ΔC<sub>A</sub> sepanjang ketebalan L. Tentukan dahulu mekanisme yang relevan, lalu pilih D yang sesuai, hitung gradien, dan terapkan tanda negatif yang menunjukkan fluks menuju konsentrasi lebih rendah. Model ini menyederhanakan struktur mikro.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk ilustrasi, anggap karbon berdifusi melalui lapisan austenitik setebal L = 1,0 × 10<sup>−3</sup> m dengan D = 1,0 × 10<sup>−11</sup> m²/s dan ΔC<sub>A</sub> = 2,0 mol/m³. Gradien besarnya 2,0 × 10³ mol/m⁴, sehingga J<sub>A</sub> = −2,0 × 10<sup>−8</sup> mol/(m²·s). Tanda negatif menunjukkan arah menuju konsentrasi yang lebih rendah.</p>

<h4>Batas Cakupan</h4>
<p>Contoh fluks memakai koefisien konstan dan perubahan konsentrasi linear. Tidak dibahas secara rinci pengaruh batas butir, cacat kisi, komposisi paduan, atau perubahan struktur membran.</p>

<h4>Keterkaitan</h4>
<p>Nilai D pada padatan umumnya jauh lebih kecil daripada nilai pada gas dan cairan, seperti dirangkum pada bagian A. Bagian E menerangkan bagaimana suhu dapat mengubah difusivitas padat tersebut.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap semua atom dalam padatan bergerak lewat mekanisme yang sama mengabaikan perbedaan ukuran dan posisi kisi. Pada contoh fluks, menghilangkan tanda negatif juga menghapus informasi arah perpindahan, meskipun besar fluksnya tetap dapat dihitung.</p>

</details>

<details>
<summary><h3>E. Ketergantungan difusivitas padatan terhadap suhu (hukum Arrhenius)</h3></summary>

<p><strong>Brief:</strong> Memakai hukum Arrhenius untuk menilai perubahan difusivitas padatan akibat perubahan suhu.</p>

<h4>Tujuan</h4>
<p>Bagian ini mengajarkan penggunaan energi aktivasi untuk membandingkan difusivitas pada dua suhu serta menafsirkan pengaruhnya terhadap perlakuan permukaan. Hubungan Arrhenius merupakan model penting untuk difusi dalam padatan (Incropera, 8e [S1]).</p>

<h4>Poin bahasan</h4>
<ul>
<li>Difusivitas padatan meningkat secara eksponensial terhadap kenaikan suhu mutlak pada model Arrhenius.</li>
<li>Energi aktivasi E<sub>d</sub> mengatur sensitivitas D terhadap perubahan suhu.</li>
<li>Perubahan D dapat mengubah skala waktu perpindahan zat selama perlakuan permukaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan Arrhenius adalah D = D₀ exp(−E<sub>d</sub>/(RT)). D₀ ialah faktor pra-eksponensial dengan satuan yang sama seperti D, E<sub>d</sub> energi aktivasi dalam J/mol, R = 8,314 J/(mol·K), dan T suhu mutlak dalam kelvin. Untuk bahan dan mekanisme yang sama, D₀ dan E<sub>d</sub> dianggap konstan dalam rentang yang dipakai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua suhu, eliminasi D₀ dengan D<sub>2</sub>/D<sub>1</sub> = exp[(E<sub>d</sub>/R)(1/T<sub>1</sub> − 1/T<sub>2</sub>)]. Ubah suhu ke kelvin, hitung selisih kebalikan suhu, kalikan dengan E<sub>d</sub>/R, lalu ambil eksponensialnya. Kalikan rasio tersebut dengan D<sub>1</sub> jika nilai absolut pada keadaan kedua diperlukan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil E<sub>d</sub> = 80 kJ/mol, T<sub>1</sub> = 800 K, T<sub>2</sub> = 900 K, dan D<sub>1</sub> = 1,0 × 10<sup>−14</sup> m²/s. Eksponen = (80.000/8,314)(1/800 − 1/900) ≈ 1,335. Maka D<sub>2</sub>/D<sub>1</sub> ≈ e<sup>1,335</sup> ≈ 3,80 dan D<sub>2</sub> ≈ 3,80 × 10<sup>−14</sup> m²/s.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini menganggap mekanisme difusi dan parameter Arrhenius tidak berubah pada rentang suhu. Perubahan fase, komposisi, atau mekanisme dapat membuat satu pasangan parameter tidak lagi memadai.</p>

<h4>Keterkaitan</h4>
<p>Dalam perlakuan permukaan, D yang lebih besar pada suhu lebih tinggi dapat mempercepat penetrasi zat, tetapi hasil proses juga ditentukan oleh lama pemanasan, geometri, dan kondisi batas konsentrasi.</p>

<h4>Kesalahan umum</h4>
<p>Menukar urutan (1/T<sub>1</sub> − 1/T<sub>2</sub>) membalik tanda eksponen dan memprediksi penurunan D untuk kenaikan suhu. Pastikan pula E<sub>d</sub> dan R memakai satuan energi yang konsisten serta suhu dinyatakan dalam kelvin.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Difusi Tak Tunak dan Kedalaman Penetrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perubahan konsentrasi terhadap waktu akibat difusi dan cara memperkirakan jarak penetrasinya. Hasilnya membantu membedakan pengangkutan yang dapat berlangsung melalui difusi saja dari proses yang memerlukan pencampuran tambahan.</p>

<details>
<summary><h3>A. Penurunan hukum Fick kedua dari neraca massa diferensial</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menurunkan persamaan difusi tak tunak satu dimensi dari neraca massa diferensial dan menyatakan asumsi yang membuat bentuk persamaan menjadi sederhana.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Neraca komponen A pada elemen tipis berketebalan dz.</li>
<li>Hubungan fluks difusi dengan gradien konsentrasi melalui hukum Fick I.</li>
<li>Pengaruh isotropi, difusivitas konstan, dan ketiadaan reaksi kimia.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan c<sub>A</sub> adalah konsentrasi molar A, t waktu, z koordinat ruang, dan N<sub>Az</sub> fluks molar A dalam arah z. D<sub>AB</sub> menyatakan difusivitas A dalam B. Neraca pada elemen dengan luas penampang S berbunyi: akumulasi = fluks masuk − fluks keluar, tanpa pembentukan atau konsumsi oleh reaksi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Secara diferensial, ∂c<sub>A</sub>/∂t = −∂N<sub>Az</sub>/∂z. Untuk medium isotropik dengan D<sub>AB</sub> konstan, hukum Fick I memberi N<sub>Az</sub> = −D<sub>AB</sub>∂c<sub>A</sub>/∂z. Substitusi menghasilkan Hukum Fick II: ∂c<sub>A</sub>/∂t = D<sub>AB</sub> ∂²c<sub>A</sub>/∂z². Langkah ini mengandaikan tidak ada reaksi kimia, aliran konvektif, atau variasi spasial D. Bentuk tersebut sejalan dengan neraca transpor diferensial [S1] (Incropera 8e).</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika gradien fluks berubah sebesar 0,020 mol m⁻⁴ s⁻¹ pada suatu titik, persamaan neraca memberi ∂c<sub>A</sub>/∂t = −0,020 mol m⁻³ s⁻¹. Tanda negatif menunjukkan penurunan lokal konsentrasi akibat fluks bersih ke luar. Latihan: tunjukkan bagaimana munculnya laju reaksi r<sub>A</sub> menambah suku sumber pada neraca.</p>

<h4>Batas Cakupan</h4>
<p>Penurunan ini terbatas pada satu dimensi dan D konstan; medium berpori, anisotropik, atau dengan reaksi memerlukan persamaan yang disesuaikan.</p>

<h4>Keterkaitan</h4>
<p>Persamaan ini menjadi dasar bagi solusi fungsi galat pada subbab B dan perhitungan penetrasi pada subbab C–D.</p>

<h4>Kesalahan umum</h4>
<p>Menghilangkan tanda negatif pada hukum Fick I dapat membalik arah fluks. Selain itu, bentuk akhir tidak berlaku otomatis jika D bergantung pada posisi atau konsentrasi.</p>

</details>

<details>
<summary><h3>B. Solusi fungsi galat (error function) pada medium semi-tak-hingga</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan solusi fungsi galat untuk menggambarkan perubahan konsentrasi setelah permukaan medium mengalami kontak mendadak dengan lingkungan berkonsentrasi tetap.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Makna medium semi-tak-hingga dan kondisi awal seragam.</li>
<li>Profil konsentrasi yang bergantung pada z/√t.</li>
<li>Penafsiran kedalaman karakteristik melalui argumen fungsi galat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>z adalah jarak dari permukaan ke dalam medium, t waktu sejak kontak, D<sub>AB</sub> difusivitas, C<sub>s</sub> konsentrasi permukaan, dan C<sub>i</sub> konsentrasi awal di bagian dalam. Fungsi galat didefinisikan sebagai erf(x) = (2/√π)∫<sub>0</sub><sup>x</sup>e<sup>−u²</sup>du. Medium semi-tak-hingga dianggap cukup tebal sehingga perubahan belum mencapai batas belakangnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk kontak mendadak yang menetapkan C<sub>s</sub> pada z = 0, solusi Hukum Fick II ialah (C − C<sub>s</sub>)/(C<sub>i</sub> − C<sub>s</sub>) = erf(z/(2√(D<sub>AB</sub>t))). Prosedurnya: tetapkan C<sub>i</sub>, C<sub>s</sub>, D, dan t; hitung ξ = z/(2√Dt); kemudian evaluasi erf(ξ) untuk memperoleh C. Pada permukaan ξ = 0 dan C = C<sub>s</sub>; jauh di dalam, erf(ξ) mendekati satu sehingga C mendekati C<sub>i</sub>. Formulasi solusi ini dibahas dalam [S2] (Cussler 3e).</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil C<sub>s</sub> = 10, C<sub>i</sub> = 2 satuan konsentrasi dan z/(2√Dt) = 0,5. Karena erf(0,5) ≈ 0,5205, maka C = 10 + (2 − 10)(0,5205) ≈ 5,84 satuan. Latihan: tentukan konsentrasi ketika argumen fungsi galat sama dengan satu.</p>

<h4>Batas Cakupan</h4>
<p>Solusi mengandaikan D tetap, permukaan berkonsentrasi konstan, dan sifat medium seragam; perubahan kondisi batas memerlukan solusi lain.</p>

<h4>Keterkaitan</h4>
<p>Profil ini mengubah ukuran penetrasi √(Dt) menjadi distribusi konsentrasi yang dapat dihitung, bukan sekadar jarak perkiraan.</p>

<h4>Kesalahan umum</h4>
<p>Menukar C<sub>i</sub> dan C<sub>s</sub> mengubah profil secara keliru. Argumen erf juga harus tak berdimensi; z tidak boleh dimasukkan tanpa dibagi 2√(Dt).</p>

</details>

<details>
<summary><h3>C. Studi kasus penetrasi CO₂ ke dalam air selama 1 jam</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memperkirakan panjang difusi karakteristik CO₂ dalam air selama satu jam dengan menggunakan difusivitas yang diberikan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Konversi waktu dari jam menjadi sekon.</li>
<li>Perhitungan panjang karakteristik 2√(Dt).</li>
<li>Makna hasil sebagai ukuran skala, bukan batas konsentrasi yang tajam.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D adalah difusivitas CO₂ dalam air, t durasi proses, dan ℓ<sub>p</sub> = 2√(Dt) panjang penetrasi karakteristik menurut skala solusi difusi. Nilai ini tidak menyatakan bahwa seluruh air sampai kedalaman tersebut memiliki konsentrasi seragam; profil sebenarnya berubah kontinu menurut fungsi galat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan D = 1,9×10⁻⁹ m²/s dan t = 3.600 s. Pertama, Dt = (1,9×10⁻⁹)(3.600) = 6,84×10⁻⁶ m². Berikutnya, √(Dt) = 2,615×10⁻³ m. Maka ℓ<sub>p</sub> = 2(2,615×10⁻³) m = 5,23×10⁻³ m = 5,23 mm. Dengan demikian, untuk CO₂ dalam air selama 1 jam, 2√(Dt) = 5,23 mm. Data dan pendekatan skala ini dirujuk pada [S2] (Cussler 3e).</p>

<h4>Contoh &amp; latihan</h4>
<p>Jawaban kasus adalah kedalaman penetrasi karakteristik 5,23 mm. Sebagai latihan, jika waktu dinaikkan menjadi empat jam dengan D tetap, panjang karakteristik menjadi dua kali nilai satu jam karena ℓ<sub>p</sub> sebanding dengan √t, yakni 10,46 mm.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan menganggap difusi molekuler tanpa pengadukan, D konstan, dan kondisi yang sesuai dengan pendekatan medium semi-tak-hingga.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan skala yang sama seperti solusi fungsi galat pada subbab B dan menyediakan pembanding bagi difusi karbon dalam baja.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan t = 1 tanpa mengubah jam menjadi sekon menghasilkan satuan yang tidak konsisten dengan D dalam m²/s. Jangan pula menyebut 5,23 mm sebagai kedalaman batas yang mutlak.</p>

</details>

<details>
<summary><h3>D. Studi kasus difusi karbon dalam baja pada 950 °C selama 10 jam</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung skala penetrasi karbon dalam baja pada temperatur 950 °C selama proses sepuluh jam dan menafsirkan hasilnya sebagai panjang karakteristik difusi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan difusivitas karbon pada temperatur yang ditetapkan.</li>
<li>Konversi waktu proses ke satuan SI.</li>
<li>Perbandingan orde penetrasi dengan kasus CO₂ dalam air.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D menyatakan difusivitas karbon dalam baja pada 950 °C, sedangkan t adalah lama perlakuan panas. Besaran ℓ<sub>p</sub> = 2√(Dt) mengukur panjang skala yang muncul dalam solusi difusi tak tunak; nilai ini tidak menggantikan penentuan profil konsentrasi atau kedalaman untuk ambang konsentrasi tertentu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Masukkan D = 1,5×10⁻¹¹ m²/s dan t = 36.000 s, setara dengan 10 jam. Hasil kali Dt = (1,5×10⁻¹¹)(36.000) = 5,4×10⁻⁷ m². Akar kuadratnya adalah √(Dt) = 7,348×10⁻⁴ m. Kalikan dua: ℓ<sub>p</sub> = 1,470×10⁻³ m = 1,47 mm. Jadi, untuk karbon dalam baja pada 950 °C selama 10 jam, 2√(Dt) = 1,47 mm. Perhitungan ini mengikuti bahasan difusi pada [S1] (Incropera 8e).</p>

<h4>Contoh &amp; latihan</h4>
<p>Jawaban eksplisit untuk kondisi yang diberikan ialah penetrasi karakteristik 1,47 mm. Jika waktu perlakuan menjadi 40 jam sementara D dianggap tetap, faktor waktu meningkat empat kali dan panjang skala meningkat dengan √4; hasilnya 2,94 mm.</p>

<h4>Batas Cakupan</h4>
<p>Nilai D diperlakukan konstan pada 950 °C. Perhitungan tidak memasukkan perubahan fasa, variasi komposisi, atau ketergantungan difusivitas terhadap suhu.</p>

<h4>Keterkaitan</h4>
<p>Kasus baja memperlihatkan bahwa waktu panjang tidak selalu berarti penetrasi besar; besar D turut menentukan skala. Hal ini melengkapi contoh fase cair pada subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan nilai D tanpa memperhatikan temperatur dapat mengubah prediksi secara berarti. Suhu 950 °C adalah kondisi data, bukan faktor yang dikalikan langsung ke dalam rumus panjang.</p>

</details>

<details>
<summary><h3>E. Perbandingan skala waktu difusi antar fase materi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan bagaimana difusivitas dan panjang lintasan menentukan waktu difusi, serta mengapa pencampuran cairan sering memerlukan pengadukan mekanis.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hubungan skala waktu dengan kuadrat jarak dan difusivitas.</li>
<li>Perbedaan laju difusi molekuler antara gas, cairan, dan padatan.</li>
<li>Peran pengadukan dalam memperpendek lintasan pencampuran pada cairan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>τ adalah waktu karakteristik difusi, L panjang lintasan, dan D difusivitas molekuler. Skala dasarnya τ ~ L²/D. Hubungan ini menyatakan kecenderungan orde besaran, bukan waktu pencampuran pasti dalam setiap geometri. Difusivitas berbeda antar fase dan kondisi, sehingga perbandingan harus memakai nilai yang sesuai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperkirakan waktu, tetapkan L dan D dalam satuan SI, lalu hitung τ ~ L²/D. Contohnya, bila lintasan diperbesar sepuluh kali dan D tetap, waktu skala menjadi seratus kali. Pada cairan, difusi molekuler relatif lambat untuk meratakan konsentrasi pada jarak makroskopik; pengadukan mekanis membangkitkan sirkulasi dan mengurangi jarak yang harus ditempuh melalui difusi saja. Perbedaan skala antar fase dan implikasi pengangkutan dibahas dalam [S2] (Cussler 3e).</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk lintasan ilustratif L = 1 mm = 10⁻³ m dan D = 10⁻⁹ m²/s, diperoleh τ ~ (10⁻³)²/(10⁻⁹) = 10³ s, atau sekitar 16,7 menit. Ini estimasi skala, bukan prediksi waktu tangki tertentu. Latihan: berapa perubahan τ jika L menjadi 3 mm? Jawab: faktor sembilan, sehingga sekitar 150 menit.</p>

<h4>Batas Cakupan</h4>
<p>Estimasi tidak memperhitungkan bentuk bejana, pola aliran, maupun daya pengaduk; waktu pencampuran aktual memerlukan analisis hidrodinamika atau data proses.</p>

<h4>Keterkaitan</h4>
<p>Skala ini menjelaskan mengapa perhitungan difusi murni pada subbab C tidak otomatis mewakili pencampuran seluruh volume cairan.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap waktu sebanding langsung dengan L mengabaikan kuadrat panjang lintasan. Kesalahan lain ialah menyamakan difusi lokal dengan pencampuran makroskopik yang dibantu konveksi.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Difusi pada Geometri Silinder, Bola, dan Material Berpori</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengaruh geometri dan struktur material terhadap hambatan serta laju difusi. Prinsip-prinsipnya diterapkan pada perpindahan melalui pipa, tetesan, pori, dan lapisan komposit.</p>

<details>
<summary><h3>A. Difusi radial tunak melalui dinding tabung dan selubung membran</h3></summary>

<p><strong>Brief:</strong> Perubahan luas lintasan difusi sepanjang arah radial membuat bentuk persamaan silinder berbeda dari difusi melalui dinding datar.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S2], Subbab ini menurunkan hambatan difusi radial pada tabung berongga dan menerapkannya untuk memperkirakan kebocoran gas atau permeasi melalui pipa plastik.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Keadaan tunak dan difusi satu dimensi radial.</li>
<li>Pengaruh jari-jari dalam, jari-jari luar, dan panjang tabung.</li>
<li>Hubungan antara beda konsentrasi, hambatan, dan laju molar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jari-jari dalam dan luar masing-masing adalah r₁ dan r₂ (m), panjang tabung L (m), serta difusivitas biner D<sub>AB</sub> (m²/s). Beda konsentrasi spesies A melintasi dinding dinyatakan ΔC<sub>A</sub> (mol/m³). Hambatan silinder ln(r₂/r₁)/(2πLD<sub>AB</sub>) memiliki satuan s/m³.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dari hukum Fick, laju molar tunak sama pada setiap permukaan silinder: laju = −2πrLD<sub>AB</sub>(dC<sub>A</sub>/dr). Integrasi dari r₁ ke r₂ menghasilkan laju = ΔC<sub>A</sub>/R, dengan R = ln(r₂/r₁)/(2πLD<sub>AB</sub>). Pastikan konsentrasi yang dipakai merujuk pada sisi dalam dan luar material.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk r₁ = 0,010 m, r₂ = 0,020 m, L = 1,0 m, D<sub>AB</sub> = 2,0 × 10⁻⁵ m²/s, dan ΔC<sub>A</sub> = 1,0 mol/m³, R = ln 2/(2π × 1,0 × 2,0 × 10⁻⁵) = 5,51 × 10³ s/m³. Laju difusi adalah 1,0/R = 1,81 × 10⁻⁴ mol/s.</p>

<h4>Batas Cakupan</h4>
<p>Model menganggap D<sub>AB</sub> konstan, dinding homogen, dan kondisi tunak. Reaksi kimia serta perubahan struktur akibat pembengkakan tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Hambatan silinder dapat dipadukan dengan hambatan lapisan lain menggunakan pendekatan seri pada subbab E.</p>

<h4>Kesalahan umum</h4>
<p>Mengganti ln(r₂/r₁) dengan selisih jari-jari mengabaikan perubahan luas permukaan terhadap radius dan menghasilkan hambatan yang keliru.</p>

</details>

<details>
<summary><h3>B. Difusi radial tunak dari partikel atau tetesan bola</h3></summary>

<p><strong>Brief:</strong> Geometri bola menyediakan model sederhana untuk perpindahan massa dari permukaan tetesan menuju udara di sekitarnya.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S2], Subbab ini menggunakan difusi radial bola untuk menghitung laju penguapan tetesan dalam udara diam, sebagai pengantar bagi model pengeringan semprot.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Perubahan luas permukaan difusi mengikuti kuadrat jarak dari pusat.</li>
<li>Konsentrasi permukaan dan konsentrasi jauh dari tetesan menentukan gaya pendorong.</li>
<li>Model tunak dapat menjadi pendekatan bagi penguapan yang berlangsung lambat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jari-jari tetesan adalah a (m), difusivitas uap dalam gas D<sub>AB</sub> (m²/s), dan konsentrasi uap pada permukaan serta jauh dari tetesan masing-masing C<sub>As</sub> dan C<sub>A∞</sub> (mol/m³). Laju penguapan ṅ<sub>A</sub> dinyatakan dalam mol/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk bola dalam medium gas luas, difusi radial tunak memberikan ṅ<sub>A</sub> = 4πD<sub>AB</sub>a(C<sub>As</sub> − C<sub>A∞</sub>). Tentukan a dan kedua konsentrasi, lalu substitusikan nilainya. Persamaan ini menganggap uap cukup encer sehingga pengaruh aliran Stefan dapat diabaikan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah tetesan berjari-jari 0,50 mm menguapkan uap dengan D<sub>AB</sub> = 2,5 × 10⁻⁵ m²/s. Jika C<sub>As</sub> − C<sub>A∞</sub> = 0,50 mol/m³, laju penguapannya adalah 4π(2,5 × 10⁻⁵)(5,0 × 10⁻⁴)(0,50) = 7,85 × 10⁻⁸ mol/s.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan menganggap tetesan berbentuk bola, konsentrasi jauh seragam, dan medan difusi quasi-tunak. Pengaruh konveksi paksa serta perubahan suhu tetesan belum dimasukkan.</p>

<h4>Keterkaitan</h4>
<p>Laju molar dapat dikonversi menjadi laju kehilangan massa dengan mengalikannya dengan massa molekul uap. Dalam pengeringan semprot, pendekatan ini menjadi dasar untuk menghitung perubahan massa tetesan terhadap waktu.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan luas permukaan 4πa² sebagai pengali langsung dalam persamaan laju mengabaikan hambatan difusi yang bertambah seiring jarak dari bola.</p>

</details>

<details>
<summary><h3>C. Difusivitas efektif pada media berpori (porositas dan tortuositas)</h3></summary>

<p><strong>Brief:</strong> Rongga pori menyediakan lintasan perpindahan, tetapi kelokan dan hambatan struktur padat dapat menurunkan difusivitas efektif.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S2], Subbab ini memperkenalkan koreksi difusivitas untuk memperkirakan transport molekul melalui bahan berpori, misalnya katalis atau membran berpori.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Porositas menyatakan fraksi volume bahan yang ditempati pori.</li>
<li>Tortuositas menggambarkan kelokan lintasan dibandingkan jarak lurus.</li>
<li>Difusivitas efektif menghubungkan struktur pori dengan fluks terukur.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Porositas ε adalah fraksi volume pori, sedangkan tortuositas τ merupakan faktor geometri tak berdimensi yang umumnya lebih besar dari satu. Difusivitas molekuler fluida adalah D<sub>AB</sub>; difusivitas efektif dalam media berpori adalah D<sub>eff</sub>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk model sederhana, D<sub>eff</sub> = (ε/τ)D<sub>AB</sub>. Hitung ε/τ, kalikan dengan D<sub>AB</sub>, lalu gunakan D<sub>eff</sub> dalam hukum Fick pada skala bahan. Koreksi ini mewakili berkurangnya luas lintasan yang tersedia dan bertambahnya panjang jalur difusi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika ε = 0,40, τ = 2,0, dan D<sub>AB</sub> = 1,8 × 10⁻⁵ m²/s, maka D<sub>eff</sub> = (0,40/2,0)(1,8 × 10⁻⁵) = 3,6 × 10⁻⁶ m²/s. Untuk ketebalan 0,010 m dan beda konsentrasi 10 mol/m³, besar fluks tunak adalah D<sub>eff</sub>ΔC/L = 3,6 × 10⁻³ mol/(m²·s).</p>

<h4>Batas Cakupan</h4>
<p>Hubungan ini merupakan pendekatan homogen untuk media dengan jaringan pori yang terhubung. Distribusi ukuran pori dan variasi lokal struktur belum dimodelkan secara eksplisit.</p>

<h4>Keterkaitan</h4>
<p>Nilai D<sub>eff</sub> dapat digunakan sebagai parameter lapisan membran saat menyusun hambatan seri pada subbab E.</p>

<h4>Kesalahan umum</h4>
<p>Mengalikan D<sub>AB</sub> dengan ετ, alih-alih membaginya dengan τ, membuat tortuositas justru tampak meningkatkan perpindahan massa.</p>

</details>

<details>
<summary><h3>D. Difusi Knudsen dalam pori berukuran nanometer</h3></summary>

<p><strong>Brief:</strong> Pada pori sangat kecil, tumbukan molekul dengan dinding dapat lebih sering daripada tumbukan antarmolekul, sehingga mekanisme difusi berubah.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S2], Subbab ini membedakan difusi molekuler dari difusi Knudsen dan menunjukkan cara memperkirakan pengaruhnya pada penyaring halus.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Rezim difusi ditentukan oleh perbandingan lintasan bebas rata-rata dengan ukuran pori.</li>
<li>Difusi Knudsen didominasi tumbukan molekul-dinding.</li>
<li>Dalam kondisi campuran, kedua mekanisme dapat diperkirakan melalui hubungan Bosanquet.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jari-jari pori adalah r<sub>p</sub> (m), suhu T (K), konstanta gas R (J/(mol·K)), dan massa molekul A adalah M<sub>A</sub> (kg/mol). D<sub>K,A</sub> menyatakan difusivitas Knudsen spesies A dalam pori lurus.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk pori silindris, D<sub>K,A</sub> = (2r<sub>p</sub>/3)√(8RT/(πM<sub>A</sub>)). Hitung kecepatan molekul rata-rata, lalu kalikan dengan 2r<sub>p</sub>/3. Jika tumbukan antarmolekul juga berarti, gunakan 1/D<sub>gab</sub> = 1/D<sub>AB</sub> + 1/D<sub>K,A</sub>; D<sub>gab</sub> lebih kecil daripada kedua nilai penyusunnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk r<sub>p</sub> = 5 nm, T = 300 K, dan M<sub>A</sub> = 0,028 kg/mol, kecepatan molekul sekitar 476 m/s sehingga D<sub>K,A</sub> = (10⁻⁸/3)(476) = 1,59 × 10⁻⁶ m²/s. Jika D<sub>AB</sub> = 2,0 × 10⁻⁵ m²/s, maka D<sub>gab</sub> ≈ 1,47 × 10⁻⁶ m²/s.</p>

<h4>Batas Cakupan</h4>
<p>Perkiraan ini menganggap pori silindris dan permukaan dinding tidak bergerak. Pori berjejaring memerlukan koreksi struktur, misalnya melalui tortuositas.</p>

<h4>Keterkaitan</h4>
<p>Jika difusi Knudsen mengendalikan transport, nilai difusivitas gabungan dapat dipakai dalam model efektif media berpori.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap pori nanometer selalu berada dalam rezim Knudsen tanpa membandingkan skala lintasan bebas rata-rata dan diameter pori dapat menghasilkan pilihan model yang tidak tepat.</p>

</details>

<details>
<summary><h3>E. Hambatan difusi seri pada komposit berlapis</h3></summary>

<p><strong>Brief:</strong> Pada komposit, spesies yang berpindah harus melewati setiap lapisan secara berurutan; hambatan tiap lapisan menentukan laju keseluruhan.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S2], Subbab ini menggabungkan hambatan lapisan gas dan lapisan membran untuk menghitung laju permeasi total pada sistem berlapis.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Fluks tunak yang sama melewati lapisan-lapisan yang tersusun seri.</li>
<li>Hambatan bergantung pada ketebalan dan difusivitas masing-masing lapisan.</li>
<li>Penurunan konsentrasi total terbagi di antara lapisan sesuai besar hambatannya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk lapisan datar i, ketebalan δ<sub>i</sub> (m) dan difusivitas D<sub>i</sub> (m²/s) memberikan hambatan per luas R″<sub>i</sub> = δ<sub>i</sub>/D<sub>i</sub> (s/m). ΔC<sub>total</sub> adalah beda konsentrasi total melintasi susunan, dan J adalah fluks molar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hambatan seri komposit berlapis dijumlahkan: R″<sub>total</sub> = Σ(δ<sub>i</sub>/D<sub>i</sub>). Hitung tiap kontribusi, jumlahkan, lalu tentukan J = ΔC<sub>total</sub>/R″<sub>total</sub>. Untuk luas A, laju molar total adalah ṅ = AJ. Gunakan kondisi antarmuka yang konsisten pada seluruh lapisan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lapisan gas memiliki δ₁ = 0,002 m dan D₁ = 2,0 × 10⁻⁵ m²/s; membran memiliki δ₂ = 0,001 m dan D₂ = 1,0 × 10⁻⁶ m²/s. R″<sub>total</sub> = 100 + 1000 = 1100 s/m. Untuk ΔC<sub>total</sub> = 10 mol/m³, J = 10/1100 = 9,09 × 10⁻³ mol/(m²·s).</p>

<h4>Batas Cakupan</h4>
<p>Model berlaku bagi transport tunak satu dimensi tanpa kebocoran samping. Hambatan akibat reaksi antarmuka atau perubahan fase tidak disertakan.</p>

<h4>Keterkaitan</h4>
<p>Hambatan lapisan membran dapat dihitung menggunakan difusivitas efektif dari subbab C, sedangkan hambatan silinder pada subbab A berlaku jika geometri tiap lapisan radial.</p>

<h4>Kesalahan umum</h4>
<p>Menjumlahkan difusivitas lapisan secara langsung tidak mewakili susunan seri; yang dijumlahkan adalah hambatan, bukan koefisien difusivitas.</p>

</details>
</details>

<details>
<summary><h2>Bab 6: Perpindahan Massa Konvektif dan Konsep Lapisan Batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan antara aliran fluida, lapisan batas, dan laju perpindahan massa. Konsep-konsepnya digunakan untuk memperkirakan koefisien transfer serta memilih sifat fluida yang sesuai untuk perhitungan.</p>

<details>
<summary><h3>A. Definisi koefisien perpindahan massa konvektif k<sub>m</sub></h3></summary>

<p><strong>Brief:</strong> Koefisien perpindahan massa menghubungkan fluks komponen dengan perbedaan konsentrasi antara permukaan dan fluida jauh dari permukaan.</p>

<h4>Tujuan</h4>
<p>Subbab ini memperkenalkan k<sub>m</sub> sebagai parameter praktis untuk menyatakan seberapa efektif konveksi massa memindahkan komponen A dari atau menuju permukaan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Persamaan fluks konvektif dan arti setiap simbolnya.</li>
<li>Satuan SI serta konsistensi satuan dalam perhitungan.</li>
<li>Ketergantungan k<sub>m</sub> pada kondisi aliran dan geometri.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Koefisien perpindahan massa konvektif k<sub>m</sub> menyatakan proporsionalitas antara fluks molar A dan beda konsentrasi yang menjadi gaya pendorong. Dengan konsentrasi dalam mol/m³ dan fluks dalam mol/(m²·s), satuan baku SI k<sub>m</sub> adalah m/s. Notasi c<sub>A,s</sub> menyatakan konsentrasi A di permukaan, sedangkan c<sub>A,∞</sub> adalah konsentrasi pada fluida di luar lapisan batas. Formulasi ini merupakan model perpindahan pada kondisi yang diringkas dalam koefisien, bukan pernyataan bahwa profil konsentrasi selalu linier [S1] Incropera 8e.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan N<sub>A</sub>=k<sub>m</sub>(c<sub>A,s</sub>−c<sub>A,∞</sub>). Untuk contoh, jika c<sub>A,s</sub>=0,080 mol/m³, c<sub>A,∞</sub>=0,020 mol/m³, dan k<sub>m</sub>=0,015 m/s, maka N<sub>A</sub>=0,015(0,060)=0,00090 mol/(m²·s). Langkahnya: samakan satuan konsentrasi, hitung beda konsentrasi, lalu kalikan dengan k<sub>m</sub>. Tanda fluks mengikuti arah yang ditetapkan oleh beda konsentrasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk data contoh tersebut, jawabannya ialah 9,0×10<sup>−4</sup> mol/(m²·s), menuju fluida curah jika fluks positif didefinisikan keluar dari permukaan. Latihan: tentukan fluks saat beda konsentrasi menjadi 0,030 mol/m³ dengan k<sub>m</sub> tetap; hasilnya 4,5×10<sup>−4</sup> mol/(m²·s).</p>

<h4>Batas Cakupan</h4>
<p>Persamaan ini tidak dengan sendirinya menentukan nilai k<sub>m</sub>; nilai tersebut harus diperoleh dari korelasi, eksperimen, atau analisis profil yang sesuai dengan sistem.</p>

<h4>Keterkaitan</h4>
<p>Makna k<sub>m</sub> menjadi lebih jelas setelah profil konsentrasi dan ketebalan lapisan batas pada subbab B dipahami.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan beda konsentrasi dalam mol/L tanpa konversi ke mol/m³ menghasilkan fluks yang meleset dengan faktor seribu. Pastikan pula satuan k<sub>m</sub> konsisten dengan satuan fluks.</p>

</details>

<details>
<summary><h3>B. Perkembangan lapisan batas konsentrasi pada pelat datar</h3></summary>

<p><strong>Brief:</strong> Di atas pelat datar, lapisan batas berkembang searah aliran; lapisan momentum, energi, dan spesies dapat memiliki ketebalan berbeda.</p>

<h4>Tujuan</h4>
<p>Subbab ini menjelaskan bagaimana difusi momentum, panas, dan komponen A membentuk lapisan batas kecepatan, termal, dan konsentrasi, serta mengapa ketebalannya tidak harus sama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Perkembangan lapisan batas dari tepi depan pelat.</li>
<li>Perbandingan ketebalan δ, δ<sub>t</sub>, dan δ<sub>c</sub>.</li>
<li>Pengaruh bilangan Prandtl dan Schmidt pada skala relatif lapisan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Lapisan batas kecepatan adalah daerah dekat permukaan tempat kecepatan berubah dari nilai permukaan menuju nilai aliran luar; ketebalannya dilambangkan δ. Lapisan batas termal, berketebalan δ<sub>t</sub>, menampung perubahan suhu. Lapisan batas konsentrasi, berketebalan δ<sub>c</sub>, menampung perubahan konsentrasi spesies. Ketiganya tumbuh sepanjang pelat, tetapi laju penyebarannya ditentukan oleh difusivitas momentum, termal, dan molekuler. Secara umum, Pr=ν/α dan Sc=ν/D<sub>AB</sub>, dengan ν viskositas kinematik, α difusivitas termal, dan D<sub>AB</sub> difusivitas massa [S3] Welty 7e.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk ilustrasi skala lapisan dalam aliran laminar, gunakan pendekatan δ<sub>t</sub>/δ≈Pr<sup>−1/3</sup> dan δ<sub>c</sub>/δ≈Sc<sup>−1/3</sup>; ini pendekatan, bukan hukum universal. Jika δ=5,0 mm, Pr=0,70, dan Sc=2,0, maka δ<sub>t</sub>≈5,0(0,70)<sup>−1/3</sup>=5,63 mm, sedangkan δ<sub>c</sub>≈5,0(2,0)<sup>−1/3</sup>=3,97 mm. Urutannya: tentukan δ, hitung bilangan tak berdimensi, lalu evaluasi rasio.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hasil contoh menunjukkan δ<sub>t</sub> lebih besar daripada δ dan δ<sub>c</sub> lebih kecil daripada δ untuk asumsi tersebut. Latihan: jika Sc=1, tentukan rasio pendekatan δ<sub>c</sub>/δ; jawaban ialah 1.</p>

<h4>Batas Cakupan</h4>
<p>Rasio di atas hanya memberikan estimasi untuk kondisi dan asumsi tertentu. Perubahan sifat, gradien tekanan, atau rezim aliran dapat mengubah hubungan antarketebalan.</p>

<h4>Keterkaitan</h4>
<p>Lapisan konsentrasi menyediakan dasar fisik bagi koefisien k<sub>m</sub> pada subbab A dan membantu menafsirkan profil dalam saluran pada subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan δ, δ<sub>t</sub>, dan δ<sub>c</sub> tanpa mempertimbangkan Pr dan Sc mengabaikan perbedaan laju difusi yang membentuk masing-masing profil.</p>

</details>

<details>
<summary><h3>C. Konveksi massa internal di dalam pipa dan saluran</h3></summary>

<p><strong>Brief:</strong> Pada aliran internal, profil konsentrasi berkembang sejak fluida memasuki pipa hingga mencapai keadaan berkembang penuh secara hidrodinamik dan perpindahan massa.</p>

<h4>Tujuan</h4>
<p>Subbab ini menguraikan perbedaan daerah masukan dan daerah berkembang penuh, serta menunjukkan bagaimana kondisi permukaan dan aliran memengaruhi perkembangan profil konsentrasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Lapisan batas yang tumbuh dari dinding menuju pusat pipa.</li>
<li>Daerah masukan pipa internal dan panjang perkembangan profil.</li>
<li>Perbedaan profil konsentrasi berkembang penuh dari profil seragam.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Daerah masukan pipa internal adalah bagian setelah inlet ketika lapisan batas masih berkembang dan bentuk profil kecepatan atau konsentrasi berubah terhadap jarak aksial. Di bagian hilir, lapisan batas dari dinding dapat bertemu di pusat; jika bentuk profil konsentrasi tidak lagi berubah sepanjang pipa, aliran disebut berkembang penuh dalam perpindahan massa. Notasi z menyatakan jarak aksial, r posisi radial, dan c<sub>A,b</sub> konsentrasi curah rata-rata. Kondisi batas dinding—misalnya konsentrasi permukaan tetap—menentukan arah dan bentuk perpindahan [S1] Incropera 8e.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk contoh neraca rata-rata sederhana dengan laju transfer per luas konstan, gunakan laju pengambilan ṅ<sub>A</sub>=k<sub>m</sub>A(c<sub>A,s</sub>−c<sub>A,b</sub>). Ambil k<sub>m</sub>=0,010 m/s, A=0,20 m², c<sub>A,s</sub>=0,050 mol/m³, dan c<sub>A,b</sub>=0,010 mol/m³. Selisih konsentrasi 0,040 mol/m³, sehingga ṅ<sub>A</sub>=0,010×0,20×0,040=8,0×10<sup>−5</sup> mol/s. Dalam penerapan sepanjang pipa, bagi panjang menjadi segmen bila k<sub>m</sub> atau konsentrasi berubah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jawaban contoh adalah 8,0×10<sup>−5</sup> mol/s dari permukaan menuju fluida curah. Latihan: jika luas menjadi 0,40 m² dengan beda konsentrasi yang sama, laju menjadi 1,6×10<sup>−4</sup> mol/s.</p>

<h4>Batas Cakupan</h4>
<p>Neraca contoh menganggap k<sub>m</sub> dan beda konsentrasi seragam; perubahan konsentrasi curah sepanjang pipa memerlukan neraca diferensial atau perhitungan bertahap.</p>

<h4>Keterkaitan</h4>
<p>Daerah masukan menentukan apakah korelasi untuk aliran berkembang penuh layak diterapkan; rezim aliran dibahas lebih lanjut pada subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kondisi inlet sebagai profil berkembang penuh dapat menghasilkan perkiraan transfer yang keliru, terutama ketika panjang pipa sebanding dengan panjang daerah masukan.</p>

</details>

<details>
<summary><h3>D. Pengaruh rezim laminar dan turbulen terhadap pengangkutan massa</h3></summary>

<p><strong>Brief:</strong> Rezim aliran menentukan cara momentum dan spesies berpindah; turbulensi menambahkan pengangkutan oleh pusaran di samping difusi molekuler.</p>

<h4>Tujuan</h4>
<p>Subbab ini membedakan mekanisme perpindahan massa laminar dan turbulen, dengan penekanan pada peran eddy diffusivity dalam pencampuran fluida.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Difusi molekuler sebagai mekanisme utama dalam arah melintang pada aliran laminar.</li>
<li>Pusaran turbulen yang meredistribusikan spesies dalam fluida.</li>
<li>Perbedaan difusivitas molekuler dan eddy diffusivity.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dalam aliran laminar, perpindahan melintang spesies terutama terjadi melalui gerak molekul akibat gradien konsentrasi. Pada aliran turbulen, pusaran juga mengangkut fluida dan spesies melintasi lapisan, sehingga pencampuran rata-rata dapat meningkat. Eddy diffusivity, dilambangkan ε<sub>M</sub>, adalah besaran pemodelan untuk mewakili kontribusi turbulen; nilainya bukan sifat molekuler universal dan bergantung pada aliran serta lokasi. Dalam model gradien sederhana, difusivitas efektif dapat ditulis D<sub>ef</sub>=D<sub>AB</sub>+ε<sub>M</sub>. Peningkatan transfer merupakan kecenderungan umum, bukan jaminan untuk setiap geometri atau kondisi [S3] Welty 7e.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk ilustrasi model, ambil D<sub>AB</sub>=1,0×10<sup>−9</sup> m²/s dan ε<sub>M</sub>=4,0×10<sup>−6</sup> m²/s. Maka D<sub>ef</sub>=4,001×10<sup>−6</sup> m²/s. Jika gradien konsentrasi besarnya 2,0 mol/m⁴, estimasi fluks gradien ialah |N<sub>A</sub>|≈D<sub>ef</sub>|∇c<sub>A</sub>|=8,002×10<sup>−6</sup> mol/(m²·s). Langkah hitung: tetapkan model, jumlahkan kontribusi difusivitas, lalu kalikan dengan besar gradien.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hasil estimasi turbulen tersebut sekitar 8,0×10<sup>−6</sup> mol/(m²·s). Jika hanya difusi molekuler digunakan, hasilnya 2,0×10<sup>−9</sup> mol/(m²·s). Latihan: hitung D<sub>ef</sub> jika ε<sub>M</sub>=0; jawaban 1,0×10<sup>−9</sup> m²/s.</p>

<h4>Batas Cakupan</h4>
<p>Model difusivitas efektif merupakan pendekatan rata-rata. Model ini tidak menggambarkan struktur pusaran secara rinci dan tidak menggantikan korelasi khusus turbulensi.</p>

<h4>Keterkaitan</h4>
<p>Perbedaan pengangkutan turbulen dan molekuler membantu menjelaskan perubahan k<sub>m</sub> serta korelasi yang digunakan pada sistem pipa.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan ε<sub>M</sub> dengan D<sub>AB</sub> sebagai sifat tetap bahan mengabaikan ketergantungannya pada intensitas dan struktur aliran turbulen.</p>

</details>

<details>
<summary><h3>E. Evaluasi konsentrasi film rata-rata pada sifat fluida berubah</h3></summary>

<p><strong>Brief:</strong> Jika sifat fluida berubah terhadap suhu atau komposisi, evaluasi viskositas dan difusivitas memerlukan kondisi film yang mewakili daerah gradien.</p>

<h4>Tujuan</h4>
<p>Subbab ini menetapkan cara praktis memilih suhu dan komposisi film sebagai titik evaluasi sifat transport, khususnya viskositas dan D<sub>AB</sub>.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan kondisi permukaan dan kondisi fluida curah.</li>
<li>Penentuan suhu serta komposisi film rata-rata.</li>
<li>Penggunaan sifat pada kondisi film dalam korelasi transfer.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Suhu film rata-rata adalah suhu representatif di antara suhu permukaan dan suhu fluida curah; komposisi film rata-rata mewakili campuran di antara komposisi permukaan dan komposisi curah. Notasi T<sub>s</sub> dan T<sub>∞</sub> masing-masing menyatakan suhu permukaan dan suhu curah. Untuk sistem dengan variasi besar, komposisi dapat dinyatakan melalui fraksi mol x<sub>A</sub> atau konsentrasi. Pemilihan kondisi film merupakan pendekatan evaluasi sifat, bukan klaim bahwa seluruh lapisan memiliki nilai seragam. Viskositas dan D<sub>AB</sub> kemudian dicari pada kondisi tersebut [S3] Welty 7e.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk campuran biner dengan pendekatan rerata aritmetika, gunakan T<sub>film</sub>=(T<sub>s</sub>+T<sub>∞</sub>)/2 dan x<sub>A,film</sub>=(x<sub>A,s</sub>+x<sub>A,∞</sub>)/2. Misalkan T<sub>s</sub>=350 K, T<sub>∞</sub>=300 K, x<sub>A,s</sub>=0,40, dan x<sub>A,∞</sub>=0,10. Maka T<sub>film</sub>=325 K dan x<sub>A,film</sub>=0,25. Prosedurnya: tetapkan kondisi batas, hitung nilai film, lalu gunakan tabel atau model untuk memperoleh μ dan D<sub>AB</sub> pada 325 K dan komposisi 0,25.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jawaban kondisi evaluasi contoh ialah 325 K dan x<sub>A,film</sub>=0,25. Jika tabel sifat memberikan μ=1,8×10<sup>−5</sup> Pa·s dan D<sub>AB</sub>=1,2×10<sup>−5</sup> m²/s pada titik itu, gunakan nilai tersebut dalam korelasi terkait. Latihan: untuk x<sub>A,s</sub>=0,60 dan x<sub>A,∞</sub>=0,20, hasil komposisi film adalah 0,40.</p>

<h4>Batas Cakupan</h4>
<p>Rerata aritmetika merupakan pilihan sederhana. Sistem nonideal, perubahan sifat yang tajam, atau korelasi tertentu dapat mensyaratkan definisi suhu dan komposisi evaluasi yang berbeda.</p>

<h4>Keterkaitan</h4>
<p>Sifat pada kondisi film dapat memengaruhi bilangan tak berdimensi dan koefisien k<sub>m</sub> yang digunakan untuk menghitung fluks.</p>

<h4>Kesalahan umum</h4>
<p>Mengevaluasi viskositas pada suhu curah tetapi D<sub>AB</sub> pada suhu permukaan tanpa alasan konsisten mencampurkan kondisi sifat yang tidak sepadan.</p>

</details>
</details>

<details>
<summary><h2>Bab 7: Bilangan Tak Berdimensi: Sherwood, Schmidt, dan Lewis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bilangan tak berdimensi yang membantu membandingkan difusi momentum, massa, dan kalor serta menilai laju perpindahan massa. Pemahaman tersebut digunakan untuk menafsirkan perilaku lapisan batas dan dominasi adveksi dalam aliran.</p>

<details>
<summary><h3>A. Bilangan Schmidt (Sc = ν/D_AB) sebagai Nisbah Difusi Momentum dan Massa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan bagaimana bilangan Schmidt menyatakan perbandingan difusivitas momentum dengan difusivitas massa, lalu menghubungkannya secara kualitatif dengan ketebalan lapisan batas kecepatan dan lapisan batas konsentrasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Makna kinematik dari ν dan makna perpindahan spesies dari D_AB.</li>
<li>Penafsiran Sc rendah, mendekati satu, atau tinggi.</li>
<li>Pengaruh Sc terhadap perbandingan skala lapisan batas, tanpa menganggapnya sebagai rumus ketebalan universal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan Schmidt didefinisikan sebagai Sc=ν/D_AB. Di sini ν adalah viskositas kinematik fluida, berdimensi m²/s, sedangkan D_AB adalah difusivitas molekuler spesies A dalam B, juga berdimensi m²/s. Karena satuannya sama, Sc tidak berdimensi. Untuk Sc besar, momentum berdifusi relatif lebih cepat daripada massa; akibatnya, dalam kondisi aliran dan geometri yang sebanding, lapisan konsentrasi cenderung lebih tipis daripada lapisan kecepatan. Sc kecil menunjukkan difusi massa relatif kuat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Sc=ν/D_AB dengan kedua sifat pada keadaan dan campuran yang sama. Pastikan satuan konsisten, masukkan nilai ν sebagai pembilang dan D_AB sebagai penyebut, lalu tafsirkan hasil sebagai rasio difusivitas, bukan pengukuran langsung ketebalan lapisan. Untuk perbandingan lapisan, sebutkan bahwa geometri, kondisi batas, dan rezim aliran turut berpengaruh. Kerangka ini sejalan dengan pembahasan Incropera 8e [S1].</p>

<h4>Contoh &amp; latihan</h4>
<p>Udara–uap air pada 25 °C memiliki ν=1,56×10⁻⁵ m²/s dan D_AB=2,6×10⁻⁵ m²/s. Maka Sc=(1,56×10⁻⁵)/(2,6×10⁻⁵)=0,600. Karena nilainya di bawah satu, difusi massa lebih cepat daripada difusi momentum. Latihan: jika ν tetap dan D_AB turun menjadi 1,3×10⁻⁵ m²/s, Sc=1,20.</p>

<h4>Batas Cakupan</h4>
<p>Sc tidak menentukan ketebalan lapisan batas secara tunggal. Hubungan kuantitatif memerlukan korelasi perpindahan yang sesuai dengan geometri dan kondisi aliran.</p>

<h4>Keterkaitan</h4>
<p>Sc memasok perbandingan difusivitas untuk korelasi Sherwood, sedangkan bilangan Lewis membandingkan difusivitas massa dengan difusivitas termal.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari ialah menyatakan bahwa Sc besar berarti difusi massa lebih cepat. Pada ν tetap, justru D_AB yang relatif kecil membuat Sc besar.</p>

</details>

<details>
<summary><h3>B. Bilangan Sherwood (Sh = k_m L/D_AB) sebagai Analog Bilangan Nusselt</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menafsirkan bilangan Sherwood sebagai ukuran peningkatan perpindahan massa konvektif dibandingkan difusi molekuler murni pada panjang karakteristik tertentu, serta mengaitkannya dengan bilangan Nusselt pada perpindahan kalor.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Peran koefisien perpindahan massa k_m dan panjang karakteristik L.</li>
<li>Perbandingan transfer konvektif dengan difusi melalui lapisan berskala L.</li>
<li>Penggunaan korelasi Sh yang sesuai dengan bentuk dan kondisi sistem.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan Sherwood dirumuskan Sh=k_m L/D_AB. Koefisien k_m menyatakan intensitas perpindahan massa konvektif, sedangkan L merupakan dimensi karakteristik, misalnya diameter pipa atau panjang pelat. D_AB adalah difusivitas molekuler. Ketiganya harus dinyatakan dalam satuan konsisten sehingga Sh tidak berdimensi. Sebagai analog, bilangan Nusselt membandingkan perpindahan kalor konvektif dengan konduksi molekuler. Analogi ini membantu membangun intuisi, tetapi tidak berarti kedua koefisien selalu memiliki nilai atau korelasi yang sama. Definisi dan penggunaannya dibahas dalam Welty 7e [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari Sh, tentukan terlebih dahulu permukaan dan L yang relevan; identifikasi k_m untuk spesies serta kondisi aliran; lalu hitung k_mL/D_AB. Jika Sh yang dicari berasal dari korelasi, pilih korelasi berdasarkan geometri dan rezim aliran, kemudian gunakan hasilnya untuk memperoleh k_m=ShD_AB/L. Periksa satuan: k_m dalam m/s, L dalam m, dan D_AB dalam m²/s.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah permukaan memiliki k_m=0,010 m/s, L=0,20 m, dan D_AB=2,0×10⁻⁵ m²/s. Maka Sh=(0,010×0,20)/(2,0×10⁻⁵)=100. Nilai ini menyatakan skala transfer massa konvektif seratus kali skala difusi molekuler yang digunakan dalam definisi. Latihan: jika L menjadi 0,10 m dan sifat lain tetap, Sh=50.</p>

<h4>Batas Cakupan</h4>
<p>Sh bukan koefisien perpindahan massa berdimensi dan bukan laju perpindahan itu sendiri. Mengubah definisi L dapat mengubah nilainya.</p>

<h4>Keterkaitan</h4>
<p>Korelasi Sherwood kerap dinyatakan menggunakan Re dan Sc. Karena itu, sifat fluida serta kondisi aliran memengaruhi nilai Sh yang diperkirakan.</p>

<h4>Kesalahan umum</h4>
<p>Jangan memasukkan D_AB sebagai pembilang atau memakai diameter pipa ketika korelasi yang digunakan mendefinisikan panjang karakteristik dengan cara lain.</p>

</details>

<details>
<summary><h3>C. Bilangan Lewis (Le = α/D_AB) sebagai Penghubung Kalor dan Massa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan perbandingan difusivitas termal dan difusivitas massa melalui bilangan Lewis, serta menunjukkan kegunaannya ketika perpindahan kalor dan massa terjadi bersamaan, seperti pada penguapan dan pengeringan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Makna α sebagai difusivitas termal dan D_AB sebagai difusivitas spesies.</li>
<li>Interpretasi Le di bawah, dekat, atau di atas satu.</li>
<li>Peran Le dalam menilai kesetaraan skala penyebaran kalor dan massa.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan Lewis didefinisikan sebagai Le=α/D_AB. Difusivitas termal α mengukur laju penyebaran pengaruh temperatur, sedangkan D_AB mengukur laju penyebaran spesies A dalam B. Keduanya bersatuan m²/s, sehingga Le tidak berdimensi. Jika Le mendekati satu, skala difusi kalor dan massa sebanding. Le lebih besar dari satu berarti difusi termal relatif lebih cepat; Le lebih kecil dari satu menunjukkan difusi massa relatif lebih cepat. Dalam pengeringan, perbandingan ini membantu mengantisipasi apakah distribusi temperatur atau konsentrasi berubah lebih cepat. Definisi tersebut merujuk pada Incropera 8e [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi α dan D_AB pada temperatur, tekanan, serta komposisi yang relevan. Hitung Le dengan membagi α oleh D_AB, kemudian jelaskan makna relatifnya. Jangan mencampurkan α dengan konduktivitas termal k: α adalah difusivitas, umumnya α=k/(ρc_p). Jika diperlukan, bandingkan Le dengan satu untuk menilai kesetaraan skala, bukan untuk langsung menyimpulkan waktu proses tanpa model tambahan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk udara–uap air pada 25 °C, α=2,21×10⁻⁵ m²/s dan D_AB=2,6×10⁻⁵ m²/s. Maka Le=(2,21×10⁻⁵)/(2,6×10⁻⁵)=0,850. Difusi massa relatif lebih cepat daripada difusi termal. Latihan: bila α tetap dan D_AB=1,105×10⁻⁵ m²/s, Le=2,00.</p>

<h4>Batas Cakupan</h4>
<p>Le saja tidak memprediksi laju pengeringan atau penguapan. Perhitungan tersebut juga memerlukan kondisi batas, energi, aliran, dan perubahan komposisi.</p>

<h4>Keterkaitan</h4>
<p>Le menghubungkan kajian perpindahan kalor dengan massa. Bersama Sc dan Pr, nilainya dapat membantu membandingkan proses yang berlangsung serentak.</p>

<h4>Kesalahan umum</h4>
<p>Jangan membalik rasio menjadi D_AB/α lalu tetap menamainya Le; pembalikan itu mengubah interpretasi terhadap dominasi difusi.</p>

</details>

<details>
<summary><h3>D. Studi Kasus Evaluasi Sc, Pr, dan Le Campuran Udara–Uap Air 25 °C</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan satu set sifat campuran udara–uap air untuk menghitung Sc, Pr, dan Le secara konsisten, sekaligus membandingkan apa yang ditunjukkan setiap bilangan tentang difusi momentum, kalor, dan massa.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan sifat campuran pada keadaan yang sama.</li>
<li>Penghitungan Sc, Pr, dan Le dari data difusivitas.</li>
<li>Perbedaan makna fisik ketiga hasil, meskipun semuanya tak berdimensi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk studi kasus ini, ν=1,56×10⁻⁵ m²/s, α=2,21×10⁻⁵ m²/s, dan D_AB=2,6×10⁻⁵ m²/s pada 25 °C. Sc=ν/D_AB membandingkan difusivitas momentum dan massa. Pr=ν/α membandingkan difusivitas momentum dan termal. Le=α/D_AB membandingkan difusivitas termal dan massa. Notasi A dan B merujuk pada spesies dalam pasangan difusi. Data dan definisi yang digunakan mengikuti Incropera 8e [S1].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Samakan satuan terlebih dahulu; ketiga data sudah dalam m²/s. Hitung Sc=(1,56×10⁻⁵)/(2,6×10⁻⁵)=0,600. Berikutnya, Pr=(1,56×10⁻⁵)/(2,21×10⁻⁵)=0,706. Terakhir, Le=(2,21×10⁻⁵)/(2,6×10⁻⁵)=0,850. Pangkat sepuluh saling meniadakan pada setiap rasio. Sebagai pemeriksaan silang, <em>Le</em> = <em>Sc</em> / <em>Pr</em> = 0,600 / 0,706 ≈ 0,850.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hasil eksplisitnya adalah Sc=0,600, Pr=0,706, dan Le=0,850. Artinya, untuk nilai-nilai yang diberikan, difusi massa relatif lebih cepat daripada difusi momentum dan termal. Latihan: jika D_AB berubah sementara ν dan α tetap, bilangan yang langsung berubah adalah Sc dan Le; Pr tetap 0,706.</p>

<h4>Batas Cakupan</h4>
<p>Hasil berlaku untuk data sifat yang ditetapkan pada kondisi studi kasus, bukan untuk semua campuran udara–air pada setiap temperatur atau tekanan.</p>

<h4>Keterkaitan</h4>
<p>Studi kasus menggabungkan definisi subbab A dan C. Rasio tersebut juga menjadi parameter masukan dalam penggunaan korelasi perpindahan konvektif.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan hitung yang sering terjadi ialah menyamakan penyebut Pr dan Le. Pr memakai α, sedangkan Le memakai D_AB.</p>

</details>

<details>
<summary><h3>E. Bilangan Peclet Massa dan Interpretasi Dominasi Adveksi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan cara memakai bilangan Peclet massa untuk membandingkan pengangkutan zat oleh aliran ruah dengan difusi molekuler, terutama untuk menilai dominasi adveksi aksial di dalam saluran pipa.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Makna kecepatan rata-rata, panjang karakteristik, dan difusivitas pada Peclet massa.</li>
<li>Penafsiran nilai jauh di atas atau di bawah satu.</li>
<li>Pembedaan adveksi aksial dari pencampuran melintang dan difusi aksial.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan Peclet massa dapat ditulis Pe_m=uL/D_AB, dengan u sebagai skala kecepatan aliran, L sebagai panjang karakteristik, dan D_AB sebagai difusivitas molekuler. Nilai Pe_m membandingkan skala pengangkutan oleh gerak ruah terhadap difusi. Dalam pipa, jika yang dikaji adalah persaingan sepanjang arah aliran, L dapat dipilih sebagai panjang aksial yang relevan. Pemilihan panjang perlu konsisten dengan masalah, karena Pe_m bukan bilangan yang bebas dari skala. Penggunaannya sebagai ukuran dominasi adveksi dibahas oleh Welty 7e [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan kecepatan rata-rata u, panjang aksial L, dan D_AB pada kondisi operasi. Hitung Pe_m=uL/D_AB. Jika Pe_m jauh lebih besar daripada satu, adveksi aksial cenderung mengungguli difusi aksial pada skala tersebut; jika jauh lebih kecil daripada satu, difusi lebih berpengaruh. Nilai dekat satu menunjukkan keduanya perlu dipertimbangkan. Kesimpulan ini tidak meniadakan dispersi akibat profil kecepatan atau difusi radial.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk u=0,20 m/s, L=1,0 m, dan D_AB=2,0×10⁻⁵ m²/s, Pe_m=(0,20×1,0)/(2,0×10⁻⁵)=10.000. Karena nilainya jauh di atas satu, adveksi aksial dominan dibandingkan difusi molekuler aksial pada panjang satu meter. Latihan: bila u=2,0×10⁻⁵ m/s dengan L dan D_AB tetap, Pe_m=1.</p>

<h4>Batas Cakupan</h4>
<p>Pe_m tidak dengan sendirinya menentukan profil konsentrasi atau waktu tinggal. Persamaan transport, kondisi batas, serta geometri saluran tetap diperlukan.</p>

<h4>Keterkaitan</h4>
<p>Pe_m dapat ditulis sebagai hasil kali Re dan Sc bila kecepatan, panjang, dan sifat yang dipakai konsisten. Bentuk ini mengaitkan konveksi dengan difusi massa.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa Pe_m besar menghapus seluruh pengaruh difusi. Difusi tetap dapat penting melintang dari dinding menuju inti aliran.</p>

</details>

<details>
<summary><h3>F. Perbandingan Nilai Sc Khas pada Fase Gas Dibandingkan Fase Cair</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membandingkan skala khas bilangan Schmidt pada gas dan cairan, lalu menjelaskan mengapa Sc yang sangat tinggi pada cairan berkaitan dengan lapisan batas massa yang tipis dalam kondisi aliran sebanding.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan relatif antara ν dan D_AB pada fase gas serta cair.</li>
<li>Rentang Sc cairan yang dapat mencapai sekitar 10²–10³.</li>
<li>Implikasi difusivitas massa yang rendah terhadap gradien konsentrasi dekat permukaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sc tetap didefinisikan sebagai ν/D_AB pada kedua fase. Perbedaannya bukan pada rumus, melainkan pada besarnya sifat transport: nilai Sc gas sering berada pada orde satu, sedangkan pada cairan dapat berada sekitar 10²–10³. Rentang tersebut bersifat khas, bukan batas universal bagi semua zat dan kondisi. Sc tinggi menunjukkan difusivitas momentum jauh lebih besar daripada difusivitas massa. Dalam geometri dan aliran yang sebanding, hal ini konsisten dengan lapisan batas konsentrasi yang jauh lebih tipis daripada lapisan batas kecepatan. Perbandingan fase ini dibahas dalam Cussler 3e [S2].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menilai suatu fase, ambil ν dan D_AB yang sesuai dengan temperatur, tekanan, serta komposisi, kemudian hitung Sc=ν/D_AB. Bandingkan hasil dengan orde khas, bukan dengan satu angka mutlak. Untuk gas, periksa apakah rasio berada dekat satu; untuk cairan, pertimbangkan apakah D_AB jauh lebih kecil daripada ν. Hubungkan hasil tersebut dengan ketebalan lapisan secara kualitatif, sambil menahan kesimpulan kuantitatif sampai korelasi yang sesuai tersedia.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan cairan memiliki ν=1,0×10⁻⁶ m²/s dan D_AB=1,0×10⁻⁹ m²/s. Sc=(1,0×10⁻⁶)/(1,0×10⁻⁹)=1.000. Nilai ini berada dalam rentang khas cairan 10²–10³ dan menunjukkan difusi massa relatif lambat. Sebagai perbandingan, bila gas mempunyai ν=1,5×10⁻⁵ dan D_AB=2,0×10⁻⁵ m²/s, Sc=0,75.</p>

<h4>Batas Cakupan</h4>
<p>Rentang khas tidak menggantikan data sifat aktual. Ketebalan lapisan juga bergantung pada kecepatan, bentuk permukaan, dan kondisi batas.</p>

<h4>Keterkaitan</h4>
<p>Perbandingan fase membantu memilih intuisi dan korelasi awal untuk transfer massa. Sc kemudian dapat digunakan bersama Re dalam korelasi Sherwood.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyatakan bahwa semua cairan selalu memiliki Sc tepat 10²–10³. Komposisi dan temperatur dapat menggeser nilai, bahkan cukup berarti.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Korelasi Konveksi Massa di Dalam Pipa dan Aliran Eksternal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan korelasi empiris untuk memperkirakan perpindahan massa konvektif di dalam pipa dan pada aliran eksternal. Pemilihan korelasi harus mempertimbangkan geometri, rezim aliran, sifat fluida, serta rentang data eksperimen yang mendasarinya.</p>

  <details>
  <summary><h3>A. Korelasi aliran turbulen internal analog Dittus–Boelter</h3></summary>

  <p><strong>Brief:</strong> Korelasi analog Dittus–Boelter menghubungkan bilangan Sherwood dengan bilangan Reynolds dan Schmidt untuk memperkirakan perpindahan massa konvektif dalam pipa pada aliran turbulen.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini bertujuan membantu pembaca menentukan koefisien transfer massa dari kondisi aliran dan sifat transport fluida, sekaligus memeriksa apakah penggunaan korelasi layak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran bilangan tak berdimensi dalam korelasi internal.</li>
    <li>Syarat bilangan Reynolds untuk penggunaan analog Dittus–Boelter.</li>
    <li>Pengaruh difusivitas molekuler melalui bilangan Schmidt.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Sherwood didefinisikan sebagai Sh = k<sub>m</sub>d/D<sub>AB</sub>, dengan k<sub>m</sub> koefisien transfer massa, d diameter pipa, dan D<sub>AB</sub> difusivitas spesies A dalam B. Re = ρud/μ dan Sc = μ/(ρD<sub>AB</sub>), dengan ρ massa jenis, u kecepatan rata-rata, dan μ viskositas dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk analog Dittus–Boelter, gunakan Sh = 0,023 Re<sup>0,8</sup> Sc<sup>0,4</sup>, dengan syarat Re ≥ 10.000 [S1] (Incropera 8e). Hitung Re dan Sc dari data fluida, evaluasi Sh, lalu tentukan k<sub>m</sub> = ShD<sub>AB</sub>/d. Nilai Sc harus berada dalam rentang yang sesuai dengan data korelasi; jangan menganggap persamaan berlaku untuk semua campuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pipa d = 50 mm dan u = 4 m/s, data terverifikasi memberikan Re = 12.821, Sc = 0,600, Sh = 36,25, dan k<sub>m</sub> = 0,01885 m/s [S1] (Incropera 8e). Periksa dahulu bahwa Re memenuhi syarat, kemudian substitusikan Sh dan sifat transport yang bersesuaian. Latihan: jelaskan mengapa nilai k<sub>m</sub> berubah jika diameter diganti, sementara Re juga berubah.</p>

  <h4>Batas Cakupan</h4>
  <p>Korelasi ditujukan bagi aliran turbulen internal dalam kondisi yang sebanding dengan dasar eksperimennya. Geometri masuk, panjang pengembangan aliran, kekasaran, dan perubahan sifat fisik dapat menggeser hasil; nilai batas Re saja tidak menjamin ketepatan.</p>

  <h4>Keterkaitan</h4>
  <p>Persamaan ini menjadi pembanding untuk studi kasus pipa pada subbab B. Tidak seperti korelasi pelat datar atau bola, bentuknya memakai diameter hidraulik karakteristik pipa dan tidak mewakili lapisan batas eksternal.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang khas ialah menerapkan persamaan saat Re di bawah 10.000 lalu menyajikan hasilnya seolah-olah berada dalam rentang turbulen yang disyaratkan. Selain itu, penggunaan diameter dalam satuan yang tidak konsisten pada definisi Re dan Sh dapat menghasilkan koefisien yang keliru.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus transfer massa dalam pipa d = 50 mm, u = 2 m/s</h3></summary>

  <p><strong>Brief:</strong> Contoh ini menelusuri penghitungan transfer massa udara–uap air dalam pipa pada kecepatan yang menghasilkan Reynolds di bawah syarat korelasi turbulen pada subbab A.</p>

  <h4>Tujuan</h4>
  <p>Pembaca berlatih mengurutkan penghitungan bilangan tak berdimensi dan koefisien transfer massa, serta mengenali bahwa hasil angka tidak otomatis membuktikan korelasi berlaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan diameter pipa dan kecepatan rata-rata dalam Re.</li>
    <li>Pengaitan Sh dengan koefisien transfer massa.</li>
    <li>Pemeriksaan konsistensi antara hasil numerik dan batas validitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus yang diminta memakai d = 50 mm dan u = 2 m/s untuk sistem udara–uap air. Re = ρud/μ menyatakan keadaan aliran, Sc = μ/(ρD<sub>AB</sub>) membandingkan difusi momentum dengan difusi massa, sedangkan k<sub>m</sub> mengukur laju perpindahan massa per beda konsentrasi sesuai definisi yang digunakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutannya adalah menetapkan sifat udara–uap air pada kondisi kasus, menghitung Re dan Sc, mengevaluasi korelasi Sh yang dipilih, lalu memperoleh k<sub>m</sub> = ShD<sub>AB</sub>/d. Hasil kasus yang diminta ialah Re = 6.410, Sh = 20,82, dan k<sub>m</sub> = 0,01083 m/s [S1] (Incropera 8e). Karena Re tersebut kurang dari 10.000, Sh ini harus dipahami sebagai hasil yang diminta untuk kasus, bukan bukti bahwa syarat analog turbulen terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan nilai kasus di atas, Sh = 20,82 dan k<sub>m</sub> = 0,01083 m/s. Sebagai pembanding terpisah, data terverifikasi untuk d = 50 mm dan u = 4 m/s menghasilkan Re = 12.821, Sc = 0,600, Sh = 36,25, dan k<sub>m</sub> = 0,01885 m/s [S1] (Incropera 8e). Latihan: bandingkan kedua kecepatan dan jelaskan mengapa perpindahan tidak harus meningkat secara linear terhadap u.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka contoh bergantung pada sifat transport dan kondisi termofisik yang digunakan. Tanpa spesifikasi lengkap temperatur, tekanan, dan difusivitas, jangan menafsirkan angka tersebut sebagai nilai universal untuk setiap campuran udara–uap air.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus ini menerapkan prosedur subbab A, tetapi menyoroti persoalan validitasnya. Pemeriksaan rezim aliran perlu mendahului perbandingan dengan perpindahan massa pada permukaan terbuka di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khusus pada contoh ini ialah menyebut aliran dengan Re = 6.410 memenuhi syarat Re ≥ 10.000. Hasil numerik yang disediakan tidak menghapus kewajiban untuk mencatat bahwa penerapan korelasi turbulen di bawah batasnya merupakan ekstrapolasi atau penggunaan di luar syarat yang dinyatakan.</p>

  </details>

  <details>
  <summary><h3>C. Korelasi pelat datar laminar dan turbulen untuk penguapan permukaan</h3></summary>

  <p><strong>Brief:</strong> Pada kolam terbuka atau baki pengering, udara yang bergerak sejajar permukaan membentuk lapisan batas eksternal. Korelasi pelat datar digunakan untuk memperkirakan transfer massa rata-rata sepanjang permukaan.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini memperkenalkan cara memilih pendekatan laminar atau turbulen bagi penguapan permukaan, serta menunjukkan peran panjang karakteristik dalam bilangan Sherwood rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran sejajar permukaan dan pertumbuhan lapisan batas konsentrasi.</li>
    <li>Pembedaan bilangan Sherwood lokal dan rata-rata.</li>
    <li>Penggunaan panjang permukaan yang terkena aliran sebagai skala karakteristik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pelat datar, L adalah panjang permukaan searah aliran dan Sh<sub>L</sub> = k̄<sub>m</sub>L/D<sub>AB</sub> adalah bilangan Sherwood rata-rata. Re<sub>L</sub> = ρuL/μ menggunakan kecepatan udara bebas u. k̄<sub>m</sub> merupakan koefisien rata-rata, bukan nilai lokal pada satu posisi x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih korelasi pelat datar yang sesuai dengan keadaan lapisan batas dan definisi kondisi tepi yang digunakan sumber. Hitung Re<sub>L</sub> serta Sc, evaluasi Sh<sub>L</sub> memakai bentuk laminar atau turbulen yang cocok, lalu peroleh k̄<sub>m</sub> = Sh<sub>L</sub>D<sub>AB</sub>/L. Rumus spesifik harus diambil dari korelasi yang rentang dan asumsi eksperimennya diketahui; jangan mencampur bentuk lokal dengan bentuk rata-rata [S2] (Cussler 3e).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk baki pengering panjang <em>L</em> = 1,0 m dengan kecepatan udara <em>u</em> = 2,0 m/s, sifat udara pada suhu film (<em>ν</em> = 1,56×10<sup>−5</sup> m<sup>2</sup>/s, <em>D<sub>AB</sub></em> = 2,6×10<sup>−5</sup> m<sup>2</sup>/s): diperoleh <em>Re<sub>L</sub></em> = <em>uL/ν</em> = 1,282×10<sup>5</sup> (laminar, &lt; 5×10<sup>5</sup>) dan <em>Sc</em> = <em>ν/D<sub>AB</sub></em> = 0,600. Dengan korelasi pelat datar laminar <em>Sh<sub>L</sub></em> = 0,664 <em>Re<sub>L</sub></em><sup>0,5</sup> <em>Sc</em><sup>1/3</sup> = 200,5, diperoleh koefisien perpindahan massa rata-rata <em>k̄<sub>m</sub></em> = <em>Sh<sub>L</sub>D<sub>AB</sub>/L</em> = <strong>0,00521 m/s</strong>.</p>

  <h4>Batas Cakupan</h4>
  <p>Model pelat datar mengandaikan permukaan relatif rata dan aliran luar yang mendekati sejajar. Tepi baki, gelombang kolam, perubahan arah angin, serta hambatan aliran di sekitar wadah dapat membuat geometri nyata menyimpang dari model.</p>

  <h4>Keterkaitan</h4>
  <p>Berbeda dari aliran internal pipa, lapisan batas di sini berkembang dari tepi depan permukaan. Kerangka eksternal ini juga membantu membedakan pelat datar dari perpindahan di sekitar tetesan yang dibahas pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang perlu dihindari ialah memakai panjang seluruh baki sebagai L ketika hanya sebagian permukaan terpapar aliran. Mengambil koefisien lokal di ujung pelat sebagai koefisien rata-rata juga mengubah estimasi penguapan secara sistematis.</p>

  </details>

  <details>
  <summary><h3>D. Korelasi bola (Ranz–Marshall) pada tetesan dan partikel padat</h3></summary>

  <p><strong>Brief:</strong> Korelasi Ranz–Marshall memberikan pendekatan perpindahan massa dari atau menuju benda berbentuk bola yang berada dalam aliran fluida relatif. Penggunaannya relevan untuk analisis tetesan semprot dan partikel padat.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini menunjukkan cara menghitung bilangan Sherwood untuk bola serta menjelaskan kontribusi difusi dasar dan konveksi paksa dalam korelasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diameter bola sebagai panjang karakteristik.</li>
    <li>Pengaruh Re dan Sc pada perpindahan massa.</li>
    <li>Penerapan terhadap penguapan tetesan dengan pemeriksaan asumsi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bola berdiameter d<sub>p</sub>, Re = ρu<sub>rel</sub>d<sub>p</sub>/μ memakai kecepatan relatif fluida terhadap bola. Sc = μ/(ρD<sub>AB</sub>) dan Sh = k<sub>m</sub>d<sub>p</sub>/D<sub>AB</sub>. Kecepatan relatif u<sub>rel</sub> tidak selalu sama dengan kecepatan udara jauh dari tetesan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ranz–Marshall menyatakan Sh = 2 + 0,6 Re<sup>0,5</sup> Sc<sup>1/3</sup> [S2] (Cussler 3e). Tentukan d<sub>p</sub>, u<sub>rel</sub>, dan sifat fluida; hitung Re serta Sc; masukkan keduanya ke korelasi; lalu hitung k<sub>m</sub> = ShD<sub>AB</sub>/d<sub>p</sub>. Suku 2 mewakili kontribusi difusi pada batas bola dalam kondisi acuan korelasi, sedangkan suku berikutnya memperhitungkan pengaruh aliran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk contoh aljabar dengan Re = 100 dan Sc = 1, Sh = 2 + 0,6(100)<sup>0,5</sup>(1)<sup>1/3</sup> = 8. Jika diameter tetesan 1 mm dan D<sub>AB</sub> = 2 × 10<sup>−5</sup> m²/s, maka k<sub>m</sub> = 8(2 × 10<sup>−5</sup>)/(1 × 10<sup>−3</sup>) = 0,16 m/s. Latihan: hitung ulang ketika kecepatan relatif turun, dengan sifat lain tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Korelasi ini tidak otomatis mewakili bentuk nonbola, interaksi antartetesan, deformasi tetesan, atau perubahan besar sifat selama penguapan. Rentang Re dan Sc serta kondisi permukaan perlu dibandingkan dengan dasar validasi sebelum prediksi dipakai.</p>

  <h4>Keterkaitan</h4>
  <p>Penggunaan d<sub>p</sub> menggantikan L pelat atau d pipa karena geometri dan pola lapisan batas berbeda. Meski bentuk tak berdimensinya serupa, korelasi bola tidak dapat dipertukarkan begitu saja dengan korelasi internal.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas dalam analisis semprot ialah menggunakan kecepatan aliran udara sebagai u<sub>rel</sub> tanpa memperhitungkan gerak tetesan. Hal itu mengubah Re, sehingga suku konvektif dan hasil k<sub>m</sub> ikut berubah.</p>

  </details>

  <details>
  <summary><h3>E. Batasan korelasi empiris dan koreksi variasi sifat fisik</h3></summary>

  <p><strong>Brief:</strong> Korelasi perpindahan massa bersifat empiris dan hanya dapat diandalkan sejauh geometri, kondisi aliran, serta sifat fluida sebanding dengan percobaan yang menjadi dasarnya.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali pembaca untuk menilai kelayakan prediksi, mengenali dampak perubahan sifat fisik, dan menghindari penggunaan persamaan di luar rentang yang telah diuji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang Re dan Sc sebagai bagian dari batas penggunaan korelasi.</li>
    <li>Pengaruh rasio panjang terhadap diameter pada aliran internal.</li>
    <li>Evaluasi perubahan sifat fluida dan pilihan sifat representatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Re, Sc, dan Sh masing-masing menyatakan rasio momentum terhadap viskositas, viskositas terhadap difusivitas massa, serta perpindahan massa konvektif terhadap difusi molekuler. Rasio L/d menunjukkan panjang aliran yang tersedia relatif terhadap diameter pipa; nilainya dapat membantu menilai apakah kondisi berkembang penuh layak diasumsikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung, cocokkan jenis geometri dan definisi koefisien dengan korelasi. Selanjutnya bandingkan Re, Sc, dan L/d kasus dengan rentang yang diuji; tentukan apakah sifat berubah nyata sepanjang sistem; lalu gunakan sifat pada kondisi yang mewakili perpindahan atau koreksi yang diizinkan sumber. Jangan menambahkan faktor koreksi tanpa dasar terverifikasi [S2] (Cussler 3e).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan korelasi yang dipilih diuji pada rentang Sc tertentu, sedangkan campuran yang dianalisis memiliki Sc di luar rentang itu. Jawaban yang dapat dipertanggungjawabkan bukanlah mengekstrapolasi Sh tanpa penjelasan, melainkan menandai prediksi sebagai tidak tervalidasi dan mencari data atau model yang lebih sesuai. Latihan: susun daftar Re, Sc, rasio L/d, temperatur, dan geometri yang perlu dilaporkan bersama hasil. <em>Contoh numerik batas Sc:</em> Untuk fluida cair dengan <em>ν</em> = 1,0×10<sup>−6</sup> m²/s dan <em>D<sub>AB</sub></em> = 2,0×10<sup>−10</sup> m²/s, diperoleh <em>Sc</em> = <em>ν/D<sub>AB</sub></em> = <strong>5.000</strong>, yang melampaui rentang validasi 0,6 &lt; <em>Sc</em> &lt; 3.000 sehingga diklasifikasikan sebagai ekstrapolasi tidak tervalidasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak ada satu koreksi universal yang mengatasi seluruh variasi temperatur, tekanan, komposisi, atau geometri. Evaluasi sifat dan faktor koreksi harus mengikuti batas eksperimen atau teori yang dinyatakan secara jelas oleh sumber.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip evaluasi ini berlaku pada semua korelasi bab: analog pipa, pelat datar, dan bola. Dengan demikian, kesesuaian rentang sama pentingnya dengan ketepatan aritmetika saat memperoleh Sh maupun k<sub>m</sub>.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang sering luput ialah menganggap kesamaan bentuk persamaan cukup untuk menjamin kesamaan validitas. Korelasi dengan eksponen serupa tetap dapat memiliki batas Re, Sc, geometri, atau rasio L/d yang berbeda; data di luar batas tersebut harus dilaporkan sebagai ekstrapolasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Analogi Perpindahan Kalor dan Massa (Chilton–Colburn)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggunakan kemiripan perpindahan momentum, kalor, dan massa untuk memperkirakan koefisien perpindahan massa. Batas keberlakuan analogi juga dibahas agar estimasi tidak diterapkan pada kondisi yang menyimpang dari asumsi dasarnya.</p>

<details>
<summary><h3>A. Analogi Reynolds dan syarat berlakunya Pr = Sc = 1</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami landasan analogi Reynolds, yakni hubungan ideal antara gesekan fluida, perpindahan kalor, dan perpindahan massa ketika sifat difusifnya seimbang.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Momentum, kalor, dan spesies kimia sama-sama diangkut oleh aliran fluida.</li>
<li>Analogi Reynolds berlaku pada kondisi ideal ketika Pr = Sc = 1.</li>
<li>Kesetaraan tersebut menghubungkan bilangan Stanton dengan faktor gesekan permukaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan Prandtl, Pr = ν/α, membandingkan difusivitas momentum ν dengan difusivitas termal α. Bilangan Schmidt, Sc = ν/D<sub>AB</sub>, membandingkan ν dengan difusivitas massa D<sub>AB</sub>. Bilangan Stanton kalor adalah St<sub>H</sub> = h/(ρu c<sub>p</sub>), sedangkan faktor gesekan Fanning dinyatakan sebagai f. Di sini h adalah koefisien perpindahan kalor, ρ massa jenis, u kecepatan karakteristik, dan c<sub>p</sub> kalor jenis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk aliran dengan sifat dan kondisi batas yang sebanding, bentuk sederhana analogi Reynolds ialah St<sub>H</sub> = f/2. Gunakan dengan menentukan Pr dan Sc terlebih dahulu, memeriksa apakah keduanya mendekati satu, lalu membandingkan bilangan Stanton dengan faktor gesekan pada definisi yang sama. Kesetaraan ini bukan pernyataan bahwa semua aliran memiliki laju perpindahan yang identik; ia merupakan pendekatan untuk konfigurasi ideal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan Pr = 1, Sc = 1, dan f = 0,020 menurut definisi Fanning. Maka St<sub>H</sub> = f/2 = 0,010. Jawaban: bilangan Stanton kalor yang diperkirakan adalah 0,010. Latihan: jelaskan mengapa hasil tersebut tidak langsung berlaku jika Pr jauh dari satu.</p>

<h4>Batas Cakupan</h4>
<p>Analogi ini paling sesuai untuk aliran turbulen yang berkembang, sifat fluida relatif konstan, kondisi batas serupa, dan kontribusi radiasi atau sumber volumetrik dapat diabaikan. Untuk pengantar hubungan ini, lihat Incropera 8e [S1].</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan bagi faktor Colburn pada Subbab B. Ketika Pr dan Sc tidak sama dengan satu, koreksi berbasis bilangan tak berdimensi diperlukan sebelum perpindahan kalor digunakan untuk memperkirakan perpindahan massa.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khusus pada analogi Reynolds ialah menyamakan Pr = Sc = 1 dengan kondisi bahwa koefisien h dan k<sub>m</sub> bernilai sama. Keduanya memiliki satuan dan definisi berbeda; yang dibandingkan melalui analogi adalah kelompok tak berdimensi, bukan angka koefisien mentah.</p>

</details>

<details>
<summary><h3>B. Faktor Colburn j_H dan j_D pada rentang Pr dan Sc luas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menurunkan hubungan Chilton–Colburn untuk mengaitkan perpindahan kalor dengan perpindahan massa pada rentang bilangan Prandtl dan Schmidt yang lebih luas daripada syarat ideal analogi Reynolds.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Faktor Colburn menyetarakan bentuk korelasi perpindahan kalor dan massa.</li>
<li>Bilangan Lewis menghubungkan difusivitas termal dan difusivitas massa.</li>
<li>Rentang penggunaan korelasi perlu diperiksa sebelum menghitung koefisien.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Faktor Colburn kalor didefinisikan sebagai j<sub>H</sub> = St<sub>H</sub>Pr<sup>2/3</sup>, dengan St<sub>H</sub> = h/(ρu c<sub>p</sub>). Faktor Colburn massa ialah j<sub>D</sub> = St<sub>D</sub>Sc<sup>2/3</sup>, dengan St<sub>D</sub> = k<sub>m</sub>/u. Bilangan Lewis Le = α/D<sub>AB</sub> = Sc/Pr untuk sifat fluida yang konsisten.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dengan j<sub>H</sub> = j<sub>D</sub>, persamaan definisi memberi h/(ρu c<sub>p</sub>)Pr<sup>2/3</sup> = (k<sub>m</sub>/u)Sc<sup>2/3</sup>. Hilangkan u dan susun ulang menggunakan Le = Sc/Pr. Hasilnya adalah h/(ρ c<sub>p</sub> k<sub>m</sub>) = Le<sup>2/3</sup>. Penerapan hubungan ini mensyaratkan 0,6&lt;Pr&lt;60 dan 0,6&lt;Sc&lt;3000. Nilai di luar rentang tersebut memerlukan korelasi atau data yang sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika Le = 1, maka Le<sup>2/3</sup> = 1 sehingga h/(ρc<sub>p</sub>k<sub>m</sub>) = 1. Jawaban: h = ρc<sub>p</sub>k<sub>m</sub> menurut hubungan ini. Latihan: tentukan apakah Pr = 0,5 memenuhi batas yang dinyatakan. Jawaban: tidak, sebab nilainya kurang dari 0,6. Penurunan korelasi ini dirujuk dalam Cussler 3e [S2].</p>

<h4>Batas Cakupan</h4>
<p>Kesetaraan faktor Colburn adalah pendekatan empiris, bukan hukum universal. Definisi kecepatan, faktor gesekan, geometri, dan kondisi aliran harus konsisten ketika membandingkan korelasi.</p>

<h4>Keterkaitan</h4>
<p>Persamaan yang diperoleh menjadi alat hitung pada Subbab C. Pemeriksaan rentang Pr dan Sc tetap diperlukan sebelum memakai nilai Le dalam estimasi.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khas pada penurunan ini ialah membalik rasio Lewis atau memakai pangkat 2/3 pada Le tanpa terlebih dahulu menetapkan Le = Sc/Pr. Langkah aman ialah menuliskan definisi kedua faktor j, menghilangkan u, kemudian menyusun kembali rasionya.</p>

</details>

<details>
<summary><h3>C. Studi kasus estimasi k_m dari h = 15 W/(m²·K) untuk udara–uap air</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan koefisien perpindahan kalor udara sebagai dasar estimasi koefisien perpindahan massa udara–uap air melalui hubungan Chilton–Colburn.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Masukkan sifat udara dan bilangan Lewis pada keadaan operasi yang relevan.</li>
<li>Susun persamaan agar k<sub>m</sub> menjadi subjek sebelum memasukkan angka.</li>
<li>Periksa satuan dan pembulatan hasil akhir.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dalam kasus ini h = 15 W/(m²·K), ρ = 1,184 kg/m³, c<sub>p</sub> = 1007 J/(kg·K), dan Le = 0,850. Koefisien k<sub>m</sub> menyatakan kecepatan perpindahan massa per beda konsentrasi sesuai konvensi korelasi yang digunakan. Angka kalor jenis 1007 J/(kg·K) sama dengan 1.007 J/(kg·K) dalam penulisan ribuan berformat Indonesia.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dari h/(ρ c<sub>p</sub> k<sub>m</sub>) = Le<sup>2/3</sup>, diperoleh k<sub>m</sub> = h/[ρ c<sub>p</sub>Le<sup>2/3</sup>]. Hitung Le<sup>2/3</sup> = 0,850<sup>2/3</sup> ≈ 0,897. Kemudian hitung ρc<sub>p</sub> = 1,184 × 1007 = 1.192,288 kg·J/(m³·K·kg) menurut hasil perkalian numerik. Substitusikan semua nilai dengan satuan yang konsisten; pembulatan akhir mengikuti ketelitian data masukan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Perhitungan memberi k<sub>m</sub> = 15/[1,184 × 1007 × 0,850<sup>2/3</sup>] ≈ 0,01402 m/s. Jawaban eksplisit: k<sub>m</sub> = 0,01402 m/s. Latihan: jika h bertambah sementara sifat dan Le tetap, bagaimana berubah estimasi k<sub>m</sub>? Jawaban: k<sub>m</sub> bertambah sebanding dengan h dalam model ini. Contoh penerapan sejenis dibahas dalam Incropera 8e [S1].</p>

<h4>Batas Cakupan</h4>
<p>Nilai tersebut merupakan estimasi berbasis kesetaraan j, bukan pengukuran langsung. Hasil dapat berbeda jika keadaan udara berubah, kondisi permukaan tidak sebanding, atau koefisien h mewakili mekanisme lain.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan persamaan Subbab B dan menunjukkan bagaimana data perpindahan kalor dapat membantu analisis penguapan. Subbab E membahas pemanfaatannya dalam perancangan peralatan.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khusus pada studi kasus ialah memakai Le alih-alih Le<sup>2/3</sup> pada penyebut. Kekeliruan itu mengubah hasil; evaluasi pangkat secara terpisah sebelum menghitung k<sub>m</sub>.</p>

</details>

<details>
<summary><h3>D. Kondisi yang menggagalkan analogi kalor–massa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali keadaan ketika perpindahan kalor dan massa tidak lagi cukup serupa untuk mendukung perkiraan koefisien melalui analogi, meskipun persamaan korelasinya dapat dituliskan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Radiasi kuat menambahkan mekanisme kalor yang tidak memiliki padanan langsung dalam difusi massa.</li>
<li>Reaksi kimia homogen dapat menciptakan atau mengonsumsi spesies di dalam fluida.</li>
<li>Pemisahan aliran tumpul menimbulkan drag bentuk dan medan aliran kompleks.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Analogi mengandaikan bahwa proses pengangkutan yang dibandingkan memiliki struktur aliran dan kondisi batas yang sebanding. Radiasi adalah perpindahan energi elektromagnetik; reaksi homogen berlangsung di dalam volume fluida; pemisahan aliran terjadi ketika lapisan batas terlepas dari permukaan, sehingga hambatan bentuk menjadi penting. Simbol k<sub>m</sub> tetap menyatakan koefisien perpindahan massa, tetapi estimasinya dari h dapat kehilangan validitas ketika asumsi tersebut gagal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sebelum memakai h/(ρc<sub>p</sub>k<sub>m</sub>) = Le<sup>2/3</sup>, lakukan pemeriksaan kualitatif: (1) tentukan apakah radiasi merupakan bagian berarti dari beban kalor; (2) identifikasi reaksi yang berlangsung di fase fluida; (3) periksa geometri dan tanda pemisahan aliran; (4) nilai apakah mekanisme kalor dan massa masih memiliki kondisi batas serupa. Jika ada penyimpangan berarti, pisahkan kontribusi mekanisme atau gunakan model dan data yang lebih sesuai, bukan memaksakan analogi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan permukaan panas menerima 70% beban kalor melalui radiasi. Menggunakan seluruh h terukur untuk menghitung k<sub>m</sub> akan menganggap seluruh kalor berpindah secara konveksi. Jawaban: estimasi itu tidak layak tanpa pemisahan kontribusi radiasi. Latihan: apakah reaksi homogen yang mengonsumsi zat terlarut mengubah interpretasi fluks massa? Jawaban: ya, karena perubahan konsentrasi tidak lagi hanya disebabkan perpindahan ke permukaan. Rujukan batas analogi dibahas dalam Cussler 3e [S2].</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini menandai kebutuhan akan analisis lebih lanjut; ia tidak menyediakan koreksi universal untuk setiap konfigurasi. Besarnya pengaruh harus ditentukan dari kondisi operasi dan model yang relevan.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi pagar penerapan bagi studi kasus Subbab C dan rancangan Subbab E. Pemeriksaan validitas perlu dilakukan sebelum hasil analogi dipakai dalam keputusan rekayasa.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari di sini ialah memasukkan koefisien perpindahan kalor total sebagai h konvektif ketika radiasi kuat. Pemisahan mekanisme terlebih dahulu mencegah estimasi k<sub>m</sub> yang bias.</p>

</details>

<details>
<summary><h3>E. Penerapan analogi pada perancangan pendingin evaporatif dan penukar gas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan bagaimana analogi dapat menyederhanakan estimasi penguapan dalam pendingin evaporatif dan penukar gas ketika informasi perpindahan massa terbatas, tetapi kurva kinerja kalor tersedia.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kurva kinerja pabrikan dapat menyediakan dasar untuk memperoleh koefisien kalor.</li>
<li>Koefisien massa kemudian dapat ditaksir dengan korelasi Chilton–Colburn.</li>
<li>Estimasi laju penguapan tetap memerlukan beda potensial massa dan luas kontak.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Laju penguapan ṁ<sub>v</sub> menyatakan massa uap yang berpindah per waktu. Untuk pendekatan berbasis beda konsentrasi, bentuk laju lokal dapat ditulis dṁ<sub>v</sub> = k<sub>m</sub>(C<sub>i</sub> − C<sub>g</sub>)dA, dengan C<sub>i</sub> konsentrasi uap pada antarmuka, C<sub>g</sub> konsentrasi uap gas utama, dan dA elemen luas. Nilai k<sub>m</sub> harus sesuai dengan definisi konsentrasi yang dipakai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Prosedurnya dimulai dengan membaca h dari kurva pabrikan pada laju alir dan keadaan operasi yang sesuai. Berikutnya, tentukan ρ, c<sub>p</sub>, dan Le, lalu estimasi k<sub>m</sub> = h/[ρc<sub>p</sub>Le<sup>2/3</sup>]. Setelah itu, tentukan beda konsentrasi antarmuka–gas dan luas efektif, kemudian integrasikan dṁ<sub>v</sub> pada permukaan kontak. Untuk pendingin evaporatif, keadaan antarmuka dan perubahan kelembapan sepanjang alat dapat berubah; karena itu, hitung per segmen bila perubahan tersebut berarti.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil estimasi Subbab C, k<sub>m</sub> = 0,01402 m/s. Jika beda konsentrasi rata-rata 0,010 kg/m³ dan luas efektif 2,0 m², maka ṁ<sub>v</sub> ≈ 0,01402 × 0,010 × 2,0 = 0,0002804 kg/s. Jawaban: perkiraan laju penguapan adalah 2,804 × 10<sup>−4</sup> kg/s. Contoh penggunaan kurva perpindahan kalor sebagai titik awal desain terkait dibahas dalam Incropera 8e [S1].</p>

<h4>Batas Cakupan</h4>
<p>Estimasi tidak menggantikan kurva atau data perpindahan massa khusus alat. Pembasahan, distribusi aliran, perubahan sifat, dan kondisi antarmuka dapat memengaruhi kinerja aktual.</p>

<h4>Keterkaitan</h4>
<p>Penerapan ini menggabungkan kesetaraan j dari Subbab B dengan hitungan k<sub>m</sub> pada Subbab C. Peringatan Subbab D tetap berlaku apabila radiasi, reaksi, atau pemisahan aliran mendominasi.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang khas pada rancangan ialah mengalikan k<sub>m</sub> dengan beda tekanan parsial seolah-olah satuan koefisiennya berbasis tekanan. Pastikan gaya pendorong massa dan definisi k<sub>m</sub> memakai basis yang sama sebelum menghitung laju.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Perpindahan Massa Antar-Fase dan Teori Dua Film</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan kesetimbangan gas–cair dan cara menghitung perpindahan massa melalui antarmuka. Pembahasan mencakup resistansi pada tiap fase, fase pengendali, serta perbandingan teori dua film dengan model penetrasi.</p>

<details>
<summary><h3>A. Kesetimbangan antarmuka gas–cair dan hukum Henry pengantar</h3></summary>

<p><strong>Brief:</strong> Antarmuka menetapkan hubungan kesetimbangan antara komponen terlarut dan tekanan parsialnya.</p>

<h4>Tujuan</h4>
<p>Menentukan keadaan setimbang di antarmuka gas–cair sebelum menghitung gaya pendorong perpindahan massa.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pada kesetimbangan, potensial kimia komponen A di kedua sisi antarmuka sama.</li>
<li>Untuk larutan encer, bentuk hukum Henry yang digunakan di bab ini adalah p<sub>A,i</sub> = H x<sub>A,i</sub>.</li>
<li>Nilai H bergantung pada pasangan zat, suhu, dan konvensi satuan yang dipakai.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>x<sub>A,i</sub> ialah fraksi mol A dalam cairan tepat di antarmuka; p<sub>A,i</sub> ialah tekanan parsial A pada sisi gas antarmuka; H ialah konstanta Henry dalam bentuk tekanan per fraksi mol. [S4] Treybal 3e membahas kesetimbangan gas–cair dan hukum Henry.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan p<sub>A,i</sub> = Hx<sub>A,i</sub>. Contoh: jika H = 2,0 × 10<sup>4</sup> kPa dan x<sub>A,i</sub> = 0,0030, maka p<sub>A,i</sub> = (2,0 × 10<sup>4</sup>)(0,0030) = 60 kPa. Sebaliknya, untuk p<sub>A,i</sub> = 40 kPa, x<sub>A,i</sub> = 40/(2,0 × 10<sup>4</sup>) = 0,0020.</p>

<h4>Contoh &amp; latihan</h4>
<p>Latihan: untuk H = 1,5 × 10<sup>4</sup> kPa dan x<sub>A,i</sub> = 0,0040, tentukan tekanan setimbang. Jawaban: p<sub>A,i</sub> = 60 kPa.</p>

<h4>Batas Cakupan</h4>
<p>Hubungan linear ini dipakai untuk larutan encer sesuai konvensi Henry yang dinyatakan, bukan sebagai hukum universal bagi semua konsentrasi.</p>

<h4>Keterkaitan</h4>
<p>Nilai kesetimbangan antarmuka menjadi penghubung antara profil di film gas dan film cair pada subbab B.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan bentuk kebalikan H tanpa memeriksa definisi konstanta dapat membalik hasil. Pastikan satuan H cocok dengan p dan x.</p>

</details>

<details>
<summary><h3>B. Teori dua film (Whitman) dan resistansi lokal k_G serta k_L</h3></summary>

<p><strong>Brief:</strong> Model Whitman mewakili hambatan perpindahan massa melalui lapisan tipis pada masing-masing sisi antarmuka.</p>

<h4>Tujuan</h4>
<p>Menghubungkan gradien lokal pada fase gas dan cair dengan laju perpindahan massa yang sama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Film gas membentang dari gas curah menuju antarmuka, sedangkan film cair membentang dari cairan curah menuju antarmuka.</li>
<li>k<sub>G</sub> dan k<sub>L</sub> menyatakan koefisien perpindahan massa lokal pada basis masing-masing fase.</li>
<li>Pada keadaan tunak tanpa penumpukan massa di antarmuka, fluks A yang melewati kedua film sama.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk basis tekanan gas dan fraksi mol cair, N<sub>A</sub> = k<sub>G</sub>(p<sub>A,G</sub> − p<sub>A,i</sub>) = k<sub>L</sub>(x<sub>A,i</sub> − x<sub>A,L</sub>). N<sub>A</sub> ialah fluks molar; subskrip G dan L merujuk kondisi curah. [S4] Treybal 3e menguraikan pendekatan dua film Whitman.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Misalkan k<sub>G</sub> = 0,020 mol m<sup>−2</sup> s<sup>−1</sup> kPa<sup>−1</sup>, p<sub>A,G</sub> − p<sub>A,i</sub> = 10 kPa, dan k<sub>L</sub> = 0,50 mol m<sup>−2</sup> s<sup>−1</sup>. Dari sisi gas, N<sub>A</sub> = 0,020(10) = 0,20 mol m<sup>−2</sup> s<sup>−1</sup>. Agar tanpa penumpukan, beda fraksi mol cair harus 0,20/0,50 = 0,40. Langkahnya: hitung fluks satu film, lalu samakan dengan fluks film lainnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika beda fraksi mol cair hanya 0,30 pada data tersebut, fluks cair yang diprediksi ialah 0,50(0,30) = 0,15 mol m<sup>−2</sup> s<sup>−1</sup>; keadaan itu belum konsisten dengan fluks gas 0,20.</p>

<h4>Batas Cakupan</h4>
<p>Model mengidealkan lapisan film dan menganggap keadaan tunak lokal; model ini tidak merinci struktur turbulensi di luar film.</p>

<h4>Keterkaitan</h4>
<p>Kesetaraan fluks menjadi dasar penggabungan kedua hambatan menjadi koefisien keseluruhan pada subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap beda konsentrasi di kedua film harus sama keliru: yang disamakan ialah fluks, sementara koefisien lokal dan skala konsentrasinya dapat berbeda.</p>

</details>

<details>
<summary><h3>C. Koefisien perpindahan massa keseluruhan K<sub>G</sub> dan K<sub>L</sub></h3></summary>

<p><strong>Brief:</strong> Koefisien keseluruhan merangkum pengaruh gabungan resistansi gas dan cair.</p>

<h4>Tujuan</h4>
<p>Menghitung laju dengan satu gaya pendorong curah tanpa perlu mengetahui keadaan antarmuka secara terpisah.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Resistansi film gas dan cair tersusun seri dalam lintasan perpindahan.</li>
<li>Untuk basis tekanan gas, hubungan yang digunakan ialah 1/K<sub>G</sub> = 1/k<sub>G</sub> + H/k<sub>L</sub>.</li>
<li>Fluks keseluruhan dapat dinyatakan N<sub>A</sub> = K<sub>G</sub>(p<sub>A,G</sub> − p<sub>A,L</sub><sup>*</sup>), dengan p<sub>A,L</sub><sup>*</sup> = Hx<sub>A,L</sub>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>K<sub>G</sub> ialah koefisien keseluruhan berbasis tekanan; K<sub>L</sub> ialah koefisien keseluruhan berbasis fraksi mol cair. H mengubah skala cair ke tekanan sesuai hukum Henry. [S4] Treybal 3e membahas penggabungan resistansi antar-fase.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Contoh: k<sub>G</sub> = 0,10 mol m<sup>−2</sup> s<sup>−1</sup> kPa<sup>−1</sup>, k<sub>L</sub> = 0,50 mol m<sup>−2</sup> s<sup>−1</sup>, H = 20 000 kPa. Maka 1/K<sub>G</sub> = 1/0,10 + 20 000/0,50 = 10 + 40 000 = 40 010; K<sub>G</sub> = 2,50 × 10<sup>−5</sup> mol m<sup>−2</sup> s<sup>−1</sup> kPa<sup>−1</sup>. Untuk beda tekanan keseluruhan 8 kPa, N<sub>A</sub> = 2,00 × 10<sup>−4</sup> mol m<sup>−2</sup> s<sup>−1</sup>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan data yang sama, hitung fraksi resistansi gas: 10/40 010 = 2,50 × 10<sup>−4</sup>, atau sekitar 0,025%. Jadi resistansi cair mendominasi.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan berlaku untuk konvensi Henry p = Hx dan definisi koefisien yang konsisten dengan basis gaya pendorong tersebut.</p>

<h4>Keterkaitan</h4>
<p>Besarnya tiap suku resistansi memungkinkan penetapan fase pengendali, yang dibahas pada subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Menjumlahkan koefisien k secara langsung, bukan resistansinya, menghasilkan nilai keseluruhan yang salah.</p>

</details>

<details>
<summary><h3>D. Identifikasi fase pengendali (gas-side vs liquid-side controlled)</h3></summary>

<p><strong>Brief:</strong> Fase pengendali ditentukan dengan membandingkan kontribusi resistansi, bukan hanya melihat besar nilai koefisien lokal.</p>

<h4>Tujuan</h4>
<p>Mengenali sisi yang paling membatasi laju total dan memahami pengaruh kelarutan gas terhadap pembagian resistansi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pada basis gas, kontribusi resistansi gas ialah 1/k<sub>G</sub>, sedangkan kontribusi cair ialah H/k<sub>L</sub>.</li>
<li>Jika H besar, A sukar larut dalam cairan pada tekanan tertentu dan suku H/k<sub>L</sub> cenderung besar.</li>
<li>Jika H kecil, resistansi cair pada basis tekanan dapat mengecil sehingga sisi gas berpotensi mengendalikan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Fase pengendali adalah fase yang menyumbang bagian terbesar terhadap resistansi keseluruhan. Rasio pembandingnya ialah (H/k<sub>L</sub>)/(1/k<sub>G</sub>) = Hk<sub>G</sub>/k<sub>L</sub>. [S2] Cussler 3e membahas identifikasi resistansi pengendali dalam perpindahan massa.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk Hk<sub>G</sub>/k<sub>L</sub> jauh di atas satu, resistansi cair dominan; jika jauh di bawah satu, resistansi gas dominan. Contoh cair-dominan: H = 1000 kPa, k<sub>G</sub> = 0,02 dan k<sub>L</sub> = 0,50 dalam satuan yang konsisten memberi rasio 40, sehingga sisi cair mengendalikan. Contoh gas-dominan: H = 0,10 kPa dengan koefisien sama memberi rasio 0,004, sehingga sisi gas mengendalikan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk H = 25 kPa, k<sub>G</sub> = 0,04 mol m<sup>−2</sup> s<sup>−1</sup> kPa<sup>−1</sup>, dan k<sub>L</sub> = 0,20 mol m<sup>−2</sup> s<sup>−1</sup>, rasio = 5. Resistansi cair lebih besar dan menjadi pengendali.</p>

<h4>Batas Cakupan</h4>
<p>Kesimpulan bergantung pada basis dan satuan koefisien. Di sekitar rasio satu, kedua film berkontribusi nyata.</p>

<h4>Keterkaitan</h4>
<p>Penentuan fase dominan membantu memilih parameter yang paling efektif untuk ditingkatkan dalam rancangan proses.</p>

<h4>Kesalahan umum</h4>
<p>Menyatakan cairan selalu mengendalikan karena koefisien k<sub>L</sub> tampak kecil mengabaikan faktor H yang mengubah skala resistansi.</p>

</details>

<details>
<summary><h3>E. Perbandingan model penetrasi Higbie terhadap model dua film</h3></summary>

<p><strong>Brief:</strong> Model penetrasi mengaitkan perpindahan massa dengan paparan elemen fluida yang berlangsung selama waktu terbatas.</p>

<h4>Tujuan</h4>
<p>Membedakan asumsi film tunak dari pendekatan transien Higbie serta mengenali ketergantungan koefisien pada difusivitas.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Model dua film menggambarkan gradien tunak melintasi lapisan dengan ketebalan efektif.</li>
<li>Model penetrasi Higbie menganggap elemen fluida bersentuhan dengan antarmuka selama waktu paparan tertentu.</li>
<li>Dalam model Higbie, koefisien sebanding dengan D<sub>AB</sub><sup>0,5</sup>, bukan ketergantungan D<sub>AB</sub><sup>1</sup> pada pendekatan film dengan ketebalan tetap.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D<sub>AB</sub> ialah difusivitas molekuler A dalam B, sedangkan D<sub>AB</sub><sup>0,5</sup> berarti akar kuadrat difusivitas. Bentuk Higbie untuk koefisien cair ialah k<sub>L</sub> = 2(D<sub>AB</sub>/πt<sub>c</sub>)<sup>0,5</sup>, dengan t<sub>c</sub> waktu kontak. [S2] Cussler 3e menguraikan model penetrasi dan skala difusivitasnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika D<sub>AB</sub> naik empat kali dan t<sub>c</sub> tetap, model Higbie memprediksi k<sub>L</sub> naik √4 = 2 kali. Sebaliknya, film tunak dengan ketebalan tetap memberi k<sub>L</sub> ≈ D<sub>AB</sub>/δ; kenaikan difusivitas empat kali menghasilkan kenaikan koefisien empat kali. Prosedurnya: tetapkan model dan parameter tetap, lalu bandingkan rasio koefisien.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk D<sub>AB</sub> berubah dari 1 × 10<sup>−9</sup> menjadi 4 × 10<sup>−9</sup> m<sup>2</sup>/s, faktor kenaikan Higbie adalah 2; prediksi film tetap adalah 4.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak menyatakan satu model selalu unggul; pemilihan bergantung pada pola kontak fluida dan asumsi waktu paparan atau ketebalan film.</p>

<h4>Keterkaitan</h4>
<p>Model penetrasi menyediakan alternatif untuk menafsirkan koefisien lokal ketika pembaruan elemen fluida membuat gambaran film tunak kurang sesuai.</p>

<h4>Kesalahan umum</h4>
<p>Menghilangkan pangkat setengah pada model Higbie akan menggandakan prediksi pengaruh D<sub>AB</sub> dan mencampuradukkan dua asumsi fisik yang berbeda.</p>

</details>
</details>

<details>
<summary><h2>Bab 11: Penguapan (Evaporation) dan Humidifikasi Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan neraca energi dan perpindahan massa pada penguapan serta humidifikasi udara. Pembahasan mencakup suhu bola basah, kolam terbuka, dan prinsip dasar menara pendingin.</p>

<details>
<summary><h3>A. Neraca massa dan energi simultan pada permukaan cairan menguap</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan hubungan antara kalor yang diterima permukaan cairan dan massa cairan yang berubah menjadi uap. Prinsip ini penting saat udara mengalir melewati permukaan cairan yang lebih dingin daripada udara.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kalor konveksi sensibel dari udara menyediakan energi bagi penguapan.</li>
<li>Kalor laten menjadi kebutuhan energi utama untuk mengubah cairan menjadi uap.</li>
<li>Neraca massa dan energi harus dipenuhi serentak pada antarmuka.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan <em>h</em> untuk koefisien perpindahan kalor konveksi, <em>T_infty</em> untuk suhu udara jauh dari permukaan, <em>T_s</em> untuk suhu permukaan, <em>N_A</em> untuk fluks molar uap, dan <em>Δ H_vap</em> untuk kalor laten molar. Dalam pendekatan tunak tanpa sumber kalor lain, kalor sensibel yang masuk sama dengan kebutuhan penguapan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Persamaan per satuan luas ialah <em>h(T_infty-T_s)=N_AΔ H_vap</em>. Jika fluks massa digunakan, tulis <em>h(T_infty-T_s)=ṁ″Δh<sub>vap</sub></em>. Tentukan beda suhu, hitung fluks kalor, lalu bagi dengan kalor laten pada suhu antarmuka. Pendekatan neraca ini sejalan dengan pembahasan perpindahan kalor dan penguapan pada Incropera 8e [S1].</p>

<h4>Contoh &amp; latihan</h4>
<p>Udara bersuhu 30 °C mengalir melewati permukaan bersuhu 20 °C. Jika <em>h=30 W/(m<sup>2</sup>·K)</em> dan kalor laten air <em>2,4×10^6 J/kg</em>, kalor sensibel yang tersedia ialah <em>30(30-20)=300 W/m<sup>2</sup></em>. Laju penguapan idealnya <em>300/(2,4×10^6)=1,25×10^-4 kg/(m<sup>2</sup>·s)</em>. Latihan: ulangi jika beda suhu menjadi 6 K; hasilnya <em>7,5×10^-5 kg/(m<sup>2</sup>·s)</em>.</p>

<h4>Batas Cakupan</h4>
<p>Model mengabaikan radiasi, konduksi dari penyangga, perubahan suhu permukaan, dan hambatan perpindahan massa yang dapat membatasi laju nyata.</p>

<h4>Keterkaitan</h4>
<p>Neraca ini menjadi dasar untuk memahami suhu bola basah pada subbab B dan kehilangan air pada kolam terbuka pada subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menyamakan kalor sensibel dengan laju penguapan tanpa membaginya dengan kalor laten. Pastikan pula satuan fluks massa adalah massa per luas per waktu.</p>

</details>

<details>
<summary><h3>B. Konsep suhu bola basah (wet-bulb) sebagai kondisi kesetimbangan dinamik</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan mengapa permukaan yang dibasahi dan terkena aliran udara mendingin hingga mencapai suhu bola basah. Suhu tersebut muncul dari keseimbangan dinamik antara pasokan kalor dan penguapan, bukan dari keadaan tanpa perpindahan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Udara memasok kalor sensibel ke permukaan basah.</li>
<li>Penguapan mengambil kalor laten dari permukaan.</li>
<li>Untuk udara–uap air dengan bilangan Lewis mendekati satu, suhu bola basah mendekati suhu jenuh adiabatik.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p><em>T_db</em> adalah suhu bola kering, <em>T_wb</em> suhu bola basah, <em>Y_infty</em> kelembapan udara ambien, dan <em>Y_s(T_wb)</em> kelembapan pada kondisi jenuh di antarmuka. Bilangan Lewis, <em>Le=alpha/D_AB</em>, membandingkan difusivitas termal dengan difusivitas massa. Kesetimbangan yang dimaksud bersifat dinamik: laju penguapan tetap ada, tetapi suhu permukaan tidak lagi berubah berarti.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan koefisien, neraca energi dapat ditulis <em>h(T_db-T_wb)=k_Y[Y_s(T_wb)-Y_infty]h_fg</em>, dengan <em>k_Y</em> berbasis beda kelembapan dan <em>h_fg</em> kalor laten per massa. Tentukan <em>T_wb</em> secara iteratif dari sifat jenuh dan neraca tersebut. Saat <em>Le≈1</em>, keserupaan perpindahan kalor dan massa mendukung kedekatan suhu bola basah dengan suhu jenuh adiabatik, sebagaimana dibahas dalam Treybal 3e [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil <em>T<sub>db</sub> = 30 °C</em>, <em>h=20 W/(m<sup>2</sup>·K)</em>, <em>k_Y=0,010 kg/(m<sup>2</sup>·s)</em> per satuan <em>Y</em>, <em>Y_s-Y_infty=0,008</em>, dan <em>h_fg=2,4×10^6 J/kg</em>. Kalor laten per luas ialah <em>0,010(0,008)(2,4×10^6)=192 W/m<sup>2</sup></em>. Maka <em>T_db-T_wb=192/20=9,6</em> K, sehingga <em><em>T</em><sub>wb</sub> = 20,4 °C</em> untuk data pendekatan ini.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tersebut menganggap koefisien dan beda kelembapan diketahui; penentuan sifat jenuh yang akurat memerlukan data psikrometri.</p>

<h4>Keterkaitan</h4>
<p>Konsep ini membantu menafsirkan pendinginan evaporatif dan menjadi pengantar operasi menara pendingin.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menganggap suhu bola basah sama dengan suhu bola kering. Keduanya hanya berimpit pada keadaan udara jenuh, ketika potensi penguapan hilang.</p>

</details>

<details>
<summary><h3>C. Faktor penggerak kelembapan pada penguapan kolam terbuka</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengidentifikasi pengaruh kondisi udara dan geometri permukaan terhadap kehilangan air dari kolam terbuka. Penilaian ini berguna untuk memperkirakan kebutuhan pengisian ulang atau perubahan simpanan air.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Angin memperbarui udara di dekat permukaan dan dapat meningkatkan perpindahan massa.</li>
<li>Luas permukaan yang lebih besar menaikkan kehilangan total jika fluks lokal tetap.</li>
<li>Kelembapan relatif ambien yang lebih tinggi mengurangi gaya penggerak penguapan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>A_s</em> adalah luas kolam, <em>N_A</em> fluks molar uap, <em>y_A,s</em> fraksi mol uap tepat di permukaan, dan <em>y_A,infty</em> fraksi mol uap di udara ambien. Untuk permukaan air, <em>y_A,s</em> berkaitan dengan tekanan uap jenuh pada suhu air. Kecepatan angin memengaruhi koefisien perpindahan massa, bukan langsung mengubah luas kolam.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Model sederhana menyatakan <em>N_A=k_c(y_A,s-y_A,infty)</em>, dengan <em>k_c</em> koefisien perpindahan massa. Laju total molar ialah <em>dot n_A=A_sN_A</em>; untuk laju massa, kalikan dengan massa molar air. Perkirakan keadaan jenuh permukaan, tentukan kelembapan ambien, pilih koefisien yang sesuai dengan kondisi angin, lalu hitung fluks dan kalikan luas. Kerangka penguapan ini konsisten dengan Incropera 8e [S1].</p>

<h4>Contoh &amp; latihan</h4>
<p>Kolam seluas <em>100 m^2</em> memiliki fluks penguapan terukur <em>0,20 kg/(m<sup>2</sup>·hari)</em>. Kehilangan harian adalah <em>100(0,20)=20 kg/hari</em>, atau sekitar 20 L per hari karena massa jenis air mendekati <em>1 kg/L</em>. Jika kondisi angin menaikkan fluks menjadi <em>0,30 kg/(m<sup>2</sup>·hari)</em>, kehilangan menjadi 30 kg per hari. Latihan: hitung kehilangan untuk luas 250 m² pada fluks awal; jawabannya 50 kg per hari.</p>

<h4>Batas Cakupan</h4>
<p>Model tidak memasukkan hujan, limpasan, perubahan suhu kolam, gelombang, atau variasi angin dan kelembapan sepanjang hari.</p>

<h4>Keterkaitan</h4>
<p>Faktor penggerak yang sama berlaku pada permukaan cairan di peralatan humidifikasi, tetapi geometri dan kondisi operasi alat berbeda.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa kelembapan relatif saja menentukan laju penguapan. Suhu air menentukan tekanan uap jenuh permukaan, sedangkan angin memengaruhi hambatan perpindahan.</p>

</details>

<details>
<summary><h3>D. Pengantar menara pendingin (cooling tower) berbasis kontak udara–air</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memperkenalkan menara pendingin sebagai alat yang memindahkan kalor dari air proses ke udara melalui kontak langsung. Sebagian air menguap, sehingga udara keluar menjadi lebih lembap dan air yang tersisa menjadi lebih dingin.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Air hangat didistribusikan agar menyediakan bidang kontak yang luas dengan udara.</li>
<li>Kalor sensibel dan penguapan bersama-sama memindahkan beban kalor.</li>
<li>Udara buang membawa uap air dan energi, sedangkan air dingin disirkulasikan kembali.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan <em>ṁ<sub>w</sub></em> untuk laju massa air sirkulasi, <em>c_p</em> untuk kalor jenis air, dan <em>T_w,in</em>, <em>T_w,out</em> untuk suhu masuk dan keluar. Beban kalor yang dilepas air adalah <em>Q=ṁ<sub>w</sub>c_p(T_w,in-T_w,out)</em>. Humidifikasi berarti penambahan uap air ke aliran gas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung dahulu beban kalor dari sisi air. Kemudian, sebagai neraca energi awal, bandingkan dengan kenaikan entalpi udara lembap, <em>Q≈ṁ<sub>da</sub>(H_out-H_in)</em>, dengan <em>ṁ<sub>da</sub></em> laju massa udara kering dan <em>H</em> entalpi per massa udara kering. Menara nyata memerlukan data kondisi sepanjang kontak dan rugi-rugi. Prinsip humidifikasi serta perpindahan kalor ini diperkenalkan dalam Treybal 3e [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Air bersirkulasi pada <em>10 kg/s</em>, didinginkan dari 40 °C menjadi 30 °C, dengan <em>c_p=4,18 kJ/(kg·K)</em>. Beban kalor yang dilepas ialah <em>10(4,18)(40-30)=418 kW</em>. Jika aliran udara kering <em>20 kg/s</em>, kenaikan entalpi rata-rata yang diperlukan adalah <em>418/20=20,9 kJ/kg</em> udara kering. Latihan: jika laju air menjadi 8 kg/s pada penurunan suhu sama, beban kalor ialah 334,4 kW.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak merancang dimensi menara, distribusi pengisi, kipas, maupun sistem pengendalian hanyutan tetes.</p>

<h4>Keterkaitan</h4>
<p>Neraca pada subbab A menjelaskan kebutuhan kalor penguapan; kondisi udara keluar menara dapat dianalisis lebih lanjut dengan konsep psikrometri.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyamakan seluruh beban kalor dengan kalor laten penguapan. Air dan udara juga bertukar kalor sensibel, sehingga neraca energi perlu mencakup perubahan entalpi udara.</p>

</details>

<details>
<summary><h3>E. Rujukan lintas buku ke psikrometri tata udara lengkap</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengarahkan pembaca ke sumber yang membahas psikrometri dan tata udara secara lengkap. Bab ini hanya memakai besaran kelembapan yang diperlukan untuk menjelaskan penguapan dan humidifikasi dasar.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bagan psikrometri menghubungkan suhu, kelembapan, entalpi, dan sifat udara lembap lainnya.</li>
<li>Analisis beban tata udara memerlukan penetapan keadaan udara masuk dan keluar secara konsisten.</li>
<li>Pembacaan bagan psikrometri dan pembahasan mendalam beban tata udara dirujuk ke Buku 53.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio kelembapan <em>w</em> adalah massa uap air per massa udara kering. Kelembapan relatif <em>phi</em> membandingkan tekanan parsial uap air dengan tekanan uap jenuh pada suhu yang sama. Entalpi udara lembap <em>H</em> biasanya dinyatakan per satuan massa udara kering. Ketiganya berbeda dan tidak dapat dipertukarkan tanpa hubungan sifat yang sesuai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk campuran gas ideal, rasio kelembapan dapat dihitung dengan <em>w = 0,622 p<sub>v</sub> / (P − p<sub>v</sub>)</em>, dengan <em>p_v</em> tekanan parsial uap air dan <em>P</em> tekanan total. Tentukan <em>p_v</em> dari data keadaan, gunakan tekanan total, lalu substitusikan ke persamaan. Persamaan ini merupakan pengantar, bukan pengganti prosedur pembacaan bagan. Incropera 8e [S1] menjadi rujukan dasar perpindahan kalor, sedangkan psikrometri dan beban tata udara lengkap dibahas pada Buku 53.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada tekanan total <em>P=101,3 kPa</em> dan tekanan parsial uap <em>p_v=2,0 kPa</em>, diperoleh <em>w=0,622(2,0)/(101,3-2,0)=0,0125 kg uap / kg udara kering</em>, setelah pembulatan. Latihan: jika <em>p_v=1,5 kPa</em> pada tekanan total yang sama, hasilnya sekitar <em>0,00935 kg/kg</em>.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menguraikan konstruksi bagan, proses pencampuran aliran, pendinginan dehumidifikasi, maupun perhitungan beban ruang secara menyeluruh.</p>

<h4>Keterkaitan</h4>
<p>Besaran psikrometri yang dirujuk di sini melengkapi neraca energi menara pendingin dan membantu menggambarkan keadaan udara ambien pada penguapan.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khas ialah memakai rasio kelembapan seolah-olah merupakan kelembapan relatif. Rasio kelembapan berbasis massa, sedangkan kelembapan relatif merupakan perbandingan tekanan uap.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Dasar Absorpsi Gas (Gas Absorption) pada Kolom Kontak</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip absorpsi gas dan cara menghubungkan neraca massa dengan rancangan awal kolom kontak. Pembahasan dibatasi pada fluida encer dan konsep dasar perpindahan massa.</p>

<details>
<summary><h3>A. Prinsip absorpsi fisik versus absorpsi kimia secara pengantar</h3></summary>

<p><strong>Brief:</strong> Absorpsi memindahkan komponen dari fase gas ke fase cair; mekanisme penyerapan membantu menentukan pilihan pelarut dan cara menganalisis proses.</p>

<h4>Tujuan</h4>
<p>Menjelaskan perbedaan penyerapan yang terutama ditentukan oleh kelarutan dan penyerapan yang melibatkan reaksi kimia, khususnya penetralan dengan basa.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pada absorpsi fisik, zat terlarut berpindah ke cairan tanpa harus bereaksi secara kimia.</li>
  <li>Pada absorpsi kimia, reaksi di dalam cairan dapat mempercepat pengambilan zat dari gas.</li>
  <li>Pemilihan mekanisme memengaruhi pemilihan pelarut dan model yang layak digunakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Absorpsi fisik adalah perpindahan zat terlarut ke fase cair yang didorong oleh perbedaan potensial kimia, dengan kelarutan sebagai pertimbangan utama. Absorpsi kimia mencakup reaksi zat terlarut setelah memasuki fase cair. Sebagai contoh pengantar, gas asam dapat diserap dengan larutan basa melalui penetralan. Notasi <em>A</em> menyatakan komponen yang diserap, <em>G</em> fase gas, dan <em>L</em> fase cair. Istilah “penetralan basa” di sini mengacu pada mekanisme umum, bukan model reaksi rinci.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk ilustrasi absorpsi fisik encer, gunakan hubungan kesetimbangan <em>y^*=mx</em>, dengan <em>y^*</em> fraksi mol gas setimbang, <em>x</em> fraksi mol cair, dan <em>m</em> kemiringan kesetimbangan. Prosedurnya: tentukan apakah reaksi relevan; untuk kasus fisik, tetapkan <em>m</em> dari data yang sesuai; lalu bandingkan kondisi operasi dengan kesetimbangan. Dalam kasus reaktif, jangan langsung memakai hubungan fisik tersebut seolah-olah reaksi tidak terjadi. Pengantar ini sejalan dengan cakupan dasar Treybal 3e [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <em>m=2</em> dan cairan memiliki <em>x=0,01</em>, maka <em>y^*=2(0,01)=0,02</em>. Jadi, pada kesetimbangan, fraksi mol gas adalah 0,02. Latihan: jelaskan secara kualitatif mengapa penetralan oleh basa dapat meningkatkan pengambilan gas asam dibandingkan pelarut yang hanya melarutkannya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menurunkan kinetika reaksi, spesiasi ion, atau termodinamika larutan kompleks. Nilai kesetimbangan ilustratif tidak mewakili zat tertentu.</p>

<h4>Keterkaitan</h4>
<p>Pembedaan mekanisme ini menjadi dasar untuk menentukan apakah garis operasi dan model kesetimbangan sederhana pada subbab B dan C memadai.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap semua absorpsi berlangsung melalui reaksi kimia adalah keliru; zat dapat terserap secara fisik hanya karena kelarutannya.</p>

</details>

<details>
<summary><h3>B. Neraca massa dan garis operasi pada kolom arus berlawanan (countercurrent)</h3></summary>

<p><strong>Brief:</strong> Garis operasi merangkum neraca zat terlarut dalam kolom dengan aliran gas dan cairan yang bergerak berlawanan arah.</p>

<h4>Tujuan</h4>
<p>Menghubungkan laju aliran gas <em>G</em> dan cairan <em>L</em> dengan perubahan komposisi zat terlarut sepanjang menara.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gas masuk dari bawah, sedangkan pelarut masuk dari atas pada susunan arus berlawanan.</li>
  <li>Neraca menyeluruh menghubungkan komposisi gas masuk dan keluar dengan komposisi cairan masuk dan keluar.</li>
  <li>Garis operasi menunjukkan hubungan komposisi kedua fase untuk laju aliran yang ditetapkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan <em>Y</em> sebagai rasio mol zat terlarut terhadap gas pembawa, dan <em>X</em> sebagai rasio mol zat terlarut terhadap pelarut. <em>G_s</em> dan <em>L_s</em> adalah laju molar gas pembawa dan pelarut, yang dianggap tetap dalam pendekatan encer. Indeks 1 menyatakan ujung bawah dan indeks 2 ujung atas kolom. Bentuk rasio ini menghindari anggapan bahwa laju total kedua fase tetap ketika zat terlarut berpindah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Neraca pada kolom memberi <em>G_s(Y_1-Y_2)=L_s(X_1-X_2)</em>. Karena itu, garis operasi dapat ditulis <em>Y=Y_2+(L_s/G_s)(X-X_2)</em>. Prosedurnya: tetapkan komposisi masuk dan keluar; hitung kemiringan <em>L_s/G_s</em>; lalu gunakan persamaan untuk menentukan pasangan <em>X,Y</em> pada suatu penampang. Persamaan ini merupakan neraca, bukan hubungan kesetimbangan. Pendekatan garis operasi untuk absorpsi dibahas dalam Treybal 3e [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan <em>G_s=100</em> kmol/jam, <em>L_s=200</em> kmol/jam, <em>Y_1=0,04</em>, dan <em>Y_2=0,01</em>. Zat yang diserap adalah <em>100(0,04-0,01)=3</em> kmol/jam. Jika <em>X_2=0</em>, maka <em>X_1=3/200=0,015</em>. Jawaban: rasio cairan keluar adalah 0,015 mol zat terlarut per mol pelarut.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan menganggap aliran pembawa konstan dan larutan encer. Perubahan besar laju aliran akibat perpindahan zat tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Garis operasi dibandingkan dengan kesetimbangan untuk menilai gaya pendorong; kebutuhan perpindahan tersebut kemudian dihubungkan dengan NTU pada subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Mencampur fraksi mol <em>y,x</em> dengan rasio <em>Y,X</em> tanpa konversi dapat menghasilkan kemiringan dan neraca yang tidak konsisten.</p>

</details>

<details>
<summary><h3>C. Konsep tinggi unit transfer (HTU) dan jumlah unit transfer (NTU)</h3></summary>

<p><strong>Brief:</strong> HTU dan NTU memisahkan pengaruh karakteristik perpindahan massa dari besarnya perubahan komposisi yang harus dicapai.</p>

<h4>Tujuan</h4>
<p>Menafsirkan hubungan tinggi packing dengan efisiensi pemindahan zat terlarut, serta melakukan estimasi awal tinggi kolom.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>NTU menyatakan ukuran tak berdimensi kebutuhan perpindahan berdasarkan gaya pendorong.</li>
  <li>HTU adalah ukuran panjang yang mewakili kinerja perpindahan massa pada kondisi tertentu.</li>
  <li>Perkalian keduanya memberikan estimasi tinggi packing yang diperlukan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>HTU berarti tinggi unit transfer; NTU berarti jumlah unit transfer. Keduanya dapat didefinisikan dengan basis gas atau cairan, sehingga basis yang dipakai harus dinyatakan. Dalam bentuk umum, tinggi packing <em>Z</em> memenuhi <em>Z=HTU×NTU</em>. Nilai HTU bergantung pada kontak dan perpindahan massa; NTU bergantung pada perubahan komposisi serta gaya pendorong yang tersedia. Hubungan ini merupakan alat rancangan konseptual, bukan jaminan bahwa semua kondisi operasi memiliki HTU konstan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <em>Z=HTU×NTU</em>. Langkah estimasi: tentukan komposisi awal dan target; evaluasi gaya pendorong dengan mempertimbangkan garis operasi dan kesetimbangan; peroleh NTU memakai definisi yang sesuai; tentukan HTU dari data atau korelasi yang sah untuk sistem; kemudian kalikan. Jangan menggabungkan HTU berbasis gas dengan NTU berbasis cairan tanpa dasar yang konsisten. Kerangka tinggi unit transfer disajikan dalam Treybal 3e [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk ilustrasi, anggap HTU berbasis gas sebesar 0,80 m dan NTU berbasis gas sebesar 5,0. Maka <em>Z=0,80×5,0=4,0</em> m. Jawaban: estimasi tinggi packing adalah 4,0 m. Nilai tersebut hanya ilustrasi; praktik desain memerlukan data sistem yang sesuai.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan korelasi HTU maupun menghitung integral NTU untuk sistem tertentu. Pengaruh distribusi cairan dan kondisi operasi nyata berada di luar estimasi sederhana ini.</p>

<h4>Keterkaitan</h4>
<p>NTU memanfaatkan kebutuhan pemisahan dari neraca dan garis operasi subbab B, sedangkan HTU berkaitan dengan kinerja kontak yang dipengaruhi packing pada subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap NTU sebagai panjang kolom merupakan kekeliruan: NTU tak berdimensi, sedangkan HTU memiliki satuan panjang.</p>

</details>

<details>
<summary><h3>D. Peran bahan isian (packing) dalam memperluas antarmuka gas–cair</h3></summary>

<p><strong>Brief:</strong> Packing menyediakan permukaan kontak untuk mendukung perpindahan massa, tetapi pemilihannya juga berkaitan dengan penurunan tekanan aliran.</p>

<h4>Tujuan</h4>
<p>Menjelaskan fungsi bahan isian dalam kolom dan menilai secara kualitatif kompromi antara luas permukaan kontak dan kebutuhan energi kipas.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bahan isian membantu menyebarkan cairan dan menyediakan antarmuka gas–cair.</li>
  <li>Luas permukaan spesifik yang tinggi berpotensi memperbesar area kontak efektif.</li>
  <li>Geometri packing memengaruhi hambatan aliran dan penurunan tekanan kolom.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Luas permukaan spesifik <em>a_p</em> adalah luas permukaan packing per volume bed, biasanya dinyatakan dalam m²/m³. Penurunan tekanan <em>Δ P</em> adalah selisih tekanan gas antara dua titik kolom atau sepanjang bed yang ditetapkan. Luas geometris tidak selalu sama dengan luas antarmuka efektif: pembasahan, distribusi cairan, dan kondisi operasi turut menentukan permukaan yang benar-benar berperan. Packing acak maupun terstruktur dapat memberi karakteristik kontak dan hambatan yang berbeda. Pembahasan fungsi packing mengacu pada Welty 7e [S3].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk rancangan awal, bandingkan kandidat packing berdasarkan <em>a_p</em>, kapasitas aliran, dan <em>Δ P</em> pada kondisi operasi yang sama. Prosedurnya: tetapkan kebutuhan kontak; pilih data geometri dan hidraulika yang tersedia; perkirakan luas kontak efektif; periksa batas penurunan tekanan yang dapat diterima; lalu evaluasi risiko operasi. Tidak ada satu rumus universal yang mengubah <em>a_p</em> langsung menjadi efisiensi tanpa data sistem. Secara praktis, packing dengan luas permukaan spesifik tinggi dapat disertai kenaikan penurunan tekanan kipas; kompromi tersebut harus diperiksa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bed ilustratif setinggi 2 m memiliki <em>a_p=250</em> m²/m³ dan luas penampang 1 m². Luas geometris packing adalah <em>250×(2×1)=500</em> m². Jawaban: 500 m² luas geometris; luas efektif belum dapat ditentukan tanpa informasi pembasahan. Latihan: sebutkan alasan <em>Δ P</em> perlu diperiksa sebelum memilih packing berpermukaan lebih besar.</p>

<h4>Batas Cakupan</h4>
<p>Contoh luas tidak memprediksi koefisien perpindahan massa atau <em>Δ P</em> numerik. Korelasi hidraulika spesifik memerlukan data packing dan kondisi aliran.</p>

<h4>Keterkaitan</h4>
<p>Packing memengaruhi kinerja kontak yang tercermin pada HTU; karena itu, pemilihan bahan isian terkait langsung dengan estimasi tinggi pada subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan luas geometris dengan luas kontak efektif mengabaikan bahwa sebagian permukaan mungkin tidak terbasahi atau tidak berkontribusi optimal.</p>

</details>

<details>
<summary><h3>E. Pemilihan pelarut dan batas keabsahan model linear encer</h3></summary>

<p><strong>Brief:</strong> Pemilihan pelarut untuk rancangan awal mempertimbangkan kemampuan menyerap zat, kecocokan operasi, dan keberlakuan pendekatan larutan encer.</p>

<h4>Tujuan</h4>
<p>Mengenali kriteria dasar pemilihan pelarut dan menentukan kapan model linear encer layak digunakan sebagai pendekatan pengantar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pelarut perlu memiliki afinitas memadai terhadap komponen yang akan dipisahkan.</li>
  <li>Viskositas, volatilitas, keselamatan, dan kemudahan penanganan turut dipertimbangkan.</li>
  <li>Model linear encer tidak boleh dianggap sah untuk semua komposisi atau larutan kompleks.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pelarut encer adalah fase cair yang mengandung zat terlarut dalam jumlah relatif kecil sehingga pendekatan sederhana dapat digunakan secara terbatas. Pada kesetimbangan encer, hubungan <em>y^*=mx</em> dapat menjadi pendekatan, dengan <em>x</em> fraksi mol zat terlarut cair, <em>y^*</em> fraksi mol gas setimbang, dan <em>m</em> kemiringan yang berlaku untuk rentang serta kondisi tertentu. Pelarut yang dipilih juga perlu cocok dengan kebutuhan pemisahan dan operasi kolom. Kriteria awal pemilihan dan asumsi model dibatasi pada pengantar Treybal 3e [S4].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Prosedur pemilihan awal: identifikasi zat sasaran; bandingkan kecenderungan kelarutannya pada pelarut kandidat; periksa kecocokan keselamatan dan operasi; lalu pastikan rentang komposisi cukup encer untuk pendekatan yang digunakan. Jika <em>y^*=mx</em> diterapkan, gunakan nilai <em>m</em> yang sesuai dengan sistem dan kondisi, bukan angka universal. Bila konsentrasi meningkat atau sifat larutan menyimpang dari asumsi, model linear harus ditinjau ulang menggunakan data yang lebih sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk contoh matematis, ambil <em>m=1,5</em> dan <em>x=0,02</em>. Maka <em>y^*=1,5(0,02)=0,03</em>. Jawaban: komposisi gas setimbang yang diperkirakan adalah <em>y^*=0,03</em>. Nilai ini hanya berlaku sebagai ilustrasi model, bukan rekomendasi pelarut atau data zat nyata.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini sengaja tidak membahas termodinamika larutan kompleks, model aktivitas, ataupun rancangan regenerasi pelarut. Pendekatan linear hanya untuk fluida encer pada rentang yang sesuai.</p>

<h4>Keterkaitan</h4>
<p>Asumsi pelarut dan kesetimbangan menentukan posisi garis kesetimbangan, yang diperlukan untuk menafsirkan garis operasi serta menghitung kebutuhan unit transfer.</p>

<h4>Kesalahan umum</h4>
<p>Mengekstrapolasi <em>y^*=mx</em> ke konsentrasi tinggi tanpa validasi dapat memberi perkiraan kesetimbangan yang tidak dapat dipercaya.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Pengantar pada Proses Pengeringan Bahan Padat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan neraca kadar air, tahapan laju pengeringan, serta pengaruh kondisi udara terhadap pengeringan bahan padat. Pembahasan berakhir dengan pendekatan awal untuk memperkirakan waktu dan kebutuhan energi.</p>

  <details>
  <summary><h3>A. Definisi kadar air basis kering (X) dan basis basah</h3></summary>

  <p><strong>Brief:</strong> Perbedaan basis kadar air penting agar massa air yang teruapkan tidak keliru dihitung sepanjang siklus pengeringan.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini membedakan dua cara menyatakan kadar air dan menunjukkan konversinya. Pembaca dapat menyusun neraca massa dengan basis yang konsisten, khususnya ketika massa bahan berubah selama pengeringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kadar air basis kering membandingkan massa air dengan massa padatan kering.</li>
    <li>Kadar air basis basah membandingkan massa air dengan massa total bahan basah.</li>
    <li>Konversi basis diperlukan sebelum menghitung air yang harus diuapkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan <em>m_w</em> untuk massa air dan <em>m_s</em> untuk massa padatan kering, yang dianggap tetap. Kadar air basis kering adalah <em>X=m_w/m_s</em>, bersatuan kg air/kg padatan kering. Kadar air basis basah adalah <em>x_w=m_w/(m_w+m_s)</em>, berupa fraksi massa; kalikan 100% untuk menyatakannya sebagai persen. Dengan demikian, <em>x_w=X/(1+X)</em> dan <em>X=x_w/(1-x_w)</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah semua kadar air ke basis kering: hitung <em>X</em> dari <em>x_w</em>, lalu gunakan <em>m_w=Xm_s</em>. Air yang teruapkan antara keadaan awal dan akhir ialah <em>Δ m_w=m_s(X_i-X_f)</em>. Periksa bahwa <em>X_i&gt;X_f</em> dan massa padatan kering sama pada kedua keadaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bahan 10 kg berkadar air 20% basis basah memiliki <em>m_s=10(1-0,20)=8</em> kg dan <em>m_w=2</em> kg. Jika dikeringkan hingga 10% basis basah, <em>m_w,f=8[0,10/(1-0,10)]=0,889</em> kg. Jadi, air teruapkan <em>=2-0,889=1,111</em> kg. Perhitungan basis ini sejalan dengan pengantar pengeringan Treybal 3e [S4].</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi ini tidak menentukan laju pengeringan atau perubahan sifat bahan. Nilainya juga mengasumsikan bahwa massa padatan kering tidak hilang melalui reaksi, pelindian, atau terbawa aliran gas.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai <em>X_i</em> dan <em>X_f</em> menjadi masukan untuk kurva laju pengeringan pada subbab B dan C serta estimasi waktu pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan khas ialah mengalikan selisih persen basis basah dengan massa padatan kering. Persentase basis basah berpenyebut massa total, sehingga harus dikonversi dahulu; untuk neraca air, jangan pula menganggap massa bahan basah tetap.</p>

  </details>

  <details>
  <summary><h3>B. Periode laju pengeringan konstan yang dikendalikan konveksi udara</h3></summary>

  <p><strong>Brief:</strong> Selama periode laju konstan, permukaan bahan tetap cukup basah sehingga perpindahan uap terutama dipengaruhi kondisi udara di sekitarnya.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini menjelaskan hubungan konveksi udara dengan penguapan air bebas dari permukaan bahan. Suhu permukaan basah mendekati suhu bola basah udara, bukan otomatis sama dengan suhu bola kering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan basah mempertahankan laju penguapan yang relatif konstan.</li>
    <li>Perpindahan panas konveksi memasok kalor laten penguapan.</li>
    <li>Suhu bola basah menghubungkan keadaan udara dengan penguapan permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan <em>N_c</em> adalah fluks penguapan, kg air/(m²·s), <em>A</em> luas permukaan basah, dan <em>h_m</em> koefisien perpindahan massa. <em>Y_s</em> ialah kelembapan udara pada antarmuka jenuh di suhu permukaan, sedangkan <em>Y_infty</em> kelembapan udara curah, keduanya dalam kg uap/kg udara kering. <em>T_wb</em> menyatakan suhu bola basah udara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pendekatan film, <em>N_c=h_m(Y_s-Y_infty)</em>. Laju total penguapan ialah <em>ṁ<sub>w</sub>=A N_c</em>. Pada kondisi kuasi tunak, panas konveksi <em>hA(T_infty-T_s)</em> memasok panas laten, sehingga <em>hA(T_infty-T_s)≈ ṁ<sub>w</sub>lambda</em>. Tentukan keadaan udara masuk, evaluasi beda kelembapan dan suhu, lalu hitung laju. Selama permukaan tetap basah, laju ini mendekati laju penguapan air bebas pada suhu bola basah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>A=0,50</em> m², <em>h_m=0,010</em> kg/(m²·s), dan <em>Y_s-Y_infty=0,020</em>, diperoleh <em>N_c=0,00020</em> kg/(m²·s), sehingga <em>ṁ<sub>w</sub>=0,00010</em> kg/s atau 0,36 kg/jam. Angka ini perkiraan periode konstan, bukan jaminan laju sepanjang siklus. Treybal 3e [S4] membahas dasar perpindahan pada pengeringan.</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengabaikan perubahan luas, penyusutan, dan hambatan internal yang berarti. Nilai koefisien serta kondisi udara harus sesuai geometri, rezim aliran, dan tekanan operasi yang sebenarnya.</p>

  <h4>Keterkaitan</h4>
  <p>Ketika permukaan tak lagi dapat memasok air secepat penguapan, asumsi subbab ini gagal dan periode laju menurun pada subbab C mulai dominan.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan suhu bola basah dengan suhu udara masuk. Pada penguapan, permukaan basah mendingin; menyamakan kedua suhu dapat melebihkan gaya pendorong panas dan menghasilkan laju yang terlalu tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Periode laju pengeringan menurun dan kendala difusi internal</h3></summary>

  <p><strong>Brief:</strong> Setelah permukaan tidak lagi tertutup air, pengangkutan air dari bagian dalam bahan menjadi pengendali penting dan laju pengeringan menurun.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini mengenalkan pergeseran hambatan dari lapisan batas udara menuju migrasi kapiler dan difusi melalui pori padat. Pemahaman ini membantu menjelaskan mengapa peningkatan aliran udara tidak selalu mempercepat pengeringan secara berarti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandungan air kritis menandai awal penurunan laju pada kondisi tertentu.</li>
    <li>Air bergerak melalui kapiler, pori, atau sebagai uap di dalam bahan.</li>
    <li>Ukuran dan struktur bahan memengaruhi lintasan perpindahan internal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan <em>X_c</em> untuk kadar air kritis pada peralihan periode, <em>X_e</em> untuk kadar air kesetimbangan terhadap udara, dan <em>D_eff</em> untuk difusivitas efektif air di dalam padatan, m²/s. Nilai <em>X_c</em> bukan konstanta universal; ia bergantung pada bahan dan kondisi pengeringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pendekatan difusi sederhana untuk lempeng setebal <em>2L</em>, skala waktu internal adalah <em>t<sub>d</sub> ~ L<sup>2</sup>/D<sub>eff</sub></em>. Untuk estimasi orde pertama, <em>t≈ (L^2/D_eff)ln[(X_i-X_e)/(X_f-X_e)]</em>, dengan asumsi geometri tetap dan difusivitas konstan. Tentukan <em>L</em> dan <em>D_eff</em>, pastikan <em>X_f&gt;X_e</em>, lalu hitung skala waktunya. Model ini bukan pengganti solusi difusi lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>L=0,005</em> m, <em>D_eff=10^-9</em> m²/s, <em>X_i=0,20</em>, <em>X_f=0,05</em>, dan <em>X_e=0,01</em>, diperoleh <em>L^2/D_eff=25.000</em> s dan faktor logaritmik <em>ln(0,19/0,04)=1,558</em>. Maka <em>t≈38.950</em> s atau 10,8 jam. Ini ilustrasi metode difusi internal, bukan nilai rancangan universal; lihat pembahasan perpindahan massa Cussler 3e [S2].</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi mengandaikan parameter efektif yang diketahui dan bentuk sederhana. Bahan berpori dapat mengalami penyusutan, perubahan porositas, atau distribusi suhu dan kadar air yang tidak seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Periode menurun mengikuti periode konstan, tetapi keduanya dapat tumpang tindih pada bahan heterogen. Besaran <em>X_f</em> juga menentukan sasaran neraca massa subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperkirakan seluruh waktu dengan laju konstan biasanya menghasilkan waktu terlalu singkat. Kesalahan lain ialah memakai panjang penuh bahan sebagai <em>L</em> pada persamaan yang mendefinisikannya sebagai setengah tebal.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh suhu udara, kelembapan relatif, dan kecepatan aliran</h3></summary>

  <p><strong>Brief:</strong> Kondisi udara menentukan gaya pendorong perpindahan massa dan panas; pemilihannya perlu menyeimbangkan kecepatan pengeringan dengan mutu bahan.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini membantu menilai secara kualitatif dampak suhu, kelembapan relatif (RH), dan kecepatan aliran udara. Pengaturan yang tepat mempercepat penguapan tanpa mengabaikan sensitivitas bahan terhadap panas atau perubahan mutu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu lebih tinggi umumnya menaikkan kapasitas udara membawa uap dan perpindahan panas.</li>
    <li>RH lebih rendah memperbesar potensi beda kelembapan antara permukaan dan udara.</li>
    <li>Kecepatan lebih tinggi dapat menipiskan lapisan batas, tetapi manfaatnya dapat berkurang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RH adalah perbandingan tekanan parsial uap air aktual dengan tekanan uap jenuh pada suhu udara yang sama, dinyatakan sebagai persen. <em>T_infty</em> menyatakan suhu udara curah dan <em>u</em> kecepatan alirannya. Kelembapan <em>Y</em>, dalam kg uap/kg udara kering, lebih langsung digunakan dalam neraca daripada RH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk udara ideal, <em>Y=0,622p_v/(P-p_v)</em>, dengan <em>p_v=(RH/100)p_sat(T_infty)</em> dan tekanan total <em>P</em>. Tetapkan tekanan, suhu, serta RH; hitung <em>p_v</em> dan <em>Y</em>; lalu bandingkan <em>Y_s-Y_infty</em>. Kecepatan memengaruhi koefisien perpindahan, tetapi hubungannya perlu korelasi sesuai alat dan geometri. Pilih kondisi dengan memperhatikan batas suhu produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>T</em><sub>∞</sub> = 40 °C, ambil <em>p_sat≈7,38</em> kPa, RH 30%, dan <em>P=101,3</em> kPa. Maka <em>p_v=2,214</em> kPa dan <em>Y=0,622(2,214)/(101,3-2,214)≈0,0139</em> kg/kg udara kering. Nilai ini dapat dibandingkan dengan <em>Y_s</em> untuk menilai gaya pendorong; prinsip pengeringan udara dibahas Treybal 3e [S4].</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menganggap udara sebagai campuran gas ideal dan mengabaikan perubahan kondisi sepanjang pengering. Sifat produk, batas suhu, serta kebutuhan mutu harus ditentukan melalui data bahan.</p>

  <h4>Keterkaitan</h4>
  <p>Gaya pendorong dan koefisien konveksi masuk ke estimasi laju subbab B. Udara yang lebih kering membantu pengeringan, tetapi tidak menghapus hambatan difusi internal pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>RH rendah tidak selalu berarti udara memiliki kadar uap absolut rendah jika suhu pembanding berbeda. Bandingkan kelembapan pada tekanan dan suhu yang jelas, bukan persentase RH saja.</p>

  </details>

  <details>
  <summary><h3>E. Estimasi awal waktu pengeringan dan efisiensi energi panas</h3></summary>

  <p><strong>Brief:</strong> Neraca massa dan energi sederhana menyediakan taksiran awal untuk waktu proses serta kebutuhan aliran udara pengering industri.</p>

  <h4>Tujuan</h4>
  <p>Subbab ini menyatukan kebutuhan penguapan air, laju pengeringan, dan panas yang diperlukan. Hasilnya berguna untuk penyaringan awal rancangan, bukan untuk menggantikan data uji atau perhitungan peralatan terperinci.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Neraca massa memberikan jumlah air yang harus dilepaskan dari bahan.</li>
    <li>Waktu dapat diperkirakan dengan membagi jumlah air oleh laju rata-rata.</li>
    <li>Neraca energi memperhitungkan panas laten dan pemanasan bahan serta udara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Δ m_w</em> adalah massa air yang diuapkan, <em>ṁ̄<sub>w</sub></em> laju rata-rata penguapan, <em>lambda</em> panas laten, dan <em>Q</em> energi panas masukan. Efisiensi termal sederhana <em>eta</em> didefinisikan sebagai panas berguna dibagi panas masukan. Nilainya bergantung pada batas sistem dan definisi panas berguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>Δ m_w=m_s(X_i-X_f)</em>. Estimasi awal waktu dengan <em>t≈Δ m_w/ṁ̄<sub>w</sub></em>, menggunakan laju representatif untuk seluruh siklus. Beban panas minimum mencakup <em>Q_min≈Δm<sub>w</sub>λ+m_s c_p,sΔ T+m_w c_p,wΔ T</em>, jika air dan padatan dipanaskan. Dengan <em>eta</em> yang diasumsikan, <em>Q_masuk=Q_min/eta</em>. Laju udara dapat ditaksir dari <em>ṁ<sub>da</sub>≈ṁ<sub>w</sub>/(Y_keluar-Y_masuk)</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 20 kg padatan kering turun dari <em>X_i=0,50</em> ke <em>X_f=0,10</em>, air yang diuapkan 8 kg. Pada laju rata-rata 2 kg/jam, waktu taksiran 4 jam. Dengan <em>lambda=2,3</em> MJ/kg, panas laten 18,4 MJ; jika hanya komponen ini dihitung dan <em>eta=0,60</em>, panas masukan sekitar 30,7 MJ. Pendekatan neraca awal selaras dengan pengantar pengeringan Cussler 3e [S2].</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh mengabaikan pemanasan sensibel, kehilangan panas, dan pemanasan peralatan. Efisiensi bukan konstanta universal; evaluasi desain industri memerlukan kondisi udara masuk-keluar dan data operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Jumlah air berasal dari definisi basis kadar air subbab A. Laju rata-rata merangkum periode konstan dan menurun, sedangkan aliran udara terkait dengan kelembapan yang dibahas pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan membagi kebutuhan air dengan laju puncak periode konstan untuk mengklaim waktu total. Laju tersebut tidak mewakili tahap menurun, dan mengabaikan pemanasan sensibel akan merendahkan taksiran energi.</p>

  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi Pengantar pada Penyaringan dan Membran Pemisah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip perpindahan massa pada membran rapat dan filter berpori. Pembahasan berfokus pada selektivitas, hambatan transportasi, serta langkah awal untuk menjaga kinerja pemisahan.</p>

<details>
<summary><h3>A. Mekanisme larutan-difusi (solution-diffusion) pada membran rapat</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Subbab ini menguraikan cara spesies menembus membran rapat melalui dua tahap: larut ke dalam bahan membran, lalu berdifusi melintasi lapisan tersebut. Kerangka ini berguna untuk memahami osmosis balik dan membran polimer tanpa menganggap adanya pori terbuka sebagai jalur utama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Spesies mula-mula berpartisi dari fluida umpan ke dalam polimer.</li>
<li>Difusi di dalam membran dipengaruhi mobilitas molekul dan struktur polimer.</li>
<li>Permeabilitas menggabungkan pengaruh kelarutan dan difusivitas spesies.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dalam model larutan-difusi, permeabilitas dinyatakan dengan hubungan wajib <strong>P = S × D</strong>. P adalah permeabilitas, S koefisien kelarutan spesies di dalam polimer, dan D difusivitasnya di dalam polimer. Nilai dan satuan P mengikuti definisi konsentrasi, tekanan, serta ketebalan yang dipakai dalam model.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk lapisan homogen pada keadaan tunak, fluks dapat ditaksir sebagai J = P(Δp)/l, dengan Δp beda tekanan parsial dan l ketebalan membran. Langkah hitung: tentukan S dan D pada kondisi yang sama; kalikan keduanya untuk memperoleh P; hitung Δp; lalu bagi hasil kali PΔp dengan l. Pastikan satuan konsisten sebelum menghitung.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan S = 2,0 × 10⁻⁵ mol m⁻³ Pa⁻¹ dan D = 1,0 × 10⁻¹² m² s⁻¹. Maka P = 2,0 × 10⁻¹⁷ mol m⁻¹ s⁻¹ Pa⁻¹. Jika Δp = 1,0 × 10⁵ Pa dan l = 1,0 × 10⁻⁴ m, fluks hasil model adalah J = 2,0 × 10⁻⁸ mol m⁻² s⁻¹. Nilai ini adalah taksiran ideal, bukan jaminan kinerja alat.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan mengasumsikan membran seragam, parameter tetap, dan keadaan tunak. Pembengkakan polimer, perubahan suhu, serta tahanan lapisan batas tidak dihitung. Model pengantar ini merujuk pada [S2] Cussler 3e.</p>

<h4>Keterkaitan</h4>
<p>Hasil subbab ini menjadi landasan untuk membandingkan permeasi beberapa gas pada subbab B dan membedakan mekanisme membran rapat dari penyaringan melalui pori pada subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyamakan S dengan D: S menjelaskan kecenderungan spesies masuk ke polimer, sedangkan D menggambarkan gerak spesies di dalamnya. Kekeliruan lain ialah melaporkan P tanpa satuan yang konsisten atau menggunakan beda tekanan total ketika yang diperlukan adalah beda tekanan parsial spesies.</p>

</details>

<details>
<summary><h3>B. Selektivitas pemisahan dan perbedaan laju permeasi antar gas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Subbab ini menjelaskan bagaimana membran dapat melewatkan satu gas lebih cepat daripada gas lain. Perbedaan ukuran molekul dapat memengaruhi difusivitas di dalam polimer, tetapi kecenderungan tersebut tidak berdiri sendiri karena kelarutan gas dalam bahan membran turut menentukan permeabilitas.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Selektivitas membandingkan permeabilitas atau laju permeasi dua spesies.</li>
<li>Molekul lebih kecil sering berdifusi lebih cepat di dalam polimer.</li>
<li>Interaksi gas–polimer dapat mengubah urutan kinerja yang diperkirakan dari ukuran saja.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Untuk gas A dan B, selektivitas ideal didefinisikan sebagai α<sub>A/B</sub> = P<sub>A</sub>/P<sub>B</sub>. Jika α lebih besar dari satu, A lebih permeabel daripada B pada kondisi pembandingan yang sama. Karena P = S × D, rasio tersebut dapat ditulis α<sub>A/B</sub> = (S<sub>A</sub>/S<sub>B</sub>)(D<sub>A</sub>/D<sub>B</sub>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung P setiap gas dari data S dan D, kemudian bagi P<sub>A</sub> dengan P<sub>B</sub>. Untuk lapisan dan beda tekanan parsial yang sama, bandingkan fluks menggunakan J<sub>i</sub> = P<sub>i</sub>Δp<sub>i</sub>/l. Jika tekanan parsial berbeda, fluks tidak boleh dibandingkan hanya berdasarkan P; masukkan masing-masing Δp<sub>i</sub> secara terpisah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Anggap P<sub>A</sub> = 8 × 10⁻¹⁶ dan P<sub>B</sub> = 2 × 10⁻¹⁶ mol m⁻¹ s⁻¹ Pa⁻¹. Maka α<sub>A/B</sub> = 4. Untuk l = 1 × 10⁻⁴ m dan Δp = 1 × 10⁵ Pa bagi masing-masing gas, J<sub>A</sub> = 8 × 10⁻⁷ dan J<sub>B</sub> = 2 × 10⁻⁷ mol m⁻² s⁻¹. Jawaban: A memiliki permeabilitas empat kali B dan fluks empat kali B pada kondisi tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Contoh mengabaikan pengaruh campuran, perubahan tekanan sepanjang modul, dan tahanan eksternal. Ukuran kecil bukan aturan mutlak untuk permeasi lebih tinggi; kelarutan dapat memperkuat atau mengimbangi perbedaan difusivitas. Rujukan pengantar: [S2] Cussler 3e.</p>

<h4>Keterkaitan</h4>
<p>Selektivitas memanfaatkan gagasan P dari subbab A. Perbandingan ini berbeda dari pemisahan berbasis ukuran pori, yang dibahas pada subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan selektivitas hanya dari diameter molekul. Membran rapat tidak bekerja semata-mata seperti ayakan: kelarutan dan difusivitas sama-sama berperan. Selain itu, rasio tekanan parsial yang berbeda dapat mengubah perbandingan fluks meskipun rasio permeabilitasnya tetap.</p>

</details>

<details>
<summary><h3>C. Polarisasi konsentrasi di dekat permukaan filter atau membran</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Subbab ini memperkenalkan polarisasi konsentrasi sebagai perubahan konsentrasi zat di lapisan fluida dekat permukaan pemisah. Fenomena tersebut penting karena akumulasi zat tertahan dapat menurunkan fluks efektif, meningkatkan hambatan perpindahan massa, dan mendorong penggunaan aliran silang.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Zat tertahan terangkut menuju permukaan bersama aliran umpan.</li>
<li>Difusi balik dan pencampuran mengangkut sebagian zat menjauhi permukaan.</li>
<li>Aliran silang membantu membatasi penumpukan lapisan konsentrasi setempat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan C<sub>m</sub> adalah konsentrasi zat tertahan di permukaan membran dan C<sub>b</sub> konsentrasi di fluida utama. Rasio polarisasi konsentrasi didefinisikan sebagai β = C<sub>m</sub>/C<sub>b</sub>. Untuk zat yang tertahan, β umumnya lebih besar dari satu; nilai tinggi menandakan pengayaan di dekat permukaan, bukan ukuran langsung fouling.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dalam model film sederhana keadaan tunak, hubungan perkiraan adalah β = exp(J<sub>v</sub>/k), dengan J<sub>v</sub> fluks volumetrik pelarut dan k koefisien perpindahan massa pada sisi umpan. Prosedur: samakan satuan J<sub>v</sub> dan k; hitung rasio J<sub>v</sub>/k; ambil eksponensialnya; lalu gunakan C<sub>m</sub> = βC<sub>b</sub>. Model ini mengasumsikan penolakan zat terlarut tinggi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan J<sub>v</sub> = 2 × 10⁻⁵ m s⁻¹, k = 1 × 10⁻⁴ m s⁻¹, dan C<sub>b</sub> = 10 kg m⁻³, diperoleh J<sub>v</sub>/k = 0,2 dan β = exp(0,2) ≈ 1,22. Jadi C<sub>m</sub> ≈ 12,2 kg m⁻³. Jawaban ini menunjukkan pengayaan permukaan sekitar 22% menurut model, bukan konsentrasi rata-rata seluruh umpan.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan film merupakan pendekatan, bukan model universal untuk semua membran. Pengendapan, reaksi, perubahan viskositas, dan penolakan yang tidak sempurna dapat mengubah profil. Uraian pengantar mengikuti [S3] Welty 7e.</p>

<h4>Keterkaitan</h4>
<p>Polarisasi konsentrasi merupakan hambatan dekat permukaan yang berbeda dari selektivitas intrinsik bahan membran. Pengendalian lapisan ini dapat membantu menjaga kinerja sebelum langkah pemeliharaan yang dibahas pada subbab E.</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyebut setiap kenaikan konsentrasi permukaan sebagai fouling permanen. Polarisasi konsentrasi dapat berkurang ketika kondisi aliran berubah, sedangkan deposit yang melekat dapat memerlukan pembersihan. Jangan pula memasukkan satuan konsentrasi ke dalam eksponen; J<sub>v</sub>/k harus tak berdimensi.</p>

</details>

<details>
<summary><h3>D. Perbedaan filtrasi ukuran pori terhadap pemisahan berbasis difusi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Subbab ini membedakan filtrasi fisik melalui pori dari pemisahan pada membran rapat. Pembeda tersebut membantu memilih model yang tepat: mikrofiltrasi terutama menahan partikel berdasarkan ukuran relatif terhadap pori, sedangkan osmosis balik dan pemisahan gas membran dijelaskan melalui transportasi dan difusi dalam bahan membran.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Mikrofiltrasi menggunakan jalur pori dan penyaringan ukuran partikel.</li>
<li>Membran rapat tidak diperlakukan sebagai kumpulan lubang ayakan terbuka.</li>
<li>Osmosis balik dan pemisahan gas bergantung pada permeasi spesies melalui bahan membran.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan d<sub>p</sub> untuk diameter karakteristik pori dan d<sub>i</sub> untuk ukuran karakteristik partikel atau spesies. Pada gambaran ideal mikrofiltrasi, partikel dengan d<sub>i</sub> lebih besar daripada bukaan efektif cenderung tertahan. Pada membran rapat, perbandingan itu bukan kriteria tunggal; permeabilitas P = S × D lebih relevan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk estimasi awal filtrasi, bandingkan d<sub>i</sub> dan d<sub>p</sub> sebagai penyaring konseptual, lalu periksa distribusi ukuran dan kondisi operasi. Untuk pemisahan berbasis difusi, gunakan J<sub>i</sub> = P<sub>i</sub>Δp<sub>i</sub>/l. Prosedur pemilihan: identifikasi apakah membran berpori atau rapat; tentukan sifat pemisah dominan; kemudian gunakan persamaan sesuai mekanisme.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan filter memiliki pori nominal 0,20 μm dan partikel berdiameter 0,50 μm. Rasio d<sub>i</sub>/d<sub>p</sub> = 2,5; secara ideal partikel tersebut cenderung tertahan. Sebaliknya, untuk gas pada membran rapat dengan P = 3 × 10⁻¹⁶ mol m⁻¹ s⁻¹ Pa⁻¹, Δp = 5 × 10⁴ Pa, dan l = 1 × 10⁻⁴ m, J = 1,5 × 10⁻⁷ mol m⁻² s⁻¹. Jawaban menunjukkan dua mekanisme dan ukuran hitung yang berlainan.</p>

<h4>Batas Cakupan</h4>
<p>Ukuran pori nominal bukan jaminan pemisahan mutlak; distribusi pori dan bentuk partikel dapat berpengaruh. Perhitungan difusi di atas menganggap kondisi ideal dan tidak menghitung hambatan tambahan. Rujukan mekanisme membran rapat: [S2] Cussler 3e.</p>

<h4>Keterkaitan</h4>
<p>Pemisahan gas pada subbab B merupakan contoh penggunaan perbedaan permeabilitas, sedangkan contoh filtrasi di sini menekankan penahanan fisik. Kedua mekanisme dapat hadir dalam sistem nyata, tetapi perlu dianalisis terpisah.</p>

<h4>Kesalahan umum</h4>
<p>Hindari menyebut osmosis balik sebagai penyaringan partikel biasa hanya karena hasilnya berupa retentat dan permeat. Jangan memakai d<sub>i</sub>/d<sub>p</sub> untuk meramalkan laju permeasi gas melalui polimer rapat; persamaan itu tidak mewakili kelarutan dan difusi dalam polimer.</p>

</details>

<details>
<summary><h3>E. Langkah pemeliharaan awal untuk menjaga fluks perpindahan massa</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Subbab ini mengenalkan pemeriksaan dan tindakan awal yang dapat membantu menjaga fluks membran. Perhatian utama adalah fouling atau pengotoran, yang menambah hambatan terhadap perpindahan massa total. Pemeliharaan perlu dilakukan berdasarkan pengamatan kinerja dan petunjuk operasi peralatan, bukan dengan asumsi bahwa satu prosedur cocok untuk semua membran.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pantau fluks pada kondisi operasi yang tercatat dan dapat dibandingkan.</li>
<li>Periksa umpan serta tanda pengotoran sebelum memilih tindakan.</li>
<li>Gunakan pembersihan atau pembilasan yang sesuai dengan bahan membran dan jenis deposit.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dalam gambaran resistansi seri, fluks pelarut dapat ditulis J<sub>v</sub> = ΔP/(μR<sub>tot</sub>), dengan ΔP beda tekanan, μ viskositas, dan R<sub>tot</sub> resistansi total. Secara sederhana R<sub>tot</sub> = R<sub>m</sub> + R<sub>f</sub>, yaitu resistansi membran bersih ditambah resistansi akibat fouling. Hubungan ini menampilkan dampak pengotoran tanpa menggambarkan semua mekanisme deposit.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Catat fluks awal J<sub>0</sub> dan fluks terukur J pada kondisi ΔP serta μ yang sebanding. Hitung rasio penurunan fluks J/J<sub>0</sub>. Jika memakai model resistansi, tetapkan R<sub>tot</sub> = ΔP/(μJ), lalu perkirakan R<sub>f</sub> = R<sub>tot</sub> − R<sub>m</sub>. Selanjutnya periksa penyebab, ikuti prosedur pembilasan atau pembersihan yang disetujui, dan ukur kembali fluks.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan J<sub>0</sub> = 60 dan J = 45 L m⁻² jam⁻¹ pada tekanan serta viskositas yang sama. Rasio J/J<sub>0</sub> = 0,75, sehingga fluks turun 25%. Jika resistansi membran bersih R<sub>m</sub> = 2,0 × 10¹² Pa s m⁻¹, maka R<sub>tot</sub> = 1/0,75 kali nilai awal. Untuk nilai awal R<sub>tot</sub> = R<sub>m</sub>, taksiran baru R<sub>tot</sub> = 2,67 × 10¹² dan R<sub>f</sub> = 0,67 × 10¹² Pa s m⁻¹. Hasil ini berlaku pada asumsi model.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan bahan kimia, suhu, atau durasi pembersihan; semuanya harus mengikuti spesifikasi membran dan keselamatan fasilitas. Langkah diagnosis serta pemantauan merujuk pada [S3] Welty 7e.</p>

<h4>Keterkaitan</h4>
<p>Penumpukan dekat permukaan pada subbab C dapat mendahului sebagian masalah kinerja, tetapi resistansi fouling tidak selalu sama dengan polarisasi konsentrasi. Pemisahan keduanya membantu menentukan tindak lanjut yang tepat.</p>

<h4>Kesalahan umum</h4>
<p>Jangan langsung menaikkan tekanan untuk mengatasi penurunan fluks: tekanan lebih tinggi dapat menutupi perubahan resistansi dan memperburuk pemadatan atau pengotoran tertentu. Kesalahan lain ialah membandingkan fluks sebelum dan sesudah pembersihan tanpa menyamakan kondisi operasi, sehingga perubahan tidak dapat dikaitkan dengan tindakan pemeliharaan secara andal.</p>

</details>
</details>

<details>
<summary><h2>Bab 15: Perpindahan Massa pada Cerobong (Stack) dan Gas Buangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perpindahan massa gas buang di dalam cerobong dan setelah dilepaskan ke atmosfer. Pembahasan mencakup pencampuran, kondensasi, dispersi, kondisi atmosfer, serta peran scrubber dalam mengendalikan emisi.</p>

<details>
<summary><h3>A. Mekanisme pencampuran gas buang di dalam saluran cerobong</h3></summary>

<p><strong>Brief:</strong> Pencampuran turbulen membantu membentuk profil gas yang lebih seragam sebelum pengukuran emisi.</p>

<h4>Tujuan</h4>
<p>Memahami bagaimana turbulensi dan waktu tinggal memengaruhi homogenitas gas buang di sepanjang saluran cerobong. Homogenitas yang memadai penting agar sampel pemantauan mewakili aliran, bukan hanya satu bagian yang kaya atau miskin komponen tertentu.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Fluktuasi kecepatan akibat turbulensi meningkatkan perpindahan massa melintang.</li>
<li>Difusi molekuler tetap berlangsung, tetapi umumnya lebih lambat daripada pencampuran turbulen pada aliran cerobong.</li>
<li>Waktu tinggal dipengaruhi panjang saluran dan kecepatan rata-rata gas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Difusivitas turbulen efektif, D<sub>t</sub> (m²/s), menyatakan laju penyebaran komponen oleh gerakan pusaran. Waktu tinggal pendekatan, t<sub>r</sub> (s), adalah waktu rata-rata gas menempuh saluran. L ialah jarak pencampuran karakteristik (m), dan u ialah kecepatan rata-rata gas (m/s).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan waktu pencampuran melintang dapat ditulis t<sub>m</sub> ≈ L²/D<sub>t</sub>, sedangkan waktu tinggal ialah t<sub>r</sub> = L<sub>z</sub>/u. Sebagai ilustrasi, untuk L = 0,20 m, D<sub>t</sub> = 0,10 m²/s, panjang saluran L<sub>z</sub> = 12 m, dan u = 6 m/s, diperoleh t<sub>m</sub> ≈ 0,40 s dan t<sub>r</sub> = 2,0 s. Karena t<sub>r</sub> lebih besar daripada t<sub>m</sub>, pencampuran melintang berpeluang berlangsung sebelum gas mencapai titik ukur. Ini perkiraan skala, bukan pengganti uji lapangan atau standar penempatan probe. Rujukan: [S3] Welty 7e.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika kecepatan naik menjadi 8 m/s pada panjang yang sama, berapakah waktu tinggal? Jawaban: 12/8 = 1,5 s. Bandingkan dengan t<sub>m</sub> 0,40 s; waktu yang tersedia masih sekitar 3,75 kali waktu pencampuran perkiraan.</p>

<h4>Batas Cakupan</h4>
<p>Model tidak menghitung geometri rinci, pusaran lokal, kebocoran, atau distribusi ukuran partikel. D<sub>t</sub> harus dipandang sebagai parameter pendekatan, bukan sifat molekuler tetap.</p>

<h4>Keterkaitan</h4>
<p>Pencampuran yang baik mendukung pengambilan sampel representatif untuk menilai emisi dan kinerja alat pengendali di bagian hilir.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kenaikan kecepatan selalu memperbaiki keseragaman sampel. Kecepatan dapat mengurangi waktu tinggal, sehingga kecukupan pencampuran perlu dinilai dengan membandingkan skala waktu, bukan hanya besar kecepatan.</p>

</details>

<details>
<summary><h3>B. Pengaruh kondensasi uap air dan asam di dinding dalam cerobong</h3></summary>

<p><strong>Brief:</strong> Perpindahan uap menuju dinding yang lebih dingin dapat memicu kondensasi dan korosi titik embun.</p>

<h4>Tujuan</h4>
<p>Menjelaskan hubungan antara perpindahan massa uap dari aliran gas ke permukaan dinding dan terbentuknya cairan kondensat. Kondensat yang mengandung komponen asam dapat mempercepat kerusakan material, terutama jika suhu permukaan berada di bawah titik embun terkait.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Uap air dan uap spesies asam berpindah melintasi lapisan batas menuju dinding.</li>
<li>Kondensasi dipengaruhi suhu permukaan, tekanan parsial uap, dan komposisi gas.</li>
<li>Korosi titik embun berkaitan dengan terbentuknya film cair yang dapat bersifat asam.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>J<sub>A</sub> ialah fluks molar komponen A menuju dinding (mol/m²·s), k<sub>c</sub> koefisien perpindahan massa (m/s), C<sub>b</sub> konsentrasi komponen di gas utama, dan C<sub>i</sub> konsentrasinya pada antarmuka. T<sub>w</sub> menandai suhu dinding; titik embun bergantung pada komposisi serta tekanan parsial.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan film, J<sub>A</sub> = k<sub>c</sub>(C<sub>b</sub> − C<sub>i</sub>). Jika kondensasi berlangsung, C<sub>i</sub> terkait dengan kesetimbangan uap-cair pada T<sub>w</sub>. Misalkan k<sub>c</sub> = 0,020 m/s, C<sub>b</sub> = 0,030 mol/m³, dan C<sub>i</sub> = 0,010 mol/m³. Maka J<sub>A</sub> = 0,020(0,030 − 0,010) = 4,0 × 10<sup>−4</sup> mol/m²·s menuju dinding. Nilai ini menunjukkan arah dan laju perkiraan perpindahan, bukan laju korosi. Evaluasi risiko memerlukan suhu aktual, spesiasi asam, material, serta karakteristik kondensat. Rujukan: [S1] Incropera 8e.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika luas permukaan yang mengalami fluks tersebut 5 m², berapa laju molar perpindahan? Jawaban: 5 × 4,0 × 10<sup>−4</sup> = 2,0 × 10<sup>−3</sup> mol/s. Angka ini belum menyatakan massa cairan atau tingkat korosivitas.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan film mengabaikan reaksi kimia, perubahan fase terperinci, dan variasi suhu sepanjang dinding. Titik embun campuran tidak boleh disamakan dengan titik embun air murni.</p>

<h4>Keterkaitan</h4>
<p>Pengendalian suhu gas dan pemilihan material cerobong perlu mempertimbangkan kemungkinan terbentuknya kondensat, termasuk setelah proses pembersihan gas.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan bahwa setiap kondensasi air pasti menyebabkan korosi asam. Kerusakan bergantung pada komposisi cairan, suhu, waktu pembasahan, dan ketahanan material.</p>

</details>

<details>
<summary><h3>C. Prinsip dasar pengenceran dan dispersi kepulan asap (plume)</h3></summary>

<p><strong>Brief:</strong> Kepulan gas buang terdilusi dan menyebar akibat momentum keluar, gaya apung termal, serta turbulensi udara ambien.</p>

<h4>Tujuan</h4>
<p>Mengenali faktor yang menentukan perubahan konsentrasi kepulan setelah keluar dari cerobong. Pelepasan bukan sekadar aliran vertikal: gerak awal gas, perbedaan suhu, dan kondisi angin bersama-sama memengaruhi lintasan serta pengencerannya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Momentum keluaran memberi kepulan kecepatan awal dan dapat mendorongnya naik.</li>
<li>Gas lebih panas daripada udara sekitar dapat mengalami gaya apung termal.</li>
<li>Turbulensi angin ambien menyebarkan kepulan secara lateral dan vertikal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q ialah laju pelepasan komponen (kg/s), u<sub>s</sub> kecepatan keluar (m/s), dan C konsentrasi di lokasi tertentu (kg/m³). Faktor pengenceran D didefinisikan sebagai C<sub>0</sub>/C, dengan C<sub>0</sub> konsentrasi acuan sebelum pengenceran pada basis yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk neraca sederhana pada aliran tercampur, C ≈ Q/Q<sub>v</sub>, dengan Q<sub>v</sub> laju volumetrik campuran (m³/s). Jika Q = 0,020 kg/s dan Q<sub>v</sub> meningkat dari 2 menjadi 10 m³/s, konsentrasi ideal turun dari 0,010 menjadi 0,0020 kg/m³; faktor pengencerannya 5. Dalam plume nyata, Q<sub>v</sub> dan distribusi konsentrasi berubah menurut jarak, angin, kestabilan, serta geometri pelepasan. Momentum dan gaya apung memengaruhi ketinggian efektif pelepasan, sedangkan turbulensi ambien memperlebar kepulan. Rujukan: [S3] Welty 7e.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan Q tetap 0,020 kg/s dan laju campuran 8 m³/s, hitung konsentrasi ideal. Jawaban: 0,020/8 = 0,0025 kg/m³. Nilai ini merupakan rata-rata tercampur, bukan konsentrasi puncak di sumbu plume.</p>

<h4>Batas Cakupan</h4>
<p>Neraca tersebut tidak memprediksi konsentrasi permukaan atau jarak sebaran. Untuk itu diperlukan model dispersi yang memperhitungkan meteorologi dan kondisi sumber.</p>

<h4>Keterkaitan</h4>
<p>Prinsip ini menjelaskan mengapa pengamatan plume perlu dibaca bersama data suhu keluaran, laju alir, dan angin sekitar.</p>

<h4>Kesalahan umum</h4>
<p>Mengartikan pengenceran sebagai penghilangan massa polutan. Pengenceran menurunkan konsentrasi lokal, tetapi tidak dengan sendirinya mengurangi laju massa emisi.</p>

</details>

<details>
<summary><h3>D. Pengaruh kecepatan angin dan stabilitas atmosfer pada konsentrasi hilir</h3></summary>

<p><strong>Brief:</strong> Angin mengangkut plume, sedangkan kestabilan atmosfer mengendalikan seberapa kuat pencampuran vertikalnya.</p>

<h4>Tujuan</h4>
<p>Menilai secara konseptual bagaimana kondisi meteorologi mengubah konsentrasi gas buangan di hilir. Perhatian khusus diberikan pada inversi suhu, yaitu keadaan ketika suhu udara meningkat terhadap ketinggian pada lapisan tertentu sehingga gerak vertikal cenderung terhambat.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Angin lebih cepat umumnya mengangkut plume lebih jauh dalam waktu yang sama dan dapat meningkatkan pengenceran.</li>
<li>Atmosfer tidak stabil mendukung gerak vertikal dan pencampuran.</li>
<li>Inversi suhu menekan difusi vertikal dan dapat mempertahankan polutan dalam lapisan terbatas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>U ialah kecepatan angin rata-rata (m/s), x jarak hilir (m), dan t<sub>a</sub> waktu adveksi. Parameter K<sub>z</sub> (m²/s) menyatakan difusivitas turbulen vertikal efektif. Inversi adalah profil suhu yang meningkat terhadap ketinggian pada lapisan atmosfer.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan waktu angkut ialah t<sub>a</sub> = x/U. Untuk x = 900 m dan U = 3 m/s, t<sub>a</sub> = 300 s. Jika kecepatan menjadi 6 m/s, waktunya 150 s. Skala difusi vertikal dapat diperkirakan dengan z<sub>d</sub> ≈ √(2K<sub>z</sub>t<sub>a</sub>). Untuk K<sub>z</sub> = 0,20 m²/s dan t<sub>a</sub> = 300 s, z<sub>d</sub> ≈ √120 ≈ 11 m. Saat inversi menurunkan pencampuran vertikal, K<sub>z</sub> efektif dapat lebih kecil; nilai numerik harus ditentukan dari data, bukan diasumsikan universal. Rujukan: [S3] Welty 7e.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika K<sub>z</sub> turun menjadi 0,05 m²/s pada waktu angkut 300 s, hitung z<sub>d</sub>. Jawaban: √(2 × 0,05 × 300) = √30 ≈ 5,5 m, lebih kecil daripada perkiraan awal.</p>

<h4>Batas Cakupan</h4>
<p>Skala difusi ini bukan prediksi konsentrasi permukaan. Arah angin, tinggi sumber, topografi, dan profil atmosfer turut menentukan paparan hilir.</p>

<h4>Keterkaitan</h4>
<p>Penilaian emisi cerobong dan dampak sebarannya memerlukan pemisahan antara laju emisi sumber dan kondisi penyebaran atmosfer.</p>

<h4>Kesalahan umum</h4>
<p>Menyatakan bahwa angin kencang selalu menurunkan konsentrasi di setiap lokasi. Pergeseran plume dapat mengubah lokasi penerima yang terkena konsentrasi tertinggi.</p>

</details>

<details>
<summary><h3>E. Hubungan scrubber gas buang terhadap penurunan emisi partikulat dan SO₂</h3></summary>

<p><strong>Brief:</strong> Scrubber menghubungkan perpindahan massa gas-cair dengan pengurangan komponen tertentu sebelum gas dilepas melalui cerobong.</p>

<h4>Tujuan</h4>
<p>Menjelaskan bagaimana unit absorpsi dapat menurunkan emisi SO₂ serta bagaimana perangkat tertentu dapat menangkap partikulat. Kinerja aktual bergantung pada rancangan, kondisi operasi, karakteristik gas, dan ketentuan batas emisi yang berlaku.</p>

<h4>Poin bahasan</h4>
<ul>
<li>SO₂ berpindah dari fase gas ke cairan penyerap melalui kontak antarfase.</li>
<li>Partikulat dapat ditangkap melalui mekanisme kontak dan pemisahan pada scrubber yang dirancang untuk tujuan tersebut.</li>
<li>Pengurangan emisi perlu diverifikasi dengan pengukuran pada kondisi operasi yang representatif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>η ialah efisiensi penghilangan, ṁ<sub>in</sub> laju massa polutan masuk, dan ṁ<sub>out</sub> laju massa keluar. Untuk gas, y<sub>SO₂</sub> menandai fraksi mol SO₂. Scrubber Bab 12 merujuk pada unit absorpsi gas-cair; kesesuaiannya untuk partikulat bergantung pada jenis dan konfigurasi peralatan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi dihitung dengan η = (ṁ<sub>in</sub> − ṁ<sub>out</sub>)/ṁ<sub>in</sub> × 100%. Jika SO₂ masuk 100 kg/jam dan keluar 25 kg/jam, η = (100 − 25)/100 × 100% = 75%. Langkah penilaian: ukur laju massa masuk dan keluar pada basis waktu yang sama; pastikan laju alir serta kondisi sampel tercatat; hitung efisiensi; lalu bandingkan emisi keluar dengan batas yang berlaku. Scrubber Bab 12 dapat menurunkan emisi SO₂ melalui absorpsi, tetapi pemenuhan batas emisi tidak boleh disimpulkan hanya dari efisiensi nominal. Rujukan: [S4] Treybal 3e.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika laju masuk partikulat 12 kg/jam dan keluar 3 kg/jam, efisiensinya ialah (12 − 3)/12 × 100% = 75%. Emisi keluar tetap 3 kg/jam; kepatuhan ditentukan dengan membandingkan nilai itu pada basis yang disyaratkan.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan tidak merancang scrubber, menentukan kebutuhan reagen, atau membahas penanganan limbah cair. Penangkapan partikulat tidak otomatis terjadi pada semua absorber.</p>

<h4>Keterkaitan</h4>
<p>Konsep perpindahan massa gas-cair pada Bab 12 menjadi dasar untuk memahami penyerapan SO₂ sebelum gas buang mencapai cerobong.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap efisiensi tinggi selalu berarti emisi memenuhi batas. Besarnya laju emisi masuk, laju alir gas, dan basis pelaporan juga memengaruhi hasil kepatuhan.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Teknik Pengukuran dan Karakterisasi Perpindahan Massa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara mengukur difusivitas dan koefisien perpindahan massa secara eksperimen. Perhatian diberikan pada prinsip alat, pengolahan data, dan ketidakpastian hasil.</p>

  <details>
  <summary><h3>A. Sel difusi Arnold dan Stefan untuk mengukur D_AB gas–uap</h3></summary>

  <p><strong>Brief:</strong> Sel difusi Arnold/Stefan gas-uap digunakan untuk menghitung difusivitas dari laju penurunan permukaan cairan di dalam tabung vertikal berpenampang seragam. [S2] Cussler 3e</p>

  <h4>Tujuan</h4>
  <p>Berdasarkan rujukan [S2], Menentukan koefisien difusi biner gas, <i>D</i><sub>AB</sub>, dengan mengamati penguapan komponen A melalui gas B yang dianggap tidak berdifusi bersih. Pengukuran perubahan posisi antarmuka cairan terhadap waktu menjadi dasar perhitungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabung vertikal memiliki luas penampang tetap dan cairan menguap dari permukaan pada kedalaman <i>z</i>.</li>
    <li>Tekanan total dan suhu dijaga tetap; tekanan uap A di antarmuka ditentukan dari kondisi cairan.</li>
    <li>Perubahan kedalaman dicatat berulang agar laju penurunan permukaan dapat diperoleh dari kemiringan data.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><i>D</i><sub>AB</sub> ialah difusivitas A dalam B (m²/s), <i>P</i> tekanan total (Pa), <i>p</i><sub>As</sub> tekanan parsial A di permukaan, <i>C</i><sub>L</sub> konsentrasi molar cairan (mol/m³), dan <i>z</i> panjang lintasan difusi gas (m). Laju surut permukaan adalah <i>dz</i>/<i>dt</i>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk penguapan A melalui B yang stagnan, <i>D</i><sub>AB</sub> = <i>C</i><sub>L</sub><i>RTz</i>(−<i>dz</i>/<i>dt</i>)/[<i>P</i> ln(<i>P</i>/(<i>P</i>−<i>p</i><sub>As</sub>))]. Ukur <i>z</i> pada beberapa waktu, tentukan kemiringan lokal, lalu masukkan nilai <i>T</i>, <i>P</i>, dan <i>p</i><sub>As</sub>. Contoh: <i>C</i><sub>L</sub>=10.000 mol/m³, <i>RT</i>=2.494 Pa·m³/mol, <i>z</i>=0,050 m, −<i>dz</i>/<i>dt</i>=1,0×10⁻⁶ m/s, <i>P</i>=100.000 Pa, dan <i>p</i><sub>As</sub>=10.000 Pa menghasilkan <i>D</i><sub>AB</sub>≈1,18×10⁻⁴ m²/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kedalaman bertambah dari 0,040 m menjadi 0,046 m dalam 600 s, laju surut rata-rata ialah 1,0×10⁻⁵ m/s. Latihan: hitung ulang <i>D</i><sub>AB</sub> dengan laju tersebut dan bandingkan hasilnya; jawabannya sepuluh kali nilai contoh apabila parameter lain sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengandaikan gas ideal, suhu seragam, tekanan total konstan, dan kontribusi konveksi paksa dapat diabaikan. Perubahan aktivitas cairan atau kebocoran dapat merusak asumsi batas antarmuka.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai difusivitas yang diperoleh menjadi masukan untuk analisis perpindahan massa konvektif dan pembandingan dengan korelasi tak berdimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan panjang tabung sebagai <i>z</i> tanpa mengukur jarak aktual antarmuka ke mulut tabung akan menghasilkan lintasan difusi keliru. Pastikan pula logaritma memakai rasio tekanan tak berdimensi.</p>

  </details>

  <details>
  <summary><h3>B. Sel diafragma untuk pengukuran difusivitas fase cair</h3></summary>

  <p><strong>Brief:</strong> Sel diafragma cair mengukur difusivitas dengan memantau perubahan konsentrasi dua kompartemen yang dipisahkan cakram berpori terkalibrasi. [S2] Cussler 3e</p>

  <h4>Tujuan</h4>
  <p>Berdasarkan rujukan [S2], Menaksir <i>D</i><sub>AB</sub> dalam fase cair melalui laju perpindahan zat terlarut antara dua volume cairan. Metode ini sesuai untuk sistem ketika pengukuran langsung gradien konsentrasi di dalam pori sulit dilakukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompartemen memiliki volume terukur dan diaduk agar konsentrasi masing-masing seragam.</li>
    <li>Cakram berpori memiliki luas, ketebalan, porositas, dan faktor geometri yang telah dikalibrasi.</li>
    <li>Analisis menggunakan perubahan selisih konsentrasi terhadap waktu, bukan satu pembacaan akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><i>V</i><sub>1</sub> dan <i>V</i><sub>2</sub> ialah volume kompartemen (m³), <i>A</i> luas cakram (m²), <i>K</i> faktor geometri efektif (m<sup>−1</sup>), dan Δ<i>C</i>=<i>C</i><sub>1</sub>−<i>C</i><sub>2</sub>. Faktor <i>K</i> mencakup porositas, tortuositas, dan ketebalan efektif cakram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca massa memberi d(Δ<i>C</i>)/d<i>t</i>=−<i>D</i><sub>AB</sub><i>AK</i>(1/<i>V</i><sub>1</sub>+1/<i>V</i><sub>2</sub>)Δ<i>C</i>. Dengan demikian, kemiringan grafik ln(Δ<i>C</i>) terhadap waktu, <i>m</i>, bernilai negatif dan <i>D</i><sub>AB</sub>=−<i>mV</i><sub>1</sub><i>V</i><sub>2</sub>/[<i>AK</i>(<i>V</i><sub>1</sub>+<i>V</i><sub>2</sub>)]. Contoh: <i>m</i>=−0,0020 s⁻¹, <i>V</i><sub>1</sub>=<i>V</i><sub>2</sub>=1,0×10⁻⁴ m³, <i>A</i>=1,0×10⁻³ m², dan <i>K</i>=100 m<sup>−1</sup> menghasilkan <i>D</i><sub>AB</sub>=1,0×10⁻⁶ m²/s. Pastikan pencampuran tidak merusak cakram dan ambil sampel pada selang waktu konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kemiringan hasil regresi berubah menjadi −0,0016 s⁻¹ dengan geometri yang sama, difusivitas terhitung ialah 8,0×10⁻⁷ m²/s. Latihan: tentukan perubahan relatif terhadap hasil contoh; jawabannya turun 20%.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan menganggap difusi di cakram sebagai hambatan dominan, sifat cairan konstan, dan tiap kompartemen tercampur sempurna. Adsorpsi zat pada bahan cakram perlu diperiksa terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Pengukuran ini melengkapi sel gas-uap: geometri pori menggantikan lintasan gas terbuka, sedangkan prinsip regresi waktu tetap digunakan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil logaritma konsentrasi salah satu kompartemen saja mengabaikan perubahan kedua sisi. Gunakan selisih konsentrasi dan jangan menyamakan ketebalan cakram dengan faktor geometri efektif.</p>

  </details>

  <details>
  <summary><h3>C. Metode sublimasi naftalena untuk memetakan koefisien massa lokal</h3></summary>

  <p><strong>Brief:</strong> Metode sublimasi naftalena mengukur pengurangan ketebalan permukaan padat untuk memvalidasi korelasi Sherwood via analogi. [S3] Welty 7e</p>

  <h4>Tujuan</h4>
  <p>Berdasarkan rujukan [S3], Memetakan variasi spasial koefisien perpindahan massa lokal, <i>k</i><sub>m</sub>, pada permukaan yang terpapar aliran. Naftalena dipakai sebagai zat yang menyublim sehingga kehilangan ketebalan dapat dikaitkan dengan fluks massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur profil permukaan sebelum dan sesudah paparan pada durasi yang diketahui.</li>
    <li>Hitung laju sublimasi setempat dari perubahan ketebalan dan densitas padatan.</li>
    <li>Bandingkan bilangan Sherwood lokal dengan korelasi atau hasil prediksi analogi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><i>h</i> adalah ketebalan naftalena (m), ρ<sub>s</sub> densitas padatan (kg/m³), <i>M</i> massa molar (kg/mol), <i>N</i><sub>A</sub> fluks molar (mol/m²·s), dan Δ<i>C</i><sub>A</sub> beda konsentrasi uap antara permukaan dan aliran ruah. <i>Sh</i><sub>x</sub>=<i>k</i><sub>m,x</sub><i>x</i>/<i>D</i><sub>AB</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan sublimasi seragam lokal, <i>N</i><sub>A</sub>=(ρ<sub>s</sub>/<i>M</i>)(−d<i>h</i>/d<i>t</i>) dan <i>k</i><sub>m,x</sub>=<i>N</i><sub>A</sub>/Δ<i>C</i><sub>A</sub>. Contoh: ρ<sub>s</sub>=1.140 kg/m³, <i>M</i>=0,128 kg/mol, laju pengurangan ketebalan 2,0×10⁻⁷ m/s, dan Δ<i>C</i><sub>A</sub>=0,050 mol/m³ memberikan <i>N</i><sub>A</sub>=1,78×10⁻³ mol/m²·s dan <i>k</i><sub>m,x</sub>=0,0356 m/s. Lakukan pemetaan ketebalan, kendalikan suhu, ukur kondisi aliran, lalu hitung nilai pada setiap lokasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <i>x</i>=0,20 m dan <i>D</i><sub>AB</sub>=6,0×10⁻⁶ m²/s, data contoh menghasilkan <i>Sh</i><sub>x</sub>≈1.187. Latihan: jika laju penipisan menjadi setengah, hasil <i>k</i><sub>m,x</sub> dan <i>Sh</i><sub>x</sub> juga menjadi setengah, yakni 0,0178 m/s dan sekitar 594.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini mengasumsikan sifat permukaan dan kondisi suhu tidak berubah berarti. Aliran sekunder, pemanasan akibat lingkungan, atau sublimasi tidak seragam dapat mengaburkan pola lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil lokal menguji korelasi Sherwood dan dapat dibandingkan dengan prediksi melalui analogi perpindahan panas apabila syarat analogi terpenuhi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kehilangan massa total untuk mengklaim distribusi lokal menghilangkan informasi posisi. Selain itu, Δ<i>C</i><sub>A</sub> harus memakai konsentrasi uap jenuh pada suhu permukaan yang terukur.</p>

  </details>

  <details>
  <summary><h3>D. Sensor kelembapan, penganalisis gas, dan pencatatan deret waktu</h3></summary>

  <p><strong>Brief:</strong> Sensor kelembapan dan penganalisis gas menghasilkan data konsentrasi untuk menilai respons perpindahan massa terhadap waktu. Penempatan sensor di luar lapisan batas mati membantu memastikan pembacaan mewakili aliran ruah. [S3] Welty 7e</p>

  <h4>Tujuan</h4>
  <p>Berdasarkan rujukan [S3], Memilih instrumen, lokasi pengukuran, dan frekuensi pencatatan yang memadai untuk memperoleh konsentrasi representatif. Deret waktu yang tertelusur memungkinkan kondisi tunak, transien, dan gangguan dikenali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor kelembapan sesuai untuk kandungan uap air, sedangkan penganalisis gas dipilih menurut komponen sasaran.</li>
    <li>Tempatkan titik sampling di aliran tercampur, bukan di daerah stagnan atau lapisan batas dekat dinding.</li>
    <li>Catat waktu, suhu, tekanan, kalibrasi, rentang alat, serta identitas kanal bersama data konsentrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><i>y</i><sub>A</sub> ialah fraksi mol komponen A, <i>C</i><sub>A</sub> konsentrasi molar, Δ<i>t</i> selang sampling, dan τ<sub>r</sub> waktu respons instrumen. Untuk gas ideal, <i>C</i><sub>A</sub>=<i>y</i><sub>A</sub><i>P</i>/(<i>RT</i>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasikan alat dengan gas atau campuran acuan, tunggu stabilisasi, lalu rekam sinyal terhadap waktu. Contoh: penganalisis membaca <i>y</i><sub>A</sub>=0,020 pada <i>P</i>=100.000 Pa dan <i>T</i>=298 K. Maka <i>C</i><sub>A</sub>=0,020×100.000/(8,314×298)=0,807 mol/m³. Jika pembacaan berubah menjadi 0,024, konsentrasi menjadi 0,968 mol/m³, atau naik 0,161 mol/m³. Pilih Δ<i>t</i> yang cukup kecil terhadap dinamika proses, tetapi hindari menafsirkan perubahan lebih cepat daripada τ<sub>r</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: pada kondisi tekanan dan suhu yang sama, sensor kelembapan menunjukkan fraksi mol 0,015. Konsentrasi uap air ialah 0,605 mol/m³. Periksa apakah tren tersebut konsisten dengan pembacaan sebelumnya setelah koreksi kalibrasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembacaan bukan gambaran seluruh medan konsentrasi apabila aliran tidak tercampur. Sensor juga dapat mengalami keterlambatan, kondensasi, drift, atau interferensi dari komponen lain.</p>

  <h4>Keterkaitan</h4>
  <p>Data konsentrasi terhadap waktu dapat dipakai untuk menentukan gaya pendorong, menguji model transien, atau menghitung <i>k</i><sub>m</sub> bersama pengukuran fluks.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap angka digital sebagai respons seketika dapat menghasilkan puncak semu akibat waktu respons alat. Catat pula lokasi probe agar data tidak keliru dianggap mewakili konsentrasi ruah.</p>

  </details>

  <details>
  <summary><h3>E. Analisis ketidakpastian eksperimen pada besaran D_AB dan k_m</h3></summary>

  <p><strong>Brief:</strong> Analisis ketidakpastian menelusuri perambatan ralat dari pengukuran suhu, panjang difusi, dan pembacaan konsentrasi menuju nilai <i>D</i><sub>AB</sub> serta <i>k</i><sub>m</sub>. [S2] Cussler 3e</p>

  <h4>Tujuan</h4>
  <p>Berdasarkan rujukan [S2], Melaporkan hasil eksperimen dengan batas ketelitian yang dapat dipertanggungjawabkan. Pemisahan sumber ralat membantu menentukan pengukuran mana yang paling perlu diperbaiki.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bedakan ketidakpastian acak dari resolusi, kalibrasi, dan bias sistematis alat.</li>
    <li>Propagasikan ketidakpastian masukan melalui persamaan hasil, termasuk besaran yang saling berkorelasi.</li>
    <li>Sajikan nilai, satuan, ketidakpastian, dan tingkat keyakinan secara konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><i>u</i><sub>x</sub> adalah ketidakpastian baku besaran <i>x</i>, dan <i>u</i><sub>r</sub> adalah ketidakpastian relatif. Untuk besaran bebas dalam perkalian atau pembagian berpangkat, kuadrat ketidakpastian relatif hasil merupakan jumlah kuadrat kontribusi relatif berpangkatnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk <i>D</i>=<i>a</i><i>Tzv</i>/(<i>P</i>q), dengan faktor selain <i>T</i>, <i>z</i>, dan <i>v</i> dianggap tetap, <i>u</i><sub>r,D</sub>=√[(<i>u</i><sub>T</sub>/<i>T</i>)²+(<i>u</i><sub>z</sub>/<i>z</i>)²+(<i>u</i><sub>v</sub>/<i>v</i>)²]. Contoh: ketidakpastian relatif suhu 0,5%, panjang difusi 1,0%, dan laju 2,0% memberi <i>u</i><sub>r,D</sub>=2,29%. Untuk <i>D</i>=1,00×10⁻⁵ m²/s, hasilnya (1,00±0,023)×10⁻⁵ m²/s sebagai ketidakpastian baku. Bagi <i>k</i><sub>m</sub>=<i>N</i>/Δ<i>C</i>, gunakan <i>u</i><sub>r,k</sub>=√[(<i>u</i><sub>N</sub>/<i>N</i>)²+(<i>u</i><sub>ΔC</sub>/Δ<i>C</i>)²] bila masukan bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fluks memiliki ketidakpastian relatif 3% dan beda konsentrasi 4%, maka <i>u</i><sub>r,k</sub>=5%. Untuk <i>k</i><sub>m</sub>=0,020 m/s, laporkan 0,020±0,001 m/s. Latihan: hitung ulang jika ketidakpastian fluks turun menjadi 1%; jawabannya 4,12% atau sekitar 0,00082 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Propagasi orde pertama sesuai untuk ketidakpastian kecil dan fungsi yang cukup mulus. Bias bersama atau masukan berkorelasi memerlukan perlakuan kovarians, bukan penjumlahan kuadrat sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Ketidakpastian menentukan apakah perbedaan antara pengukuran sel, sensor, dan korelasi Sherwood bermakna secara eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan persentase ralat secara langsung dapat membesar-besarkan ketidakpastian acak; sebaliknya, mengabaikan bias kalibrasi dapat membuatnya terlalu kecil. Nyatakan secara jelas apakah angka yang dilaporkan merupakan ketidakpastian baku atau rentang diperluas.</p>

  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum, Validasi Asumsi, dan Strategi Pemecahan Soal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membantu pembaca mengenali kesalahan pemodelan perpindahan massa sebelum kesalahan tersebut merambat ke hasil akhir. Setiap perhitungan perlu diperiksa melalui konsistensi satuan, keabsahan asumsi, dan kewajaran fisik.</p>

<details>
<summary><h3>A. Pencampuran satuan molar (mol/m³) dengan satuan massa (kg/m³)</h3></summary>

<p><strong>Brief:</strong> Dasar utama subbab ini ialah memastikan besaran fluks dan koefisien perpindahan massa menggunakan basis yang konsisten sebelum angka dimasukkan ke persamaan [S1] Incropera 8e.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S1], Pembaca mampu membedakan konsentrasi molar dari konsentrasi massa, lalu memeriksa dimensi setiap suku persamaan fluks dan k<sub>m</sub>. Pemeriksaan dilakukan sebelum substitusi, bukan setelah hasil tampak janggal.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Konsentrasi molar C memiliki satuan mol/m³, sedangkan konsentrasi massa ρ memiliki satuan kg/m³.</li>
<li>Fluks molar N<sub>A</sub> dinyatakan dalam mol/(m²·s); fluks massa dalam kg/(m²·s).</li>
<li>Konversi basis memerlukan massa molar M<sub>A</sub>, dengan ρ<sub>A</sub> = M<sub>A</sub>C<sub>A</sub>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>C<sub>A</sub> adalah konsentrasi molar spesies A, ρ<sub>A</sub> konsentrasi massanya, M<sub>A</sub> massa molar, N<sub>A</sub> fluks molar, dan k<sub>m</sub> koefisien perpindahan massa berbasis molar. Untuk N<sub>A</sub> = k<sub>m</sub>(C<sub>As</sub> − C<sub>A∞</sub>), satuan k<sub>m</sub> harus m/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa satuan beda konsentrasi, pastikan fluks dan konsentrasi memakai basis yang sama, kemudian hitung. Jika tersedia data massa, ubah dengan C<sub>A</sub> = ρ<sub>A</sub>/M<sub>A</sub>. Contoh: ρ<sub>A</sub> = 2,0 kg/m³ dan M<sub>A</sub> = 0,040 kg/mol memberi C<sub>A</sub> = 50 mol/m³. Untuk k<sub>m</sub> = 0,010 m/s dan beda konsentrasi 10 mol/m³, N<sub>A</sub> = 0,10 mol/(m²·s).</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika fluks massa yang diminta, ubah hasil molar: N<sub>A,m</sub> = M<sub>A</sub>N<sub>A</sub> = 0,0040 kg/(m²·s). Periksa apakah satuan keluaran sesuai dengan yang diminta soal.</p>

<h4>Batas Cakupan</h4>
<p>Konversi ini menganggap massa molar spesies diketahui dan tidak mengubah definisi fluks yang digunakan.</p>

<h4>Keterkaitan</h4>
<p>Audit satuan melengkapi pemeriksaan model pada subbab D dan uji kewajaran pada subbab E.</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan khasnya ialah memasukkan ρ dalam kg/m³ ke persamaan yang koefisiennya diturunkan untuk C dalam mol/m³, lalu tetap melaporkan fluks molar. Hasilnya dapat berbeda sebesar faktor massa molar dan satuannya tidak menutup.</p>

</details>

<details>
<summary><h3>B. Pengabaian efek aliran ruah Stefan pada konsentrasi tinggi</h3></summary>

<p><strong>Brief:</strong> Subbab ini menilai kapan perpindahan spesies yang menguap menginduksi aliran ruah sehingga pendekatan campuran encer tidak lagi memadai [S4] Treybal 3e.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S4], Pembaca dapat membandingkan model difusi encer dengan persamaan Stefan dan menyatakan ambang praktis fraksi mol secara transparan, tanpa menganggapnya sebagai batas universal.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Aliran ruah Stefan muncul saat penguapan A mendorong gerak campuran di sekitar antarmuka.</li>
<li>Pada fraksi mol A yang kecil, pendekatan encer dapat menjadi pendekatan awal.</li>
<li>Galat meningkat ketika y<sub>As</sub> membesar; ambang bergantung pada toleransi galat dan kondisi sistem.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>y<sub>A</sub> ialah fraksi mol A dalam campuran gas, D<sub>AB</sub> difusivitas biner, z koordinat normal terhadap antarmuka, dan N<sub>A</sub> fluks molar. Untuk A berdifusi melalui B yang tidak larut, faktor Stefan muncul sebagai ln[(1 − y<sub>A2</sub>)/(1 − y<sub>A1</sub>)].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk lapisan gas setebal L, bentuk terintegrasi ialah N<sub>A</sub> = (D<sub>AB</sub>C/L) ln[(1 − y<sub>A2</sub>)/(1 − y<sub>A1</sub>)]. Bandingkan dengan pendekatan encer N<sub>A</sub> ≈ (D<sub>AB</sub>C/L)(y<sub>A1</sub> − y<sub>A2</sub>). Contoh, y<sub>A1</sub> = 0,20 dan y<sub>A2</sub> = 0 memberi faktor Stefan ln(1/0,8) = 0,223, sedangkan pendekatan encer memberi 0,200. Pendekatan encer meremehkan hasil sekitar 10,4% dibanding nilai Stefan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan toleransi galat sekitar 10%, kasus contoh sudah berada di sekitar ambang peninjauan. Sebagai pedoman, fraksi permukaan sekitar 0,1–0,2 patut memicu perbandingan model, bukan keputusan otomatis.</p>

<h4>Batas Cakupan</h4>
<p>Rumus tersebut mengandaikan keadaan tunak, D<sub>AB</sub> dan C seragam, serta B tidak mengalami fluks molar netto.</p>

<h4>Keterkaitan</h4>
<p>Identifikasi fasa dan asumsi pada subbab D menentukan apakah model Stefan ini sesuai.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap setiap penguapan dapat dihitung dengan gradien linear encer tanpa menguji fraksi mol. Sebaliknya, menerapkan koreksi Stefan pada sistem yang tidak memenuhi asumsi B stagnan juga dapat menghasilkan model keliru.</p>

</details>

<details>
<summary><h3>C. Kesalahan arah analogi dan pemilihan bilangan tak berdimensi</h3></summary>

<p><strong>Brief:</strong> Fokusnya ialah memilih bilangan tak berdimensi sesuai mekanisme yang sedang diperkirakan, lalu menjaga arah analogi dan eksponen korelasi tetap konsisten [S3] Welty 7e.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S3], Pembaca dapat membedakan analogi perpindahan massa dari analogi perpindahan kalor serta memeriksa apakah korelasi yang digunakan memang mengaitkan besaran yang tepat.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bilangan Schmidt digunakan untuk transfer massa; bilangan Prandtl digunakan untuk transfer kalor.</li>
<li>Bilangan Reynolds menggambarkan pengaruh inersia relatif terhadap difusi momentum.</li>
<li>Eksponen korelasi bersifat spesifik terhadap geometri, kondisi aliran, dan rentang data.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sc = ν/D<sub>AB</sub> = μ/(ρD<sub>AB</sub>), sedangkan Pr = ν/α. Di sini ν adalah difusivitas momentum, D<sub>AB</sub> difusivitas massa, α difusivitas termal, μ viskositas dinamik, dan ρ densitas. Sh = k<sub>m</sub>L/D<sub>AB</sub> merupakan bilangan Sherwood; Nu = hL/k merupakan bilangan Nusselt.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan bentuk korelasi yang diberikan untuk sistem bersangkutan, misalnya Sh = c Re<sup>m</sup>Sc<sup>n</sup>; jangan mengganti Sc dengan Pr hanya karena analogi kalor tersedia. Contoh ilustratif: untuk c = 0,60, Re = 1000, m = 0,5, Sc = 0,70, dan n = 1/3, diperoleh Sh ≈ 0,60(31,62)(0,888) = 16,85. Jika L = 0,10 m dan D<sub>AB</sub> = 2,0 × 10<sup>−5</sup> m²/s, k<sub>m</sub> = ShD<sub>AB</sub>/L ≈ 3,37 × 10<sup>−3</sup> m/s.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ulangi hitungan dengan nilai Sc yang dihitung dari sifat campuran pada suhu operasi. Jawaban latihan harus menyebutkan korelasi sumber dan rentang berlaku, bukan hanya angka Sh. <em>Contoh terhitung:</em> Untuk <em>Sc</em> = 0,60 dengan parameter yang sama (<em>c</em> = 0,60, <em>Re</em> = 1.000, <em>m</em> = 0,5, <em>n</em> = 1/3, <em>L</em> = 0,10 m, <em>D<sub>AB</sub></em> = 2,0×10<sup>−5</sup> m²/s), diperoleh <em>Sh</em> = 0,60 × 1.000<sup>0,5</sup> × 0,60<sup>1/3</sup> = <strong>16,00</strong> dan <em>k<sub>m</sub></em> = 16,00 × 2,0×10<sup>−5</sup> / 0,10 = <strong>3,20×10<sup>−3</sup> m/s</strong>.</p>

<h4>Batas Cakupan</h4>
<p>Korelasi contoh bersifat ilustratif, bukan persamaan umum untuk semua geometri atau rejim aliran.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan batas korelasi masuk daftar periksa subbab D; hasil k<sub>m</sub> kemudian diuji pada subbab E.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan Pr di dalam korelasi Sherwood atau memakai eksponen dari korelasi geometri lain. Analogi membantu membangun perkiraan, tetapi tidak membenarkan pertukaran bilangan tak berdimensi secara sembarang.</p>

</details>

<details>
<summary><h3>D. Daftar periksa pemodelan lima langkah sebelum menghitung</h3></summary>

<p><strong>Brief:</strong> Sebelum memilih persamaan, susun model melalui lima keputusan eksplisit agar perhitungan menjawab sistem fisik yang benar [S2] Cussler 3e.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S2], Daftar periksa ini mencegah pemilihan persamaan berdasarkan kemiripan soal semata. Setiap langkah menghasilkan informasi yang dapat diverifikasi dan dicatat.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan sistem koordinat dan arah positif fluks.</li>
<li>Tentukan keadaan tunak atau tak tunak serta identifikasi fasa pengendali.</li>
<li>Verifikasi data D<sub>AB</sub> dan batas keabsahan korelasi yang dipilih.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Fasa pengendali ialah fasa yang memberikan hambatan dominan terhadap perpindahan keseluruhan. D<sub>AB</sub> menyatakan difusivitas A dalam B; k<sub>m</sub> koefisien transfer massa pada basis yang ditetapkan. Koordinat x atau z harus memiliki arah dan titik acuan yang jelas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Lima langkah: (1) gambar geometri, koordinat, dan arah fluks; (2) nyatakan tunak atau tak tunak; (3) tentukan fasa pengendali serta kondisi batas; (4) pilih D<sub>AB</sub> pada kondisi relevan dan periksa satuannya; (5) cocokkan korelasi dengan geometri, rejim aliran, dan rentang berlakunya. Contoh, untuk film gas tunak setebal 2 mm, A berdifusi melalui B stagnan, D<sub>AB</sub> = 2 × 10<sup>−5</sup> m²/s, pilih koordinat tegak lurus film dan evaluasi model Stefan bila y<sub>A</sub> tidak kecil. Langkah ini menetapkan model sebelum mencari fluks.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk latihan, tulis kelima keputusan bagi pengeringan tetesan. Jawaban yang baik menyebutkan fasa pengendali berdasarkan data atau asumsi yang dinyatakan, bukan menebaknya dari nama proses. <em>Contoh terhitung:</em> Untuk film gas tebal <em>L</em> = 2,0 mm (0,002 m), <em>D<sub>AB</sub></em> = 2,5×10<sup>−5</sup> m²/s, konsentrasi total <em>c</em> = 40,9 mol/m³, dan beda fraksi mol Δ<em>x<sub>A</sub></em> = 0,03, fluks difusi molar <em>N<sub>A</sub></em> = <em>cD<sub>AB</sub>Δx<sub>A</sub>/L</em> = <strong>0,0153 mol/(m²·s)</strong>.</p>

<h4>Batas Cakupan</h4>
<p>Daftar ini mengarahkan pemodelan, tetapi tidak menggantikan neraca massa, kondisi batas, ataupun validasi data properti.</p>

<h4>Keterkaitan</h4>
<p>Langkah keempat terkait audit satuan subbab A; penentuan model aliran juga menentukan perlunya koreksi Stefan.</p>

<h4>Kesalahan umum</h4>
<p>Langsung memasukkan angka ke korelasi tanpa menetapkan koordinat atau kondisi tunak. Kebiasaan itu dapat membalik tanda fluks atau menerapkan data difusivitas dan korelasi di luar kondisi yang mendasarinya.</p>

</details>

<details>
<summary><h3>E. Uji kewajaran fisik hasil akhir dan pemeriksaan batas ekstrem</h3></summary>

<p><strong>Brief:</strong> Hasil hitungan belum layak diterima sebelum diuji terhadap orde magnitudo, batas fisik, dan arah perubahan yang diharapkan [S1] Incropera 8e.</p>

<h4>Tujuan</h4>
<p>Berdasarkan rujukan [S1], Pembaca dapat menguji kewajaran k<sub>m</sub>, kedalaman penetrasi, dan laju penguapan dengan estimasi independen serta perilaku batas yang sederhana.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pastikan k<sub>m</sub> memiliki satuan panjang per waktu dan sesuai skala D<sub>AB</sub>/L.</li>
<li>Bandingkan kedalaman penetrasi dengan skala √(D<sub>AB</sub>t).</li>
<li>Uji apakah laju penguapan konsisten dengan luas, beda konsentrasi, dan hambatan transfer.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>δ adalah kedalaman penetrasi difusi, t waktu kontak, A<sub>s</sub> luas permukaan, dan ṅ<sub>A</sub> laju molar. Skala penetrasi tak tunak dapat diperkirakan dengan δ ~ √(D<sub>AB</sub>t), sedangkan pendekatan film memberi laju ṅ<sub>A</sub> ≈ k<sub>m</sub>A<sub>s</sub>ΔC.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung ulang satuan, estimasikan δ, lalu bandingkan ṅ dengan neraca material dan kondisi batas. Contoh: D<sub>AB</sub> = 2 × 10<sup>−5</sup> m²/s dan t = 10 s menghasilkan δ ~ √(2 × 10<sup>−4</sup>) ≈ 1,4 × 10<sup>−2</sup> m. Jika k<sub>m</sub> = 0,003 m/s, A<sub>s</sub> = 0,020 m², dan ΔC = 5 mol/m³, laju perkiraan ialah 3 × 10<sup>−4</sup> mol/s. Periksa angka tersebut terhadap persediaan A dan durasi proses.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika waktu kontak diperkecil seratus kali, skala δ diperkirakan turun sepuluh kali. Nilai yang justru meningkat tajam memerlukan pemeriksaan ulang asumsi atau aritmetika.</p>

<h4>Batas Cakupan</h4>
<p>Estimasi orde magnitudo bukan pengganti solusi lengkap; geometri, reaksi, dan tahanan antarmuka dapat mengubah hasil.</p>

<h4>Keterkaitan</h4>
<p>Validasi ini menutup rangkaian dari pemilihan model pada subbab D sampai pemeriksaan konsistensi satuan di subbab A.</p>

<h4>Kesalahan umum</h4>
<p>Menerima hasil hanya karena kalkulator menghasilkan angka dengan banyak digit. Nilai k<sub>m</sub> tanpa satuan, laju yang melampaui persediaan zat, atau penetrasi jauh lebih besar daripada skala geometri harus memicu evaluasi ulang.</p>

</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Rekayasa Perpindahan Massa Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan pengeringan udara, perpindahan massa dalam saluran, absorpsi gas, dan pelepasan gas melalui cerobong. Perhitungan digunakan untuk menafsirkan koefisien perpindahan massa dan mengenali batas analisis yang memerlukan rujukan lanjutan.</p>

<details>
<summary><h3>A. Deskripsi masalah terpadu: pengeringan udara dan scrubber gas buang</h3></summary>

<p><strong>Brief:</strong> Rangkaian kasus dimulai dari pengondisian udara lembap dan berakhir pada pemeriksaan gas buang setelah pengolahan.</p>

<h4>Tujuan</h4>
<p>Menetapkan data proses minimum untuk menganalisis beban uap air pada pengering serta target pengurangan konsentrasi gas terlarut pada scrubber.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan suhu, tekanan, dan kelembapan udara masuk serta laju alirnya.</li>
<li>Hitung beban penguapan dari laju umpan dan perubahan kadar air bahan.</li>
<li>Tetapkan konsentrasi gas masuk, konsentrasi sasaran keluar, dan kondisi cairan penyerap.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan rasio kelembapan Y, dalam kilogram uap air per kilogram udara kering; laju udara kering G; dan laju air yang diuapkan ṁ<sub>evap</sub>. Untuk scrubber, y<sub>in</sub> dan y<sub>out</sub> adalah fraksi mol gas terlarut pada gas masuk dan keluar, sedangkan η adalah fraksi penghilangan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan Y dari keadaan udara, lalu hitung kebutuhan penguapan dengan ṁ<sub>evap</sub> = G(Y<sub>out</sub> − Y<sub>in</sub>). Hitung efisiensi scrubber sebagai η = (y<sub>in</sub> − y<sub>out</sub>)/y<sub>in</sub>. Urutannya ialah menetapkan basis alir, menyusun neraca air, kemudian menetapkan spesifikasi emisi dan memeriksa konsistensi satuan. Pendekatan kasus terpadu ini mengikuti pembahasan peralatan dan proses pada Treybal edisi ketiga [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika G = 1,0 kg/s, Y<sub>in</sub> = 0,010, dan Y<sub>out</sub> = 0,020 kg/kg udara kering, kebutuhan penguapan adalah 1,0(0,020 − 0,010) = 0,010 kg/s. Jika y<sub>in</sub> = 0,010 dan sasaran y<sub>out</sub> = 0,002, efisiensi penghilangan yang diperlukan ialah 0,80 atau 80%. Latihan: ulangi neraca saat laju udara naik 25% dengan rasio kelembapan yang sama.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak merinci psikrometri lengkap, perubahan sifat bahan, ataupun kesetimbangan kimia gas-cair. Asumsi keadaan tunak dan data yang diberikan harus diperiksa sebelum dipakai untuk desain.</p>

<h4>Keterkaitan</h4>
<p>Besaran masukan ini menjadi dasar analisis difusi pada subbab B, koefisien saluran pada subbab C, serta pemeriksaan kinerja scrubber dan cerobong pada subbab D–E.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan laju udara basah sebagai basis G tanpa konversi dapat membuat neraca air keliru. Kesalahan lain ialah menyebut penurunan konsentrasi sebagai efisiensi tanpa membaginya dengan konsentrasi masuk.</p>

</details>

<details>
<summary><h3>B. Analisis difusi molekuler dan skala penetrasi komponen kritis</h3></summary>

<p><strong>Brief:</strong> Difusi molekuler mengangkut komponen melalui gradien konsentrasi, sementara aliran fluida dan lapisan batas menentukan jarak serta waktu perpindahan yang relevan.</p>

<h4>Tujuan</h4>
<p>Mengevaluasi difusivitas gas–uap pada kondisi operasi dan menafsirkan apakah tahanan lapisan batas berpotensi mengendalikan laju perpindahan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hubungkan fluks dengan gradien konsentrasi melalui hukum Fick.</li>
<li>Bedakan difusivitas D<sub>AB</sub> dari koefisien perpindahan massa k<sub>m</sub>.</li>
<li>Gunakan skala penetrasi sebagai perkiraan jarak difusi selama waktu kontak.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D<sub>AB</sub> adalah difusivitas komponen A dalam B (m²/s), J<sub>A</sub> fluks molar (mol m⁻² s⁻¹), dan δ ketebalan lapisan batas (m). Skala penetrasi ℓ<sub>p</sub> memperkirakan jarak yang dapat dijangkau difusi selama waktu t; skala ini bukan pengukuran langsung ketebalan lapisan batas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk difusi satu dimensi sederhana, J<sub>A</sub> = −D<sub>AB</sub> dC<sub>A</sub>/dx. Untuk pendekatan lapisan batas dengan gradien rata-rata, N<sub>A</sub> ≈ k<sub>m</sub>(C<sub>A,i</sub> − C<sub>A,b</sub>) dan k<sub>m</sub> ≈ D<sub>AB</sub>/δ. Perkirakan ℓ<sub>p</sub> ≈ √(D<sub>AB</sub>t), kemudian bandingkan dengan ukuran karakteristik geometri. Sifat difusi dan penerapan hukum Fick dirujuk pada Cussler edisi ketiga [S2].</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil D<sub>AB</sub> = 2,0 × 10⁻⁵ m²/s dan waktu kontak t = 0,50 s. Maka ℓ<sub>p</sub> ≈ √(2,0 × 10⁻⁵ × 0,50) = 3,16 × 10⁻³ m, atau 3,16 mm. Jika δ diperkirakan 1,0 mm, k<sub>m</sub> ≈ 0,020 m/s. Latihan: hitung kembali ℓ<sub>p</sub> untuk waktu kontak empat kali lebih lama.</p>

<h4>Batas Cakupan</h4>
<p>Perkiraan tersebut mengandaikan difusi Fickian dengan sifat konstan dan geometri sederhana. Ia tidak mewakili difusi multikomponen, reaksi cepat, atau perubahan fase tanpa model tambahan.</p>

<h4>Keterkaitan</h4>
<p>Hasilnya membantu memberi makna fisik pada k<sub>m</sub> dari korelasi aliran di subbab C dan pada pembagian tahanan gas-cair di subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan ℓ<sub>p</sub> dengan panjang pipa mengabaikan waktu kontak dan geometri. Selain itu, tanda negatif pada hukum Fick menunjukkan arah fluks menuruni gradien, bukan nilai fluks yang negatif dalam semua keadaan.</p>

</details>

<details>
<summary><h3>C. Perhitungan Re, Sc, Sh, Le, dan koefisien k<sub>m</sub> saluran pipa</h3></summary>

<p><strong>Brief:</strong> Kasus pipa menunjukkan cara menghubungkan kondisi aliran dengan perpindahan massa dan membandingkan dua pendekatan estimasi k<sub>m</sub>.</p>

<h4>Tujuan</h4>
<p>Menghitung kelompok tak berdimensi dan koefisien perpindahan massa pada pipa, sambil membedakan kondisi operasi yang diberikan dari kasus pembanding.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan diameter, kecepatan, viskositas, dan difusivitas yang sesuai untuk Re dan Sc.</li>
<li>Tentukan Sh dari korelasi yang dinyatakan untuk geometri serta rezim aliran terkait.</li>
<li>Bandingkan k<sub>m</sub> hasil korelasi massa dengan estimasi analogi Chilton–Colburn.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Re = ud/ν, Sc = ν/D<sub>AB</sub>, Sh = k<sub>m</sub>d/D<sub>AB</sub>, Le = α/D<sub>AB</sub> = Sc/Pr, dengan ν viskositas kinematik, α difusivitas termal, dan Pr bilangan Prandtl. Nilai Sh bergantung pada korelasi dan syarat penerapannya; Le menghubungkan difusi panas dan massa.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk prosedur pipa d = 50 mm dan u = 2 m/s, hasil yang ditetapkan ialah Sh = 20,82 dan k<sub>m</sub> = 0,01083 m/s. Gunakan k<sub>m</sub> = ShD<sub>AB</sub>/d untuk memperoleh koefisien dari Sh. Pada pembandingan analogi Chilton–Colburn, nilai h = 15 memberikan k<sub>m</sub> = 0,01402 m/s. Sebagai kondisi terpisah, data d = 50 mm dan u = 4 m/s menghasilkan Re = 12.821, Sc = 0,600, Sh = 36,25, dan k<sub>m</sub> = 0,01885 m/s. Prosedur kelompok tak berdimensi merujuk Incropera edisi kedelapan [S1].</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada kasus u = 2 m/s, selisih estimasi terhadap hasil analogi ialah 0,01402 − 0,01083 = 0,00319 m/s. Nilai analogi sekitar 29,5% lebih tinggi daripada hasil korelasi massa, dengan 0,01083 m/s sebagai penyebut. Latihan: hitung persentase selisih dengan memakai nilai analogi sebagai penyebut dan nyatakan basisnya.</p>

<h4>Batas Cakupan</h4>
<p>Data kecepatan 2 m/s dan 4 m/s adalah dua kondisi kasus yang berbeda, bukan satu perhitungan yang harus menghasilkan Sh sama. Korelasi dan analogi tidak menggantikan validasi kondisi masuk, sifat fluida, atau efek panjang masuk.</p>

<h4>Keterkaitan</h4>
<p>Koefisien pipa memberi kerangka perbandingan bagi koefisien film pada absorpsi; namun tahanan kolom juga mencakup sisi cair dan luas antarmuka.</p>

<h4>Kesalahan umum</h4>
<p>Mencampur hasil u = 2 m/s dengan Re untuk u = 4 m/s menghasilkan pasangan data yang tidak konsisten. Kekeliruan lain ialah menganggap analogi panas-massa harus identik dengan korelasi Sh.</p>

</details>

<details>
<summary><h3>D. Penentuan tahanan dominan pada kolom absorpsi countercurrent</h3></summary>

<p><strong>Brief:</strong> Pada absorpsi berlawanan arah, gas dan cairan bergerak saling berlawanan; laju perpindahan dipengaruhi tahanan film, gaya pendorong, dan luas kontak efektif.</p>

<h4>Tujuan</h4>
<p>Mengenali tahanan dominan dan menilai apakah peningkatan laju cairan atau penambahan luas packing lebih tepat untuk meningkatkan kinerja.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bedakan tahanan perpindahan pada sisi gas dan sisi cair.</li>
<li>Gunakan profil konsentrasi dan koefisien film untuk menilai kendali proses.</li>
<li>Uji pengaruh luas packing dengan mempertimbangkan distribusi cairan dan hidrodinamika.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>K<sub>G</sub>a dan K<sub>L</sub>a menyatakan koefisien perpindahan massa keseluruhan berbasis gas atau cairan per volume packing; a adalah luas antarmuka efektif per volume. Dalam model tahanan seri, 1/K keseluruhan berkaitan dengan jumlah tahanan film setelah koefisien dikonversi ke basis gaya pendorong yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulailah dengan menyatakan hukum laju N<sub>A</sub> = KΔC<sub>lm</sub> atau bentuk ekuivalen berbasis tekanan parsial. Susun tahanan film gas dan cair pada basis yang konsisten, lalu bandingkan kontribusinya. Pada kasus terpadu ini, tahanan dominan dinyatakan berada pada absorpsi countercurrent. Karena itu, evaluasi lebih dahulu apakah penambahan luas packing meningkatkan luas antarmuka efektif; kenaikan laju cair tidak otomatis memperbaiki efisiensi bila distribusi atau kapasitas kolom menjadi pembatas. Pembahasan absorpsi dan packing merujuk Treybal edisi ketiga [S4].</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan model ilustratif memberikan R<sub>G</sub> = 2 dan R<sub>L</sub> = 8 dalam satuan tahanan yang sama. Jumlahnya 10; fraksi tahanan cair ialah 8/10 = 0,80. Pengurangan R<sub>L</sub> sebesar 25% menurunkan jumlah menjadi 2 + 6 = 8, sedangkan pengurangan R<sub>G</sub> sebesar 25% menghasilkan 1,5 + 8 = 9,5. Latihan: bandingkan dampak penggandaan luas antarmuka jika tahanan cair tetap dominan.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tahanan bersifat ilustratif, bukan data desain kolom. Kesimpulan operasional perlu diperiksa terhadap pembasahan packing, flooding, distribusi aliran, kesetimbangan, serta kemungkinan reaksi.</p>

<h4>Keterkaitan</h4>
<p>Koefisien film dari subbab C membantu membingkai laju lokal, sedangkan konsentrasi sasaran subbab A menentukan gaya pendorong yang tersedia.</p>

<h4>Kesalahan umum</h4>
<p>Menaikkan laju cairan tanpa memeriksa flooding dapat menurunkan kapasitas gas dan memperburuk operasi. Menafsirkan koefisien individual sebagai koefisien keseluruhan juga mengabaikan tahanan seri.</p>

</details>

<details>
<summary><h3>E. Evaluasi dampak pada cerobong pembuangan dan kondisi ambien</h3></summary>

<p><strong>Brief:</strong> Suhu gas keluar perlu diperiksa terhadap titik embun dinding cerobong agar risiko pengembunan dan dampaknya pada operasi tidak diabaikan.</p>

<h4>Tujuan</h4>
<p>Berdasarkan Welty edisi ketujuh [S3], memeriksa konsistensi suhu gas keluar dengan kondisi titik embun di dinding cerobong serta mengenali data yang dibutuhkan untuk penilaian ambien.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bedakan titik embun gas dari suhu gas rata-rata.</li>
<li>Bandingkan suhu dinding lokal dengan titik embun komponen yang dapat mengembun.</li>
<li>Catat bahwa evaluasi dispersi ambien memerlukan data meteorologi dan geometri cerobong.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>T<sub>g,out</sub> adalah suhu gas keluar, T<sub>w</sub> suhu dinding lokal, dan T<sub>dp</sub> titik embun campuran terkait. Pengembunan mungkin terjadi bila T<sub>w</sub> berada di bawah T<sub>dp</sub>; membandingkan T<sub>g,out</sub> saja dengan titik embun tidak selalu cukup untuk mengetahui suhu dinding.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan komposisi serta tekanan parsial komponen yang dapat mengembun, lalu cari T<sub>dp</sub> dari hubungan kesetimbangan yang sesuai. Perkirakan profil suhu dinding dengan data perpindahan panas, bukan menyamakannya dengan suhu gas. Periksa margin ΔT = T<sub>w</sub> − T<sub>dp</sub> di lokasi terdingin. Jika ΔT &lt; 0, risiko kondensasi perlu dikaji. Pemeriksaan termal cerobong dan implikasi kondisi keluar dirujuk pada Welty edisi ketujuh [S3].</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk contoh ilustratif, jika T<sub>dp</sub> = 55 °C dan T<sub>w</sub> = 48 °C, maka ΔT = −7 °C sehingga kondisi dinding berada di bawah titik embun. Ini menunjukkan potensi pengembunan, bukan kepastian laju kondensat. Latihan: tentukan margin bila suhu dinding dinaikkan menjadi 60 °C dan jelaskan batas kesimpulannya.</p>

<h4>Batas Cakupan</h4>
<p>Data numerik contoh bukan hasil pengukuran cerobong tertentu. Penilaian konsentrasi ambien memerlukan model dispersi, laju emisi, kecepatan angin, stabilitas atmosfer, dan kondisi lokasi.</p>

<h4>Keterkaitan</h4>
<p>Komposisi gas keluaran scrubber dari subbab D menjadi masukan untuk titik embun, sementara sasaran emisi subbab A menentukan komposisi yang harus diperiksa.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap gas yang lebih hangat daripada titik embun pasti tidak mengembun mengabaikan pendinginan lokal pada dinding. Mengabaikan tekanan parsial juga dapat menghasilkan titik embun yang tidak mewakili campuran aktual.</p>

</details>

<details>
<summary><h3>F. Ringkasan batas keilmuan dan rujukan pendalaman lanjutan</h3></summary>

<p><strong>Brief:</strong> Rangkuman ini memisahkan hasil yang dapat ditentukan dengan neraca dan korelasi dasar dari persoalan yang memerlukan model serta data lebih lengkap.</p>

<h4>Tujuan</h4>
<p>Mengarahkan pembaca memilih metode lanjutan secara tepat tanpa memperluas kesimpulan perhitungan ilustratif melampaui asumsi yang digunakan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kenali kebutuhan data sifat, kondisi batas, dan rentang validitas korelasi.</li>
<li>Bedakan neraca makroskopik dari kinetika reaksi dan kesetimbangan multikomponen.</li>
<li>Gunakan Buku 53 untuk pendalaman psikrometri lengkap.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Model neraca menggambarkan konservasi massa dan energi; model laju menghubungkan fluks dengan gaya pendorong; model kinetika menyatakan laju reaksi sebagai fungsi keadaan. Simbol k<sub>m</sub>, K, dan Y dalam bab ini hanya berlaku menurut definisi basis lokal yang dinyatakan, sehingga tidak boleh dipertukarkan tanpa konversi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sebelum menerima hasil, periksa dimensi setiap suku, basis laju, kondisi batas, dan kesesuaian korelasi. Untuk pengeringan, lengkapi hubungan psikrometri serta neraca energi; rujukan pendalaman yang diarahkan dalam bab ini ialah Buku 53. Untuk reaksi gas-cair dan adsorpsi penuh, gunakan literatur teknik kimia yang membahas kesetimbangan, kinetika, dan perpindahan massa terkopel. Dasar kelompok tak berdimensi dapat ditelusuri melalui Incropera edisi kedelapan [S1], sedangkan difusi molekuler melalui Cussler edisi ketiga [S2].</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika hasil neraca memberikan laju penguapan 0,010 kg/s, tetapi tidak tersedia suhu masuk, tekanan, atau kelembapan relatif, neraca massa tersebut tetap dapat dibaca sebagai hasil berbasis Y yang diasumsikan; kebutuhan energi pengering belum dapat ditetapkan secara unik. Latihan: daftarkan tiga data tambahan yang dibutuhkan untuk menghitung beban panas dan jelaskan fungsi tiap data.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menyediakan desain rinci peralatan, validasi eksperimental, kinetika reaksi terperinci, atau model adsorpsi lengkap. Angka kasus hanya berlaku pada kondisi dan prosedur yang dinyatakan.</p>

<h4>Keterkaitan</h4>
<p>Subbab A–E membangun alur dari spesifikasi proses menuju difusi, estimasi koefisien, analisis absorpsi, dan pemeriksaan termal cerobong; bagian ini menetapkan batas interpretasinya.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap banyaknya angka signifikan menjamin ketelitian fisik dapat menyesatkan bila sifat atau kondisi batas tidak diketahui. Memperluas korelasi di luar rentang validitasnya juga tidak dapat dibenarkan hanya karena hasilnya tampak masuk akal.</p>

</details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2017). <em>Fundamentals of Heat and Mass Transfer</em> (8th ed.). Wiley. ISBN 978-1-119-35388-1. <a href="https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881R150">https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881R150</a></li>
  <li><strong>[S2]</strong> Cussler, E. L. (2009). <em>Diffusion: Mass Transfer in Fluid Systems</em> (3rd ed.). Cambridge University Press. ISBN 978-0-521-87121-1. <a href="https://www.cambridge.org/highereducation/books/diffusion/52ADCBD2746CA771AFF0CC572CE190A6">https://www.cambridge.org/highereducation/books/diffusion/52ADCBD2746CA771AFF0CC572CE190A6</a></li>
  <li><strong>[S3]</strong> Welty, J., Rorrer, G. L., &amp; Foster, D. G. (2019). <em>Fundamentals of Momentum, Heat, and Mass Transfer</em> (7th ed.). Wiley. ISBN 978-1-119-49541-3. <a href="https://www.wiley.com/en-us/shop/general-introductory-chemical-engineering/fundamentals-of-momentum-heat-and-mass-transfer-7th-edition-p-9781119495413">https://www.wiley.com/en-us/shop/general-introductory-chemical-engineering/fundamentals-of-momentum-heat-and-mass-transfer-7th-edition-p-9781119495413</a></li>
  <li><strong>[S4]</strong> Treybal, R. E. (1980). <em>Mass-Transfer Operations</em> (3rd ed.). McGraw-Hill. ISBN 978-0-07-065176-0. <a href="https://www.biblio.com/book/mass-transfer-operations-3rd-edition-treybal/d/446037196">https://www.biblio.com/book/mass-transfer-operations-3rd-edition-treybal/d/446037196</a></li>
</ul>
