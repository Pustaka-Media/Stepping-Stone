<h1>Blueprint Buku 04: Difusi Material: Atom yang Pindah</h1>

<p><strong>Bidang:</strong> 02. Teknik Mesin | <strong>Cabang:</strong> Material dan Metalurgi | <strong>Rumpun:</strong> Ilmu dan Rekayasa Material</p>
<p><strong>Versi:</strong> v2 (Upgrade Substantif &amp; Verifikasi Perhitungan Python) | <strong>Tanggal:</strong> 2026-12-25</p>
<p><strong>Batas Cakupan:</strong> Difusi pengantar dan mekanisme (vacancy, interstisial); Hukum Fick I dan II dalam bentuk umum; difusivitas, energi aktivasi, dan pengaruh suhu; difusi interstisial versus substitusional; aplikasi pengantar homogenisasi, karburizing, nitridasi, dan sintering; difusi di paduan baja. TIDAK membahas proses perlakuan panas industri penuh (milik rumpun Perlakuan Panas dan Pengerasan di Material dan Metalurgi) dan TIDAK membahas metalurgi serbuk serta sintering penuh (milik rumpun Metalurgi Serbuk dan Material Maju di Material dan Metalurgi).</p>

<details>
<summary><h2>Peta Sumber Primer &amp; Daftar Pustaka</h2></summary>
<ul>
<li><strong>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018).</strong> <em>Materials Science and Engineering: An Introduction</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-32159-0. Digunakan untuk mekanisme vacancy/interstisial, Hukum Fick I &amp; II, tabel D0/Qd (Tabel 5.2), efek Kirkendall, dan karburizing baja.</li>
<li><strong>Shackelford, J. F. (2021).</strong> <em>Introduction to Materials Science for Engineers</em> (9th ed.). Pearson. ISBN 978-0-13-565012-7. Digunakan untuk perbandingan lintas kelas material (logam, keramik, polimer), permeasi membran, teknik karakterisasi difusi, serta konteks rekayasa.</li>
<li><strong>Askeland, D. R., &amp; Wright, W. J. (2016).</strong> <em>The Science and Engineering of Materials</em> (7th ed.). Cengage Learning. ISBN 978-1-305-07676-1. Digunakan untuk difusi jalur cepat, homogenisasi coran/SDAS, dekarburisasi, oksidasi parabolik, dan kestabilan mikrostruktur paduan.</li>
</ul>
</details>

<h2>Daftar Bab Buku 04</h2>

<details>
<summary><h2>Bab 1: Fenomena Difusi dalam Padatan dan Peta Konsep Buku</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perpindahan massa tingkat atom dalam padatan, alasan termodinamika di baliknya, serta batas cakupan buku terhadap rumpun perlakuan panas dan metalurgi serbuk.</p>
  <details>
  <summary><h3>A. Mengapa Atom Berpindah di Dalam Padatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan konsep difusi sebagai gerakan acak atom yang dipicu energi termal dan menghasilkan perpindahan neto akibat gradien konsentrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep difusi sebagai gerakan acak atom yang dipicu energi termal dan menghasilkan perpindahan neto akibat gradien konsentrasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan gerak acak atom (random walk) vs fluks neto menuju konsentrasi lebih rendah; contoh pasangan difusi Cu–Ni.</p>
  <h4>Definisi &amp; notasi</h4><p>Difusi = perpindahan massa melalui migrasi atom; pasangan difusi (diffusion couple); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi dua spesies atom yang bersentuhan, 2) tentukan keberadaan gradien konsentrasi dan suhu yang cukup tinggi, 3) amati pelebaran zona transisi antar-muka seiring waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat batang tembaga murni dan nikel murni ditekan bersama lalu dipanaskan pada suhu tinggi selama puluhan jam, terbentuk lapisan paduan Cu–Ni kontinu di antara keduanya. Latihan: sebutkan dua syarat fisik utama agar difusi neto dapat teramati secara berarti pada logam padat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konveksi fluida atau difusi gas bebas (lihat rumpun Perpindahan Kalor dan Massa).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi seluruh pembahasan mekanisme atomik Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap atom padatan benar-benar diam membeku selama logam tidak mencair.</p>
  </details>
  <details>
  <summary><h3>B. Posisi Buku terhadap Rumpun Ilmu dan Aplikasi Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan hubungan antara dasar difusi di buku ini dengan rumpun Perlakuan Panas dan Pengerasan serta Metalurgi Serbuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara dasar difusi di buku ini dengan rumpun Perlakuan Panas dan Pengerasan serta Metalurgi Serbuk.</p>
  <h4>Poin bahasan</h4><p>Batas tegas: buku ini membahas fisika difusi, Hukum Fick, dan pengantar karburizing/homogenisasi/sintering tanpa mengulang prosedur pabrik penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur rumpun: Ilmu dan Rekayasa Material (Buku 04) → Perlakuan Panas &amp; Metalurgi Serbuk; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pelajari mekanisme dan perhitungan Fick di buku ini, 2) gunakan hasilnya sebagai prasyarat saat membaca perlakuan panas baja, 3) hindari lompatan ke resep dapur industri sebelum paham profil konsentrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang memahami persamaan kedalaman difusi karbon di sini dapat langsung mengevaluasi waktu pemanasan tungku pada rumpun Perlakuan Panas tanpa menebak-nebak durasi. Latihan: sebutkan dua topik praktis yang sengaja diserahkan ke rumpun lain.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses perlakuan panas industri penuh maupun metalurgi serbuk penuh.</p>
  <h4>Keterkaitan</h4><p>Menetapkan ekspektasi pembaca sejak bab pembuka.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan teori dasar koefisien difusi dengan SOP tungku industri tertentu.</p>
  </details>
  <details>
  <summary><h3>C. Difusi Mandiri (Self-Diffusion) vs Interdifusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan perpindahan atom sejenis menggunakan isotop pelacak dari perpindahan antar-spesies berbeda pada paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perpindahan atom sejenis menggunakan isotop pelacak dari perpindahan antar-spesies berbeda pada paduan.</p>
  <h4>Poin bahasan</h4><p>Peran isotop radioaktif untuk mengamati difusi mandiri dan pergeseran antarmuka Matano pada interdifusi.</p>
  <h4>Definisi &amp; notasi</h4><p>D* = koefisien difusi pelacak (tracer); interdifusi = perpindahan dua spesies berbeda; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah gradien kimia melibatkan spesies berbeda atau hanya perbedaan isotop, 2) pilih model D mandiri untuk logam murni, 3) gunakan koefisien interdifusi untuk pasangan paduan biner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada logam besi murni yang diberi isotop Fe-55 tipis di permukaan, atom besi tetap berpindah ke dalam meski tidak ada perbedaan unsur kimia. Latihan: mengapa self-diffusion tidak menghasilkan perubahan komposisi kimia yang dapat dilihat mikroskop optik?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci metode instrumentasi deteksi radiasi isotop.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembedaan laju difusi yang diukur pada Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira difusi hanya terjadi ketika dua logam berbeda jenis disentuhkan bersama.</p>
  </details>
  <details>
  <summary><h3>D. Energi Termal dan Ambang Suhu Difusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan temperatur absolut dengan getaran kisi atom yang melampaui penghalang energi lompatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan temperatur absolut dengan getaran kisi atom yang melampaui penghalang energi lompatan.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis suhu homolog T/T_m untuk memperkirakan apakah difusi substitusional sudah aktif atau masih terabaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>T_h = T / T_m (dalam Kelvin, dengan T_m lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi suhu operasi dan suhu leleh ke satuan Kelvin, 2) hitung rasio T/T_m, 3) nilai apakah logam berada di rezim difusi lambat (T_h di bawah 0,3) atau aktif (T_h di atas 0,4–0,5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja dengan T_m ≈ 1.800 K, pada suhu ruang 300 K nilai T_h = 0,17 sehingga difusi substitusional praktis berhenti; pada 1.173 K (900 °C) nilai T_h = 0,65 sehingga difusi sangat aktif. Latihan: hitung rasio T_h aluminium (T_m = 933 K) saat dipanaskan pada 300 °C / 573 K (kunci: 0,61).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika statistik kuantum getaran fonon.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke persamaan Arrhenius pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai suhu dalam derajat Celsius saat menghitung rasio suhu homolog T/T_m.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Peran Gradien Konsentrasi dan Potensial Kimia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara kualitatif bahwa gaya penggerak sejati difusi adalah gradien potensial kimia, bukan hanya konsentrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif bahwa gaya penggerak sejati difusi adalah gradien potensial kimia, bukan hanya konsentrasi.</p>
  <h4>Poin bahasan</h4><p>Konsep difusi menanjak (uphill diffusion) singkat sebagai pengecualian ketika aktivitas kimia tidak sejalan dengan konsentrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Δμ = gradien potensial kimia; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan pendekatan gradien konsentrasi untuk larutan encer/ideal, 2) waspadai penyimpangan pada paduan multi-komponen pekat (seperti baja paduan tinggi), 3) periksa apakah fase stabil berbeda menyebabkan pemisahan atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada larutan biner ideal Cu–Ni, atom selalu mengalir dari daerah kaya ke daerah miskin; namun pada beberapa baja paduan dengan unsur Si dan C, karbon dapat terdorong menjauhi daerah kaya silikon. Latihan: sebutkan satu alasan mengapa gradien konsentrasi saja kadang belum cukup menjelaskan arah perpindahan atom.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan formulasi termodinamika potensial kimia multi-komponen secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pengantar dan mengantar ke mekanisme atomik (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap difusi mustahil terjadi melawan gradien konsentrasi dalam segala kondisi paduan nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Mekanisme Difusi Atomik: Kekosongan (Vacancy) dan Interstisial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan jalur fisik lompatan atom di dalam kisi kristal, baik melalui tempat kosong (vacancy) maupun melalui celah antar-atom (interstisial).</p>
  <details>
  <summary><h3>A. Mekanisme Kekosongan (Vacancy Diffusion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana atom induk atau atom substitusional berpindah dengan bertukar tempat bersama kekosongan kisi di sebelahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana atom induk atau atom substitusional berpindah dengan bertukar tempat bersama kekosongan kisi di sebelahnya.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan laju difusi kekosongan pada jumlah vacancy termal yang meningkat eksponensial terhadap temperatur.</p>
  <h4>Definisi &amp; notasi</h4><p>N_v / N = exp(−Q_v / (R · T)) (dengan T dalam Kelvin dan lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung fraksi kekosongan setimbang pada suhu tertentu memakai energi pembentukan Q_v, 2) bandingkan perubahan orde besar saat suhu dinaikkan, 3) pahami bahwa arah gerak kekosongan berlawanan arah gerak atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tembaga (Q_v ≈ 0,90 eV = 86.836 J/mol), fraksi vacancy di suhu ruang 298,15 K hanya 6,11 × 10^-16, namun melonjak menjadi 2,74 × 10^-4 pada 1.000 °C (1.273,15 K). Latihan: sebutkan mengapa kekosongan bertindak seperti pembawa ruang gerak bagi atom substitusional.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembentukan vacancy akibat radiasi energi tinggi.</p>
  <h4>Keterkaitan</h4><p>Mendasari laju difusi substitusional pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira atom logam besar bisa melompat langsung melewati atom padat di sebelahnya tanpa ruang kosong.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Interstisial (Interstitial Diffusion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan perpindahan atom berukuran kecil (H, C, N, O) yang melompat dari satu celah kisi ke celah kisi kosong di sebelahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perpindahan atom berukuran kecil (H, C, N, O) yang melompat dari satu celah kisi ke celah kisi kosong di sebelahnya.</p>
  <h4>Poin bahasan</h4><p>Alasan laju difusi interstisial jauh lebih cepat daripada mekanisme kekosongan: banyaknya celah kosong dan energi aktivasi migrasi yang rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Atom terlarut kecil (jari-jari r_solut jauh lebih kecil dari r_induk); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan rasio ukuran jari-jari atom terlarut terhadap atom matriks, 2) identifikasi apakah atom masuk ke celah oktahedral/tetrahedral, 3) perkirakan bahwa mekanisme ini tidak menunggu kehadiran vacancy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: atom karbon berjari-jari sekitar 0,071 nm sangat mudah melompat antar celah kisi besi (jari-jari 0,124 nm) dibanding atom nikel yang berukuran hampir sama dengan besi. Latihan: sebutkan tiga unsur non-logam yang lazim berdifusi secara interstisial pada baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci perhitungan geometri koordinasi kristalografi penuh (lihat Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kecepatan proses karburizing dan nitridasi yang dibahas pada Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi aktivasi difusi karbon di besi dengan difusi krom atau mangan di besi.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Pertukaran Langsung dan Cincin (Ring Mechanism)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai mengapa dua atom padat jarang bertukar posisi langsung akibat distorsi kisi yang terlalu besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai mengapa dua atom padat jarang bertukar posisi langsung akibat distorsi kisi yang terlalu besar.</p>
  <h4>Poin bahasan</h4><p>Perbandingan energi distorsi kisi antara pertukaran langsung (direct exchange), mekanisme cincin, dan mekanisme vacancy.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi aktivasi pertukaran langsung lebih tinggi jauh dibanding vacancy; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) visualisasikan celah ruang saat dua atom harus saling berpapasan dalam kisi rapat FCC, 2) bandingkan dengan lompatan satu atom ke ruang kosong vacancy, 3) simpulkan mekanisme dominan pada logam struktural.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada logam struktur rapat seperti tembaga dan aluminium (FCC), dua atom tetangga harus mendorong banyak atom di sekelilingnya untuk bertukar tempat langsung sehingga energi aktivasinya tidak menguntungkan dibanding jalur vacancy. Latihan: sebutkan alasan singkat mengapa mekanisme vacancy jauh lebih umum terjadi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamika molekuler untuk menghitung hambatan energi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta kemungkinan mekanisme atomik selain 2A dan 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh mekanisme teoretis terjadi dengan frekuensi yang sama di dalam logam padat.</p>
  </details>
  <details>
  <summary><h3>D. Peran Energi Pembentukan vs Energi Migrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan energi yang dibutuhkan untuk menciptakan ruang kosong (Q_v) dari energi untuk mendorong atom melompati pelana potensial (Q_m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan energi yang dibutuhkan untuk menciptakan ruang kosong (Q_v) dari energi untuk mendorong atom melompati pelana potensial (Q_m).</p>
  <h4>Poin bahasan</h4><p>Hubungan penjumlahan total energi aktivasi pada difusi kekosongan (Q_d = Q_v + Q_m) versus hanya Q_m pada difusi interstisial.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_d (vacancy) = Q_v + Q_m; Q_d (interstisial) ≈ Q_m; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali apakah spesies berdifusi lewat jalur vacancy atau interstisial, 2) pada jalur vacancy pisahkan faktor ketersediaan tempat kosong dan energi lompatan, 3) bandingkan besarnya Q_d dalam kJ/mol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karbon dalam besi FCC memiliki Q_d ≈ 148 kJ/mol karena tidak perlu membentuk vacancy, sedangkan difusi mandiri tembaga memiliki Q_d ≈ 197 kJ/mol karena harus membayar energi pembentukan vacancy sekaligus migrasi. Latihan: hitung rasio Q_d Cu terhadap Q_d C di besi FCC (kunci: 1,33).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kurva potensial interatomik secara kuantum.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar fisik eksponen Arrhenius pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira Q_d pada difusi interstisial juga wajib mengandung suku energi pembentukan vacancy.</p>
  </details>
  <details>
  <summary><h3>E. Difusi Jalur Cepat: Batas Butir, Dislokasi, dan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa atom berpindah jauh lebih cepat sepanjang cacat kisi berstruktur terbuka dibanding di dalam butir kristal utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa atom berpindah jauh lebih cepat sepanjang cacat kisi berstruktur terbuka dibanding di dalam butir kristal utuh.</p>
  <h4>Poin bahasan</h4><p>Urutan laju difusi: D_permukaan lebih besar dari D_batas_butir lebih besar dari D_dislokasi lebih besar dari D_kisi (bulk).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_permukaan di bawah Q_batas_butir di bawah Q_kisi; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi ukuran butir dan kepadatan cacat material, 2) perhatikan bahwa jalur cepat sangat dominan pada suhu menengah–rendah, 3) nilai dampak ukuran butir halus terhadap laju perpindahan atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja berbutir sangat halus yang dipanaskan pada suhu sedang, atom dapat bergerak menyusuri batas butir berkali-kali lipat lebih cepat dibanding menembus bagian tengah butir kristal. Latihan: urutkan tiga jalur difusi (kisi, permukaan, batas butir) dari yang paling lambat hingga paling cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model matematika difusi Fisher untuk batas butir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan cacat kristal (Buku 03) dengan laju difusi nyata Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai D kisi murni secara mentah untuk memprediksi difusi pada lapisan tipis nanokristalin bersuhu rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Difusi Interstisial vs Substitusional pada Sistem Paduan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan karakteristik laju, batas kelarutan, dan dampak rekayasa antara perpindahan atom interstisial dan atom substitusional.</p>
  <details>
  <summary><h3>A. Pengaruh Rasio Ukuran Atom dan Jenis Kisi Kristal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memprediksi perbedaan kecepatan difusi atom C dalam besi BCC (α) dibandingkan dalam besi FCC (γ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi perbedaan kecepatan difusi atom C dalam besi BCC (α) dibandingkan dalam besi FCC (γ).</p>
  <h4>Poin bahasan</h4><p>Kaitan faktor pengepakan atom (APF) dan keterbukaan ruang kisi BCC (0,68) terhadap FCC (0,74) pada kelincahan atom karbon.</p>
  <h4>Definisi &amp; notasi</h4><p>BCC APF = 0,68; FCC APF = 0,74; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi struktur kristal matriks pada suhu operasi, 2) bandingkan energi aktivasi spesies interstisial yang sama pada kedua kisi, 3) hitung rasio koefisien difusi D pada satu suhu pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 900 °C (1.173,15 K), difusi karbon dalam besi BCC (D = 1,70 × 10^-10 m^2/s) sekitar 28,7 kali lebih cepat daripada dalam besi FCC (D = 5,91 × 10^-12 m^2/s) karena struktur BCC lebih terbuka. Latihan: sebutkan mengapa karburizing tetap dilakukan pada fase FCC meski D di BCC lebih besar (petunjuk: kelarutan karbon).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung volume polihedral interstitial menggunakan geometri kristal 3D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur kristal (Buku 02) dengan aplikasi paduan baja (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa fase dengan koefisien difusi lebih cepat otomatis memiliki kelarutan maksimum yang lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Orde Besar Koefisien Difusi Interstisial vs Substitusional</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengkuantifikasi selisih beberapa orde besar antara pergerakan atom karbon/nitrogen dibanding logam paduan seperti krom atau nikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi selisih beberapa orde besar antara pergerakan atom karbon/nitrogen dibanding logam paduan seperti krom atau nikel.</p>
  <h4>Poin bahasan</h4><p>Implikasi rekayasa: homogenisasi unsur paduan logam membutuhkan waktu jauh lebih lama dan suhu lebih tinggi dibanding karburizing.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh pada 900 °C: C di FCC Fe ≈ 5,91 × 10^-12 m^2/s vs self-diff Cu di 1.000 °C ≈ 1,65 × 10^-13 m^2/s; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil nilai D0 dan Qd masing-masing pasangan unsur, 2) hitung D pada suhu proses yang sama, 3) bandingkan waktu difusi yang berbanding terbalik dengan D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 500 °C (773,15 K), nitrogen dalam besi BCC memiliki D = 2,15 × 10^-12 m^2/s sedangkan difusi mandiri tembaga hanya 9,80 × 10^-19 m^2/s (berselisih lebih dari enam orde besar). Latihan: jika D suatu unsur 100 kali lebih kecil pada jarak target sama, berapa kali lipat waktu yang dibutuhkan? (kunci: 100 kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun tabel lengkap seluruh unsur paduan tabel periodik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman waktu proses pada homogenisasi (Bab 11) dan karburizing (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh unsur paduan dalam baja bergerak dengan kecepatan yang sebanding selama pemanasan.</p>
  </details>
  <details>
  <summary><h3>C. Batas Kelarutan Padat dan Pengaruh Interaksi Kimia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami mengapa keberadaan unsur terlarut tinggi dapat mengubah energi aktivasi dan batas fase selama difusi berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa keberadaan unsur terlarut tinggi dapat mengubah energi aktivasi dan batas fase selama difusi berlangsung.</p>
  <h4>Poin bahasan</h4><p>Pembentukan endapan karbida atau senyawa antar-logam saat konsentrasi difusi melewati batas kelarutan padat.</p>
  <h4>Definisi &amp; notasi</h4><p>C_maks = batas kelarutan pada diagram fase; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa diagram fase biner pada suhu pemanasan, 2) pastikan konsentrasi permukaan C_s berada dalam satu fase padat tunggal bila memakai solusi Fick II standar, 3) waspadai terbentuknya lapisan senyawa baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proses karburizing gas, potensial karbon harus dikontrol agar tetap di daerah austenit tunggal; jika terlalu tinggi, akan muncul jaringan karbida getas di batas butir. Latihan: sebutkan risiko metalurgi jika konsentrasi karbon permukaan melampaui batas kelarutan austenit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembacaan penuh diagram fase Fe–Fe3C (lihat buku diagram fase).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat batas difusi dengan realitas industri baja.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus error function Fick II melintasi dua daerah fase berbeda tanpa koreksi antarmuka.</p>
  </details>
  <details>
  <summary><h3>D. Efek Kirkendall dan Pergeseran Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan pengamatan klasik bahwa laju difusi dua unsur substitusional yang tidak sama menimbulkan aliran balik vacancy dan porositas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengamatan klasik bahwa laju difusi dua unsur substitusional yang tidak sama menimbulkan aliran balik vacancy dan porositas.</p>
  <h4>Poin bahasan</h4><p>Pemasangan kawat penanda molibdenum pada pasangan Cu–Zn (kuningan) untuk membuktikan difusi vacancy.</p>
  <h4>Definisi &amp; notasi</h4><p>J_A tidak sama dengan J_B → J_v = −(J_A + J_B); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan difusivitas intrinsik kedua logam (misal D_Zn lebih besar dari D_Cu), 2) identifikasi sisi yang kehilangan atom bersih (kelebihan vacancy), 3) perhatikan potensi terbentuknya pori Kirkendall.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pasangan difusi tembaga dan kuningan, atom seng keluar lebih cepat dibanding atom tembaga masuk sehingga penanda inert bergeser menuju sisi kuningan dan muncul rongga mikroskopis. Latihan: sebutkan dampak buruk pori Kirkendall pada sambungan las logam berbeda jenis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Darken secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bukti eksperimental nyata atas mekanisme vacancy (Bab 2A).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pasangan dua logam substitusional selalu berdifusi bolak-balik pada laju yang persis sama.</p>
  </details>
  <details>
  <summary><h3>E. Studi Pemilihan Suhu Berdasarkan Jenis Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan pemahaman interstisial vs substitusional untuk memperkirakan rentang suhu kerja yang masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemahaman interstisial vs substitusional untuk memperkirakan rentang suhu kerja yang masuk akal.</p>
  <h4>Poin bahasan</h4><p>Ringkasan: interstisial aktif di suhu menengah (misal 500–950 °C untuk N/C di Fe), substitusional menuntut suhu tinggi mendekati 0,6–0,85 T_m.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu praktis vs Q_d; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan spesies mana yang ingin digerakkan (misal karbon atau atom logam paduan), 2) cek nilai D pada dua kandidat suhu, 3) pilih suhu paling rendah yang masih memberi durasi proses ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nitridasi baja dapat berhasil di sekitar 500 °C karena nitrogen berdifusi cepat secara interstisial, sementara homogenisasi segregasi krom pada baja cor menuntut suhu jauh di atas 1.000 °C. Latihan: mengapa menaikkan suhu sedikit saja sering memangkas waktu tungku hingga setengahnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya energi tungku maupun deformasi komponen akibat suhu terlalu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan mekanisme sebelum masuk ke formulasi Hukum Fick I (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan segregasi atom krom pada baja cor dengan pemanasan suhu rendah 500 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hukum Fick I: Difusi Keadaan Tunak (Steady-State)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan melatih penggunaan Hukum Fick I untuk kasus profil konsentrasi yang tidak berubah terhadap waktu.</p>
  <details>
  <summary><h3>A. Definisi Fluks Difusi (J) dan Satuan SI</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung laju perpindahan massa per satuan luas per satuan waktu secara konsisten dalam satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju perpindahan massa per satuan luas per satuan waktu secara konsisten dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Hubungan massa M, luas penampang tegak lurus A, dan waktu t dalam aliran difusi tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>J = M / (A · t) dengan satuan kg/(m^2·s), untuk A dan t lebih besar dari 0; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan massa M dalam kg, luas penampang A dalam m^2, dan durasi t dalam detik, 2) bagi M dengan hasil kali A dan t, 3) interpretasikan tanda negatif pada bentuk diferensial sebagai arah dari konsentrasi tinggi ke rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gas bermassa 0,036 kg menembus membran seluas 0,02 m^2 dalam 3.600 detik secara konstan, maka fluks J = 0,036 / (0,02 × 3.600) = 5,0 × 10^-4 kg/(m^2·s). Latihan: hitung massa total yang menembus membran dalam 2 jam jika J = 1,25 × 10^-8 kg/(m^2·s) dan A = 0,5 m^2 (kunci: 4,5 × 10^-5 kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluks konveksi atau fluks listrik ion.</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran utama pada persamaan Hukum Fick I (4B).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi satuan waktu dari jam menjadi detik atau luas dari cm^2 ke m^2.</p>
  </details>
  <details>
  <summary><h3>B. Formulasi Hukum Fick I dan Gradien Konsentrasi Linear</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan persamaan linear keadaan tunak untuk pelat datar tipis dengan konsentrasi konstan di kedua sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan linear keadaan tunak untuk pelat datar tipis dengan konsentrasi konstan di kedua sisi.</p>
  <h4>Poin bahasan</h4><p>Arti fisis tanda negatif dan syarat profil konsentrasi garis lurus: tidak ada penumpukan atom di dalam pelat.</p>
  <h4>Definisi &amp; notasi</h4><p>J = −D · (dC/dx) ≈ −D · (C_2 − C_1) / (x_2 − x_1) (dengan x_2 lebih besar dari x_1); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan kondisi sistem telah mencapai tunak (profil C terhadap x lurus), 2) samakan satuan konsentrasi (kg/m^3), tebal pelat (m), dan D (m^2/s), 3) hitung fluks J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karbon melewati pelat baja setebal 10 mm (0,01 m) dengan C_1 = 1,2 kg/m^3, C_2 = 0,3 kg/m^3, dan D = 2,0 × 10^-10 m^2/s menghasilkan fluks J = −2,0 × 10^-10 × (0,3 − 1,2)/0,01 = 1,80 × 10^-8 kg/(m^2·s). Latihan: hitung fluks jika tebal pelat digandakan menjadi 20 mm dengan data lain tetap (kunci: 9,00 × 10^-9 kg/(m^2·s)).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada proses transien awal ketika profil konsentrasi masih melengkung.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat konseptual sebelum melangkah ke Hukum Fick II (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan %berat langsung di dalam rumus tanpa mengubahnya menjadi konsentrasi massa kg/m^3 atau mol/m^3.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Membran Gas dan Pemurnian Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan Hukum Fick I untuk menganalisis laju perembesan gas melalui dinding tipis logam atau polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Hukum Fick I untuk menganalisis laju perembesan gas melalui dinding tipis logam atau polimer.</p>
  <h4>Poin bahasan</h4><p>Pengaruh ketebalan dinding, perbedaan tekanan parsial (hukum Sieverts untuk gas diatomik), dan pilihan material membran.</p>
  <h4>Definisi &amp; notasi</h4><p>J = −D · (C_2 − C_1) / Δx (membran tipis Δx lebih besar dari 0); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan konsentrasi permukaan sisi masuk dan keluar membran, 2) pastikan tebal dinding seragam dan tidak berlubang, 3) hitung kebutuhan luas permukaan membran untuk mencapai target laju aliran massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membran pemisah nitrogen setebal 2 mm (0,002 m) dengan beda konsentrasi 0,5 kg/m^3 dan D = 5,0 × 10^-11 m^2/s menghasilkan J = 5,0 × 10^-11 × 0,5 / 0,002 = 1,25 × 10^-8 kg/(m^2·s). Latihan: sebutkan satu kerugian mekanis jika ketebalan membran dibuat terlalu tipis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur gulungan membran polimer industri.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan nyata rumus steady-state selain pada logam struktural.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai konsentrasi gas terlarut di permukaan padat langsung dengan densitas gas bebas di udara.</p>
  </details>
  <details>
  <summary><h3>D. Batasan dan Pemeriksaan Kapan Keadaan Tunak Tercapai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan situasi yang benar-benar steady-state dari situasi yang tampak konstan namun sebenarnya masih berubah lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan situasi yang benar-benar steady-state dari situasi yang tampak konstan namun sebenarnya masih berubah lambat.</p>
  <h4>Poin bahasan</h4><p>Waktu relaksasi kasar t_ss ≈ L^2 / D untuk memastikan gradien linear sudah terbentuk stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>t_ss ~ L^2 / D (dengan D lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung perkiraan waktu relaksasi dari tebal dinding L dan difusivitas D, 2) bandingkan dengan lama operasi sebenarnya, 3) bila t operasi jauh lebih kecil dari t_ss, beralihlah ke Hukum Fick II.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelat baja setebal 2 mm (0,002 m) dengan D = 2,0 × 10^-10 m^2/s, waktu relaksasi kasar adalah (0,002)^2 / (2,0 × 10^-10) = 20.000 detik (sekitar 5,6 jam) sebelum profil benar-benar tunak. Latihan: hitung t_ss jika tebal pelat dikurangi menjadi 1 mm (kunci: 5.000 detik atau 1,4 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis deret Fourier transien lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan logis menuju Hukum Fick II pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai Hukum Fick I pada menit-menit pertama pemanasan pelat tebal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Periksa Satuan dan Konsistensi Geometri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari kesalahan perhitungan klasik akibat pencampuran satuan mm, cm, m, serta atom/cm^3 dan kg/m^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan perhitungan klasik akibat pencampuran satuan mm, cm, m, serta atom/cm^3 dan kg/m^3.</p>
  <h4>Poin bahasan</h4><p>Prosedur verifikasi dimensi untuk memastikan seluruh sisi persamaan Fick I kembali ke kg/(m^2·s).</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi: [D] = m^2/s; [dC/dx] = kg/m^4 → [J] = kg/(m^2·s); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis satuan tiap variabel sebelum memasukkan angka, 2) ubah semua panjang ke meter (1 mm = 10^-3 m), 3) periksa apakah tanda hasil sesuai arah aliran dari tinggi ke rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: salah memasukkan tebal pelat 5 mm sebagai 5 (bukan 0,005 m) akan memperkecil nilai fluks hingga 1.000 kali lipat dari nilai sebenarnya. Latihan: konversikan nilai D = 3,5 × 10^-7 cm^2/s ke satuan SI m^2/s (kunci: 3,5 × 10^-11 m^2/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakpastian pengukuran sensor gas laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menutup bab keadaan tunak sebelum membahas sifat dasar difusivitas (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konversi cm^2/s ke m^2/s saat mengambil angka D dari buku referensi lama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Difusivitas (D), Pengukuran, dan Faktor Penentu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas makna fisis koefisien difusi D, parameter yang mengendalikannya, serta metode dasar penentuannya dari profil konsentrasi eksperimen.</p>
  <details>
  <summary><h3>A. Faktor Penentu Nilai Difusivitas D</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi tiga peubah utama yang mengubah D: jenis spesies yang berdifusi, jenis dan struktur matriks, serta temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga peubah utama yang mengubah D: jenis spesies yang berdifusi, jenis dan struktur matriks, serta temperatur.</p>
  <h4>Poin bahasan</h4><p>Pengaruh tambahan tekanan hidrostatis (menekan vacancy) dan kepadatan cacat kisi terhadap laju difusi.</p>
  <h4>Definisi &amp; notasi</h4><p>D = f(spesies, matriks, T, struktur kristal); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat pasangan unsur secara persis (misal C dalam BCC Fe bukan sekadar C dalam baja), 2) periksa fase kristal stabil pada suhu uji, 3) pastikan kemurnian material referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai D karbon dalam besi murni α-Fe pada 500 °C adalah 2,44 × 10^-12 m^2/s, jauh berbeda dari D karbon dalam γ-Fe pada 900 °C yaitu 5,91 × 10^-12 m^2/s karena perbedaan struktur kisi sekaligus suhu. Latihan: sebutkan satu faktor mekanis selain suhu yang dapat mempercepat difusi pada logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model kuantitatif koefisien aktivitas termodinamika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data tabel literatur dengan perhitungan Fick (Bab 4 dan Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai D satu unsur dari tabel tanpa memeriksa fase kristal (BCC vs FCC) yang dirujuk.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Profil Konsentrasi Pasangan Difusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca kurva berbentuk huruf S dari hasil pemanasan dua logam yang saling berdifusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva berbentuk huruf S dari hasil pemanasan dua logam yang saling berdifusi.</p>
  <h4>Poin bahasan</h4><p>Pengertian kedalaman penetrasi dan simetri vs asimetri kurva akibat perubahan nilai D terhadap komposisi.</p>
  <h4>Definisi &amp; notasi</h4><p>C(x, t) dari hasil analisis garis (line scan) EDS atau spektroskopi; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) panaskan pasangan difusi pada suhu tetap T selama waktu terukur t, 2) potong melintang dan ukur komposisi sepanjang sumbu x, 3) tentukan titik tengah antarmuka dan lebar zona transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila kurva konsentrasi Cu–Ni tidak simetris sempurna, hal tersebut menunjukkan koefisien interdifusi bergantung pada persentase nikel lokal (semakin kaya nikel, D semakin kecil). Latihan: apa yang terjadi pada bentuk kurva S bila waktu pemanasan diperpanjang empat kali lipat? (kunci: lebar zona transisi menjadi dua kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengoperasian mikroskop elektron SEM/EDS secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data eksperimen untuk metode analisis Boltzmann–Matano (pengantar).</p>
  <h4>Kesalahan umum</h4><p>Menarik garis lurus di atas profil konsentrasi pasangan difusi transien.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan D pada Komposisi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami bahwa asumsi D konstan hanya tepat pada rentang konsentrasi encer atau selisih komposisi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa asumsi D konstan hanya tepat pada rentang konsentrasi encer atau selisih komposisi kecil.</p>
  <h4>Poin bahasan</h4><p>Kapan insinyur boleh memakai satu nilai D rata-rata dan kapan variasi D terhadap komposisi harus diperhitungkan.</p>
  <h4>Definisi &amp; notasi</h4><p>D(C) ≠ konstan pada paduan pekat; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa rentang konsentrasi antara inti dan permukaan (misal 0,2%C ke 1,0%C), 2) jika selisih kecil, gunakan nilai D rata-rata, 3) jika selisih lebar dan D sensitif terhadap komposisi, gunakan pemodelan numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada karburizing baja, koefisien difusi karbon di austenit sedikit meningkat ketika konsentrasi karbon naik dari 0,2% ke 1,0%, sehingga kedalaman penetrasi aktual sedikit lebih besar dibanding prediksi D konstan encer. Latihan: sebutkan satu alasan mengapa asumsi D konstan tetap populer untuk perhitungan estimasi awal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan skema beda hingga numerik untuk D(C) non-linear.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas akurasi solusi analitik Hukum Fick II pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kecocokan 100% antara prediksi D konstan dengan hasil uji karburizing industri ber-konsentrasi karbon tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Referensi D0 dan Qd untuk Pasangan Umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali besaran khas faktor pra-eksponensial D0 (m^2/s) dan energi aktivasi Qd (kJ/mol) bagi difusi interstisial dan substitusional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali besaran khas faktor pra-eksponensial D0 (m^2/s) dan energi aktivasi Qd (kJ/mol) bagi difusi interstisial dan substitusional.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pola angka: C/N dalam Fe memiliki Qd sekitar 76–148 kJ/mol, sedangkan Cu/Fe substitusional sekitar 197–250 kJ/mol.</p>
  <h4>Definisi &amp; notasi</h4><p>D = D_0 · exp(−Q_d / (R · T)) dengan R = 8,314 J/(mol·K); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil D0 dan Qd dari sumber primer terverifikasi (misal Callister &amp; Rethwisch Tabel 5.2), 2) ubah Qd dari kJ/mol ke J/mol agar cocok dengan R, 3) hitung nilai D pada suhu Kelvin target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk C dalam BCC α-Fe (D0 = 6,2 × 10^-7 m^2/s, Qd = 80 kJ/mol), pada T = 773,15 K (500 °C) diperoleh D = 6,2 × 10^-7 × exp(−80.000 / (8,314 × 773,15)) = 2,44 × 10^-12 m^2/s. Latihan: hitung D untuk N dalam BCC α-Fe pada 500 °C (D0 = 3,0 × 10^-7 m^2/s, Qd = 76,15 kJ/mol) (kunci: 2,15 × 10^-12 m^2/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim tabel berlaku tanpa verifikasi pada paduan kompleks ber-unsur jamak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data input numerik langsung bagi seluruh soal di Bab 6, 7, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan Qd dalam kJ/mol langsung bersama R = 8,314 J/(mol·K) tanpa mengalikan 1.000.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Data Literatur dan Sumber Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa konsistensi suhu, atmosfer, dan satuan saat membandingkan nilai D dari dua buku teks atau artikel berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi suhu, atmosfer, dan satuan saat membandingkan nilai D dari dua buku teks atau artikel berbeda.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecil pada D0 dan Qd antar sumber dapat menghasilkan variasi waktu proses yang berarti pada suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan D dari sumber sekunder vs primer; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cocokkan edisi dan tahun terbit sumber data, 2) cek apakah satuan D0 memakai m^2/s atau cm^2/s, 3) lakukan uji sensitivitas ±20% pada nilai D bila merancang jadwal tungku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua referensi yang mencantumkan Qd berbeda hanya 5 kJ/mol untuk reaksi pada 1.173 K dapat mengubah angka koefisien D hampir 40%. Latihan: hitung faktor perubahan exp(−ΔQ/(R·T)) jika ΔQ = 5.000 J/mol pada T = 1.173,15 K (kunci: 0,60 atau turun 40%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode meta-analisis statistik data eksperimen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesiapan data sebelum memasuki pemodelan transien (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai D0 dari satu referensi dengan Qd dari referensi lain dalam satu persamaan Arrhenius.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Hukum Fick II: Difusi Non-Tunak (Transient)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan persamaan difusi berubah terhadap waktu, solusi fungsi galat (error function) untuk padatan semi-tak-hingga, serta hubungan skala jarak dan waktu.</p>
  <details>
  <summary><h3>A. Persamaan Diferensial Parsial Hukum Fick II</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan laju perubahan konsentrasi terhadap waktu dengan kelengkungan profil konsentrasi terhadap posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju perubahan konsentrasi terhadap waktu dengan kelengkungan profil konsentrasi terhadap posisi.</p>
  <h4>Poin bahasan</h4><p>Penurunan singkat dari kekekalan massa pada elemen volume tipis yang menghasilkan ∂C/∂t = D · ∂²C/∂x² (untuk D konstan).</p>
  <h4>Definisi &amp; notasi</h4><p>∂C/∂t = D · ∂²C/∂x² (dengan D konstan lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) perhatikan tanda turunan kedua: profil cekung ke atas berarti konsentrasi sedang naik, 2) profil cembung ke atas berarti konsentrasi sedang turun, 3) bila kelengkungan nol (garis lurus), sistem kembali tunak (∂C/∂t = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di bagian depan lapisan karburizing tempat profil C melengkung cekung ke atas, karbon masuk lebih cepat daripada yang keluar sehingga konsentrasi lokal terus naik seiring waktu. Latihan: kapan turunan kedua ∂²C/∂x² bernilai nol?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi deret fungsi Bessel untuk silinder dan bola.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan solusi semi-tak-hingga pada subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ∂C/∂t = D · ∂²C/∂x² untuk kasus ketika D berubah drastis terhadap posisi x.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Error Function untuk Padatan Semi-Tak-Hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan rumus analitik standar untuk memprediksi konsentrasi pada kedalaman x dan waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus analitik standar untuk memprediksi konsentrasi pada kedalaman x dan waktu t.</p>
  <h4>Poin bahasan</h4><p>Syarat batas: konsentrasi awal seragam C_0, konsentrasi permukaan dijaga konstan C_s, serta pelat cukup tebal dibanding kedalaman penetrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>(C_x − C_0) / (C_s − C_0) = 1 − erf(x / (2·√(D·t))) (dengan C_s ≠ C_0, D lebih besar dari 0, t lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung rasio fraksi konsentrasi tak berdimensi di ruas kiri, 2) cari nilai argumen z dari tabel fungsi erf sehingga erf(z) = 1 − rasio, 3) selesaikan persamaan z = x / (2·√(D·t)) untuk mencari x, t, atau D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja C_0 = 0,20% dengan C_s = 1,00% dan target C_x = 0,60%, rasio bernilai 0,50 sehingga erf(z) = 0,50 dan z = 0,4769. Latihan: berapa nilai erf(z) jika target konsentrasi C_x tepat tiga perempat jalan dari C_0 ke C_s? (kunci: 0,25).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus fluks permukaan konstan atau pelat tipis dua sisi.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada studi kasus karburizing (Bab 12) dan dekarburisasi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor angka 2 di depan akar D·t pada argumen fungsi error.</p>
  </details>
  <details>
  <summary><h3>C. Membaca dan Menginterpolasi Tabel Fungsi Error (erf)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung nilai erf(z) secara akurat di antara dua baris tabel standar maupun menggunakan fungsi komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai erf(z) secara akurat di antara dua baris tabel standar maupun menggunakan fungsi komputer.</p>
  <h4>Poin bahasan</h4><p>Sifat dasar: erf(0) = 0, erf(0,5) = 0,5205, erf(1,0) = 0,8427, dan mendekati 1 saat z di atas 2,0.</p>
  <h4>Definisi &amp; notasi</h4><p>erf(z) = (2/√π) ∫_0^z exp(−y^2) dy; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan dua nilai tabel terdekat yang mengapit nilai erf target, 2) lakukan interpolasi linear sederhana, 3) verifikasi hasil dengan kalkulator atau fungsi math.erf() di Python.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai erf(0,4769) = 0,5000, sedangkan erf(0,5000) = 0,5205 dan erf(1,0000) = 0,8427. Latihan: bila z = 0,6588, apakah konsentrasi target pada kasus karburizing di atas lebih dekat ke C_0 atau C_s? (petunjuk: erf = 0,6485 sehingga fraksi naik 0,3515, lebih dekat ke C_0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan ekspansi deret Taylor fungsi error.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketelitian numerik dalam seluruh soal transien Bab 6, 12, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira erf(z) bersifat linear sepanjang rentang 0 hingga 2.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Skala Kuadratik Jarak dan Waktu (x ~ √(D·t))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan hubungan kesebangunan cepat untuk menaksir perubahan waktu proses saat target kedalaman berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan hubungan kesebangunan cepat untuk menaksir perubahan waktu proses saat target kedalaman berubah.</p>
  <h4>Poin bahasan</h4><p>Jarak difusi karakteristik 2·√(D·t) berarti menggandakan kedalaman penetrasi menuntut waktu empat kali lebih lama.</p>
  <h4>Definisi &amp; notasi</h4><p>x_2 / x_1 = √(t_2 / t_1) (pada suhu/D dan rasio C konstan); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek apakah suhu (D) dan kondisi batas permukaan tetap identik, 2) kuadratkan rasio kedalaman target, 3) kalikan terhadap waktu proses awal untuk memperoleh waktu baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pemanasan C dalam FCC Fe pada 900 °C selama 4 jam (14.400 s) menghasilkan jarak karakteristik 2·√(D·t) = 0,584 mm, maka untuk mencapai dua kali jarak tersebut (1,168 mm) dibutuhkan 16 jam. Latihan: berapa kali lipat waktu dibutuhkan untuk menaikkan kedalaman kasus dari 0,5 mm menjadi 1,5 mm pada suhu sama? (kunci: 9 kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika suhu tungku diubah di tengah proses.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mahalnya kedalaman karburizing tebal dan lamanya homogenisasi butir kasar (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kedalaman penetrasi bertambah secara linear terhadap waktu pemanasan.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung: Dekarburisasi Permukaan Baja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan solusi erf dengan tanda terbalik (permukaan miskin karbon C_s rendah) untuk mengevaluasi kehilangan karbon permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan solusi erf dengan tanda terbalik (permukaan miskin karbon C_s rendah) untuk mengevaluasi kehilangan karbon permukaan.</p>
  <h4>Poin bahasan</h4><p>Pembentukan lapisan lunak (soft skin) di permukaan baja akibat pemanasan pada atmosfer oksidasi.</p>
  <h4>Definisi &amp; notasi</h4><p>(C_x − C_0)/(C_s − C_0) = 1 − erf(x / (2·√(D·t))) dengan C_s di bawah C_0; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan C_0 awal baja (misal 0,80%C) dan C_s permukaan = 0%, 2) hitung argumen z = x / (2·√(D·t)), 3) baca erf(z) lalu hitung C_x = C_0 · erf(z) bila C_s = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 0,80%C dipanaskan selama 2 jam (7.200 s) dengan D = 2,0 × 10^-11 m^2/s dalam atmosfer C_s = 0%. Pada x = 0,5 mm, z = 0,0005 / (2·√(2,0×10^-11×7.200)) = 0,6588, erf(z) = 0,6485, sehingga kadar karbon turun menjadi C_x = 0,80 × 0,6485 = 0,52%C. Latihan: pada kondisi sama, apakah kadar karbon di kedalaman 0,5 mm masih memenuhi batas minimal 0,60%C? (kunci: tidak, turun ke 0,52%C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian atmosfer tungku nitrogen–metanol industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap aplikasi karburizing positif di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Bingung dengan tanda negatif pada (C_x − C_0)/(C_s − C_0) saat C_s bernilai nol.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Ringkas Profil Tunak (Linear) vs Transien (erf)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyandingkan ciri grafik, syarat batas, dan kebutuhan data antara Hukum Fick I dan solusi semi-tak-hingga Hukum Fick II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan ciri grafik, syarat batas, dan kebutuhan data antara Hukum Fick I dan solusi semi-tak-hingga Hukum Fick II.</p>
  <h4>Poin bahasan</h4><p>Visualisasi transisi profil melengkung pada waktu singkat menuju garis lurus ketika waktu melampaui t_ss.</p>
  <h4>Definisi &amp; notasi</h4><p>t jauh lebih kecil dari L^2/D (erf) vs t jauh lebih besar dari L^2/D (linear); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot C terhadap x pada t = 1 jam, 4 jam, dan kondisi tunak akhir, 2) pastikan kelengkungan berkurang seiring bertambahnya waktu, 3) verifikasi bahwa fluks lokal seragam hanya setelah profil menjadi lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada membran berketebalan 2 mm dengan D = 2,0 × 10^-10 m^2/s, pada menit ke-10 profil masih berupa kurva melengkung curam di dekat sisi masuk, baru mendekati garis lurus di sekitar 5,6 jam (t_ss = 20.000 s). Latihan: sebutkan ciri matematis turunan kedua ∂²C/∂x² ketika profil tepat mencapai kondisi tunak (kunci: bernilai nol).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan solusi deret transien lengkap untuk pelat berhingga.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian pemodelan Hukum Fick II sebelum masuk ke Arrhenius (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap gradien konsentrasi langsung lurus sempurna begitu sisi masuk diberi gas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persamaan Arrhenius: Energi Aktivasi dan Pengaruh Suhu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi lonjakan eksponensial laju difusi akibat kenaikan temperatur serta cara mengekstraksi parameter D0 dan Qd dari data laboratorium.</p>
  <details>
  <summary><h3>A. Bentuk Eksponensial dan Linear Persamaan Arrhenius</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah hubungan eksponensial D terhadap T menjadi persamaan garis lurus pada plot semi-logaritmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hubungan eksponensial D terhadap T menjadi persamaan garis lurus pada plot semi-logaritmik.</p>
  <h4>Poin bahasan</h4><p>Arti fisis sumbu tegak ln(D) terhadap sumbu datar 1/T dengan gradien −Qd/R dan titik potong ln(D0).</p>
  <h4>Definisi &amp; notasi</h4><p>D = D_0 · exp(−Q_d / (R · T)); ln(D) = ln(D_0) − (Q_d / R) · (1/T) (dengan T dalam K lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi seluruh suhu ke Kelvin (K = °C + 273,15), 2) hitung ln(D) dan kebalikan suhu 1/T, 3) pastikan semakin curam garis negatif semakin besar energi aktivasi Qd.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk karbon di besi FCC (D0 = 2,3 × 10^-5 m^2/s, Qd = 148 kJ/mol), kenaikan suhu dari 900 °C (1.173,15 K) ke 1.000 °C (1.273,15 K) menaikkan D dari 5,91 × 10^-12 menjadi 1,95 × 10^-11 m^2/s (naik 3,29 kali lipat hanya karena naik 100 °C!). Latihan: sebutkan arti fisik titik potong sumbu tegak saat 1/T secara teoretis menuju nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi non-linear statistik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama optimasi suhu pada Bab 11–13.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi log10 alih-alih ln tanpa memasukkan faktor konversi 2,303.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Energi Aktivasi Qd dari Dua Titik Data</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan energi aktivasi dan D0 suatu pasangan difusi bila diketahui nilai D pada dua suhu berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan energi aktivasi dan D0 suatu pasangan difusi bila diketahui nilai D pada dua suhu berbeda.</p>
  <h4>Poin bahasan</h4><p>Manipulasi logaritma rasio dua persamaan Arrhenius yang saling menghilangkan faktor D0.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_d = −R · ln(D_2 / D_1) / (1/T_2 − 1/T_1) (dengan T_1 ≠ T_2); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis pasangan data (T1, D1) dan (T2, D2) dalam Kelvin dan m^2/s, 2) hitung selisih 1/T2 − 1/T1 secara presisi (minimal 5 angka penting), 3) kalikan dengan −R = −8,314 J/(mol·K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai D1 = 5,913 × 10^-12 m^2/s (1.173,15 K) dan D2 = 1,947 × 10^-11 m^2/s (1.273,15 K), kita peroleh Qd = −8,314 × ln(1,947/0,5913) / (0,00078545 − 0,00085241) ≈ 148.000 J/mol (148 kJ/mol). Latihan: jika setelah dihitung Qd bernilai negatif, kesalahan apa yang paling mungkin terjadi? (kunci: urutan T1/T2 atau D1/D2 tertukar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rentang ketidakpastian eksperimen pada data dua titik.</p>
  <h4>Keterkaitan</h4><p>Melatih kemampuan menurunkan parameter bahan langsung dari laporan pengujian.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan angka 1/T terlalu kasar (misal menjadi 0,0008) sehingga merusak nilai Qd puluhan persen.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Waktu Proses Terhadap Kenaikan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkirakan penghematan waktu tungku ketika suhu pemanasan dinaikkan 50–100 °C pada target penetrasi tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan penghematan waktu tungku ketika suhu pemanasan dinaikkan 50–100 °C pada target penetrasi tetap.</p>
  <h4>Poin bahasan</h4><p>Hubungan waktu t berbanding terbalik terhadap D sehingga kenaikan suhu kecil memangkas durasi pemanasan secara dramatis.</p>
  <h4>Definisi &amp; notasi</h4><p>t_2 / t_1 = D_1 / D_2 = exp[(Q_d / R) · (1/T_2 − 1/T_1)]; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung rasio D pada suhu awal dan suhu baru, 2) balikkan rasio tersebut untuk memperoleh penghematan waktu, 3) verifikasi apakah komponen masih aman dari peleburan lokal atau pertumbuhan butir kasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk karburizing 1 mm (0,60%C dari 0,20%→1,00%C) dalam FCC Fe, menaikkan suhu dari 900 °C ke 1.000 °C memangkas waktu dari 51,64 jam menjadi hanya 15,68 jam (hemat sekitar 70% waktu!). Latihan: sebutkan satu risiko metalurgi jika suhu karburizing dinaikkan terlalu tinggi melebihi 1.050 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan konsumsi bahan bakar tungku gas atau listrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan praktis utama pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengejar penghematan waktu dengan menaikkan suhu tanpa memeriksa risiko distorsi dan pembesaran butir.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Kemiringan Plot Arrhenius (Diskontinuitas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan patahan atau perubahan gradien pada grafik ln(D) vs 1/T akibat transisi fase atau dominasi jalur batas butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan patahan atau perubahan gradien pada grafik ln(D) vs 1/T akibat transisi fase atau dominasi jalur batas butir.</p>
  <h4>Poin bahasan</h4><p>Dua mekanisme paralel: suhu tinggi didominasi difusi kisi (Qd besar, curam), suhu rendah didominasi jalur cacat/batas butir (Qd kecil, landai).</p>
  <h4>Definisi &amp; notasi</h4><p>D_efektif = D_kisi + f_gb · D_gb; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah material mengalami perubahan struktur kristal (misal α↔γ pada besi di 912 °C), 2) deteksi belokan gradien menuju suhu rendah, 3) jangan mengekstrapolasi data suhu tinggi jauh ke suhu rendah secara buta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada besi murni di sekitar 912 °C, perubahan struktur dari BCC (α) menjadi FCC (γ) menyebabkan lonjakan turun mendadak pada grafik ln(D) karbon terhadap 1/T. Latihan: mengapa ekstrapolasi garis Arrhenius dari 1.000 °C ke 300 °C sering meremehkan laju difusi sebenarnya pada material berbutir halus?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung faktor geometri fraksi luas batas butir f_gb.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan jalur cepat (Bab 2E) dengan evaluasi eksperimen Arrhenius.</p>
  <h4>Kesalahan umum</h4><p>Menarik satu garis lurus tunggal melewati titik perubahan fase BCC–FCC.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Terpadu: Konversi Satuan Energi eV/atom vs kJ/mol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan pembaca mampu berpindah mulus antara satuan fisikawan (eV/atom) dan satuan insinyur (kJ/mol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca mampu berpindah mulus antara satuan fisikawan (eV/atom) dan satuan insinyur (kJ/mol).</p>
  <h4>Poin bahasan</h4><p>Faktor konversi menggunakan bilangan Avogadro dan muatan elektron: 1 eV/atom ≈ 96,485 kJ/mol.</p>
  <h4>Definisi &amp; notasi</h4><p>R = 8,314 J/(mol·K) dan k_B = 8,617 × 10^-5 eV/(atom·K); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bila Qd diberi dalam eV/atom, pasangkan dengan konstanta Boltzmann k_B dalam eV/K, 2) bila Qd dalam J/mol, pasangkan dengan konstanta gas ideal R dalam J/(mol·K), 3) cek bahwa rasio Qd/(k_B·T) identik dengan Qd/(R·T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: energi pembentukan kekosongan tembaga sebesar 0,90 eV/atom setara dengan 0,90 × 96,485 = 86,84 kJ/mol (86.836 J/mol). Latihan: konversikan energi aktivasi 1,53 eV/atom ke satuan kJ/mol (kunci: 147,6 kJ/mol ≈ 148 kJ/mol).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem satuan imperial BTU/lb-mol.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan satuan eksponen Arrhenius pada seluruh bab aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Mencampur Qd dalam satuan eV dengan konstanta gas R = 8,314 J/(mol·K).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Difusi pada Berbagai Jenis Material: Logam, Keramik, dan Polimer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan mekanisme perpindahan massa di luar logam murni untuk memperluas perspektif rekayasa material.</p>
  <details>
  <summary><h3>A. Difusi pada Keramik Ionik dan Syarat Netralitas Muatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami bahwa pergerakan ion bermuatan pada keramik harus menjaga keseimbangan listrik lokal (defek Schottky dan Frenkel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa pergerakan ion bermuatan pada keramik harus menjaga keseimbangan listrik lokal (defek Schottky dan Frenkel).</p>
  <h4>Poin bahasan</h4><p>Perbedaan laju difusi kation kecil dibanding anion oksigen besar serta pengaruh pengotor (doping) valensi berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan muatan Σ z_i · J_i = 0; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali muatan kation dan anion pembentuk kristal keramik, 2) identifikasi apakah terdapat substitusi kation bervalensi lain yang memicu vacancy tambahan, 3) evaluasi ketergantungan konduktivitas ionik pada suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada zirkonia terstabilisasi itria (YSZ) yang dipakai sebagai sensor oksigen dan sel bahan bakar padat, penggantian Zr^4+ oleh Y^3+ menciptakan kekosongan oksigen sehingga ion O^2− berdifusi jauh lebih cepat pada suhu tinggi. Latihan: sebutkan mengapa keramik umumnya memiliki suhu sintering jauh lebih tinggi dibanding logam sebanding.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan Nernst–Einstein elektrokimia secara penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi wawasan mekanisme vacancy (Bab 2A) pada bahan non-logam.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan difusi ion keramik persis seperti atom netral logam tanpa memperhatikan syarat netralitas muatan.</p>
  </details>
  <details>
  <summary><h3>B. Permeasi dan Difusi Molekul Kecil pada Polimer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan perpindahan gas (O_2, H_2O, CO_2) menembus ruang bebas (free volume) di antara rantai polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perpindahan gas (O_2, H_2O, CO_2) menembus ruang bebas (free volume) di antara rantai polimer.</p>
  <h4>Poin bahasan</h4><p>Hubungan koefisien permeabilitas P_m = D · S dengan sifat penghalang (barrier) kemasan pangan dan lapisan pelindung.</p>
  <h4>Definisi &amp; notasi</h4><p>P_m = D · S (D = difusivitas, S = kelarutan); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa derajat kristalinitas dan suhu transisi gelas (T_g) polimer, 2) pahami bahwa daerah kristal lebih sulit ditembus daripada daerah amorf, 3) hitung laju permeasi berdasarkan ketebalan film.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: film polietilena berdensitas tinggi (HDPE) yang lebih kristalin menahan uap air lebih baik dibanding LDPE yang lebih amorf dan longgar. Latihan: sebutkan dua parameter struktur polimer yang dapat menurunkan laju permeasi oksigen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika viskoelastis rantai polimer (lihat buku sifat polimer).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep membran (Bab 4C) dengan material non-logam.</p>
  <h4>Kesalahan umum</h4><p>Mengira molekul gas melewati polimer dengan melompati kekosongan kisi ionik seperti pada keramik.</p>
  </details>
  <details>
  <summary><h3>C. Difusi pada Semikonduktor dan Proses Doping</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali peran difusi terkendali atom pengotor (boron, fosfor) dalam pembuatan sambungan p–n silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran difusi terkendali atom pengotor (boron, fosfor) dalam pembuatan sambungan p–n silikon.</p>
  <h4>Poin bahasan</h4><p>Tahap pra-deposisi (pre-deposition) diikuti tahap pendorongan (drive-in) untuk mengatur kedalaman sambungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil konsentrasi Gaussian vs error function; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kontrol jumlah atom dopan permukaan pada tahap pre-deposition, 2) dorong dopan masuk tanpa menambah sumber baru pada tahap drive-in, 3) pantau kedalaman sambungan dalam skala mikrometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: difusi fosfor ke dalam wafer silikon murni dilakukan pada suhu sekitar 900–1.100 °C untuk menciptakan lapisan tipe-n setebal hanya beberapa mikrometer. Latihan: mengapa proses doping silikon menuntut kebersihan ruang dan kontrol suhu jauh lebih ketat dibanding karburizing baja?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika pita energi semikonduktor maupun litografi chip.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesamaan hukum matematika Fick II lintas disiplin rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh aplikasi difusi hanya bertujuan mengeraskan permukaan baja mesin.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Umum Energi Aktivasi Lintas Kelas Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyandingkan orde besar Qd serta suhu kerja difusi logam, keramik ionik, dan polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan orde besar Qd serta suhu kerja difusi logam, keramik ionik, dan polimer.</p>
  <h4>Poin bahasan</h4><p>Ikatan kimia kovalen/ionik kuat menghasilkan Qd tinggi pada keramik, sedangkan ikatan sekunder van der Waals lemah memungkinkan difusi di dekat suhu ruang pada polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan umum: Q_ikatan_ionik/kovalen lebih besar dari Q_logam lebih besar dari Q_polimer; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) klasifikasikan jenis ikatan atom dominan suatu material, 2) perkirakan sensitivitas difusi terhadap suhu ruang, 3) pilih strategi perlindungan (lapisan penghalang atau pendinginan) sesuai kelas bahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: difusi molekul air ke dalam epoksi sudah teramati pada 25–60 °C, sedangkan difusi kation dalam alumina (Al_2O_3) baru signifikan di atas 1.200 °C. Latihan: jelaskan keterkaitan antara kekuatan ikatan atom dan tinggi rendahnya energi aktivasi Qd.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel lengkap energi ikatan per senyawa.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan lintas material sebelum kembali fokus ke proses rekayasa logam (Bab 9–14).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penyerapan kelembaban lambat pada komponen komposit polimer selama pemakaian di iklim lembab.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Korosi Antarmuka dan Lapisan Oksida Pelindung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana difusi ion logam atau oksigen menembus kerak oksida mengendalikan kecepatan oksidasi suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana difusi ion logam atau oksigen menembus kerak oksida mengendalikan kecepatan oksidasi suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan oksida parabolik (x^2 = k_p · t) yang analog langsung dengan hukum jarak difusi transien.</p>
  <h4>Definisi &amp; notasi</h4><p>x^2 = k_p · t (dengan t tidak negatif); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah lapisan oksida bersifat padat dan melekat (seperti Cr_2O_3 atau Al_2O_3), 2) pantau penebalan kerak mengikuti hukum akar waktu, 3) bedakan dari oksida berpori yang gagal menahan difusi oksigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ketebalan lapisan oksida pelindung tumbuh 5 μm setelah 10 jam pada 800 °C, mengikuti hukum parabolik ketebalan mencapai 10 μm setelah 40 jam. Latihan: mengapa baja tahan karat mengandung minimal ~10,5% krom? (kunci: membentuk lapisan oksida Cr_2O_3 tipis padat yang menghambat difusi oksigen lanjutan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme korosi elektrokimia basah di air laut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hukum skala √t (Bab 6D) dengan ketahanan oksidasi suhu tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kerak oksida yang terbentuk di permukaan logam pasti melindungi logam dari korosi lanjutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengukuran Eksperimental dan Teknik Karakterisasi Difusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara insinyur memperoleh profil konsentrasi dan menghitung nilai D secara nyata di laboratorium pengujian.</p>
  <details>
  <summary><h3>A. Pembuatan Pasangan Difusi dan Pengendalian Suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyiapkan antarmuka logam bersih serta menjaga stabilitas temperatur dan waktu annealing agar data D sahih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan antarmuka logam bersih serta menjaga stabilitas temperatur dan waktu annealing agar data D sahih.</p>
  <h4>Poin bahasan</h4><p>Pencegahan oksidasi antarmuka melalui pemolesan cermin, tekanan jepit, dan atmosfer inert/vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi suhu tungku ±1–2 °C; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ratakan dan poles kedua permukaan logam yang akan ditempelkan, 2) bersihkan minyak/oksida dan jepit di dalam jig, 3) panaskan pada suhu stabil dalam tabung vakum atau gas argon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: celah udara atau lapisan oksida setebal beberapa mikrometer di antara blok Cu dan Ni sudah cukup menghambat difusi dan merusak kurva konsentrasi akhir. Latihan: sebutkan dampak fluktuasi suhu +10 °C terhadap ketepatan perhitungan nilai D Arrhenius.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci protokol keselamatan operasi tungku vakum laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengambilan data eksperimen sebelum karakterisasi komposisi (9B).</p>
  <h4>Kesalahan umum</h4><p>Memulai pemanasan uji tanpa memperhitungkan waktu tunda pemanasan awal (ramp-up time) benda kerja.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi Profil: EDS Line-Scan, EPMA, dan SIMS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih teknik pengukuran profil konsentrasi yang tepat sesuai resolusi kedalaman yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik pengukuran profil konsentrasi yang tepat sesuai resolusi kedalaman yang dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan skala: EDS/EPMA untuk kedalaman beberapa mikrometer hingga milimeter vs SIMS untuk kedalaman nanometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi spasial μm vs nm; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) perkirakan jarak karakteristik difusi 2·√(D·t), 2) pilih EPMA/EDS jika penetrasi lebih besar dari 5 μm, 3) gunakan SIMS jika profil tipis kurang dari 1 μm (misal doping semikonduktor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: profil karburizing sedalam 1,2 mm sangat cocok diukur menggunakan EPMA atau pengikisan bertahap (milling/combustion), sedangkan profil doping 0,2 μm membutuhkan SIMS. Latihan: sebutkan risiko memakai sinar elektron EDS yang terlalu lebar pada gradien konsentrasi sangat curam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori fisika spektrometri sinar-X atau ion sekunder secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data kurva konsentrasi (Bab 5B) dengan alat ukur nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih alat ukur berskala milimeter untuk menguji lapisan tipis skala nanometer.</p>
  </details>
  <details>
  <summary><h3>C. Uji Ketepatan Model Fick II Terhadap Data Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memplot ulang data eksperimen pada skala probabilitas atau menghitung selisih kuadrat (residual) terhadap kurva erf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memplot ulang data eksperimen pada skala probabilitas atau menghitung selisih kuadrat (residual) terhadap kurva erf.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi penyimpangan akibat ketergantungan D terhadap komposisi, efek jalur batas butir, atau kegagalan syarat batas C_s konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kecocokan R^2 dan pola residual acak vs sistematis; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung nilai argumen z = erf^-1[1 − (C_x − C_0)/(C_s − C_0)] tiap titik ukur, 2) plot z terhadap kedalaman x, 3) bila D konstan, titik data akan membentuk garis lurus melewati (0, 0) dengan kemiringan 1/(2·√(D·t)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika plot z terhadap x melurus sempurna di dekat permukaan tetapi melengkung naik pada kedalaman besar, hal itu mengindikasikan adanya kontribusi difusi jalur cepat batas butir. Latihan: hitung D jika kemiringan garis lurus z vs x adalah 1.000 m^-1 pada t = 10.000 s (kunci: 2,5 × 10^-11 m^2/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak fitting non-linear spesifik.</p>
  <h4>Keterkaitan</h4><p>Mengubah rumus teoretis Bab 6B menjadi alat uji validasi laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Langsung memaksakan garis erf terbaik tanpa mengecek apakah bentuk residual menunjukkan deviasi sistematis.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Pengaruh Waktu Pemanasan dan Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung waktu efektif ekuivalen saat benda uji melewati kurva pemanasan naik dan pendinginan turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu efektif ekuivalen saat benda uji melewati kurva pemanasan naik dan pendinginan turun.</p>
  <h4>Poin bahasan</h4><p>Integral ∫ D(T(t)) dt terhadap sejarah temperatur tungku sebenarnya dibanding asumsi fungsi tangga ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>(D·t)_efektif = ∫ D(T(t)) dt; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) rekam kurva suhu termokopel setiap menit selama siklus tungku, 2) hitung D tiap interval waktu dengan Arrhenius, 3) jumlahkan D_i · Δt_i untuk mengoreksi waktu total efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proses durasi singkat 15 menit, waktu ramp-up 10 menit bisa menyumbang lebih dari 20% total penetrasi sehingga mengabaikannya menghasilkan estimasi D terlalu tinggi. Latihan: kapan waktu ramp-up dapat diabaikan secara praktis? (petunjuk: bila durasi tahan panas jauh lebih panjang dibanding waktu pemanasan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi perpindahan panas transien di dalam dinding tungku.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketepatan eksperimen yang dirancang di Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Memakai stopwatch tepat saat tungku dinyalakan padahal suhu benda belum mencapai nilai target.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Pelaporan Data Difusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun laporan pengujian lengkap agar nilai D dapat direplikasi dan dibandingkan dengan literatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan pengujian lengkap agar nilai D dapat direplikasi dan dibandingkan dengan literatur.</p>
  <h4>Poin bahasan</h4><p>Kewajiban mencantumkan komposisi kimia sampel, ukuran butir, fase kristal, suhu Kelvin, durasi efektif, metode ukur, dan ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist keterlacakan eksperimen; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tuliskan detail perlakuan awal sampel dan ukuran butir rata-rata, 2) sajikan tabel data mentah x vs C(x) bersama grafik fitting, 3) cantumkan rentang galat D dalam satuan SI m^2/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melaporkan angka D tanpa menyebut apakah sampel berbutir halus 10 μm atau berbutir kasar 200 μm menyulitkan pembaca memisahkan kontribusi difusi kisi dan batas butir. Latihan: sebutkan tiga informasi wajib yang harus tertera pada tabel nilai D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar akreditasi laboratorium ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menutup blok dasar teori/ukur (Bab 1–9) dan membuka blok aplikasi (Bab 10–18).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hanya angka akhir D0 dan Qd tanpa melampirkan data profil konsentrasi mentah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengaruh Cacat Kisi, Pengerjaan Dingin, dan Ukuran Butir</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana dislokasi hasil deformasi plastis dan kerapatan batas butir mempercepat difusi pada temperatur menengah.</p>
  <details>
  <summary><h3>A. Difusi Sepanjang Inti Dislokasi (Pipe Diffusion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan percepatan lokal laju lompatan atom di sepanjang jalur regangan inti dislokasi dibanding kisi sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan percepatan lokal laju lompatan atom di sepanjang jalur regangan inti dislokasi dibanding kisi sempurna.</p>
  <h4>Poin bahasan</h4><p>Dampak pengerjaan dingin (cold work) yang meningkatkan kerapatan dislokasi dan menyediakan saluran migrasi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>D_pipe lebih besar dari D_kisi; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nilai tingkat pengerjaan dingin sebelum pemanasan, 2) identifikasi bahwa efek pipe diffusion paling terasa di suhu menengah–rendah, 3) waspadai pemulihan/rekristalisasi yang menghapus dislokasi di suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat baja yang ditarik dingin mengalami difusi unsur pengotor lebih cepat pada suhu sekitar 400 °C dibanding baja hasil anil penuh karena kerapatan dislokasinya jauh lebih tinggi. Latihan: mengapa kontribusi pipe diffusion berkurang drastis saat suhu dinaikkan mendekati 0,8 T_m?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori medan tegangan dislokasi tepi/ulir secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan cacat kristal (Buku 03) dengan perubahan laju difusi.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengaruh pengerjaan dingin terhadap difusi tetap bertahan setelah logam mengalami rekristalisasi penuh.</p>
  </details>
  <details>
  <summary><h3>B. Model Laju Difusi Efektif dengan Jalur Batas Butir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengkuantifikasi perbandingan sumbangan difusi kisi terhadap difusi batas butir berdasarkan diameter butir rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi perbandingan sumbangan difusi kisi terhadap difusi batas butir berdasarkan diameter butir rata-rata.</p>
  <h4>Poin bahasan</h4><p>Semakin kecil ukuran butir d, semakin besar fraksi luas batas butir (∝ 1/d) yang mempercepat perpindahan atom neto.</p>
  <h4>Definisi &amp; notasi</h4><p>D_eff = D_kisi + (δ / d) · D_gb (δ = lebar batas butir efektif ~0,5 nm, d lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur diameter butir rata-rata d dari mikrograf, 2) bandingkan rasio D_gb/D_kisi pada suhu kerja, 3) hitung porsi kontribusi batas butir terhadap D_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pada suhu rendah D_gb = 10^5 × D_kisi dan δ = 0,5 nm, maka pada logam berbutir halus d = 100 nm suku (δ/d)·D_gb = 500 × D_kisi (jauh mendominasi!), sedangkan pada butir kasar d = 100 μm nilainya hanya 0,5 × D_kisi. Latihan: hitung nilai (δ/d)·(D_gb/D_kisi) untuk d = 10 μm dengan data yang sama (kunci: 5,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan difusi Whipple atau Suzuoka 2D.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan konsep jalur cepat (Bab 2E) dengan hitungan fraksi geometri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran butir sama sekali tidak memengaruhi laju difusi pada suhu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan Difusi dan Proses Pemulihan–Rekristalisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami bahwa gerak batas butir saat pertumbuhan butir dan penataan ulang dislokasi sangat dikendalikan oleh energi aktivasi difusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa gerak batas butir saat pertumbuhan butir dan penataan ulang dislokasi sangat dikendalikan oleh energi aktivasi difusi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan mobilitas atom memungkinkan pengurangan energi regangan internal tanpa peleburan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju rekristalisasi ∝ exp(−Q_rek / (R·T)); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) amati perubahan bentuk butir memanjang menjadi ekuiaxial saat pemanasan, 2) kaitkan suhu rekristalisasi dengan suhu homolog sekitar 0,3–0,5 T_m, 3) cegah pertumbuhan butir berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aluminium murni (T_m = 933 K) sudah mengalami rekristalisasi pada suhu sekitar 150 °C (423 K, T_h = 0,45) karena mobilitas atomnya sudah memadai untuk memindahkan batas butir. Latihan: mengapa baja tahan karat memerlukan suhu anil jauh lebih tinggi dibanding tembaga atau aluminium?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengaturan jadwal pemanasan tungku anil industri.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran difusi sebagai pendorong perubahan struktur mikro logam.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan fenomena pertumbuhan butir dari mekanisme difusi atom di batas butir.</p>
  </details>
  <details>
  <summary><h3>D. Difusi Permukaan dan Penyembuhan Retak Mikro</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan cepatnya atom berpindah di permukaan bebas akibat energi ikatan yang lebih rendah karena tetangga atom tidak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cepatnya atom berpindah di permukaan bebas akibat energi ikatan yang lebih rendah karena tetangga atom tidak lengkap.</p>
  <h4>Poin bahasan</h4><p>Peran difusi permukaan pada pembentukan leher (necking) awal partikel serbuk dan perataan kekasaran mikro.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_permukaan paling rendah di antara seluruh jalur difusi; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) perhatikan kondisi kebersihan permukaan partikel atau retakan, 2) evaluasi suhu awal pengikatan partikel sebelum difusi volume aktif, 3) kaitkan dengan prinsip awal sintering (Bab 13).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua butiran serbuk tembaga bersih yang bersentuhan di dalam ruang vakum mulai membentuk jembatan leher mikroskopis terutama melalui difusi permukaan sebelum penyusutan pori besar terjadi. Latihan: sebutkan satu hal yang menghambat difusi permukaan pada serbuk logam yang lama disimpan di udara terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pelapisan uap tipis PVD/CVD.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar konseptual langsung bagi Bab 13 (pengantar sintering).</p>
  <h4>Kesalahan umum</h4><p>Mengira penyusutan volume total padat selama sintering hanya bisa terjadi lewat difusi permukaan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Pengecilan Ukuran Butir atau Pengkasaran untuk Mengontrol Difusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih ukuran butir sesuai tujuan rekayasa: halus untuk mempercepat nitridasi/sintering, kasar untuk menekan creep suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran butir sesuai tujuan rekayasa: halus untuk mempercepat nitridasi/sintering, kasar untuk menekan creep suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Trade-off keandalan: butir kasar menahan difusi batas butir pada komponen turbin panas, sedangkan butir halus unggul untuk kekuatan suhu ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan d vs laju difusi batas butir; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan apakah aplikasi membutuhkan percepatan atau penghambatan difusi, 2) periksa suhu operasi terhadap ambang 0,4 T_m, 3) pilih spesifikasi ukuran butir ASTM yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sudu turbin gas suhu tinggi sering dibuat berbutir kasar memanjang atau kristal tunggal (tanpa batas butir) guna memutus jalur difusi cepat penyebab mulur (creep). Latihan: sebutkan alasan mengapa menghilangkan batas butir menguntungkan ketahanan komponen pada suhu sangat tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme creep atau kelelahan mekanis penuh (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori cacat dengan desain pemilihan mikrostruktur aplikasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih material berbutir nanokristalin ultra-halus untuk komponen struktural yang harus bekerja permanen di atas 0,7 T_m.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aplikasi 1: Homogenisasi Coran dan Pengurangan Segregasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penerapan Hukum Fick untuk menghilangkan perbedaan komposisi kimia mikroskopis (dendrit/coring) yang terbentuk selama pembekuan logam cor.</p>
  <details>
  <summary><h3>A. Terbentuknya Segregasi Dendritik Saat Pembekuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa bagian inti dan tepi dendrit logam cor memiliki komposisi paduan berbeda yang harus diratakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa bagian inti dan tepi dendrit logam cor memiliki komposisi paduan berbeda yang harus diratakan.</p>
  <h4>Poin bahasan</h4><p>Ketidaksetimbangan difusi padat selama pendinginan cepat menyebabkan unsur paduan menumpuk di ruang antar-dendrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak lengan dendrit sekunder (SDAS, λ_2) sebagai panjang difusi karakteristik; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa mikrograf sampel coran untuk mengukur jarak antar-dendrit λ_2, 2) kenali unsur substitusional yang paling lambat berdifusi (misal Cr, Mn, Mo pada baja), 3) tetapkan sasaran tingkat homogenisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ingot baja paduan besar yang membeku lambat memiliki jarak dendrit mencapai 200 μm dengan kadar krom lebih kaya di area antar-dendrit dibanding pusat lengan dendrit. Latihan: sebutkan satu dampak negatif segregasi kimia parah terhadap proses pengerjaan panas atau ketangguhan komponen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi pembekuan cetakan pengecoran penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi masalah rekayasa pertama yang diselesaikan menggunakan teori difusi substitusional Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh logam hasil pengecoran langsung memiliki komposisi kimia seragam sempurna di tingkat mikro.</p>
  </details>
  <details>
  <summary><h3>B. Perkiraan Waktu Homogenisasi dari Jarak Dendrit (L^2/D)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung pengaruh jarak lengan dendrit dan suhu pemanasan terhadap lamanya waktu anil homogenisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh jarak lengan dendrit dan suhu pemanasan terhadap lamanya waktu anil homogenisasi.</p>
  <h4>Poin bahasan</h4><p>Pengurangan jarak dendrit melalui pendinginan coran lebih cepat memberikan penghematan waktu kuadratik (∝ λ_2^2).</p>
  <h4>Definisi &amp; notasi</h4><p>t_hom ~ L^2 / D (dengan L ≈ λ_2 / 2, D lebih besar dari 0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil L sebagai separuh jarak antar-puncak segregasi dendrit, 2) hitung D unsur paling lambat pada suhu homogenisasi, 3) bandingkan waktu homogenisasi untuk dua ukuran dendrit berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperbesar jarak dendrit empat kali lipat dari 50 μm menjadi 200 μm membuat waktu homogenisasi membengkak menjadi (200/50)^2 = 16 kali lipat pada suhu yang sama. Latihan: berapa kali lebih cepat proses homogenisasi jika jarak dendrit dipangkas dari 120 μm menjadi 60 μm? (kunci: 4 kali lebih cepat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan biaya bahan bakar tungku pemanas ingot.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan hubungan skala kuadratik Bab 6D pada masalah metalurgi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghemat biaya dengan memperpanjang pendinginan cetakan hingga dendrit kasar lalu mengandalkan homogenisasi singkat.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Suhu Homogenisasi dan Risiko Peleburan Lokal (Incipient Melting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyeimbangkan kebutuhan suhu tinggi untuk memperbesar D terhadap bahaya mencairnya fase bertitik leleh rendah di batas butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan kebutuhan suhu tinggi untuk memperbesar D terhadap bahaya mencairnya fase bertitik leleh rendah di batas butir.</p>
  <h4>Poin bahasan</h4><p>Penetapan batas aman suhu homogenisasi sedikit di bawah suhu solidus non-ekuilibrium area antar-dendrit.</p>
  <h4>Definisi &amp; notasi</h4><p>T_hom harus lebih kecil dari T_solidus_lokal; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi unsur pengotor (seperti S, P) atau fase eutektik bertitik leleh rendah di daerah segregasi, 2) jaga suhu tungku minimal 30–50 °C di bawah titik leleh lokal tersebut, 3) pertimbangkan pemanasan bertahap bila segregasi parah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada paduan aluminium cor seri 2xxx, memanaskan terlalu dekat ke suhu eutektik demi mempercepat homogenisasi tembaga berisiko memicu peleburan lokal (burning) yang merusak keuletan secara permanen. Latihan: sebutkan dampak mekanis jika logam mengalami incipient melting selama pemanasan homogenisasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram fase terner paduan aluminium secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menekankan batas keamanan pemilihan suhu Arrhenius (Bab 7C).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu solidus rata-rata paduan nominal tanpa memperhitungkan titik leleh lebih rendah di daerah kaya pengotor.</p>
  </details>
  <details>
  <summary><h3>D. Peran Deformasi Panas dalam Memperpendek Jarak Difusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bagaimana proses penempaan (forging) atau pengerolan (rolling) memotong jarak difusi L sehingga homogenisasi jauh lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana proses penempaan (forging) atau pengerolan (rolling) memotong jarak difusi L sehingga homogenisasi jauh lebih cepat.</p>
  <h4>Poin bahasan</h4><p>Sinergi deformasi plastis dan difusi suhu tinggi untuk meratakan pita segregasi (banding) dalam baja tempa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecilan ketebalan L memperkecil waktu t ∝ L^2; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kurangi ukuran penampang ingot lewat pengerolan panas bertahap, 2) lakukan pemanasan penahanan (soaking) pada suhu austenit tinggi, 3) evaluasi kerataan struktur pita mikro.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meratakan segregasi ingot baja tanpa penempaan bisa memakan waktu ratusan jam di tungku, namun setelah penampang ditekan hingga jarak pita menyusut separuh, waktu difusi langsung turun menjadi seperempatnya. Latihan: sebutkan satu alasan mengapa baja cor langsung tidak mudah menggantikan baja tempa untuk poros beban berat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan gaya tekan mesin tempa atau roll mill.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi homogenisasi statis (11B) dengan praktik industri termomekanis.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu kali pemanasan statis untuk menghilangkan cacat pita segregasi parah tanpa deformasi mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan: Kapan Homogenisasi Laboratorium vs Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan batas antara kalkulasi difusi pengantar di buku ini terhadap perancangan resep tungku produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas antara kalkulasi difusi pengantar di buku ini terhadap perancangan resep tungku produksi.</p>
  <h4>Poin bahasan</h4><p>Ringkasan faktor industri yang tidak dihitung di model sederhana: keseragaman suhu beban tungku, atmosfer pelindung, dan waktu pendinginan akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi menuju rumpun Perlakuan Panas dan Pengerasan; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan estimasi t_hom buku ini sebagai patokan awal orde besar, 2) lanjutkan ke panduan tungku dan diagram fase industri untuk SOP pabrik, 3) verifikasi hasil dengan uji mikroskopik dan kekerasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model difusi satu dimensi mungkin memprediksi waktu 8 jam pada 1.150 °C, namun muatan tungku seberat 5 ton membutuhkan waktu tambahan beberapa jam agar bagian inti ingot mencapai suhu target. Latihan: sebutkan dua faktor lapangan di luar persamaan Fick yang memperpanjang waktu siklus tungku.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan siklus perlakuan panas industri lengkap (milik rumpun Perlakuan Panas dan Pengerasan).</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi homogenisasi dan mengantar ke aplikasi karburizing (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menjadikan angka estimasi t_hom satu dimensi langsung sebagai instruksi operator tungku industri tanpa uji sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi 2: Pengantar Karburizing dan Nitridasi Berbasis Difusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan solusi error function Hukum Fick II secara kuantitatif untuk merancang kedalaman difusi karbon (karburizing) dan pengenalan nitridasi permukaan.</p>
  <details>
  <summary><h3>A. Prinsip Dasar Karburizing Permukaan Baja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami tujuan rekayasa karburizing: menciptakan lapisan permukaan keras tahan aus sambil mempertahankan inti ulet tahan kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tujuan rekayasa karburizing: menciptakan lapisan permukaan keras tahan aus sambil mempertahankan inti ulet tahan kejut.</p>
  <h4>Poin bahasan</h4><p>Proses berlangsung pada fase austenit (FCC, sekitar 900–950 °C) agar kelarutan karbon tinggi dan merata.</p>
  <h4>Definisi &amp; notasi</h4><p>C_0 (inti rendah, misal 0,15–0,25%C) dan C_s (permukaan, misal 0,80–1,10%C); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih baja karbon rendah agar inti tetap tangguh, 2) panaskan hingga daerah austenit stabil, 3) paparkan gas kaya karbon atau media padat agar gradien C_s lebih besar dari C_0 mendorong difusi ke dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gigi transmisi otomotif memakai baja 0,20%C yang dikarburizing permukaannya hingga 0,85–1,00%C sehingga gigi tahan gesekan namun tidak patah getas saat menerima hentakan torsi. Latihan: sebutkan alasan mengapa tidak dipakai baja karbon tinggi 1,0%C langsung untuk roda gigi tahan kejut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses pendinginan celup (quenching) dan penemperan lanjutan (milik rumpun Perlakuan Panas).</p>
  <h4>Keterkaitan</h4><p>Menerapkan solusi Fick II (Bab 6B) pada contoh industri paling ikonik.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh ketebalan roda gigi harus jenuh karbon tinggi agar tahan aus.</p>
  </details>
  <details>
  <summary><h3>B. Studi Terhitung: Menentukan Waktu Karburizing pada 900 °C vs 1.000 °C</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung secara presisi durasi pemanasan untuk mencapai target kadar karbon 0,60%C pada kedalaman 1 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara presisi durasi pemanasan untuk mencapai target kadar karbon 0,60%C pada kedalaman 1 mm.</p>
  <h4>Poin bahasan</h4><p>Penggunaan parameter D0 = 2,3 × 10^-5 m^2/s, Qd = 148 kJ/mol, C0 = 0,20%, Cs = 1,00%, Cx = 0,60%, dan erf(z) = 0,50 (z = 0,4769).</p>
  <h4>Definisi &amp; notasi</h4><p>t = [x / (2·z)]^2 / D (dengan z dan D lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung rasio (0,60 − 0,20)/(1,00 − 0,20) = 0,50 → z = 0,4769, 2) hitung D pada 900 °C (5,91 × 10^-12 m^2/s) dan 1.000 °C (1,95 × 10^-11 m^2/s), 3) substitusikan x = 0,001 m untuk mencari t dalam detik dan jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 900 °C dibutuhkan t = [0,001/(2×0,4769)]^2 / 5,913×10^-12 = 185.914 s (51,64 jam); pada 1.000 °C waktu turun tajam menjadi 56.455 s (15,68 jam). Latihan: berapa jam waktu karburizing pada 1.000 °C jika target kedalaman diperkecil menjadi 0,5 mm? (kunci: 3,92 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan tahanan perpindahan massa gas–padat di permukaan (asumsi C_s tercapai instan).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Arrhenius (Bab 7A) dan error function (Bab 6B) dalam satu kalkulasi lengkap.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah target kedalaman 1 mm menjadi 0,001 m sebelum mengkuadratkannya.</p>
  </details>
  <details>
  <summary><h3>C. Tahap Boost–Diffuse dalam Karburizing Modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami cara praktis menyingkat waktu proses dengan menjaga C_s tinggi di tahap awal (boost) lalu menurunkannya (diffuse).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara praktis menyingkat waktu proses dengan menjaga C_s tinggi di tahap awal (boost) lalu menurunkannya (diffuse).</p>
  <h4>Poin bahasan</h4><p>Strategi menghindari pembentukan karbida batas butir berlebih sambil tetap mendorong karbon masuk lebih dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua tahap kondisi batas C_s,boost diikuti C_s,diffuse; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) terapkan potensial karbon tinggi saat awal untuk cepat menaikkan gradien konsentrasi, 2) turunkan potensial karbon ke target akhir (misal 0,80–0,90%C), 3) biarkan karbon merata tanpa melewati batas kelarutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daripada menahan baja di atmosfer potensial karbon sedang selama puluhan jam penuh, siklus boost 2 jam + diffuse 4 jam menghasilkan profil kedalaman efektif yang jauh lebih halus dan ekonomis. Latihan: sebutkan manfaat menurunkan potensial karbon di tahap diffuse.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman pengontrol sensor oksigen (oxygen probe) tungku industri.</p>
  <h4>Keterkaitan</h4><p>Memperkaya model satu tahap ideal pada subbab 12B dengan logika kendali praktis.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan tahap boost berkepanjangan hingga permukaan membentuk jaringan karbida getas.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Nitridasi dan Keunggulan Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan mekanisme difusi nitrogen dalam besi ferit (~500 °C) dengan karburizing karbon dalam austenit (~900 °C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan mekanisme difusi nitrogen dalam besi ferit (~500 °C) dengan karburizing karbon dalam austenit (~900 °C).</p>
  <h4>Poin bahasan</h4><p>Keuntungan utama nitridasi: tidak memerlukan transformasi fase atau pendinginan kejut sehingga distorsi dimensi komponen minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>N dalam BCC α-Fe (500 °C): D = 2,15 × 10^-12 m^2/s; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan komponen mengandung unsur pembentuk nitrida (Al, Cr, Mo, V), 2) jaga suhu proses di bawah suhu transformasi ferit–austenit, 3) evaluasi kedalaman difusi tipis (biasanya 0,1–0,5 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 500 °C nitrogen mampu menembus baja ferit dengan D = 2,15 × 10^-12 m^2/s membentuk lapisan sangat keras namun komponen presisi seperti poros bubungan tidak melengkung akibat pendinginan cepat. Latihan: sebutkan satu keunggulan nitridasi dibanding karburizing untuk komponen jadi yang sudah digerinda presisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail instalasi plasma nitriding atau reaktor gas amonia industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data difusivitas BCC Bab 5D dengan aplikasi pengerasan permukaan alternatif.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nitridasi ketika komponen membutuhkan kedalaman kasus tebal lebih dari 2 mm dalam waktu singkat.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Jarak Penetrasi dan Definisi Kedalaman Kasus (Case Depth)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan kedalaman kasus total terhadap kedalaman kasus efektif (misal pada kadar karbon tertentu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kedalaman kasus total terhadap kedalaman kasus efektif (misal pada kadar karbon tertentu).</p>
  <h4>Poin bahasan</h4><p>Pentingnya menyepakati satu definisi target konsentrasi C_x sebelum menghitung waktu pemanasan dengan rumus Fick II.</p>
  <h4>Definisi &amp; notasi</h4><p>ECD (Effective Case Depth) pada ambang C_x spesifik; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat apakah gambar teknik menyebut kedalaman total atau kedalaman efektif (misal pada 0,40%C), 2) masukkan ambang konsentrasi itu sebagai C_x pada solusi erf, 3) verifikasi hasil dengan uji mikrohardness setelah perlakuan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kurva karburizing yang sama, jarak menuju titik 0,60%C jauh lebih dangkal dibanding jarak menuju titik 0,25%C (hampir mendekati inti), sehingga salah membaca definisi gambar memicu perbedaan waktu tungku berlipat ganda. Latihan: mengapa pemeriksaan akhir kedalaman kasus pada produksi tetap memakai profil kekerasan mikro?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur uji kekerasan mikro Vickers/Knoop (milik Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi karburizing/nitridasi sebelum melangkah ke sintering (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu angka 'case depth 1 mm' sudah cukup tanpa menyertakan ambang konsentrasi atau kekerasannya.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Kualitas Karburizing: Kekerasan Permukaan vs Ketangguhan Inti</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengaitkan profil konsentrasi karbon hasil difusi dengan keseimbangan sifat akhir setelah pengerasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan profil konsentrasi karbon hasil difusi dengan keseimbangan sifat akhir setelah pengerasan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kemiringan gradien karbon (case-to-core transition) terhadap risiko mengelupas (spalling) pada beban kontak roda gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi halus kadar C permukaan (~0,85%) menuju inti (~0,20%); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa kehalusan penurunan profil C(x) dari permukaan ke inti, 2) pastikan tidak ada lonjakan karbida batas butir di permukaan, 3) verifikasi kedalaman kasus efektif pada beban kontak desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gradien karbon yang terlalu curam akibat tahap boost ekstrem tanpa tahap diffuse memicu batas tajam keras–lunak yang rawan mengelupas di bawah tekanan kontak berulang. Latihan: sebutkan alasan mengapa kadar karbon inti roda gigi karburizing sengaja dijaga rendah (0,15–0,25%C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian kekuatan tekan kontak Hertzian maupun uji kekerasan Rockwell (milik Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menutup bab aplikasi karburizing/nitridasi dan menghubungkan ke pengantar sintering (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menilai mutu karburizing hanya dari satu angka kekerasan permukaan tanpa memeriksa profil kedalaman transisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi 3: Pengantar Sintering dan Pengikatan Padat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan peran difusi permukaan, batas butir, dan volume dalam menyatukan serbuk logam atau keramik menjadi benda padat tanpa peleburan penuh.</p>
  <details>
  <summary><h3>A. Gaya Penggerak Sintering: Pengurangan Energi Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa partikel serbuk halus cenderung menyatu ketika dipanaskan di bawah titik lelehnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa partikel serbuk halus cenderung menyatu ketika dipanaskan di bawah titik lelehnya.</p>
  <h4>Poin bahasan</h4><p>Tumpukan serbuk memiliki luas permukaan spesifik sangat tinggi sehingga sistem menurunkan energi bebas dengan membentuk leher sambungan dan menghilangkan pori.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔG_sinter = γ_s · ΔA (dengan ΔA negatif); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan ukuran partikel serbuk (semakin halus semakin besar gaya penggerak), 2) pastikan kontak antar-partikel cukup rapat akibat pemadatan awal, 3) panaskan hingga rezim 0,6–0,85 T_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk keramik alumina berdiameter 0,5 μm memiliki energi permukaan jauh lebih besar dibanding butiran 50 μm sehingga dapat disinter jauh lebih rapat pada suhu yang lebih rendah. Latihan: mengapa pemadatan awal (compacting) sangat penting sebelum serbuk dimasukkan ke tungku sintering?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur die-compaction maupun peralatan Metal Injection Molding (MIM) penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan difusi permukaan (Bab 10D) dengan teknologi pembuatan komponen padat.</p>
  <h4>Kesalahan umum</h4><p>Mengira partikel serbuk logam hanya dapat menyatu jika dipanaskan melewati titik lelehnya.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Awal, Menengah, dan Akhir Sintering</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan pertumbuhan leher tanpa penyusutan besar (tahap awal) dari penutupan pori dan densifikasi (tahap menengah–akhir).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pertumbuhan leher tanpa penyusutan besar (tahap awal) dari penutupan pori dan densifikasi (tahap menengah–akhir).</p>
  <h4>Poin bahasan</h4><p>Transisi pori saling terhubung (open porosity) menjadi pori terisolasi (closed porosity) di dalam benda kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas relatif ρ_rel = ρ_aktual / ρ_teoretis; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pantau pertumbuhan leher antar-partikel pada tahap awal, 2) ukur penyusutan linear komponen saat saluran pori mulai menyempit, 3) batasi suhu dan waktu akhir agar butir tidak tumbuh terlalu kasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan perunggu berpori (self-lubricating bearing) sengaja dihentikan pada tahap sintering awal–menengah agar porositas terbuka tetap tersisa untuk menampung minyak pelumas. Latihan: sebutkan perbedaan antara pori terbuka dan pori tertutup terkait sifat kebocoran komponen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode hot isostatic pressing (HIP) industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta fenomena difusi pada bahan berpori.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan seluruh proses sintering selalu menargetkan densitas 100% tanpa pori sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Jalur Difusi Pemicu Pertumbuhan Leher vs Densifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan mekanisme yang hanya menebalkan leher sambungan dari mekanisme yang benar-benar menarik pusat partikel saling mendekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan mekanisme yang hanya menebalkan leher sambungan dari mekanisme yang benar-benar menarik pusat partikel saling mendekat.</p>
  <h4>Poin bahasan</h4><p>Difusi permukaan/uap menumbuhkan leher tanpa menyusutkan jarak antar-partikel, sedangkan difusi batas butir dan difusi volume menghasilkan penyusutan nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyusutan jarak pusat partikel menuntut migrasi vacancy keluar dari leher; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali jalur difusi dominan berdasarkan ukuran partikel dan suhu, 2) bila targetnya densifikasi tinggi, naikkan suhu hingga difusi batas butir/kisi aktif, 3) hindari terlalu lama di suhu rendah yang menghabiskan gaya penggerak lewat difusi permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memanaskan serbuk keramik terlalu lambat di suhu sedang bisa membuat leher menebal dan partikel menjadi kasar (coarsening) melalui difusi permukaan tanpa banyak menaikkan kepadatan benda. Latihan: jalur difusi mana yang paling berperan mendorong penyusutan pusat partikel menuju pori tertutup?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan eksponen hukum pertumbuhan leher x^n = B·t secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara ilmiah peran perbedaan D_permukaan vs D_gb vs D_kisi (Bab 2E).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penebalan leher sambungan serbuk otomatis selalu menandakan penyusutan pori yang sempurna.</p>
  </details>
  <details>
  <summary><h3>D. Peran Atmosfer Pelindung Selama Sintering</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami bahwa lapisan oksida tipis di permukaan partikel serbuk dapat menghambat seluruh jalannya difusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa lapisan oksida tipis di permukaan partikel serbuk dapat menghambat seluruh jalannya difusi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan gas pereduksi (seperti hidrogen atau atmosfer vakum) untuk menjaga permukaan logam tetap murni dan reaktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghilangan oksida permukaan agar kontak logam–logam langsung; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali kecenderungan oksidasi unsur serbuk (misal Cr, Ti, Al sangat peka oksigen), 2) pilih atmosfer inert, vakum, atau gas pereduksi sesuai material, 3) pastikan titik embun (dew point) gas cukup rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk baja tahan karat yang kaya krom gagal disinter rapat dalam atmosfer udara biasa karena langsung terbungkus lapisan Cr_2O_3 stabil yang menghalangi perpindahan atom antar-butir. Latihan: sebutkan dampak adanya oksigen bocor ke dalam tungku sintering serbuk besi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem katup keselamatan pembakaran gas hidrogen industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebersihan antarmuka (Bab 9A) dengan keberhasilan penyatuan serbuk.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan udara ruangan masuk ke tungku sintering dengan anggapan panas tinggi saja cukup menyatukan serbuk logam.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Terhadap Rumpun Metalurgi Serbuk dan Material Maju</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan bahwa pembahasan penuh fabrikasi serbuk, pencetakan, dan kendali mutu akhir dibahas pada rumpun terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa pembahasan penuh fabrikasi serbuk, pencetakan, dan kendali mutu akhir dibahas pada rumpun terpisah.</p>
  <h4>Poin bahasan</h4><p>Peta transisi: buku ini meletakkan fisika dasar difusi sintering, sedangkan perancangan cetakan dan sifat akhir berada di rumpun Metalurgi Serbuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi rumpun: Ilmu dan Rekayasa Material → Metalurgi Serbuk dan Material Maju; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pahami gaya penggerak energi permukaan dan jalur difusi di bab ini, 2) lanjutkan ke rumpun Metalurgi Serbuk untuk perhitungan kompaksi dan toleransi penyusutan cetakan, 3) hubungkan dengan karakterisasi porositas akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perhitungan kompensasi penyusutan cetakan 15% saat merancang roda gigi sinter membutuhkan data empiris serbuk dari panduan Metalurgi Serbuk, bukan hanya hukum difusi dasar. Latihan: sebutkan dua topik praktis sintering yang berada di luar cakupan buku ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses produksi metalurgi serbuk dan sintering penuh.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin batas cakupan buku sesuai daftar awal berkas.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menentukan dimensi cetakan presisi pabrik hanya dari teori kualitatif pertumbuhan leher.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Difusi pada Paduan Baja dan Fenomena Transformasi Terkendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan perilaku karbon dan unsur paduan di dalam besi untuk menjelaskan bagaimana difusi mengendalikan pengerasan, dekarburisasi, serta stabilitas baja suhu tinggi.</p>
  <details>
  <summary><h3>A. Difusi Karbon dalam Fase α-Fe (BCC) vs γ-Fe (FCC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum kontras kelincahan dan batas kelarutan karbon pada dua alotropi utama baja struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum kontras kelincahan dan batas kelarutan karbon pada dua alotropi utama baja struktural.</p>
  <h4>Poin bahasan</h4><p>Mengapa transformasi perlit/ferit–sementit sangat bergantung pada kemampuan karbon berdifusi jarak pendek pada batas fase.</p>
  <h4>Definisi &amp; notasi</h4><p>BCC: Q_d = 80 kJ/mol, kelarutan rendah; FCC: Q_d = 148 kJ/mol, kelarutan tinggi; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi suhu operasi terhadap batas transformasi 727 °C dan 912 °C, 2) gunakan D0 dan Qd yang sesuai fase stabil, 3) pahami bahwa pendinginan terlalu cepat menghentikan difusi karbon dan menghasilkan martensit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pendinginan lambat austenit, karbon memiliki waktu berdifusi membentuk lapisan bergantian ferit dan sementit (perlit); jika didinginkan super cepat, karbon terjebak dalam kisi dan memicu kekerasan tinggi martensit. Latihan: sebutkan satu perbedaan utama antara perlit dan martensit ditinjau dari sempat tidaknya karbon berdifusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembacaan penuh diagram TTT/CCT (milik rumpun Perlakuan Panas).</p>
  <h4>Keterkaitan</h4><p>Menyatukan data Tabel 5.2 (Bab 5D) dengan perilaku nyata paduan baja.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan mendadak nilai D karbon saat baja melewati suhu transformasi kritis BCC–FCC.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Unsur Paduan (Cr, Mo, Ni, Mn) Terhadap Difusi Karbon</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali mengapa baja paduan lebih lambat berubah fase dibanding baja karbon polos saat didinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa baja paduan lebih lambat berubah fase dibanding baja karbon polos saat didinginkan.</p>
  <h4>Poin bahasan</h4><p>Pembentuk karbida kuat (Cr, Mo, V) memperlambat gerak karbon dan menuntut atom paduan substitusional ikut berdifusi.</p>
  <h4>Definisi &amp; notasi</h4><p>D_substitusional lebih kecil jauh dibanding D_karbon interstisial; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek apakah baja mengandung unsur paduan pembentuk karbida, 2) pahami efek perlambatan tersebut terhadap kemampuan pengerasan (hardenability), 3) waspadai perlunya waktu tahan lebih lama saat anil atau tempering.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja perkakas yang kaya krom dan molibdenum membutuhkan suhu tempering dan waktu tahan lebih terkendali karena atom-atom Cr dan Mo bergerak jauh lebih lambat dibanding atom karbon saat membentuk karbida sekunder. Latihan: mengapa penambahan unsur paduan kecil pada baja dapat memudahkan pembentukan martensit tanpa pendinginan air ekstrem?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimiawi kompleks pembentukan seluruh jenis karbida (M_23C_6, M_6C).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbandingan interstisial vs substitusional (Bab 3) dengan perilaku baja industri.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh baja paduan memiliki waktu pemanasan dan laju pendinginan identik dengan baja karbon polos 1020.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Dekarburisasi dan Kehilangan Kekerasan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan kembali hitungan dekarburisasi (Bab 6E) dengan langkah pencegahan praktis di bengkel tempa dan las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kembali hitungan dekarburisasi (Bab 6E) dengan langkah pencegahan praktis di bengkel tempa dan las.</p>
  <h4>Poin bahasan</h4><p>Penggunaan atmosfer pelindung, pelapis anti-dekarburisasi, serta pembuangan lapisan kulit luar (machining allowance).</p>
  <h4>Definisi &amp; notasi</h4><p>Δx_dekarb ~ 2·√(D·t); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) perkirakan ketebalan lapisan kehilangan karbon dari waktu dan suhu pemanasan, 2) tambahkan cadangan pembubutan lebih besar daripada Δx_dekarb, 3) pantau atmosfer tungku agar tidak bersifat mengoksidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas baja berkarbon tinggi yang kehilangan karbon setebal 0,3 mm di permukaannya akibat pemanasan udara terbuka akan cepat mengalami patah lelah karena lapisan luar menjadi lunak dan lemah. Latihan: sebutkan dua cara sederhana menekan dekarburisasi saat memanaskan batang baja di bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pengelasan khusus baja karbon tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan contoh hitung Bab 6E dengan dampak keandalan komponen nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mutu permukaan baja hanya dari uji kekerasan di bagian inti setelah pemanasan udara terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Difusi Hidrogen dan Risiko Kegetasan Hidrogen (Hydrogen Embrittlement)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami bahaya atom hidrogen berukuran sangat kecil yang dapat berdifusi cepat di dalam baja bahkan pada suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahaya atom hidrogen berukuran sangat kecil yang dapat berdifusi cepat di dalam baja bahkan pada suhu ruang.</p>
  <h4>Poin bahasan</h4><p>Pengumpulan atom hidrogen di daerah tegangan tarik tinggi dan cacat mikro yang memicu retak tertunda mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari H sangat kecil → mobilitas tinggi di kisi BCC pada T ruang; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi sumber masuknya hidrogen (pelapisan elektrokimia, pengelasan lembab, lingkungan H_2S), 2) terapkan pemanggangan pelepasan hidrogen (baking ~200 °C) segera setelah pelapisan baut kekuatan tinggi, 3) hindari paparan korosi asam pada baja ultra-kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut baja berkekuatan tarik sangat tinggi yang selesai dilapisi seng dapat retak patah sendiri berjam-jam setelah dikencangkan jika atom hidrogen tidak segera dikeluarkan melalui pemanasan baking. Latihan: mengapa proses pemanggangan pelepasan hidrogen dapat bekerja cukup baik pada suhu rendah sekitar 200 °C?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme patah getas mekanika rekahan penuh (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sisi destruktif dari difusi interstisial cepat pada suhu rendah.</p>
  <h4>Kesalahan umum</h4><p>Menunda proses baking baut berkekuatan tinggi terlalu lama hingga retak mikro telanjur muncul.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Stabilitas Mikrostruktur Baja pada Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan batas suhu kerja baja tahan panas akibat percepatan difusi yang melunakkan endapan penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas suhu kerja baja tahan panas akibat percepatan difusi yang melunakkan endapan penguat.</p>
  <h4>Poin bahasan</h4><p>Konsep pengkasaran endapan (coarsening / Ostwald ripening) sebagai akibat perpindahan atom substitusional jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu jangka panjang baja feritik vs baja tahan karat austenitik; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cocokkan suhu layanan pipa atau boiler terhadap ambang aktivitas difusi paduan, 2) perhatikan gejala spheroidisasi sementit dan pengkasaran karbida setelah puluhan ribu jam operasi, 3) pilih paduan berbasis nikel atau austenitik untuk suhu ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap baja feritik yang dioperasikan puluhan tahun di atas batas suhunya perlahan mengalami perubahan bentuk perlit berlapis menjadi bola-bola sementit kasar yang menurunkan kekuatannya. Latihan: sebutkan mengapa peningkatan waktu layanan pada suhu tinggi dapat menurunkan kekuatan baja meski tidak ada korosi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi umur sisa creep (Larson–Miller).</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi material dan mengantar ke studi kesalahan umum &amp; latihan terpadu (Bab 15–18).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kekuatan tarik suhu ruang baja sebagai jaminan ketahanan jangka panjang pada suhu 600 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Perhitungan dan Interpretasi Difusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kekeliruan teknis paling sering terjadi saat menyelesaikan soal maupun menganalisis data difusi di dunia rekayasa.</p>
  <details>
  <summary><h3>A. Salah Konversi Suhu (°C ke K) dan Energi (kJ ke J)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangkap dua sumber kesalahan aritmatika terbesar dalam penerapan persamaan Arrhenius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap dua sumber kesalahan aritmatika terbesar dalam penerapan persamaan Arrhenius.</p>
  <h4>Poin bahasan</h4><p>Pembuktian dampak numerik bila memasukkan suhu Celsius atau energi kJ/mol tanpa penyelarasan konstanta R.</p>
  <h4>Definisi &amp; notasi</h4><p>K = °C + 273,15; 1 kJ = 1.000 J; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek selalu apakah satuan suhu sudah K sebelum menekan tombol exp(), 2) pastikan energi aktivasi dan konstanta gas sama-sama dalam J/mol atau sama-sama eV/atom, 3) uji kewajaran nilai eksponen (umumnya berkisar −5 hingga −40 pada logam padat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan Qd = 148 (bukan 148.000) bersama R = 8,314 pada T = 1.173 K menghasilkan exp(−0,015) ≈ 0,985 alih-alih nilai benar exp(−15,17) ≈ 2,57 × 10^-7 (meleset jutaan kali!). Latihan: sebutkan cara cepat mendeteksi apakah angka D hasil kalkulasi Anda masuk akal untuk logam padat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesalahan pemrograman umum pada bahasa komputer tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi numerik seluruh persamaan Bab 5, 7, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan kalkulator tanpa menulis satuan di samping angka terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Mencampuradukkan Hukum Fick I dan Hukum Fick II</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan pembaca tidak memakai rumus linear gradien tetap pada kasus transien seperti karburizing atau dekarburisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca tidak memakai rumus linear gradien tetap pada kasus transien seperti karburizing atau dekarburisasi.</p>
  <h4>Poin bahasan</h4><p>Pohon keputusan singkat: apakah C di dalam benda berubah terhadap waktu? Ya → Fick II; Tidak → Fick I.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunak (∂C/∂t = 0) vs Transien (∂C/∂t ≠ 0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca skenario soal untuk mencari kata kunci durasi pemanasan dan kedalaman penetrasi, 2) bila diminta fluks konstan melewati membran tipis gunakan Fick I, 3) bila diminta profil konsentrasi pada x dan t gunakan Fick II.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan J = −D·ΔC/Δx untuk mencari kedalaman penetrasi karbon 1 mm selama 4 jam mengabaikan penumpukan atom di dalam baja sehingga gagal total menggambarkan profil melengkung. Latihan: tentukan apakah aliran hidrogen konstan melintasi dinding pipa tipis yang telah beroperasi 100 jam memakai Fick I atau Fick II (kunci: Fick I).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian numerik beda hingga untuk kondisi campuran.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemisahan Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih rumus Fick I hanya karena lebih pendek daripada fungsi error Fick II.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Batas Validitas Solusi Semi-Tak-Hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa apakah benda kerja cukup tebal agar gelombang difusi dari kedua permukaan tidak saling bertabrakan di tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah benda kerja cukup tebal agar gelombang difusi dari kedua permukaan tidak saling bertabrakan di tengah.</p>
  <h4>Poin bahasan</h4><p>Syarat praktis: ketebalan benda L jauh lebih besar daripada 2·√(D·t) (biasanya separuh tebal di atas 4·√(D·t)).</p>
  <h4>Definisi &amp; notasi</h4><p>L / 2 lebih besar dari 4·√(D·t) untuk menjaga konsentrasi tengah tetap C_0; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung jarak karakteristik 2·√(D·t) setelah menghitung kasus, 2) bandingkan dengan separuh ketebalan pelat atau jari-jari poros, 3) jika sudah bertemu di tengah, gunakan solusi deret pelat berhingga (bukan erf tunggal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lembaran baja tipis setebal 0,4 mm yang dikarburizing dari kedua sisi dengan jarak karakteristik 0,5 mm, karbon dari kedua sisi bertemu di tengah sehingga konsentrasi inti ikut naik di atas C_0. Latihan: kapan kita harus waspada terhadap asumsi padatan semi-tak-hingga pada proses perlakuan pelat tipis?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan solusi deret Fourier pelat berhingga.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan penerapan solusi analitik Bab 6B pada komponen tipis.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus error function semi-tak-hingga pada kawat halus atau pelat tipis berdurasi pemanasan sangat lama.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Menentukan Nilai C_s, C_0, dan C_x pada Solusi Error</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan ketiga variabel konsentrasi secara konsisten agar tanda dan rasio pecahan selalu berada di antara 0 dan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketiga variabel konsentrasi secara konsisten agar tanda dan rasio pecahan selalu berada di antara 0 dan 1.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan cepat: C_x selalu wajib berada di antara nilai C_0 (awal) dan C_s (permukaan).</p>
  <h4>Definisi &amp; notasi</h4><p>0 ≤ (C_x − C_0)/(C_s − C_0) ≤ 1; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tandai secara tertulis mana kadar awal inti (C_0), mana kadar atmosfer permukaan (C_s), dan mana target kedalaman (C_x), 2) pastikan hasil pecahan tidak pernah negatif atau melebihi 1, 3) selesaikan nilai erf(z) = 1 − pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tertukarnya C_0 = 0,20% dengan C_s = 1,00% saat target C_x = 0,40% menghasilkan rasio (0,40 − 1,00)/(0,20 − 1,00) = 0,75 alih-alih 0,25 sehingga durasi karburizing menjadi meleset tajam. Latihan: periksa apakah target C_x = 1,2% mungkin dicapai bila C_0 = 0,2% dan C_s = 1,0%? (kunci: tidak mungkin tanpa menaikkan C_s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus difusi dengan batas C_s berubah terhadap waktu.</p>
  <h4>Keterkaitan</h4><p>Menutup celah kesalahan paling sering dalam latihan kelas maupun praktik industri.</p>
  <h4>Kesalahan umum</h4><p>Menghitung argumen z tanpa terlebih dulu mengecek kewajaran angka fraksi di ruas kiri.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Cepat Sebelum Menyimpulkan Angka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberikan lima langkah verifikasi mandiri setiap kali menyelesaikan kalkulasi difusi rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan lima langkah verifikasi mandiri setiap kali menyelesaikan kalkulasi difusi rekayasa.</p>
  <h4>Poin bahasan</h4><p>Checklist: 1) Satuan SI (K, m, s, J/mol); 2) Mekanisme &amp; fase benar; 3) Fick I vs II tepat; 4) Syarat semi-tak-hingga lolos; 5) Nilai D dan t masuk akal.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar verifikasi lima titik; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis ulang semua data input dalam satuan SI, 2) periksa kembali kecocokan sumber tabel D0 dan Qd, 3) lakukan uji kewajaran terhadap jarak skala kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menemukan hasil waktu karburizing 0,002 detik atau 500 tahun untuk kedalaman 1 mm pada baja 950 °C adalah alarm instan bahwa terjadi kesalahan satuan pada D0, Qd, atau x. Latihan: sebutkan dua tanda angka tidak wajar yang wajib memicu perhitungan ulang dari awal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan validasi eksperimen langsung pada sampel nyata.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi studi kasus terpadu di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung percaya pada angka keluaran perangkat lunak atau kalkulator tanpa pemeriksaan orde besar fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu dan Soal Evaluasi Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan perhitungan Arrhenius, Fick I, Fick II, dan skala dendrit dalam beberapa skenario terpadu lengkap dengan kunci verifikasi.</p>
  <details>
  <summary><h3>A. Kasus 1: Optimasi Siklus Karburizing Roda Gigi Baja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggabungkan analisis Arrhenius, kelarutan fase, dan waktu tahan untuk memilih suhu proses paling rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan analisis Arrhenius, kelarutan fase, dan waktu tahan untuk memilih suhu proses paling rasional.</p>
  <h4>Poin bahasan</h4><p>Perbandingan teknis 900 °C (51,64 jam) vs 1.000 °C (15,68 jam) untuk target 1 mm 0,60%C beserta pertimbangan pertumbuhan butir.</p>
  <h4>Definisi &amp; notasi</h4><p>D_FCC (900 °C) = 5,91 × 10^-12 m^2/s; D_FCC (1.000 °C) = 1,95 × 10^-11 m^2/s; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung kebutuhan waktu pada kedua suhu memakai solusi erf, 2) bandingkan penghematan durasi (~70%), 3) diskusikan risiko distorsi dan pembesaran butir sebelum memilih suhu akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan suhu dari 900 °C ke 1.000 °C memang memangkas waktu proses dari 51,64 jam menjadi 15,68 jam, tetapi operator wajib memastikan baja mengandung unsur penghambat butir halus (seperti Al atau Nb). Latihan: hitung rasio penghematan waktu jika suhu dinaikkan dari 900 °C ke 1.000 °C (kunci: turun 69,6%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas harga gas alam maupun kapasitas tungku pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 6, 7, dan 12 dalam satu evaluasi keputusan nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih suhu tertinggi mutlak tanpa mempertimbangkan degradasi ukuran butir austenit.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Evaluasi Membran Logam Penahan Gas di Industri Kimia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan ketebalan dan luas minimum dinding pemisah untuk membatasi laju kebocoran gas di bawah ambang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ketebalan dan luas minimum dinding pemisah untuk membatasi laju kebocoran gas di bawah ambang aman.</p>
  <h4>Poin bahasan</h4><p>Penggunaan Hukum Fick I keadaan tunak untuk mengonversi batas kebocoran kg/hari menjadi spesifikasi desain pelat.</p>
  <h4>Definisi &amp; notasi</h4><p>M = J · A · t = D · A · t · ΔC / Δx (dengan Δx lebih besar dari 0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi batas kebocoran maksimum harian menjadi satuan kg/s, 2) masukkan beda konsentrasi dan nilai D material pada suhu operasi, 3) hitung ketebalan minimum dinding Δx.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila batas kebocoran untuk membran luas A = 2 m^2 selama 24 jam (86.400 s) adalah 0,002 kg dengan ΔC = 0,5 kg/m^3 dan D = 5,0 × 10^-11 m^2/s, maka J_maks = 1,16 × 10^-8 kg/(m^2·s) sehingga ketebalan minimum Δx = (5,0×10^-11 × 0,5) / (1,16×10^-8) = 2,16 mm. Latihan: berapa ketebalan minimum jika luas membran diperkecil menjadi 1 m^2? (kunci: 1,08 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi kekuatan tekan dinding membran (lihat Mekanika Kekuatan Material).</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan praktis Hukum Fick I (Bab 4) dalam desain keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Melupakan konversi waktu operasi harian ke detik saat mencari ketebalan minimum.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Perhitungan Pengendalian Mutu Dekarburisasi Pegas Baja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan batas waktu pemanasan maksimum di udara sebelum lapisan kulit luar baja kehilangan kekuatan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas waktu pemanasan maksimum di udara sebelum lapisan kulit luar baja kehilangan kekuatan desain.</p>
  <h4>Poin bahasan</h4><p>Evaluasi balik solusi erf untuk mencari batas waktu maksimum t bila kedalaman kehilangan karbon kritis sudah ditentukan.</p>
  <h4>Definisi &amp; notasi</h4><p>t_maks = [x_kritis / (2·z)]^2 / D; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan kedalaman maksimum diizinkan yang masih bisa dibuang atau ditoleransi (x_kritis), 2) tentukan z dari batas penurunan karbon permukaan yang diizinkan, 3) hitung durasi pemanasan maksimum t_maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja 0,80%C pada atmosfer C_s = 0% dengan batas aman 0,52%C di x = 0,5 mm (z = 0,6588, D = 2,0 × 10^-11 m^2/s), waktu maksimum adalah 7.200 s (2 jam); melebihi 2 jam langsung mendorong zona lunak lebih dalam. Latihan: apa yang terjadi pada t_maks jika x_kritis diperketat menjadi 0,25 mm? (kunci: turun menjadi seperempatnya yaitu 0,5 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik lapisan cat pelindung anti-dekarburisasi komersial.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali analisis Bab 6E dan 14C sebagai kendali mutu bengkel.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kehilangan karbon 0,1 mm selalu tidak berbahaya tanpa memeriksa tegangan maksimum permukaan pegas.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Pemilihan Antara Perhalusan Coran vs Pemanasan Lama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan dampak pendinginan cetakan cepat (mengecilkan dendrit) terhadap biaya energi homogenisasi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dampak pendinginan cetakan cepat (mengecilkan dendrit) terhadap biaya energi homogenisasi jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Menghitung penghematan waktu kuadratik akibat mengecilkan jarak lengan dendrit sekunder SDAS.</p>
  <h4>Definisi &amp; notasi</h4><p>t_2 / t_1 = (λ_2b / λ_2a)^2; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur SDAS rata-rata pada dua desain cetakan berbeda (pasir vs logam dingin), 2) hitung rasio kuadrat pengurangan waktu homogenisasi, 3) evaluasi trade-off biaya cetakan vs jam tungku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti cetakan pasir yang menghasilkan λ_2 = 160 μm dengan cetakan logam (chill) ber-λ_2 = 40 μm memangkas waktu homogenisasi secara teoretis hingga (40/160)^2 = 1/16 kali (turun 93,75%). Latihan: berapa kali lipat penghematan waktu jika λ_2 diturunkan dari 100 μm menjadi 50 μm? (kunci: 4 kali lipat lebih cepat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas risiko retak panas akibat pendinginan cetakan terlalu cepat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori homogenisasi Bab 11 dengan keputusan manufaktur.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya harga cetakan tanpa menghitung biaya puluhan jam energi tungku homogenisasi.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Diagnosis Kegagalan Sambungan Las Dua Logam Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan kemunculan rongga mikro di antarmuka sambungan logam berbeda yang bekerja pada suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kemunculan rongga mikro di antarmuka sambungan logam berbeda yang bekerja pada suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Menerapkan konsep efek Kirkendall dan pembentukan lapisan senyawa getas akibat difusi substitusional tak seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran balik vacancy akibat D_A ≠ D_B; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi perbedaan difusivitas intrinsik kedua logam yang disambung, 2) periksa lokasi munculnya pori di sisi logam dengan atom yang berdifusi lebih cepat, 3) pertimbangkan penggunaan lapisan penghalang difusi (diffusion barrier).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sambungan suhu tinggi antara dua paduan berbeda yang satu unsur utamanya jauh lebih lincah, muncul deretan pori di sepanjang garis las yang akhirnya menjadi awal retak patah. Latihan: sebutkan satu cara material mencegah dua logam berinteraksi langsung terlalu cepat pada suhu kerja tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian tarik atau uji impak sambungan las.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian studi kasus dengan mengaitkan efek klasik Bab 3D ke kegagalan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan cacat gelembung gas tukang las tanpa memeriksa kemungkinan terbentuknya pori Kirkendall.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Panduan Ringkas Pemodelan Numerik dan Simulasi Difusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan dasar metode beda hingga (finite difference) ketika asumsi analitik D konstan atau geometri sederhana tidak lagi memadai.</p>
  <details>
  <summary><h3>A. Kapan Solusi Analitik Error Function Harus Ditinggalkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali kondisi batas atau sifat material nyata yang menuntut pemecahan numerik berbasis komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi batas atau sifat material nyata yang menuntut pemecahan numerik berbasis komputer.</p>
  <h4>Poin bahasan</h4><p>Tiga pemicu utama: D bergantung kuat pada konsentrasi D(C), suhu berubah terhadap waktu T(t), serta geometri komponen rumit 2D/3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan numerik eksplisit vs implisit; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah kasus memiliki D dan T konstan serta geometri semi-tak-hingga, 2) jika ya, tetap gunakan rumus analitik erf yang cepat, 3) jika tidak, diskritisasikan ruang dan waktu ke dalam jaring node.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses karburizing gas dua tahap (boost–diffuse) pada roda gigi berlekuk tajam tidak dapat diselesaikan persis dengan satu rumus erf sehingga insinyur memakai skema beda hingga. Latihan: sebutkan satu keuntungan utama simulasi numerik untuk siklus pemanasan bertingkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menulis perangkat lunak komersial penuh atau membahas algoritma matriks besar.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori analitik Bab 6 menuju perangkat bantu komputasi rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Memakai perangkat lunak simulasi mahal tanpa pernah memvalidasi langkah awalnya terhadap solusi analitik sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Diskritisasi Ruang (Δx) dan Waktu (Δt)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara intuitif cara mengubah persamaan diferensial parsial Hukum Fick II menjadi hitungan penjumlahan sederhana antar-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara intuitif cara mengubah persamaan diferensial parsial Hukum Fick II menjadi hitungan penjumlahan sederhana antar-titik.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi baru di satu titik bergantung pada konsentrasi titik itu sendiri dan rata-rata dua titik tetangganya.</p>
  <h4>Definisi &amp; notasi</h4><p>C_i^(n+1) = C_i^n + r · (C_(i+1)^n − 2·C_i^n + C_(i−1)^n) dengan r = D·Δt / Δx^2; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bagi ketebalan komponen menjadi segmen merata Δx, 2) pilih langkah waktu Δt yang memenuhi syarat kestabilan, 3) hitung profil langkah demi langkah dari waktu awal menuju waktu akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk simulasi sederhana 1D eksplisit, nilai bilangan Fourier difusi r = D·Δt/Δx^2 wajib dijaga di bawah atau sama dengan 0,5 agar perhitungan tidak berosilasi tak terkendali. Latihan: jika Δx diperkecil menjadi separuh demi ketelitian lebih tinggi, bagaimana batas Δt maksimum berubah agar r tetap aman? (kunci: harus diperkecil menjadi seperempatnya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode elemen hingga (FEM) atau volume hingga (FVM) 3D.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara kerja paling transparan di balik simulator difusi.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar langkah waktu Δt sesuka hati pada skema eksplisit hingga angka konsentrasi meledak menjadi negatif.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Kestabilan Numerik dan Pemeriksaan Kekekalan Massa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan hasil perhitungan komputer tetap masuk akal secara fisik dengan memantau stabilitas dan total massa atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil perhitungan komputer tetap masuk akal secara fisik dengan memantau stabilitas dan total massa atom.</p>
  <h4>Poin bahasan</h4><p>Kriteria r ≤ 0,5 pada skema eksplisit 1D serta penjumlahan integral luas kurva C(x) untuk menguji tidak ada massa yang hilang atau muncul gaib.</p>
  <h4>Definisi &amp; notasi</h4><p>r = D·Δt / Δx^2 ≤ 0,5 (untuk 1D eksplisit); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung nilai r sebelum menjalankan perulangan waktu, 2) pantau apakah setiap nilai C hasil hitungan tetap berada di antara C_min dan C_max, 3) periksa konvergensi hasil dengan mengecilkan Δx menjadi separuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila Δx = 0,1 mm (10^-4 m) dan D = 2,0 × 10^-11 m^2/s, maka batas aman langkah waktu adalah Δt ≤ 0,5 × (10^-4)^2 / (2,0 × 10^-11) = 250 detik. Latihan: hitung batas Δt maksimum bila D = 5,0 × 10^-12 m^2/s pada Δx = 0,1 mm (kunci: 1.000 detik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stabilitas tanpa syarat skema Crank–Nicolson secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menanamkan disiplin verifikasi kode bagi insinyur material.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerima grafik mulus hasil spreadsheet atau skrip tanpa memeriksa nilai r atau uji kekekalan massa.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Model Numerik Menggunakan Solusi Analitik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji ketepatan skrip perhitungan beda hingga pada kondisi khusus sederhana sebelum dipakai untuk kasus nyata kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketepatan skrip perhitungan beda hingga pada kondisi khusus sederhana sebelum dipakai untuk kasus nyata kompleks.</p>
  <h4>Poin bahasan</h4><p>Benchmark wajib: setel D konstan dan C_s tetap pada model numerik lalu bandingkan profilnya terhadap fungsi erf analitik.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif = |C_num − C_erf| / C_erf × 100%; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jalankan kode numerik pada data uji karburizing Bab 12B, 2) hitung selisih hasil terhadap rumus erf pada beberapa kedalaman x, 3) lanjutkan ke fitur lanjutan (seperti D(C) atau T(t)) hanya setelah galat kurang dari 1–2%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika perhitungan beda hingga Anda untuk kasus 900 °C menghasilkan selisih lebih dari 10% dibanding solusi analitik erf pada x = 0,5 mm, kemungkinan terdapat salah ketik rumus batas atau ukuran Δx terlalu kasar. Latihan: sebutkan dua keuntungan memiliki satu kasus benchmark analitik sebelum memulai simulasi industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas validasi statistik desain eksperimen (DoE).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komputasi modern dengan ketepatan analitik Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tampilan grafik komputer yang rapi tanpa pernah mengujinya terhadap satu kasus teoretis pasti.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kesiapan Menuju Perangkat Lunak Komersial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membekali pembaca daftar periksa kritis saat kelak memakai perangkat simulasi difusi/metalurgi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membekali pembaca daftar periksa kritis saat kelak memakai perangkat simulasi difusi/metalurgi industri.</p>
  <h4>Poin bahasan</h4><p>Kewajiban memeriksa sumber basis data D0/Qd bawaan perangkat lunak, syarat batas permukaan, dan sensitivitas ukuran mesh.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit input perangkat lunak teknik; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan basis data paduan perangkat lunak sesuai kelas baja yang dikerjakan, 2) lakukan uji sensitivitas kehalusan mesh, 3) bandingkan hasil akhir dengan satu sampel uji laboratorium nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang memahami batas r, kondisi batas permukaan, dan D(C) tidak akan terjebak keluaran otomatis perangkat lunak ketika ada salah input satuan suhu atau koefisien transfer karbon. Latihan: sebutkan dua parameter input yang paling sering salah diatur pengguna pemula pada perangkat lunak simulasi difusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lisensi atau perbandingan merek perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar komputasi sebelum sintesis akhir buku (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi komputer sebagai kotak hitam (black box) yang selalu benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir, Peta Kompetensi, dan Jembatan ke Buku Selanjutnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur besar fisika difusi, peta rujukan primer, serta keterkaitannya dengan sifat mekanis material dan rumpun lanjutan.</p>
  <details>
  <summary><h3>A. Peta Terpadu Konsep Difusi: Dari Atom Hingga Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatukan seluruh rangkaian konsep dari energi termal, mekanisme vacancy/interstisial, Hukum Fick I/II, Arrhenius, hingga homogenisasi dan karburizing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh rangkaian konsep dari energi termal, mekanisme vacancy/interstisial, Hukum Fick I/II, Arrhenius, hingga homogenisasi dan karburizing.</p>
  <h4>Poin bahasan</h4><p>Diagram mental lengkap: gradien potensial kimia → jalur atomik → koefisien D(T) → profil C(x,t) → aplikasi rekayasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi Bab 1–17; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) mulai selalu dari identifikasi mekanisme dan fase kristal, 2) pilih hukum Fick sesuai tunak atau transien, 3) terapkan Arrhenius untuk melihat sensitivitas suhu, 4) tutup dengan verifikasi batas validitas dan uji eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika menghadapi masalah komponen baja lunak di permukaan, pembaca dapat langsung menelusuri jalur dari dekarburisasi, menghitung D(T), mengecek profil erf, lalu mengusulkan perbaikan atmosfer atau machining allowance. Latihan: susun ulang tiga langkah paling krusial saat menaksir waktu karburizing baja baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah rumus atau kasus baru di luar materi Bab 1–17.</p>
  <h4>Keterkaitan</h4><p>Merangkum benang merah seluruh buku secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan rumus terpisah-pisah tanpa memahami alur fisik mengapa atom bergerak.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan Perbandingan Kunci: Vacancy vs Interstisial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyandingkan perbedaan mendasar kedua mekanisme utama dalam satu tabel ringkasan konseptual untuk pegangan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan perbedaan mendasar kedua mekanisme utama dalam satu tabel ringkasan konseptual untuk pegangan cepat.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ukuran atom, kebutuhan vacancy, energi aktivasi Qd, orde besar D, sensitivitas suhu, serta contoh aplikasi utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Vacancy (substitusional, lambat, homogenisasi) vs Interstisial (cepat, karburizing/nitridasi); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) klasifikasikan unsur terlarut berdasarkan ukuran relatif atom, 2) gunakan tabel ringkasan ini untuk memperkirakan orde suhu dan waktu proses, 3) validasi detail dengan tabel D0/Qd terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbandingan langsung menegaskan bahwa memanaskan baja untuk menggerakkan karbon (interstisial) berlangsung puluhan kali hingga ratusan kali lebih cepat dibanding menggerakkan krom atau nikel (substitusional). Latihan: sebutkan satu pengecualian di mana atom kecil bergerak cepat bahkan pada suhu ruang dan merusak baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang hitungan numerik rinci dari Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi kartu contekan akhir bagi mahasiswa maupun praktisi.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan mekanisme difusi oksigen dalam keramik ionik dengan mekanisme interstisial logam.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Penggunaan Daftar Pustaka dan Rujukan Primer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengarahkan pembaca pada kekuatan masing-masing buku rujukan yang tercantum di awal berkas untuk pendalaman mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca pada kekuatan masing-masing buku rujukan yang tercantum di awal berkas untuk pendalaman mandiri.</p>
  <h4>Poin bahasan</h4><p>Callister &amp; Rethwisch (2018) untuk dasar kristal/Fick/tabel D0–Qd, Shackelford (2021) untuk perspektif teknik material lintas kelas, serta Askeland &amp; Wright (2016) untuk aplikasi paduan dan mikrostruktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Lihat bagian Peta Sumber Primer &amp; Daftar Pustaka di awal berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) rujuk Callister &amp; Rethwisch (2018) saat membutuhkan penurunan rumus standar dan tabel parameter difusi, 2) gunakan Shackelford (2021) untuk perbandingan logam–keramik–polimer, 3) rujuk Askeland &amp; Wright (2016) untuk kasus aplikasi paduan dan pemrosesan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila harus memverifikasi apakah data Qd suatu logam memakai satuan J/mol atau eV/atom, periksa langsung tabel asli pada sumber primer di awal berkas sebelum melakukan perhitungan proyek. Latihan: pilih satu topik di buku ini yang ingin Anda dalami dan tentukan buku rujukan primernya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan makalah jurnal penelitian terbaru untuk paduan maju spesifik.</p>
  <h4>Keterkaitan</h4><p>Memastikan keterlacakan bibliografis seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai konstanta difusi dari catatan blog anonim tanpa mencocokkannya dengan buku teks primer.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Menuju Buku 05: Sifat Mekanis Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan hasil perubahan komposisi dan struktur mikro akibat difusi dengan perilaku kuat, liat, dan tangguh material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan hasil perubahan komposisi dan struktur mikro akibat difusi dengan perilaku kuat, liat, dan tangguh material.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung: bagaimana karburizing, homogenisasi, dekarburisasi, dan kegetasan hidrogen mengubah kurva tegangan–regangan serta ketahanan komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi buku: Buku 04 (Difusi Material) → Buku 05 (Sifat Mekanis Material); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pahami bagaimana atom terlarut dan endapan memodifikasi gerak dislokasi, 2) lanjutkan ke Buku 05 untuk mempelajari cara mengukur tegangan, regangan, modulus elastis, dan kekuatan luluh, 3) evaluasi trade-off kekuatan vs keuletan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lapisan karburizing yang memperkaya karbon permukaan secara langsung menaikkan batas luluh dan ketahanan aus luar, namun perubahan sifat ini hanya dapat diukur secara kuantitatif memakai konsep sifat mekanis Buku 05. Latihan: sebutkan dua sifat mekanis utama yang dipengaruhi langsung oleh dekarburisasi permukaan baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus pengujian tarik ASTM E8 atau regangan plastis (milik Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kelanjutan alami seri Ilmu dan Rekayasa Material.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari proses difusi terpisah dari dampak akhirnya terhadap kekuatan dan keselamatan komponen mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Kompetensi Akhir dan Latihan Rencana Studi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyediakan indikator capaian belajar nyata agar pembaca dapat menilai penguasaan materi difusi sebelum melangkah lebih jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan indikator capaian belajar nyata agar pembaca dapat menilai penguasaan materi difusi sebelum melangkah lebih jauh.</p>
  <h4>Poin bahasan</h4><p>Enam indikator: menjelaskan mekanisme atomik, memakai Fick I, memakai erf Fick II, menerapkan Arrhenius, membaca batas cakupan aplikasi, dan mengaudit kesalahan satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi mandiri pembaca; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) coba kerjakan ulang satu kasus Fick I, satu kasus karburizing Fick II, dan satu ekstraksi Qd Arrhenius tanpa melihat buku, 2) cocokkan hasil terhadap kunci verifikasi Python di bab relevan, 3) tandai subbab mana yang masih memerlukan pengulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang mampu menghitung sendiri waktu karburizing 1 mm pada 900 °C vs 1.000 °C dan menjelaskan mengapa skala jarak mengikuti √t sudah memiliki fondasi siap pakai untuk kuliah lanjut maupun analisis pabrik. Latihan: susun satu soal kasus difusi sederhana dari benda logam di sekitar Anda dan selesaikan langkah demi langkah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjadi standar ujian sertifikasi profesi resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan Buku 04 secara tuntas.</p>
  <h4>Kesalahan umum</h4><p>Berhenti membaca pada teori kualitatif tanpa melatih tangan menghitung konversi satuan dan fungsi error.</p>
  </details>
</details>
