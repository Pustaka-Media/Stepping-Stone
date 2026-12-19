<h1>Model Keandalan Komponen</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / Rumpun 08. Matematika Terapan / Cabang 02. Model Pertumbuhan, Populasi, dan Perubahan / Blueprint Buku 13.</p>

<p><strong>Sumber Utama Terverifikasi:</strong> <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

<h2>Daftar Bab Buku 13</h2>
<ol>
  <li>Bab 1: Gagasan keandalan</li>
  <li>Bab 2: Fungsi keandalan</li>
  <li>Bab 3: Sebaran waktu sampai gagal</li>
  <li>Bab 4: Laju kegagalan</li>
  <li>Bab 5: Keandalan dengan laju tetap</li>
  <li>Bab 6: Umur pakai rata-rata</li>
  <li>Bab 7: Keandalan pada selang waktu</li>
  <li>Bab 8: Data uji hidup</li>
  <li>Bab 9: Tabel keandalan</li>
  <li>Bab 10: Penaksiran dari data terbatas</li>
  <li>Bab 11: Kesalahan umum keandalan komponen</li>
  <li>Bab 12: Latihan fungsi keandalan</li>
  <li>Bab 13: Latihan umur pakai</li>
  <li>Bab 14: Soal cerita jadwal penggantian lampu</li>
  <li>Bab 15: Menaksir peluang gagal</li>
  <li>Bab 16: Keandalan dan biaya perawatan</li>
  <li>Bab 17: Gabungan keandalan komponen</li>
  <li>Bab 18: Kajian kasus pompa air pabrik</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan keandalan</h2></summary>

<p><strong>Catatan:</strong> Definisi formal keandalan (reliability), kondisi operasi, waktu misi, dan sistem biner berfungsi/gagal. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Pengertian keandalan sebagai peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami keandalan sebagai probabilitas komponen bekerja sesuai spesifikasi selama waktu misi tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian keandalan sebagai peluang: R(t) = P(T &gt; t).</li>
    <li>Memahami keandalan sebagai probabilitas komponen bekerja sesuai spesifikasi selama waktu misi tertentu.</li>
    <li>Contoh acuan: Jika 95 dari 100 sakelar bekerja melampaui 1.000 jam, estimasi keandalannya adalah R(1.000) = 0,95.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(t) = P(T di atas  t) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan empat unsur definisi: peluang, fungsi yang jelas, waktu misi t, dan kondisi operasi.</p>
  <ul>
    <li>Gunakan relasi R(t) = P(T &gt; t) sesuai konteks pengertian keandalan sebagai peluang.</li>
    <li>Jalankan tahap hitung: Nyatakan empat unsur definisi: peluang, fungsi yang jelas, waktu misi t, dan kondisi operasi.</li>
    <li>Uji silang hasil numerik: Jika 95 dari 100 sakelar bekerja melampaui 1.000 jam, estimasi keandalannya adalah R(1.000) = 0,95.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 95 dari 100 sakelar bekerja melampaui 1.000 jam, estimasi keandalannya adalah R(1.000) = 0,95.</p>
  <ul>
    <li>Sebutkan empat unsur definisi keandalan untuk baterai ponsel.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi konseptual satu komponen tunggal tanpa membahas perbaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar matematis bagi fungsi R(t) dan F(t) pada Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Peran kondisi lingkungan dan beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa angka keandalan berubah saat suhu, getaran, atau beban listrik meningkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran kondisi lingkungan dan beban: R(t | kondisi berat) &lt; R(t | kondisi normal).</li>
    <li>Menunjukkan mengapa angka keandalan berubah saat suhu, getaran, atau beban listrik meningkat.</li>
    <li>Contoh acuan: Kapasitor ber-R(5.000) = 0,96 di suhu 40°C dapat merosot ke 0,82 saat bekerja kontinu pada 85°C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(t | kondisi berat) di bawah  R(t | kondisi normal) (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat batas suhu dan beban nominal setiap kali mengutip spesifikasi pabrikan.</p>
  <ul>
    <li>Gunakan relasi R(t | kondisi berat) &lt; R(t | kondisi normal) sesuai konteks peran kondisi lingkungan dan beban.</li>
    <li>Jalankan tahap hitung: Catat batas suhu dan beban nominal setiap kali mengutip spesifikasi pabrikan.</li>
    <li>Uji silang hasil numerik: Kapasitor ber-R(5.000) = 0,96 di suhu 40°C dapat merosot ke 0,82 saat bekerja kontinu pada 85°C.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitor ber-R(5.000) = 0,96 di suhu 40°C dapat merosot ke 0,82 saat bekerja kontinu pada 85°C.</p>
  <ul>
    <li>Mengapa pengujian pabrik selalu menyertakan parameter suhu kerja?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan fisika kegagalan Arrhenius secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman konteks operasi sebelum membedakan kualitas dan keandalan di 1C.</p>

  </details>

  <details>
  <summary><h3>C. Kualitas awal versus keandalan waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan cacat produksi saat t = 0 dari kemampuan bertahan hidup di lapangan sepanjang waktu t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kualitas awal versus keandalan waktu: Kualitas: t = 0; Keandalan: t &gt; 0.</li>
    <li>Membedakan cacat produksi saat t = 0 dari kemampuan bertahan hidup di lapangan sepanjang waktu t.</li>
    <li>Contoh acuan: Dua merek lampu sama-sama lulus cek nyala t = 0 (100%), namun Merek A bertahan 8.000 jam sementara Merek B 2.000 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas: t = 0; Keandalan: t di atas  0 (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kualitas menangkap barang cacat awal, sedangkan uji hidup menilai ketahanan jangka panjang.</p>
  <ul>
    <li>Gunakan relasi Kualitas: t = 0; Keandalan: t &gt; 0 sesuai konteks kualitas awal versus keandalan waktu.</li>
    <li>Jalankan tahap hitung: Uji kualitas menangkap barang cacat awal, sedangkan uji hidup menilai ketahanan jangka panjang.</li>
    <li>Uji silang hasil numerik: Dua merek lampu sama-sama lulus cek nyala t = 0 (100%), namun Merek A bertahan 8.000 jam sementara Merek B 2.000 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua merek lampu sama-sama lulus cek nyala t = 0 (100%), namun Merek A bertahan 8.000 jam sementara Merek B 2.000 jam.</p>
  <ul>
    <li>Beri satu contoh produk berkualitas baik di awal namun berkeandalan rendah.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada perbandingan definisi tanpa masuk ke bagan kendali mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke ruang peristiwa gagal/selamat di subbab 1D.</p>

  </details>

  <details>
  <summary><h3>D. Keadaan biner berfungsi dan gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan umur komponen T sebagai variabel acak kontinu non-negatif dengan dua hasil komplementer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan biner berfungsi dan gagal: T ≥ 0; Gagal: T ≤ t, Selamat: T &gt; t.</li>
    <li>Memodelkan umur komponen T sebagai variabel acak kontinu non-negatif dengan dua hasil komplementer.</li>
    <li>Contoh acuan: Sebuah katup dianggap gagal apabila tekanan bocor melampaui 0,5 bar pada menit ke-120 (T = 120).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T ≥ 0; Gagal: T ≤ t, Selamat: T di atas  t (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan ambang kegagalan terukur sebelum mencatat waktu T.</p>
  <ul>
    <li>Gunakan relasi T ≥ 0; Gagal: T ≤ t, Selamat: T &gt; t sesuai konteks keadaan biner berfungsi dan gagal.</li>
    <li>Jalankan tahap hitung: Tentukan ambang kegagalan terukur sebelum mencatat waktu T.</li>
    <li>Uji silang hasil numerik: Sebuah katup dianggap gagal apabila tekanan bocor melampaui 0,5 bar pada menit ke-120 (T = 120).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah katup dianggap gagal apabila tekanan bocor melampaui 0,5 bar pada menit ke-120 (T = 120).</p>
  <ul>
    <li>Jelaskan mengapa definisi kriteria gagal harus objektif dan terukur.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan sistem tiga keadaan (baik, menurun, rusak).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mendasari pelengkap peluang F(t) = 1 - R(t) pada Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Peta aplikasi keandalan rekayasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan manfaat model keandalan pada garansi produk, penjadwalan suku cadang, dan keselamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta aplikasi keandalan rekayasa: Keandalan → Garansi · Perawatan · Keselamatan.</li>
    <li>Menunjukkan manfaat model keandalan pada garansi produk, penjadwalan suku cadang, dan keselamatan.</li>
    <li>Contoh acuan: Target R(24 bulan) = 0,98 membantu produsen membatasi klaim garansi di bawah 2% dari total penjualan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan → Garansi · Perawatan · Keselamatan (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan target R(t) minimum dengan tingkat risiko teknis dan biaya klaim.</p>
  <ul>
    <li>Gunakan relasi Keandalan → Garansi · Perawatan · Keselamatan sesuai konteks peta aplikasi keandalan rekayasa.</li>
    <li>Jalankan tahap hitung: Hubungkan target R(t) minimum dengan tingkat risiko teknis dan biaya klaim.</li>
    <li>Uji silang hasil numerik: Target R(24 bulan) = 0,98 membantu produsen membatasi klaim garansi di bawah 2% dari total penjualan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Target R(24 bulan) = 0,98 membantu produsen membatasi klaim garansi di bawah 2% dari total penjualan.</p>
  <ul>
    <li>Identifikasi satu sistem kritis yang wajib memiliki R(t) di atas 0,9999.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pengantar ruang lingkup aplikasi Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka rangkaian analisis matematis fungsi keandalan di Bab 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi keandalan</h2></summary>

<p><strong>Catatan:</strong> Hubungan saling melengkapi antara fungsi survival R(t), fungsi distribusi kumulatif F(t), dan fungsi kepadatan f(t). Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Fungsi survival R(t) dan sifat monoton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan sifat wajib R(0) = 1, R(∞) = 0, dan R(t) tidak pernah naik seiring waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi survival R(t) dan sifat monoton: R(0) = 1; R(∞) = 0; R'(t) ≤ 0.</li>
    <li>Menetapkan sifat wajib R(0) = 1, R(∞) = 0, dan R(t) tidak pernah naik seiring waktu.</li>
    <li>Contoh acuan: Untuk model eksponensial λ=0,0005/jam: R(0)=1,00; R(500)=0,7788; R(1.000)=0,6065; R(1.500)=0,4724.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(0) = 1; R(∞) = 0; R'(t) ≤ 0 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga syarat batas tersebut setiap kali mengusulkan rumus R(t).</p>
  <ul>
    <li>Gunakan relasi R(0) = 1; R(∞) = 0; R'(t) ≤ 0 sesuai konteks fungsi survival r(t) dan sifat monoton.</li>
    <li>Jalankan tahap hitung: Periksa ketiga syarat batas tersebut setiap kali mengusulkan rumus R(t).</li>
    <li>Uji silang hasil numerik: Untuk model eksponensial λ=0,0005/jam: R(0)=1,00; R(500)=0,7788; R(1.000)=0,6065; R(1.500)=0,4724.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model eksponensial λ=0,0005/jam: R(0)=1,00; R(500)=0,7788; R(1.000)=0,6065; R(1.500)=0,4724.</p>
  <ul>
    <li>Buktikan fungsi R(t) tidak mungkin bernilai negatif untuk t berapa pun.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada komponen tunggal tanpa perbaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Pasangan komplementernya, F(t), dibahas langsung pada 2B.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi peluang gagal kumulatif F(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang komponen sudah rusak sebelum atau tepat pada waktu t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi peluang gagal kumulatif F(t): F(t) = P(T ≤ t) = 1 - R(t).</li>
    <li>Menghitung peluang komponen sudah rusak sebelum atau tepat pada waktu t.</li>
    <li>Contoh acuan: Bila R(1.000) = 0,6065, maka peluang komponen gagal sebelum 1.000 jam adalah F(1.000) = 0,3935 (39,35%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(t) = P(T ≤ t) = 1 - R(t) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan nilai keandalan dari 1 untuk memperoleh peluang gagal kumulatif.</p>
  <ul>
    <li>Gunakan relasi F(t) = P(T ≤ t) = 1 - R(t) sesuai konteks fungsi peluang gagal kumulatif f(t).</li>
    <li>Jalankan tahap hitung: Kurangkan nilai keandalan dari 1 untuk memperoleh peluang gagal kumulatif.</li>
    <li>Uji silang hasil numerik: Bila R(1.000) = 0,6065, maka peluang komponen gagal sebelum 1.000 jam adalah F(1.000) = 0,3935 (39,35%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila R(1.000) = 0,6065, maka peluang komponen gagal sebelum 1.000 jam adalah F(1.000) = 0,3935 (39,35%).</p>
  <ul>
    <li>Hitung F(500) bila diketahui R(500) = 0,7788.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi gagal diskrit per siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi hubungan integral f(t) pada subbab 2C.</p>

  </details>

  <details>
  <summary><h3>C. Kepadatan peluang gagal f(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan turunan F(t) dan negatif turunan R(t) sebagai kepadatan kegagalan sesaat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan peluang gagal f(t): f(t) = dF(t)/dt = -dR(t)/dt.</li>
    <li>Menghubungkan turunan F(t) dan negatif turunan R(t) sebagai kepadatan kegagalan sesaat.</li>
    <li>Contoh acuan: Pada model eksponensial λ=0,0005/jam, kepadatan di t=1.000 adalah f(1.000) = 0,0005 × 0,6065 = 0,000303.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f(t) = dF(t)/dt = -dR(t)/dt (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan f(t) dari t sampai ∞ untuk mendapatkan kembali R(t).</p>
  <ul>
    <li>Gunakan relasi f(t) = dF(t)/dt = -dR(t)/dt sesuai konteks kepadatan peluang gagal f(t).</li>
    <li>Jalankan tahap hitung: Integralkan f(t) dari t sampai ∞ untuk mendapatkan kembali R(t).</li>
    <li>Uji silang hasil numerik: Pada model eksponensial λ=0,0005/jam, kepadatan di t=1.000 adalah f(1.000) = 0,0005 × 0,6065 = 0,000303.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model eksponensial λ=0,0005/jam, kepadatan di t=1.000 adalah f(1.000) = 0,0005 × 0,6065 = 0,000303.</p>
  <ul>
    <li>Verifikasi luas total di bawah kurva f(t) dari 0 sampai ∞ sama dengan 1.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fungsi kepadatan kontinu satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan grafis f(t), F(t), dan R(t) diperdalam di subbab 2D.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan grafis kurva R(t) dan F(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca titik perpotongan R(t) = F(t) = 0,5 sebagai umur median komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan grafis kurva R(t) dan F(t): R(t_med) = F(t_med) = 0,5.</li>
    <li>Membaca titik perpotongan R(t) = F(t) = 0,5 sebagai umur median komponen.</li>
    <li>Contoh acuan: Untuk λ=0,0005/jam, kurva R(t) dan F(t) berpotongan tepat pada umur median t_med = 1.386,3 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(t_med) = F(t_med) = 0,5 (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik silang kurva naik F(t) dan kurva turun R(t) pada sumbu waktu.</p>
  <ul>
    <li>Gunakan relasi R(t_med) = F(t_med) = 0,5 sesuai konteks hubungan grafis kurva r(t) dan f(t).</li>
    <li>Jalankan tahap hitung: Cari titik silang kurva naik F(t) dan kurva turun R(t) pada sumbu waktu.</li>
    <li>Uji silang hasil numerik: Untuk λ=0,0005/jam, kurva R(t) dan F(t) berpotongan tepat pada umur median t_med = 1.386,3 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ=0,0005/jam, kurva R(t) dan F(t) berpotongan tepat pada umur median t_med = 1.386,3 jam.</p>
  <ul>
    <li>Mengapa titik median tidak sama dengan rata-rata MTTF pada kurva miring?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis interpretasi grafik satu dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar untuk menghitung peluang gagal di selang waktu pada Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan identitas antar-fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi dengan lancar antara ketiga representasi R(t), F(t), dan f(t).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan identitas antar-fungsi: F(t) = 1 - R(t) = ∫_0^t f(u) du.</li>
    <li>Mengonversi dengan lancar antara ketiga representasi R(t), F(t), dan f(t).</li>
    <li>Contoh acuan: Pada t=1.000 dan λ=0,0005: R=0,6065, F=0,3935, dan R + F = 1,0000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(t) = 1 - R(t) = ∫_0^t f(u) du (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih bentuk fungsi yang paling mudah dihitung sesuai data soal.</p>
  <ul>
    <li>Gunakan relasi F(t) = 1 - R(t) = ∫_0^t f(u) du sesuai konteks ringkasan identitas antar-fungsi.</li>
    <li>Jalankan tahap hitung: Pilih bentuk fungsi yang paling mudah dihitung sesuai data soal.</li>
    <li>Uji silang hasil numerik: Pada t=1.000 dan λ=0,0005: R=0,6065, F=0,3935, dan R + F = 1,0000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t=1.000 dan λ=0,0005: R=0,6065, F=0,3935, dan R + F = 1,0000.</p>
  <ul>
    <li>Tuliskan rumus R(t) langsung dari fungsi f(t) tanpa melalui F(t).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2 sebelum masuk ke ragam sebaran waktu hidup di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh sebaran waktu hidup pada Bab 3 bertumpu pada identitas ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sebaran waktu sampai gagal</h2></summary>

<p><strong>Catatan:</strong> Membandingkan distribusi eksponensial, Weibull, normal, dan lognormal untuk memodelkan umur pakai komponen. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Distribusi eksponensial satu parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan kegagalan acak dengan laju konstan λ selama fase masa pakai berguna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi eksponensial satu parameter: f(t) = λ e^{-λt}; R(t) = e^{-λt}.</li>
    <li>Memodelkan kegagalan acak dengan laju konstan λ selama fase masa pakai berguna.</li>
    <li>Contoh acuan: Baterai sensor dengan λ=0,0005/jam memiliki R(1.000) = 0,6065 dan F(1.000) = 0,3935.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f(t) = λ e^{-λt}; R(t) = e^{-λt} (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter tunggal λ dari kebalikan umur rata-rata (1/MTTF).</p>
  <ul>
    <li>Gunakan relasi f(t) = λ e^{-λt}; R(t) = e^{-λt} sesuai konteks distribusi eksponensial satu parameter.</li>
    <li>Jalankan tahap hitung: Hitung parameter tunggal λ dari kebalikan umur rata-rata (1/MTTF).</li>
    <li>Uji silang hasil numerik: Baterai sensor dengan λ=0,0005/jam memiliki R(1.000) = 0,6065 dan F(1.000) = 0,3935.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Baterai sensor dengan λ=0,0005/jam memiliki R(1.000) = 0,6065 dan F(1.000) = 0,3935.</p>
  <ul>
    <li>Hitung R(2.000) untuk komponen yang sama.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada fase laju gagal konstan, bukan fase keausan.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan sebaran fleksibel Weibull pada subbab 3B.</p>

  </details>

  <details>
  <summary><h3>B. Distribusi Weibull dua parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan parameter bentuk β dan skala η untuk memodelkan gagal awal, acak, maupun aus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi Weibull dua parameter: R(t) = exp[-(t/η)^β].</li>
    <li>Menggunakan parameter bentuk β dan skala η untuk memodelkan gagal awal, acak, maupun aus.</li>
    <li>Contoh acuan: Bantalan bola dengan β=2 dan η=1.000 jam memiliki R(500) = exp(-0,25) = 0,7788.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(t) = exp[-(t/η)^β] (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi β &lt; 1 (gagal awal), β = 1 (konstan/eksponensial), β &gt; 1 (aus).</p>
  <ul>
    <li>Gunakan relasi R(t) = exp[-(t/η)^β] sesuai konteks distribusi weibull dua parameter.</li>
    <li>Jalankan tahap hitung: Identifikasi β &lt; 1 (gagal awal), β = 1 (konstan/eksponensial), β &gt; 1 (aus).</li>
    <li>Uji silang hasil numerik: Bantalan bola dengan β=2 dan η=1.000 jam memiliki R(500) = exp(-0,25) = 0,7788.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan bola dengan β=2 dan η=1.000 jam memiliki R(500) = exp(-0,25) = 0,7788.</p>
  <ul>
    <li>Buktikan bahwa pada β=1 distribusi Weibull berubah persis menjadi eksponensial.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Weibull dua parameter tanpa parameter geser lokasi γ.</p>

  <h4>Keterkaitan</h4>
  <p>Laju gagal meningkat Weibull dihitung lebih lanjut di Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi normal terpotong untuk keausan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan umur komponen mekanis yang gagal rapat di sekitar rata-rata μ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi normal terpotong untuk keausan: R(t) = 1 - Φ[(t - μ) / σ].</li>
    <li>Memodelkan umur komponen mekanis yang gagal rapat di sekitar rata-rata μ.</li>
    <li>Contoh acuan: Komponen ber-μ=1.000 jam dan σ=100 jam memiliki peluang bertahan t=900 sebesar 1 - Φ(-1) = 0,8413.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(t) = 1 - Φ[(t - μ) / σ] (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skor-z pada tabel normal baku apabila μ jauh lebih besar dari 3σ.</p>
  <ul>
    <li>Gunakan relasi R(t) = 1 - Φ[(t - μ) / σ] sesuai konteks distribusi normal terpotong untuk keausan.</li>
    <li>Jalankan tahap hitung: Gunakan skor-z pada tabel normal baku apabila μ jauh lebih besar dari 3σ.</li>
    <li>Uji silang hasil numerik: Komponen ber-μ=1.000 jam dan σ=100 jam memiliki peluang bertahan t=900 sebesar 1 - Φ(-1) = 0,8413.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen ber-μ=1.000 jam dan σ=100 jam memiliki peluang bertahan t=900 sebesar 1 - Φ(-1) = 0,8413.</p>
  <ul>
    <li>Hitung R(1.200) pada komponen mekanis dengan parameter sama.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak cocok bila σ terlalu besar karena memberi ekor t negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Diperbandingkan terhadap distribusi lognormal miring kanan di 3D.</p>

  </details>

  <details>
  <summary><h3>D. Distribusi lognormal untuk kelelahan material</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan umur komponen yang logaritma waktunya berdistribusi normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi lognormal untuk kelelahan material: ln(T) ~ N(μ_L, σ_L^2).</li>
    <li>Memodelkan umur komponen yang logaritma waktunya berdistribusi normal.</li>
    <li>Contoh acuan: Komponen dengan μ_L=6,9 dan σ_L=0,5 pada t=1.000 (ln≈6,9078) bertahan dengan peluang ≈ 0,494.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ln(T) ~ N(μ_L, σ_L^2) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil logaritma natural dari waktu misi t sebelum menghitung skor-z.</p>
  <ul>
    <li>Gunakan relasi ln(T) ~ N(μ_L, σ_L^2) sesuai konteks distribusi lognormal untuk kelelahan material.</li>
    <li>Jalankan tahap hitung: Ambil logaritma natural dari waktu misi t sebelum menghitung skor-z.</li>
    <li>Uji silang hasil numerik: Komponen dengan μ_L=6,9 dan σ_L=0,5 pada t=1.000 (ln≈6,9078) bertahan dengan peluang ≈ 0,494.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen dengan μ_L=6,9 dan σ_L=0,5 pada t=1.000 (ln≈6,9078) bertahan dengan peluang ≈ 0,494.</p>
  <ul>
    <li>Mengapa lognormal selalu bebas dari masalah waktu negatif t &lt; 0?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas definisi dan evaluasi peluang dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria memilih di antara keempat sebaran dirangkum di subbab 3E.</p>

  </details>

  <details>
  <summary><h3>E. Panduan memilih sebaran waktu gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencocokkan mekanisme fisik kegagalan dengan distribusi probabilitas yang paling sesuai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panduan memilih sebaran waktu gagal: Acak → Eksponensial; Aus → Weibull(β&gt;1)/Normal.</li>
    <li>Mencocokkan mekanisme fisik kegagalan dengan distribusi probabilitas yang paling sesuai.</li>
    <li>Contoh acuan: Komponen elektronik stabil cocok dengan eksponensial, sedangkan ban dan bantalan lebih pas dengan Weibull.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Acak → Eksponensial; Aus → Weibull(βdi atas 1)/Normal (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji kecocokan data aktual sebelum mengunci satu model.</p>
  <ul>
    <li>Gunakan relasi Acak → Eksponensial; Aus → Weibull(β&gt;1)/Normal sesuai konteks panduan memilih sebaran waktu gagal.</li>
    <li>Jalankan tahap hitung: Selalu uji kecocokan data aktual sebelum mengunci satu model.</li>
    <li>Uji silang hasil numerik: Komponen elektronik stabil cocok dengan eksponensial, sedangkan ban dan bantalan lebih pas dengan Weibull.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen elektronik stabil cocok dengan eksponensial, sedangkan ban dan bantalan lebih pas dengan Weibull.</p>
  <ul>
    <li>Sebaran mana yang paling tepat untuk retak lelah (fatigue) pada logam?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan uji statistik Kolmogorov-Smirnov secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan untuk memformalkan laju kegagalan h(t) pada Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Laju kegagalan</h2></summary>

<p><strong>Catatan:</strong> Definisi fungsi hazard h(t), kurva bak mandi (bathtub curve), dan tiga fase umur komponen. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Fungsi hazard h(t) sebagai peluang sesaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan laju kegagalan bersyarat komponen yang telah selamat hingga waktu t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi hazard h(t) sebagai peluang sesaat: h(t) = f(t) / R(t) = -d/dt [ln R(t)].</li>
    <li>Menurunkan laju kegagalan bersyarat komponen yang telah selamat hingga waktu t.</li>
    <li>Contoh acuan: Pada Weibull β=2, η=1.000 jam di t=500: h(500) = (2/1.000)(0,5) = 0,0010 gagal/jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h(t) = f(t) / R(t) = -d/dt [ln R(t)] (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi kepadatan gagal f(t) dengan peluang bertahan R(t) di titik waktu yang sama.</p>
  <ul>
    <li>Gunakan relasi h(t) = f(t) / R(t) = -d/dt [ln R(t)] sesuai konteks fungsi hazard h(t) sebagai peluang sesaat.</li>
    <li>Jalankan tahap hitung: Bagi kepadatan gagal f(t) dengan peluang bertahan R(t) di titik waktu yang sama.</li>
    <li>Uji silang hasil numerik: Pada Weibull β=2, η=1.000 jam di t=500: h(500) = (2/1.000)(0,5) = 0,0010 gagal/jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Weibull β=2, η=1.000 jam di t=500: h(500) = (2/1.000)(0,5) = 0,0010 gagal/jam.</p>
  <ul>
    <li>Buktikan satuan h(t) adalah kebalikan satuan waktu (misal 1/jam).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada komponen tak diperbaiki (non-repairable).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membangun fungsi hazard kumulatif H(t) di 4B.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan hazard kumulatif H(t) dan R(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi integral laju kegagalan langsung menjadi fungsi keandalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan hazard kumulatif H(t) dan R(t): H(t) = ∫_0^t h(u) du ; R(t) = exp[-H(t)].</li>
    <li>Mengonversi integral laju kegagalan langsung menjadi fungsi keandalan.</li>
    <li>Contoh acuan: Jika h(t) = λ = 0,0005 konstan, maka H(1.000) = 0,50 sehingga R(1.000) = e^{-0,50} = 0,6065.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H(t) = ∫_0^t h(u) du ; R(t) = exp[-H(t)] (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan h(t) dari nol hingga waktu misi t lalu terapkan eksponensial negatif.</p>
  <ul>
    <li>Gunakan relasi H(t) = ∫_0^t h(u) du ; R(t) = exp[-H(t)] sesuai konteks hubungan hazard kumulatif h(t) dan r(t).</li>
    <li>Jalankan tahap hitung: Integralkan h(t) dari nol hingga waktu misi t lalu terapkan eksponensial negatif.</li>
    <li>Uji silang hasil numerik: Jika h(t) = λ = 0,0005 konstan, maka H(1.000) = 0,50 sehingga R(1.000) = e^{-0,50} = 0,6065.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika h(t) = λ = 0,0005 konstan, maka H(1.000) = 0,50 sehingga R(1.000) = e^{-0,50} = 0,6065.</p>
  <ul>
    <li>Hitung R(t) apabila h(t) = 0,0002·t naik linear terhadap waktu.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup integral satu variabel terhadap waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar memahami kurva bak mandi pada subbab 4C.</p>

  </details>

  <details>
  <summary><h3>C. Kurva bak mandi (bathtub curve)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga rezim kegagalan: infant mortality, useful life, dan wear-out.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva bak mandi (bathtub curve): Fase 1: h↓ ; Fase 2: h tetap ; Fase 3: h↑.</li>
    <li>Mengidentifikasi tiga rezim kegagalan: infant mortality, useful life, dan wear-out.</li>
    <li>Contoh acuan: Burn-in test di pabrik menyaring fase infant mortality agar pelanggan menerima unit pada fase berguna yang datar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fase 1: h↓ ; Fase 2: h tetap ; Fase 3: h↑ (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan mekanisme gagal berdasarkan arah kemiringan kurva h(t).</p>
  <ul>
    <li>Gunakan relasi Fase 1: h↓ ; Fase 2: h tetap ; Fase 3: h↑ sesuai konteks kurva bak mandi (bathtub curve).</li>
    <li>Jalankan tahap hitung: Kelompokkan mekanisme gagal berdasarkan arah kemiringan kurva h(t).</li>
    <li>Uji silang hasil numerik: Burn-in test di pabrik menyaring fase infant mortality agar pelanggan menerima unit pada fase berguna yang datar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Burn-in test di pabrik menyaring fase infant mortality agar pelanggan menerima unit pada fase berguna yang datar.</p>
  <ul>
    <li>Sebutkan satu contoh penyebab fisik kegagalan pada fase keausan (wear-out).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan sambungan kurva tiga segmen secara piecewise.</p>

  <h4>Keterkaitan</h4>
  <p>Implikasi praktis ketiga fase diulas terpisah pada subbab 4D–4E.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan laju tetap dan tanpa memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pada fase useful life umur lampau tidak memperburuk peluang gagal sesaat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menafsirkan laju tetap dan tanpa memori: h(t) = λ konstan (eksponensial).</li>
    <li>Menunjukkan bahwa pada fase useful life umur lampau tidak memperburuk peluang gagal sesaat.</li>
    <li>Contoh acuan: Pada resistor elektronik fase stabil, unit berumur 2.000 jam memiliki laju gagal sama dengan unit baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h(t) = λ konstan (eksponensial) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan data lapangan tidak menunjukkan tren keausan sebelum mengasumsikan λ tetap.</p>
  <ul>
    <li>Gunakan relasi h(t) = λ konstan (eksponensial) sesuai konteks menafsirkan laju tetap dan tanpa memori.</li>
    <li>Jalankan tahap hitung: Pastikan data lapangan tidak menunjukkan tren keausan sebelum mengasumsikan λ tetap.</li>
    <li>Uji silang hasil numerik: Pada resistor elektronik fase stabil, unit berumur 2.000 jam memiliki laju gagal sama dengan unit baru.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada resistor elektronik fase stabil, unit berumur 2.000 jam memiliki laju gagal sama dengan unit baru.</p>
  <ul>
    <li>Mengapa penggantian preventif tidak berguna bagi komponen ber-λ tetap?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penafsiran laju konstan satu komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Memuluskan transisi ke Bab 5 (Keandalan dengan Laju Tetap).</p>

  </details>

  <details>
  <summary><h3>E. Strategi menghadapi fase keausan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan kenaikan h(t) untuk menetapkan jadwal penggantian preventif optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi menghadapi fase keausan: h(t) meningkat ⇒ jadwalkan penggantian sebelum puncak aus.</li>
    <li>Memanfaatkan kenaikan h(t) untuk menetapkan jadwal penggantian preventif optimal.</li>
    <li>Contoh acuan: Sabuk transmisi mesin dengan β=3 diganti berkala setiap 4.000 jam sebelum laju gagal melonjak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>h(t) meningkat ⇒ jadwalkan penggantian sebelum puncak aus (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya penggantian terencana dengan kerugian akibat mogok mendadak.</p>
  <ul>
    <li>Gunakan relasi h(t) meningkat ⇒ jadwalkan penggantian sebelum puncak aus sesuai konteks strategi menghadapi fase keausan.</li>
    <li>Jalankan tahap hitung: Bandingkan biaya penggantian terencana dengan kerugian akibat mogok mendadak.</li>
    <li>Uji silang hasil numerik: Sabuk transmisi mesin dengan β=3 diganti berkala setiap 4.000 jam sebelum laju gagal melonjak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sabuk transmisi mesin dengan β=3 diganti berkala setiap 4.000 jam sebelum laju gagal melonjak.</p>
  <ul>
    <li>Kapan inspeksi kondisi lebih hemat daripada penggantian berbasis waktu?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus optimasi interval perawatan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum pembahasan khusus model eksponensial Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keandalan dengan laju tetap</h2></summary>

<p><strong>Catatan:</strong> Sifat lengkap model eksponensial: sifat tanpa memori (memoryless), konversi satuan waktu, dan nilai B10 life. Rujukan: <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>; <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>.</p>

  <details>
  <summary><h3>A. Rumus inti R(t) = e^{-λt}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung keandalan langsung dari laju gagal konstan dan lama misi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus inti R(t) = e^{-λt}: R(t) = exp(-λ · t).</li>
    <li>Menghitung keandalan langsung dari laju gagal konstan dan lama misi.</li>
    <li>Contoh acuan: Untuk λ = 0,0005/jam: R(500) = 0,7788, R(1.000) = 0,6065, dan R(2.000) = 0,3679.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(t) = exp(-λ · t) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satuan λ dan t saling meniadakan (jam⁻¹ × jam).</p>
  <ul>
    <li>Gunakan relasi R(t) = exp(-λ · t) sesuai konteks rumus inti r(t) = e^{-λt}.</li>
    <li>Jalankan tahap hitung: Pastikan satuan λ dan t saling meniadakan (jam⁻¹ × jam).</li>
    <li>Uji silang hasil numerik: Untuk λ = 0,0005/jam: R(500) = 0,7788, R(1.000) = 0,6065, dan R(2.000) = 0,3679.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ = 0,0005/jam: R(500) = 0,7788, R(1.000) = 0,6065, dan R(2.000) = 0,3679.</p>
  <ul>
    <li>Hitung keandalan pada t = 250 jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk laju gagal tetap tanpa efek penuaan.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat khas tanpa memori dibuktikan pada subbab 5B.</p>

  </details>

  <details>
  <summary><h3>B. Sifat tanpa memori (memoryless property)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan peluang bertahan tambahan s jam tidak bergantung pada lama pakai sebelumnya t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat tanpa memori (memoryless property): P(T &gt; t + s | T &gt; t) = P(T &gt; s) = e^{-λs}.</li>
    <li>Membuktikan peluang bertahan tambahan s jam tidak bergantung pada lama pakai sebelumnya t.</li>
    <li>Contoh acuan: R(1.500 | sudah hidup 1.000) = 0,4724 / 0,6065 = 0,7788 = R(500).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(T di atas  t + s | T di atas  t) = P(T di atas  s) = e^{-λs} (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan definisi peluang bersyarat R(t+s)/R(t) untuk menyederhanakan eksponen.</p>
  <ul>
    <li>Gunakan relasi P(T &gt; t + s | T &gt; t) = P(T &gt; s) = e^{-λs} sesuai konteks sifat tanpa memori (memoryless property).</li>
    <li>Jalankan tahap hitung: Gunakan definisi peluang bersyarat R(t+s)/R(t) untuk menyederhanakan eksponen.</li>
    <li>Uji silang hasil numerik: R(1.500 | sudah hidup 1.000) = 0,4724 / 0,6065 = 0,7788 = R(500).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>R(1.500 | sudah hidup 1.000) = 0,4724 / 0,6065 = 0,7788 = R(500).</p>
  <ul>
    <li>Jelaskan akibat sifat ini terhadap nilai jual komponen bekas ber-λ tetap.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada Weibull (β ≠ 1) maupun distribusi normal.</p>

  <h4>Keterkaitan</h4>
  <p>Diperkuat melalui konversi satuan waktu laju gagal di 5C.</p>

  </details>

  <details>
  <summary><h3>C. Konversi satuan λ (FIT, tahun, jam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan satuan laju gagal per jam, per tahun, dan Failures In Time (FIT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi satuan λ (FIT, tahun, jam): 1 FIT = 10^{-9} gagal/jam; 1 thn ≈ 8.760 jam.</li>
    <li>Menyeragamkan satuan laju gagal per jam, per tahun, dan Failures In Time (FIT).</li>
    <li>Contoh acuan: Laju 500 FIT setara 5×10⁻⁷ gagal/jam atau 0,00438 gagal per tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 FIT = 10^{-9} gagal/jam; 1 thn ≈ 8.760 jam (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan atau bagi λ dengan faktor konversi waktu sebelum memasukkan ke exp(-λt).</p>
  <ul>
    <li>Gunakan relasi 1 FIT = 10^{-9} gagal/jam; 1 thn ≈ 8.760 jam sesuai konteks konversi satuan λ (fit, tahun, jam).</li>
    <li>Jalankan tahap hitung: Kalikan atau bagi λ dengan faktor konversi waktu sebelum memasukkan ke exp(-λt).</li>
    <li>Uji silang hasil numerik: Laju 500 FIT setara 5×10⁻⁷ gagal/jam atau 0,00438 gagal per tahun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Laju 500 FIT setara 5×10⁻⁷ gagal/jam atau 0,00438 gagal per tahun.</p>
  <ul>
    <li>Konversikan λ = 0,002 gagal/bulan ke satuan per jam (30 hari/bulan).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keseragaman unit tanpa melibatkan siklus kerja intermiten.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka perhitungan target waktu misi B-life pada 5D.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung umur keandalan B_p (B10 life)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan waktu misi t ketika tepat p% populasi komponen telah gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung umur keandalan B_p (B10 life): t_p = -ln(1 - p) / λ.</li>
    <li>Menemukan waktu misi t ketika tepat p% populasi komponen telah gagal.</li>
    <li>Contoh acuan: Dengan λ=0,0005/jam, B10 life = -ln(0,90)/0,0005 = 210,7 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_p = -ln(1 - p) / λ (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan p = 0,10 (R = 0,90) untuk memperoleh nilai B10 life standar industri.</p>
  <ul>
    <li>Gunakan relasi t_p = -ln(1 - p) / λ sesuai konteks menghitung umur keandalan b_p (b10 life).</li>
    <li>Jalankan tahap hitung: Gunakan p = 0,10 (R = 0,90) untuk memperoleh nilai B10 life standar industri.</li>
    <li>Uji silang hasil numerik: Dengan λ=0,0005/jam, B10 life = -ln(0,90)/0,0005 = 210,7 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan λ=0,0005/jam, B10 life = -ln(0,90)/0,0005 = 210,7 jam.</p>
  <ul>
    <li>Hitung B5 life (saat R = 0,95) untuk komponen yang sama.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk model laju tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh pemilihan komponen tunggal di 5E.</p>

  </details>

  <details>
  <summary><h3>E. Aturan praktis e^{-x} ≈ 1 - x untuk misi pendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan peluang gagal cepat ketika perkalian λt sangat kecil (&lt; 0,1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis e^{-x} ≈ 1 - x untuk misi pendek: λt &lt; 0,1 ⇒ F(t) ≈ λt dan R(t) ≈ 1 - λt.</li>
    <li>Memperkirakan peluang gagal cepat ketika perkalian λt sangat kecil (&lt; 0,1).</li>
    <li>Contoh acuan: Untuk λ=0,0005 dan t=100 jam (λt=0,05): aproksimasi F≈5,00% mendekati nilai eksak 4,88%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λt di bawah  0,1 ⇒ F(t) ≈ λt dan R(t) ≈ 1 - λt (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aproksimasi linear hanya pada misi berisiko rendah.</p>
  <ul>
    <li>Gunakan relasi λt &lt; 0,1 ⇒ F(t) ≈ λt dan R(t) ≈ 1 - λt sesuai konteks aturan praktis e^{-x} ≈ 1 - x untuk misi pendek.</li>
    <li>Jalankan tahap hitung: Gunakan aproksimasi linear hanya pada misi berisiko rendah.</li>
    <li>Uji silang hasil numerik: Untuk λ=0,0005 dan t=100 jam (λt=0,05): aproksimasi F≈5,00% mendekati nilai eksak 4,88%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ=0,0005 dan t=100 jam (λt=0,05): aproksimasi F≈5,00% mendekati nilai eksak 4,88%.</p>
  <ul>
    <li>Berapa besar galat bila aturan ini dipaksakan pada λt = 0,50?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5 sebelum masuk ke ukuran rata-rata MTTF di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Aproksimasi ini sering dipakai pada taksiran cepat Bab 15.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Umur pakai rata-rata</h2></summary>

<p><strong>Catatan:</strong> Menurunkan Mean Time To Failure (MTTF), umur median, dan pembedaan MTTF terhadap MTBF. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Definisi umum MTTF sebagai integral R(t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung harapan waktu hidup dari luas total di bawah kurva keandalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi umum MTTF sebagai integral R(t): MTTF = E[T] = ∫_0^∞ R(t) dt.</li>
    <li>Menghitung harapan waktu hidup dari luas total di bawah kurva keandalan.</li>
    <li>Contoh acuan: Untuk eksponensial λ=0,0005/jam, MTTF = 1 / 0,0005 = 2.000 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MTTF = E[T] = ∫_0^∞ R(t) dt (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi integral tentu dari nol sampai tak hingga.</p>
  <ul>
    <li>Gunakan relasi MTTF = E[T] = ∫_0^∞ R(t) dt sesuai konteks definisi umum mttf sebagai integral r(t).</li>
    <li>Jalankan tahap hitung: Evaluasi integral tentu dari nol sampai tak hingga.</li>
    <li>Uji silang hasil numerik: Untuk eksponensial λ=0,0005/jam, MTTF = 1 / 0,0005 = 2.000 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk eksponensial λ=0,0005/jam, MTTF = 1 / 0,0005 = 2.000 jam.</p>
  <ul>
    <li>Jelaskan mengapa luas di bawah R(t) sama dengan nilai harapan waktu hidup.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus komponen tak diperbaiki (gagal sekali lalu dibuang).</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan terhadap MTBF diulas langsung di subbab 6B.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan MTTF versus MTBF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan umur rata-rata komponen sekali pakai dari jarak antargagal sistem yang diperbaiki.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan MTTF versus MTBF: MTBF = MTTF + MTTR.</li>
    <li>Memisahkan umur rata-rata komponen sekali pakai dari jarak antargagal sistem yang diperbaiki.</li>
    <li>Contoh acuan: Pompa dengan MTTF=1.000 jam dan waktu perbaikan MTTR=20 jam memiliki MTBF = 1.020 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MTBF = MTTF + MTTR (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan MTTF untuk lampu/chip dan MTBF untuk pompa/server yang diservis.</p>
  <ul>
    <li>Gunakan relasi MTBF = MTTF + MTTR sesuai konteks perbedaan mttf versus mtbf.</li>
    <li>Jalankan tahap hitung: Gunakan MTTF untuk lampu/chip dan MTBF untuk pompa/server yang diservis.</li>
    <li>Uji silang hasil numerik: Pompa dengan MTTF=1.000 jam dan waktu perbaikan MTTR=20 jam memiliki MTBF = 1.020 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa dengan MTTF=1.000 jam dan waktu perbaikan MTTR=20 jam memiliki MTBF = 1.020 jam.</p>
  <ul>
    <li>Mengapa istilah MTBF keliru dipakai pada sekering listrik sekali putus?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi waktu perbaikan MTTR secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Fakta bahwa R(MTTF) bukan 50% dibahas pada subbab 6C.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa R(MTTF) hanya 36,8% pada eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kesalahpahaman bahwa separuh komponen masih hidup saat mencapai MTTF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa R(MTTF) hanya 36,8% pada eksponensial: R(MTTF) = e^{-1} ≈ 0,3679.</li>
    <li>Meluruskan kesalahpahaman bahwa separuh komponen masih hidup saat mencapai MTTF.</li>
    <li>Contoh acuan: Pada λ=0,0005/jam, hanya 36,79% komponen bertahan melampaui 2.000 jam; sisanya 63,21% sudah gagal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(MTTF) = e^{-1} ≈ 0,3679 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan t_med = 0,693 × MTTF terhadap MTTF penuh.</p>
  <ul>
    <li>Gunakan relasi R(MTTF) = e^{-1} ≈ 0,3679 sesuai konteks mengapa r(mttf) hanya 36,8% pada eksponensial.</li>
    <li>Jalankan tahap hitung: Bandingkan t_med = 0,693 × MTTF terhadap MTTF penuh.</li>
    <li>Uji silang hasil numerik: Pada λ=0,0005/jam, hanya 36,79% komponen bertahan melampaui 2.000 jam; sisanya 63,21% sudah gagal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ=0,0005/jam, hanya 36,79% komponen bertahan melampaui 2.000 jam; sisanya 63,21% sudah gagal.</p>
  <ul>
    <li>Hitung berapa persen populasi yang sudah gagal pada 0,5 × MTTF.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada distribusi eksponensial yang miring ke kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan numerik MTTF dan median dilanjutkan di 6D.</p>

  </details>

  <details>
  <summary><h3>D. MTTF pada distribusi Weibull</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan fungsi Gamma untuk menghitung rata-rata umur komponen aus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MTTF pada distribusi Weibull: MTTF_Weib = η · Γ(1 + 1/β).</li>
    <li>Menggunakan fungsi Gamma untuk menghitung rata-rata umur komponen aus.</li>
    <li>Contoh acuan: Untuk β=2 dan η=1.000 jam, Γ(1,5) ≈ 0,8862 sehingga MTTF ≈ 886,2 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MTTF_Weib = η · Γ(1 + 1/β) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari nilai fungsi Gamma berdasarkan parameter bentuk β.</p>
  <ul>
    <li>Gunakan relasi MTTF_Weib = η · Γ(1 + 1/β) sesuai konteks mttf pada distribusi weibull.</li>
    <li>Jalankan tahap hitung: Cari nilai fungsi Gamma berdasarkan parameter bentuk β.</li>
    <li>Uji silang hasil numerik: Untuk β=2 dan η=1.000 jam, Γ(1,5) ≈ 0,8862 sehingga MTTF ≈ 886,2 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk β=2 dan η=1.000 jam, Γ(1,5) ≈ 0,8862 sehingga MTTF ≈ 886,2 jam.</p>
  <ul>
    <li>Tentukan MTTF jika β=1 dan bandingkan terhadap eksponensial.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup rumus eksak tanpa penurunan integral Gamma.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan ukuran ketersediaan (availability) dasar di 6E.</p>

  </details>

  <details>
  <summary><h3>E. Ketersediaan intrinsik (availability)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio waktu sistem aktif terhadap total waktu siklus operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketersediaan intrinsik (availability): A_i = MTTF / (MTTF + MTTR).</li>
    <li>Menghitung rasio waktu sistem aktif terhadap total waktu siklus operasi.</li>
    <li>Contoh acuan: Dengan MTTF=1.000 jam dan MTTR=20 jam, ketersediaan A_i = 1.000/1.020 = 98,04%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_i = MTTF / (MTTF + MTTR) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan rata-rata waktu hidup dan rata-rata waktu perbaikan.</p>
  <ul>
    <li>Gunakan relasi A_i = MTTF / (MTTF + MTTR) sesuai konteks ketersediaan intrinsik (availability).</li>
    <li>Jalankan tahap hitung: Substitusikan rata-rata waktu hidup dan rata-rata waktu perbaikan.</li>
    <li>Uji silang hasil numerik: Dengan MTTF=1.000 jam dan MTTR=20 jam, ketersediaan A_i = 1.000/1.020 = 98,04%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan MTTF=1.000 jam dan MTTR=20 jam, ketersediaan A_i = 1.000/1.020 = 98,04%.</p>
  <ul>
    <li>Berapa MTTR maksimum agar availability mencapai minimal 99%?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup availability intrinsik tanpa waktu tunggu logistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju perhitungan selang waktu pada Bab 7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keandalan pada selang waktu</h2></summary>

<p><strong>Catatan:</strong> Menghitung peluang kegagalan di dalam selang [t_1, t_2] dan peluang bertahan bersyarat. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Peluang gagal dalam selang [t_1, t_2]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih keandalan ujung awal dan akhir interval waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang gagal dalam selang [t_1, t_2]: P(t_1 &lt; T ≤ t_2) = R(t_1) - R(t_2).</li>
    <li>Menghitung selisih keandalan ujung awal dan akhir interval waktu.</li>
    <li>Contoh acuan: Pada λ=0,0005/jam, peluang gagal antara 500–1.500 jam adalah 0,7788 - 0,4724 = 0,3064.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(t_1 di bawah  T ≤ t_2) = R(t_1) - R(t_2) (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tanda urutan benar agar peluang tetap positif.</p>
  <ul>
    <li>Gunakan relasi P(t_1 &lt; T ≤ t_2) = R(t_1) - R(t_2) sesuai konteks peluang gagal dalam selang [t_1, t_2].</li>
    <li>Jalankan tahap hitung: Pastikan tanda urutan benar agar peluang tetap positif.</li>
    <li>Uji silang hasil numerik: Pada λ=0,0005/jam, peluang gagal antara 500–1.500 jam adalah 0,7788 - 0,4724 = 0,3064.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ=0,0005/jam, peluang gagal antara 500–1.500 jam adalah 0,7788 - 0,4724 = 0,3064.</p>
  <ul>
    <li>Hitung peluang gagal pada selang [0, 500] dan [1.500, ∞).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu interval waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan untuk peluang bertahan bersyarat pada 7B.</p>

  </details>

  <details>
  <summary><h3>B. Keandalan misi bersyarat R(t_0 + Δt | t_0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai peluang bertahan tambahan Δt jam bagi unit yang sudah lolos usia t_0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keandalan misi bersyarat R(t_0 + Δt | t_0): R(Δt | t_0) = R(t_0 + Δt) / R(t_0).</li>
    <li>Menilai peluang bertahan tambahan Δt jam bagi unit yang sudah lolos usia t_0.</li>
    <li>Contoh acuan: Jika komponen sudah hidup 1.000 jam, peluang bertahan 500 jam lagi pada λ tetap adalah 0,7788.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(Δt | t_0) = R(t_0 + Δt) / R(t_0) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi keandalan total pada akhir misi dengan keandalan pada awal misi baru.</p>
  <ul>
    <li>Gunakan relasi R(Δt | t_0) = R(t_0 + Δt) / R(t_0) sesuai konteks keandalan misi bersyarat r(t_0 + δt | t_0).</li>
    <li>Jalankan tahap hitung: Bagi keandalan total pada akhir misi dengan keandalan pada awal misi baru.</li>
    <li>Uji silang hasil numerik: Jika komponen sudah hidup 1.000 jam, peluang bertahan 500 jam lagi pada λ tetap adalah 0,7788.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen sudah hidup 1.000 jam, peluang bertahan 500 jam lagi pada λ tetap adalah 0,7788.</p>
  <ul>
    <li>Mengapa nilai ini lebih kecil dari R(500) bila komponen mengalami keausan (Weibull β&gt;1)?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bentuk umum berlaku bagi semua distribusi kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan untuk menentukan garansi selisih waktu di 7C.</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi burn-in untuk meningkatkan R misi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pengujian awal t_b menyaring komponen cacat bayi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aplikasi burn-in untuk meningkatkan R misi: Pilih t_b sehingga R(t_m | t_b) meningkat.</li>
    <li>Menjelaskan bagaimana pengujian awal t_b menyaring komponen cacat bayi.</li>
    <li>Contoh acuan: Untuk komponen elektronik ber-β=0,5, burn-in 100 jam menaikkan peluang lolos garansi 1 tahun secara signifikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih t_b sehingga R(t_m | t_b) meningkat (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai R bersyarat hanya relevan bila h(t) menurun (β &lt; 1).</p>
  <ul>
    <li>Gunakan relasi Pilih t_b sehingga R(t_m | t_b) meningkat sesuai konteks aplikasi burn-in untuk meningkatkan r misi.</li>
    <li>Jalankan tahap hitung: Uji nilai R bersyarat hanya relevan bila h(t) menurun (β &lt; 1).</li>
    <li>Uji silang hasil numerik: Untuk komponen elektronik ber-β=0,5, burn-in 100 jam menaikkan peluang lolos garansi 1 tahun secara signifikan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk komponen elektronik ber-β=0,5, burn-in 100 jam menaikkan peluang lolos garansi 1 tahun secara signifikan.</p>
  <ul>
    <li>Mengapa burn-in justru merugikan bila diterapkan pada komponen aus (β &gt; 1)?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung biaya listrik dan ruang uji burn-in.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu perencanaan jumlah kegagalan per periode di 7D.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir jumlah unit gagal dalam selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalikan ukuran populasi N dengan peluang gagal pada interval [t_1, t_2].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir jumlah unit gagal dalam selang: E[Gagal] = N · [R(t_1) - R(t_2)].</li>
    <li>Mengalikan ukuran populasi N dengan peluang gagal pada interval [t_1, t_2].</li>
    <li>Contoh acuan: Dari 1.000 unit pada λ=0,0005/jam, diperkirakan 306 unit gagal antara jam 500–1.500.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Gagal] = N · [R(t_1) - R(t_2)] (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan untuk merencanakan stok suku cadang dan tim teknisi bulanan.</p>
  <ul>
    <li>Gunakan relasi E[Gagal] = N · [R(t_1) - R(t_2)] sesuai konteks menaksir jumlah unit gagal dalam selang.</li>
    <li>Jalankan tahap hitung: Gunakan untuk merencanakan stok suku cadang dan tim teknisi bulanan.</li>
    <li>Uji silang hasil numerik: Dari 1.000 unit pada λ=0,0005/jam, diperkirakan 306 unit gagal antara jam 500–1.500.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 1.000 unit pada λ=0,0005/jam, diperkirakan 306 unit gagal antara jam 500–1.500.</p>
  <ul>
    <li>Hitung ekspektasi unit gagal pada 500 jam pertama.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh unit mulai bekerja serentak dan independen.</p>

  <h4>Keterkaitan</h4>
  <p>Ringkasan pembagian selang waktu disajikan di 7E.</p>

  </details>

  <details>
  <summary><h3>E. Rekapitulasi evaluasi multi-selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa jumlah peluang seluruh selang partisi sama dengan 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekapitulasi evaluasi multi-selang: Σ P(selang_i) = 1,00.</li>
    <li>Memverifikasi bahwa jumlah peluang seluruh selang partisi sama dengan 1.</li>
    <li>Contoh acuan: Uji partisi [0,500] + [500,1.500] + [1.500,∞) = 0,2212 + 0,3064 + 0,4724 = 1,0000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ P(selang_i) = 1,00 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas ini untuk mengecek hitungan manual.</p>
  <ul>
    <li>Gunakan relasi Σ P(selang_i) = 1,00 sesuai konteks rekapitulasi evaluasi multi-selang.</li>
    <li>Jalankan tahap hitung: Gunakan identitas ini untuk mengecek hitungan manual.</li>
    <li>Uji silang hasil numerik: Uji partisi [0,500] + [500,1.500] + [1.500,∞) = 0,2212 + 0,3064 + 0,4724 = 1,0000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji partisi [0,500] + [500,1.500] + [1.500,∞) = 0,2212 + 0,3064 + 0,4724 = 1,0000.</p>
  <ul>
    <li>Lanjut ke pengolahan data uji hidup di Bab 8.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 sebelum masuk ke estimasi empiris data lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Berdampingan langsung dengan konsep data tersensor di Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Data uji hidup</h2></summary>

<p><strong>Catatan:</strong> Jenis pengujian hidup, data lengkap versus tersensor (censoring), dan penghitungan total jam operasi T_tot. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Perbedaan data lengkap dan data tersensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan unit yang belum gagal tetap membawa informasi penting dalam uji hidup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan data lengkap dan data tersensor: Gagal: t_i eksak; Tersensor: T_i &gt; t_i.</li>
    <li>Memahami alasan unit yang belum gagal tetap membawa informasi penting dalam uji hidup.</li>
    <li>Contoh acuan: Dari 10 pompa diuji 1.000 jam, 3 gagal di jam 400, 700, 900 dan 7 masih hidup (tersensor kanan di 1.000).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gagal: t_i eksak; Tersensor: T_i di atas  t_i (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat status gagal (F) atau bertahan/tersensor (S) pada setiap unit sampel.</p>
  <ul>
    <li>Gunakan relasi Gagal: t_i eksak; Tersensor: T_i &gt; t_i sesuai konteks perbedaan data lengkap dan data tersensor.</li>
    <li>Jalankan tahap hitung: Catat status gagal (F) atau bertahan/tersensor (S) pada setiap unit sampel.</li>
    <li>Uji silang hasil numerik: Dari 10 pompa diuji 1.000 jam, 3 gagal di jam 400, 700, 900 dan 7 masih hidup (tersensor kanan di 1.000).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 pompa diuji 1.000 jam, 3 gagal di jam 400, 700, 900 dan 7 masih hidup (tersensor kanan di 1.000).</p>
  <ul>
    <li>Mengapa membuang data 7 pompa yang masih hidup membuat estimasi MTTF bias rendah?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyensoran kanan (right censoring).</p>

  <h4>Keterkaitan</h4>
  <p>Menghitung total waktu uji T_tot dilanjutkan di 8B.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung total waktu uji T_tot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan jam hidup seluruh unit gagal maupun unit yang belum gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung total waktu uji T_tot: T_tot = Σ t_gagal + Σ t_tersensor.</li>
    <li>Menjumlahkan jam hidup seluruh unit gagal maupun unit yang belum gagal.</li>
    <li>Contoh acuan: Pada contoh 8A: T_tot = (400+700+900) + 7×1.000 = 9.000 jam operasi total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_tot = Σ t_gagal + Σ t_tersensor (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan seluruh waktu hingga gagal serta waktu henti uji bagi unit selamat.</p>
  <ul>
    <li>Gunakan relasi T_tot = Σ t_gagal + Σ t_tersensor sesuai konteks menghitung total waktu uji t_tot.</li>
    <li>Jalankan tahap hitung: Tambahkan seluruh waktu hingga gagal serta waktu henti uji bagi unit selamat.</li>
    <li>Uji silang hasil numerik: Pada contoh 8A: T_tot = (400+700+900) + 7×1.000 = 9.000 jam operasi total.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 8A: T_tot = (400+700+900) + 7×1.000 = 9.000 jam operasi total.</p>
  <ul>
    <li>Hitung T_tot jika pengujian dihentikan di jam ke-800 (2 gagal, 8 tersensor).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh unit diuji di bawah kondisi beban serupa.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk estimasi MLE laju gagal di subbab 8C.</p>

  </details>

  <details>
  <summary><h3>C. Estimator MLE laju gagal λ̂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi jumlah kegagalan teramati r dengan total jam operasi T_tot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimator MLE laju gagal λ̂: λ̂ = r / T_tot ; MTTF̂ = T_tot / r.</li>
    <li>Membagi jumlah kegagalan teramati r dengan total jam operasi T_tot.</li>
    <li>Contoh acuan: Dengan r=3 gagal dan T_tot=6.000 jam, λ̂ = 0,00050/jam dan MTTF̂ = 2.000 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ̂ = r / T_tot ; MTTF̂ = T_tot / r (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan formula ini saat mengasumsikan sebaran eksponensial.</p>
  <ul>
    <li>Gunakan relasi λ̂ = r / T_tot ; MTTF̂ = T_tot / r sesuai konteks estimator mle laju gagal λ̂.</li>
    <li>Jalankan tahap hitung: Gunakan formula ini saat mengasumsikan sebaran eksponensial.</li>
    <li>Uji silang hasil numerik: Dengan r=3 gagal dan T_tot=6.000 jam, λ̂ = 0,00050/jam dan MTTF̂ = 2.000 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan r=3 gagal dan T_tot=6.000 jam, λ̂ = 0,00050/jam dan MTTF̂ = 2.000 jam.</p>
  <ul>
    <li>Hitung λ̂ untuk r=5 gagal dalam total 20.000 jam operasi.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi likelihood secara simbolik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Uji jenis penghentian waktu vs jumlah gagal dibahas di 8D.</p>

  </details>

  <details>
  <summary><h3>D. Penyensoran Tipe I vs Tipe II</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan uji yang berhenti pada batas waktu tetap versus pada jumlah kegagalan tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyensoran Tipe I vs Tipe II: Tipe I: waktu t_0 tetap; Tipe II: jumlah gagal r tetap.</li>
    <li>Membedakan uji yang berhenti pada batas waktu tetap versus pada jumlah kegagalan tetap.</li>
    <li>Contoh acuan: Menghentikan uji tepat di 1.000 jam adalah Tipe I; menunggu sampai tepat 5 unit rusak adalah Tipe II.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe I: waktu t_0 tetap; Tipe II: jumlah gagal r tetap (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Tipe I bila jadwal rilis produk ketat, dan Tipe II bila butuh presisi statistik pasti.</p>
  <ul>
    <li>Gunakan relasi Tipe I: waktu t_0 tetap; Tipe II: jumlah gagal r tetap sesuai konteks penyensoran tipe i vs tipe ii.</li>
    <li>Jalankan tahap hitung: Pilih Tipe I bila jadwal rilis produk ketat, dan Tipe II bila butuh presisi statistik pasti.</li>
    <li>Uji silang hasil numerik: Menghentikan uji tepat di 1.000 jam adalah Tipe I; menunggu sampai tepat 5 unit rusak adalah Tipe II.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghentikan uji tepat di 1.000 jam adalah Tipe I; menunggu sampai tepat 5 unit rusak adalah Tipe II.</p>
  <ul>
    <li>Apa risiko utama uji Tipe I pada komponen sangat andal?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi bahasan pada rancangan uji laboratorium standar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke penyusunan tabel keandalan empiris pada Bab 9.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan uji dengan penggantian unit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan perhitungan T_tot saat unit rusak langsung diganti unit baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan uji dengan penggantian unit: T_tot = N × t_uji (jika langsung diganti).</li>
    <li>Menyederhanakan perhitungan T_tot saat unit rusak langsung diganti unit baru.</li>
    <li>Contoh acuan: Sepuluh bangku uji berjalan 500 jam penuh dengan penggantian otomatis memberi T_tot = 5.000 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_tot = N × t_uji (jika langsung diganti) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan waktu ganti sangat singkat sehingga dapat diabaikan.</p>
  <ul>
    <li>Gunakan relasi T_tot = N × t_uji (jika langsung diganti) sesuai konteks pencatatan uji dengan penggantian unit.</li>
    <li>Jalankan tahap hitung: Pastikan waktu ganti sangat singkat sehingga dapat diabaikan.</li>
    <li>Uji silang hasil numerik: Sepuluh bangku uji berjalan 500 jam penuh dengan penggantian otomatis memberi T_tot = 5.000 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sepuluh bangku uji berjalan 500 jam penuh dengan penggantian otomatis memberi T_tot = 5.000 jam.</p>
  <ul>
    <li>Lanjut ke penyusunan tabel keandalan di Bab 9.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 sebelum masuk ke penyajian tabel empiris.</p>

  <h4>Keterkaitan</h4>
  <p>Data T_tot dan r langsung dipakai pada Bab 9 dan Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel keandalan</h2></summary>

<p><strong>Catatan:</strong> Menyusun tabel keandalan empiris (life table) untuk data lapangan yang terbagi dalam kelas waktu. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Anatomi kolom tabel keandalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur interval waktu, jumlah awal n_i, gagal d_i, estimasi R̂, dan ĥ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi kolom tabel keandalan: R̂_i = R̂_{i-1} × (1 - d_i / n_i).</li>
    <li>Mengatur interval waktu, jumlah awal n_i, gagal d_i, estimasi R̂, dan ĥ.</li>
    <li>Contoh acuan: Jika 100 unit memulai interval [0,200] dan 8 gagal, maka peluang bertahan interval 1 adalah 92/100 = 0,92.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R̂_i = R̂_{i-1} × (1 - d_i / n_i) (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris berurutan secara kronologis dari interval pertama.</p>
  <ul>
    <li>Gunakan relasi R̂_i = R̂_{i-1} × (1 - d_i / n_i) sesuai konteks anatomi kolom tabel keandalan.</li>
    <li>Jalankan tahap hitung: Susun baris berurutan secara kronologis dari interval pertama.</li>
    <li>Uji silang hasil numerik: Jika 100 unit memulai interval [0,200] dan 8 gagal, maka peluang bertahan interval 1 adalah 92/100 = 0,92.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 100 unit memulai interval [0,200] dan 8 gagal, maka peluang bertahan interval 1 adalah 92/100 = 0,92.</p>
  <ul>
    <li>Hitung R̂_2 apabila 92 unit masuk interval [200,400] dan 10 gagal.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk data berkelompok tanpa penarikan unit.</p>

  <h4>Keterkaitan</h4>
  <p>Penyesuaian jika ada unit tersensor di tengah disajikan di 9B.</p>

  </details>

  <details>
  <summary><h3>B. Penyesuaian unit tersensor di tengah interval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pendekatan aktuaria n_i* = n_i - 0,5·c_i bagi unit keluar sebelum akhir interval.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyesuaian unit tersensor di tengah interval: n_i* = n_i - (c_i / 2).</li>
    <li>Menggunakan pendekatan aktuaria n_i* = n_i - 0,5·c_i bagi unit keluar sebelum akhir interval.</li>
    <li>Contoh acuan: Masuk 50 unit, keluar tersensor 6, gagal 4: n_i* = 47 sehingga peluang gagal interval ≈ 4/47 = 0,0851.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_i* = n_i - (c_i / 2) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi setengah jumlah unit tersensor agar penyebut tidak bias.</p>
  <ul>
    <li>Gunakan relasi n_i* = n_i - (c_i / 2) sesuai konteks penyesuaian unit tersensor di tengah interval.</li>
    <li>Jalankan tahap hitung: Kurangi setengah jumlah unit tersensor agar penyebut tidak bias.</li>
    <li>Uji silang hasil numerik: Masuk 50 unit, keluar tersensor 6, gagal 4: n_i* = 47 sehingga peluang gagal interval ≈ 4/47 = 0,0851.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Masuk 50 unit, keluar tersensor 6, gagal 4: n_i* = 47 sehingga peluang gagal interval ≈ 4/47 = 0,0851.</p>
  <ul>
    <li>Bandingkan hasil bila c_i salah dikurangkan penuh (4/44).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan penarikan unit tersebar merata sepanjang interval.</p>

  <h4>Keterkaitan</h4>
  <p>Menghitung laju gagal empiris interval dilanjutkan di 9C.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung laju gagal empiris ĥ_i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi proporsi gagal dengan lebar waktu interval Δt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung laju gagal empiris ĥ_i: ĥ_i = d_i / (n_i* · Δt).</li>
    <li>Membagi proporsi gagal dengan lebar waktu interval Δt.</li>
    <li>Contoh acuan: Jika 8 dari 100 unit gagal dalam lebar 200 jam, maka ĥ_1 = 8 / 20.000 = 0,0004 gagal/jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ĥ_i = d_i / (n_i* · Δt) (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ĥ_i untuk mendeteksi secara visual apakah komponen sedang aus.</p>
  <ul>
    <li>Gunakan relasi ĥ_i = d_i / (n_i* · Δt) sesuai konteks menghitung laju gagal empiris ĥ_i.</li>
    <li>Jalankan tahap hitung: Gunakan ĥ_i untuk mendeteksi secara visual apakah komponen sedang aus.</li>
    <li>Uji silang hasil numerik: Jika 8 dari 100 unit gagal dalam lebar 200 jam, maka ĥ_1 = 8 / 20.000 = 0,0004 gagal/jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 8 dari 100 unit gagal dalam lebar 200 jam, maka ĥ_1 = 8 / 20.000 = 0,0004 gagal/jam.</p>
  <ul>
    <li>Tafsirkan artinya bila ĥ naik dari 0,0004 ke 0,0009 pada interval berikutnya.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sensitif terhadap pemilihan lebar interval Δt.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh lengkap lima baris di 9D.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun tabel 4 interval lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai nilai R̂, F̂, dan ĥ dalam satu lembar ringkasan audit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel 4 interval lengkap: R̂_k + F̂_k = 1 di setiap baris.</li>
    <li>Merangkai nilai R̂, F̂, dan ĥ dalam satu lembar ringkasan audit.</li>
    <li>Contoh acuan: Dari 100 unit awal dengan gagal berturut-turut 5, 6, 8, 10, keandalan akhir baris ke-4 adalah 0,71.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R̂_k + F̂_k = 1 di setiap baris (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa monoton turun kolom R̂ dan jumlah d_i ≤ n_0.</p>
  <ul>
    <li>Gunakan relasi R̂_k + F̂_k = 1 di setiap baris sesuai konteks menyusun tabel 4 interval lengkap.</li>
    <li>Jalankan tahap hitung: Periksa monoton turun kolom R̂ dan jumlah d_i ≤ n_0.</li>
    <li>Uji silang hasil numerik: Dari 100 unit awal dengan gagal berturut-turut 5, 6, 8, 10, keandalan akhir baris ke-4 adalah 0,71.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 100 unit awal dengan gagal berturut-turut 5, 6, 8, 10, keandalan akhir baris ke-4 adalah 0,71.</p>
  <ul>
    <li>Lengkapi kolom F̂ dan ĥ bila tiap interval selebar 100 jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuatan pita kepercayaan grafis.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke pembacaan cepat tren tabel pada 9E.</p>

  </details>

  <details>
  <summary><h3>E. Validasi visual tren tabel hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca pola laju gagal datar, turun, atau naik dari deret ĥ_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi visual tren tabel hidup: ĥ naik → Weibull β &gt; 1; ĥ datar → eksponensial.</li>
    <li>Membaca pola laju gagal datar, turun, atau naik dari deret ĥ_i.</li>
    <li>Contoh acuan: Deret ĥ: 0,0002 → 0,0003 → 0,0006 → 0,0012 jelas mengindikasikan fase keausan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ĥ naik → Weibull β di atas  1; ĥ datar → eksponensial (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan grafik batang ĥ_i sebagai langkah awal pemilihan model parametrik.</p>
  <ul>
    <li>Gunakan relasi ĥ naik → Weibull β &gt; 1; ĥ datar → eksponensial sesuai konteks validasi visual tren tabel hidup.</li>
    <li>Jalankan tahap hitung: Gunakan grafik batang ĥ_i sebagai langkah awal pemilihan model parametrik.</li>
    <li>Uji silang hasil numerik: Deret ĥ: 0,0002 → 0,0003 → 0,0006 → 0,0012 jelas mengindikasikan fase keausan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Deret ĥ: 0,0002 → 0,0003 → 0,0006 → 0,0012 jelas mengindikasikan fase keausan.</p>
  <ul>
    <li>Lanjut ke penaksiran dari data terbatas pada Bab 10.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebelum isu sampel kecil di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan validasi model pada Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penaksiran dari data terbatas</h2></summary>

<p><strong>Catatan:</strong> Menghitung estimasi keandalan saat jumlah sampel atau jumlah kegagalan sangat kecil (termasuk nol kegagalan). Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Ketidakpastian estimasi titik pada sampel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari lebarnya selang kesalahan apabila hanya 3–5 komponen yang rusak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakpastian estimasi titik pada sampel kecil: Makin kecil r, makin lebar selang kepercayaan.</li>
    <li>Menyadari lebarnya selang kesalahan apabila hanya 3–5 komponen yang rusak.</li>
    <li>Contoh acuan: Dua kegagalan dalam 1.000 jam secara titik memberi λ̂=0,002, namun batas atas 90% jauh lebih tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Makin kecil r, makin lebar selang kepercayaan (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan selalu estimasi batas bawah konservatif di samping estimasi titik.</p>
  <ul>
    <li>Gunakan relasi Makin kecil r, makin lebar selang kepercayaan sesuai konteks ketidakpastian estimasi titik pada sampel kecil.</li>
    <li>Jalankan tahap hitung: Sajikan selalu estimasi batas bawah konservatif di samping estimasi titik.</li>
    <li>Uji silang hasil numerik: Dua kegagalan dalam 1.000 jam secara titik memberi λ̂=0,002, namun batas atas 90% jauh lebih tinggi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kegagalan dalam 1.000 jam secara titik memberi λ̂=0,002, namun batas atas 90% jauh lebih tinggi.</p>
  <ul>
    <li>Mengapa keputusan keselamatan dilarang hanya mengandalkan estimasi titik dari r=1?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tabel kuantil chi-square penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Penanganan kasus khusus nol kegagalan dibahas di 10B.</p>

  </details>

  <details>
  <summary><h3>B. Kasus nol kegagalan (zero-failure bound)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas bawah keandalan memakai distribusi binomial atau chi-square.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus nol kegagalan (zero-failure bound): R_bawah = (1 - CL)^{1 / N}.</li>
    <li>Menghitung batas bawah keandalan memakai distribusi binomial atau chi-square.</li>
    <li>Contoh acuan: Pada N=20 unit lulus penuh uji misi dengan keyakinan 90%, batas bawah R ≥ (0,10)^{1/20} = 0,8913.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_bawah = (1 - CL)^{1 / N} (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus ini ketika seluruh N sampel lulus uji tanpa satu pun gagal.</p>
  <ul>
    <li>Gunakan relasi R_bawah = (1 - CL)^{1 / N} sesuai konteks kasus nol kegagalan (zero-failure bound).</li>
    <li>Jalankan tahap hitung: Gunakan rumus ini ketika seluruh N sampel lulus uji tanpa satu pun gagal.</li>
    <li>Uji silang hasil numerik: Pada N=20 unit lulus penuh uji misi dengan keyakinan 90%, batas bawah R ≥ (0,10)^{1/20} = 0,8913.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N=20 unit lulus penuh uji misi dengan keyakinan 90%, batas bawah R ≥ (0,10)^{1/20} = 0,8913.</p>
  <ul>
    <li>Berapa unit N yang harus lulus tanpa gagal untuk menjamin R ≥ 0,95 di keyakinan 90%?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup uji lulus-gagal tanpa kerusakan.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada batas atas laju gagal λ di 10C.</p>

  </details>

  <details>
  <summary><h3>C. Batas atas laju gagal λ_atas (keyakinan 90%)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan estimasi konservatif λ maksimum menggunakan faktor χ².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas laju gagal λ_atas (keyakinan 90%): λ_atas = χ²_{α, 2r+2} / (2 · T_tot).</li>
    <li>Menentukan estimasi konservatif λ maksimum menggunakan faktor χ².</li>
    <li>Contoh acuan: Bila r=0 dalam T_tot=10.000 jam, batas atas λ pada keyakinan 90% adalah 4,605/20.000 = 0,00023/jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_atas = χ²_{α, 2r+2} / (2 · T_tot) (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk r=0 dan keyakinan 90%, gunakan nilai χ²_{0,10; 2} ≈ 4,605.</p>
  <ul>
    <li>Gunakan relasi λ_atas = χ²_{α, 2r+2} / (2 · T_tot) sesuai konteks batas atas laju gagal λ_atas (keyakinan 90%).</li>
    <li>Jalankan tahap hitung: Untuk r=0 dan keyakinan 90%, gunakan nilai χ²_{0,10; 2} ≈ 4,605.</li>
    <li>Uji silang hasil numerik: Bila r=0 dalam T_tot=10.000 jam, batas atas λ pada keyakinan 90% adalah 4,605/20.000 = 0,00023/jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila r=0 dalam T_tot=10.000 jam, batas atas λ pada keyakinan 90% adalah 4,605/20.000 = 0,00023/jam.</p>
  <ul>
    <li>Hitung batas bawah MTTF konservatif dari hasil λ_atas tersebut.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada asumsi eksponensial laju konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Diperbandingkan dengan uji percepatan di 10D.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung ukuran sampel minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merencanakan jumlah unit uji agar target keandalan dapat dibuktikan secara statistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ukuran sampel minimum: N = ln(1 - CL) / ln(R_target).</li>
    <li>Merencanakan jumlah unit uji agar target keandalan dapat dibuktikan secara statistik.</li>
    <li>Contoh acuan: Untuk membuktikan R ≥ 0,90 pada CL=95% tanpa gagal, dibutuhkan N = ln(0,05)/ln(0,90) ≈ 29 unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N = ln(1 - CL) / ln(R_target) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan N apabila anggaran waktu uji terbatas.</p>
  <ul>
    <li>Gunakan relasi N = ln(1 - CL) / ln(R_target) sesuai konteks menghitung ukuran sampel minimum.</li>
    <li>Jalankan tahap hitung: Naikkan N apabila anggaran waktu uji terbatas.</li>
    <li>Uji silang hasil numerik: Untuk membuktikan R ≥ 0,90 pada CL=95% tanpa gagal, dibutuhkan N = ln(0,05)/ln(0,90) ≈ 29 unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan R ≥ 0,90 pada CL=95% tanpa gagal, dibutuhkan N = ln(0,05)/ln(0,90) ≈ 29 unit.</p>
  <ul>
    <li>Bandingkan jumlah unit untuk CL=90% versus CL=95%.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada kegagalan selama pengujian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan batasan uji dipercepat di 10E.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar accelerated life testing (ALT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami cara mempercepat kemunculan gagal memakai suhu atau tegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengantar accelerated life testing (ALT): Beban tinggi → mempercepat waktu gagal.</li>
    <li>Memahami cara mempercepat kemunculan gagal memakai suhu atau tegangan tinggi.</li>
    <li>Contoh acuan: Menjalankan chip pada 125°C selama 500 jam dapat setara ribuan jam kerja di suhu ruang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban tinggi → mempercepat waktu gagal (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu catat model ekstrapolasi beban sebelum menarik kesimpulan kondisi normal.</p>
  <ul>
    <li>Gunakan relasi Beban tinggi → mempercepat waktu gagal sesuai konteks pengantar accelerated life testing (alt).</li>
    <li>Jalankan tahap hitung: Selalu catat model ekstrapolasi beban sebelum menarik kesimpulan kondisi normal.</li>
    <li>Uji silang hasil numerik: Menjalankan chip pada 125°C selama 500 jam dapat setara ribuan jam kerja di suhu ruang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan chip pada 125°C selama 500 jam dapat setara ribuan jam kerja di suhu ruang.</p>
  <ul>
    <li>Lanjut ke enam kesalahan umum keandalan pada Bab 11.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar konseptual tanpa regresi Arrhenius.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju audit kesalahan umum di Bab 11.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum keandalan komponen</h2></summary>

<p><strong>Catatan:</strong> Enam kekeliruan teknis paling lazim dalam pemodelan dan penaksiran keandalan. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Menganggap R(MTTF) sama dengan 50%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan anggapan bahwa separuh unit masih hidup tepat pada umur rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganggap R(MTTF) sama dengan 50%: Eksponensial: R(MTTF) = 36,8% (bukan 50%).</li>
    <li>Meluruskan anggapan bahwa separuh unit masih hidup tepat pada umur rata-rata.</li>
    <li>Contoh acuan: Pada MTTF=2.000 jam, median baru berada di 1.386 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksponensial: R(MTTF) = 36,8% (bukan 50%) (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan jelas antara rata-rata (MTTF) dan nilai tengah (median).</p>
  <ul>
    <li>Gunakan relasi Eksponensial: R(MTTF) = 36,8% (bukan 50%) sesuai konteks menganggap r(mttf) sama dengan 50%.</li>
    <li>Jalankan tahap hitung: Pisahkan jelas antara rata-rata (MTTF) dan nilai tengah (median).</li>
    <li>Uji silang hasil numerik: Pada MTTF=2.000 jam, median baru berada di 1.386 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada MTTF=2.000 jam, median baru berada di 1.386 jam.</p>
  <ul>
    <li>Berapa persen unit yang masih bertahan pada 2×MTTF?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus meluruskan bias distribusi eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kesalahan asumsi λ tetap pada subbab 11B.</p>

  </details>

  <details>
  <summary><h3>B. Memakai model eksponensial untuk barang aus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah prediksi berlebihan pada komponen mekanis ber-β &gt; 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai model eksponensial untuk barang aus: Cek tren h(t) sebelum memilih e^{-λt}.</li>
    <li>Mencegah prediksi berlebihan pada komponen mekanis ber-β &gt; 1.</li>
    <li>Contoh acuan: Bantalan roda yang makin sering rusak di atas 50.000 km tidak boleh dimodelkan dengan laju gagal konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek tren h(t) sebelum memilih e^{-λt} (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Weibull atau normal bila keausan jelas terlihat.</p>
  <ul>
    <li>Gunakan relasi Cek tren h(t) sebelum memilih e^{-λt} sesuai konteks memakai model eksponensial untuk barang aus.</li>
    <li>Jalankan tahap hitung: Gunakan Weibull atau normal bila keausan jelas terlihat.</li>
    <li>Uji silang hasil numerik: Bantalan roda yang makin sering rusak di atas 50.000 km tidak boleh dimodelkan dengan laju gagal konstan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan roda yang makin sering rusak di atas 50.000 km tidak boleh dimodelkan dengan laju gagal konstan.</p>
  <ul>
    <li>Apa akibatnya jika manajer perawatan salah memakai λ tetap pada sabuk mesin?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit kesalahan pemilihan sebaran.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke kekeliruan satuan waktu di 11C.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakcocokan satuan waktu λ dan t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah hitung akibat mencampur gagal/tahun dengan misi dalam jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakcocokan satuan waktu λ dan t: Konversi dulu: λ(jam⁻¹) × t(jam).</li>
    <li>Mencegah salah hitung akibat mencampur gagal/tahun dengan misi dalam jam.</li>
    <li>Contoh acuan: Memasukkan λ=0,05/tahun langsung dengan t=500 jam menghasilkan e^{-25} ≈ 0 (keliru besar!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi dulu: λ(jam⁻¹) × t(jam) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pembatalan satuan dimensi sebelum menghitung exp(-λt).</p>
  <ul>
    <li>Gunakan relasi Konversi dulu: λ(jam⁻¹) × t(jam) sesuai konteks ketidakcocokan satuan waktu λ dan t.</li>
    <li>Jalankan tahap hitung: Periksa pembatalan satuan dimensi sebelum menghitung exp(-λt).</li>
    <li>Uji silang hasil numerik: Memasukkan λ=0,05/tahun langsung dengan t=500 jam menghasilkan e^{-25} ≈ 0 (keliru besar!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasukkan λ=0,05/tahun langsung dengan t=500 jam menghasilkan e^{-25} ≈ 0 (keliru besar!).</p>
  <ul>
    <li>Ubah λ=0,05/tahun menjadi satuan per jam terlebih dahulu.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsistensi dimensi waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyoroti pembuangan data tersensor di 11D.</p>

  </details>

  <details>
  <summary><h3>D. Membuang data unit yang belum gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari bias rendah akibat hanya menghitung rata-rata dari unit yang sudah rusak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuang data unit yang belum gagal: Sertakan t_tersensor ke dalam T_tot.</li>
    <li>Menghindari bias rendah akibat hanya menghitung rata-rata dari unit yang sudah rusak.</li>
    <li>Contoh acuan: Membuang 7 unit yang hidup 1.000 jam memangkas T_tot dari 9.000 menjadi 2.000 jam — salah 4,5× lipat!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertakan t_tersensor ke dalam T_tot (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan formula MLE r / T_tot yang menghargai seluruh jam operasi.</p>
  <ul>
    <li>Gunakan relasi Sertakan t_tersensor ke dalam T_tot sesuai konteks membuang data unit yang belum gagal.</li>
    <li>Jalankan tahap hitung: Gunakan formula MLE r / T_tot yang menghargai seluruh jam operasi.</li>
    <li>Uji silang hasil numerik: Membuang 7 unit yang hidup 1.000 jam memangkas T_tot dari 9.000 menjadi 2.000 jam — salah 4,5× lipat!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membuang 7 unit yang hidup 1.000 jam memangkas T_tot dari 9.000 menjadi 2.000 jam — salah 4,5× lipat!</p>
  <ul>
    <li>Jelaskan dampak kesalahan ini terhadap biaya garansi perusahaan.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh pengumpulan data lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Kesalahan mengira R sistem seri rata-rata dibahas di 11E.</p>

  </details>

  <details>
  <summary><h3>E. Mengira keandalan seri adalah rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sistem seri selalu lebih lemah daripada komponen terlemahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengira keandalan seri adalah rata-rata: R_seri = Π R_i ≤ min(R_i).</li>
    <li>Membuktikan sistem seri selalu lebih lemah daripada komponen terlemahnya.</li>
    <li>Contoh acuan: Tiga komponen seri (0,90; 0,95; 0,98) memberi R_seri = 0,8379, lebih rendah dari 0,90.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_seri = Π R_i ≤ min(R_i) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh keandalan komponen yang disusun seri.</p>
  <ul>
    <li>Gunakan relasi R_seri = Π R_i ≤ min(R_i) sesuai konteks mengira keandalan seri adalah rata-rata.</li>
    <li>Jalankan tahap hitung: Kalikan seluruh keandalan komponen yang disusun seri.</li>
    <li>Uji silang hasil numerik: Tiga komponen seri (0,90; 0,95; 0,98) memberi R_seri = 0,8379, lebih rendah dari 0,90.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga komponen seri (0,90; 0,95; 0,98) memberi R_seri = 0,8379, lebih rendah dari 0,90.</p>
  <ul>
    <li>Hitung R_seri untuk 10 komponen masing-masing R=0,95.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kegagalan antarkomponen saling independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menyoroti kesalahan paralel di 11F.</p>

  </details>

  <details>
  <summary><h3>F. Menjumlahkan peluang gagal pada paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari nilai peluang &gt; 1 atau keliru pada konfigurasi cadangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjumlahkan peluang gagal pada paralel: R_par = 1 - Π (1 - R_i).</li>
    <li>Menghindari nilai peluang &gt; 1 atau keliru pada konfigurasi cadangan.</li>
    <li>Contoh acuan: Dua pompa paralel R=0,90 memberi R_par = 1 - (0,10)^2 = 0,99 (bukan 1,80).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_par = 1 - Π (1 - R_i) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan peluang gagal tiap cabang lalu kurangkan dari 1.</p>
  <ul>
    <li>Gunakan relasi R_par = 1 - Π (1 - R_i) sesuai konteks menjumlahkan peluang gagal pada paralel.</li>
    <li>Jalankan tahap hitung: Kalikan peluang gagal tiap cabang lalu kurangkan dari 1.</li>
    <li>Uji silang hasil numerik: Dua pompa paralel R=0,90 memberi R_par = 1 - (0,10)^2 = 0,99 (bukan 1,80).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa paralel R=0,90 memberi R_par = 1 - (0,10)^2 = 0,99 (bukan 1,80).</p>
  <ul>
    <li>Lanjut ke latihan fungsi keandalan di Bab 12.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 sebelum sesi latihan numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Disambung langsung oleh soal terhitung Bab 12–13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan fungsi keandalan</h2></summary>

<p><strong>Catatan:</strong> Latihan langkah demi langkah evaluasi R(t), F(t), B10 life, dan peluang selang waktu. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Latihan R(t) dan F(t) eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung R(1.000) dan F(1.000) untuk λ = 0,0005/jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan R(t) dan F(t) eksponensial: R(1.000) = e^{-0,5}; F = 1 - R.</li>
    <li>Menghitung R(1.000) dan F(1.000) untuk λ = 0,0005/jam.</li>
    <li>Contoh acuan: Diperoleh R(1.000) = 0,6065 dan F(1.000) = 0,3935.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(1.000) = e^{-0,5}; F = 1 - R (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung eksponen -λt lalu evaluasi e^{-x} empat desimal.</p>
  <ul>
    <li>Gunakan relasi R(1.000) = e^{-0,5}; F = 1 - R sesuai konteks latihan r(t) dan f(t) eksponensial.</li>
    <li>Jalankan tahap hitung: Hitung eksponen -λt lalu evaluasi e^{-x} empat desimal.</li>
    <li>Uji silang hasil numerik: Diperoleh R(1.000) = 0,6065 dan F(1.000) = 0,3935.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh R(1.000) = 0,6065 dan F(1.000) = 0,3935.</p>
  <ul>
    <li>Hitung ulang bila λ turun separuh menjadi 0,00025/jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus latihan model eksponensial satu komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke latihan sifat tanpa memori pada 12B.</p>

  </details>

  <details>
  <summary><h3>B. Latihan peluang bersyarat tanpa memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung R(1.500 | 1.000) dan membandingkannya terhadap R(500).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan peluang bersyarat tanpa memori: R(1.500)/R(1.000) = R(500).</li>
    <li>Menghitung R(1.500 | 1.000) dan membandingkannya terhadap R(500).</li>
    <li>Contoh acuan: Rasio memberi 0,7788 — identik dengan R(500).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(1.500)/R(1.000) = R(500) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio kedua eksponensial secara langsung.</p>
  <ul>
    <li>Gunakan relasi R(1.500)/R(1.000) = R(500) sesuai konteks latihan peluang bersyarat tanpa memori.</li>
    <li>Jalankan tahap hitung: Hitung rasio kedua eksponensial secara langsung.</li>
    <li>Uji silang hasil numerik: Rasio memberi 0,7788 — identik dengan R(500).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio memberi 0,7788 — identik dengan R(500).</p>
  <ul>
    <li>Apakah kesetaraan ini tetap berlaku jika β = 2?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan pada satu pasangan waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke latihan Weibull di 12C.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Weibull dua parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung R(500) dan h(500) untuk β=2 dan η=1.000 jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan Weibull dua parameter: R(500)=e^{-0,25}; h(500)=(2/1.000)(0,5).</li>
    <li>Menghitung R(500) dan h(500) untuk β=2 dan η=1.000 jam.</li>
    <li>Contoh acuan: Hasil: R(500) = 0,7788 dan h(500) = 0,0010/jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R(500)=e^{-0,25}; h(500)=(2/1.000)(0,5) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan rasio t/η sebelum memangkatkan β.</p>
  <ul>
    <li>Gunakan relasi R(500)=e^{-0,25}; h(500)=(2/1.000)(0,5) sesuai konteks latihan weibull dua parameter.</li>
    <li>Jalankan tahap hitung: Substitusikan rasio t/η sebelum memangkatkan β.</li>
    <li>Uji silang hasil numerik: Hasil: R(500) = 0,7788 dan h(500) = 0,0010/jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: R(500) = 0,7788 dan h(500) = 0,0010/jam.</p>
  <ul>
    <li>Tentukan nilai R(1.000) untuk parameter Weibull sama.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan estimasi parameter grafis.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke latihan B10 life pada 12D.</p>

  </details>

  <details>
  <summary><h3>D. Latihan target waktu B10 life</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari waktu misi saat keandalan tepat menyentuh 90%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan target waktu B10 life: t_B10 = -ln(0,90) / 0,0005.</li>
    <li>Mencari waktu misi saat keandalan tepat menyentuh 90%.</li>
    <li>Contoh acuan: Hasil eksak: B10 = 210,7 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_B10 = -ln(0,90) / 0,0005 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil logaritma natural 0,90 lalu bagi negatif laju gagal.</p>
  <ul>
    <li>Gunakan relasi t_B10 = -ln(0,90) / 0,0005 sesuai konteks latihan target waktu b10 life.</li>
    <li>Jalankan tahap hitung: Ambil logaritma natural 0,90 lalu bagi negatif laju gagal.</li>
    <li>Uji silang hasil numerik: Hasil eksak: B10 = 210,7 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil eksak: B10 = 210,7 jam.</p>
  <ul>
    <li>Hitung B10 bagi komponen Weibull β=2, η=1.000.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi latihan pada satu tingkat persen.</p>

  <h4>Keterkaitan</h4>
  <p>Rekap audit Bab 12 disajikan di 12E.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 12</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa semua hasil R berada di [0, 1] dan R + F = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 12: 0 ≤ R ≤ 1 ; R(t) turun terhadap t.</li>
    <li>Memverifikasi bahwa semua hasil R berada di [0, 1] dan R + F = 1.</li>
    <li>Contoh acuan: Urutan sah: 0,7788 &gt; 0,6065 &gt; 0,4724.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ R ≤ 1 ; R(t) turun terhadap t (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan R(500) &gt; R(1.000) &gt; R(1.500).</p>
  <ul>
    <li>Gunakan relasi 0 ≤ R ≤ 1 ; R(t) turun terhadap t sesuai konteks audit kunci bab 12.</li>
    <li>Jalankan tahap hitung: Bandingkan R(500) &gt; R(1.000) &gt; R(1.500).</li>
    <li>Uji silang hasil numerik: Urutan sah: 0,7788 &gt; 0,6065 &gt; 0,4724.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Urutan sah: 0,7788 &gt; 0,6065 &gt; 0,4724.</p>
  <ul>
    <li>Lanjut ke latihan umur pakai pada Bab 13.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup audit internal Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan latihan MTTF dan MLE di Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan umur pakai</h2></summary>

<p><strong>Catatan:</strong> Latihan perhitungan MTTF, median, estimasi MLE data tersensor, dan availability. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Latihan MTTF dan median eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung umur rata-rata dan umur median dari λ=0,0005/jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan MTTF dan median eksponensial: MTTF = 1/λ ; Median = ln(2)/λ.</li>
    <li>Menghitung umur rata-rata dan umur median dari λ=0,0005/jam.</li>
    <li>Contoh acuan: MTTF = 2.000 jam dan median = 1.386,3 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MTTF = 1/λ ; Median = ln(2)/λ (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa median tepat 69,3% dari nilai MTTF.</p>
  <ul>
    <li>Gunakan relasi MTTF = 1/λ ; Median = ln(2)/λ sesuai konteks latihan mttf dan median eksponensial.</li>
    <li>Jalankan tahap hitung: Tunjukkan bahwa median tepat 69,3% dari nilai MTTF.</li>
    <li>Uji silang hasil numerik: MTTF = 2.000 jam dan median = 1.386,3 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>MTTF = 2.000 jam dan median = 1.386,3 jam.</p>
  <ul>
    <li>Hitung rasio t_med / MTTF untuk λ = 0,001/jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan terbatas pada laju konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke latihan data tersensor pada 13B.</p>

  </details>

  <details>
  <summary><h3>B. Latihan MLE λ̂ dan MTTF̂ tersensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi titik dari 3 gagal dengan total waktu 6.000 jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan MLE λ̂ dan MTTF̂ tersensor: λ̂ = 3 / 6.000 ; MTTF̂ = 6.000 / 3.</li>
    <li>Menghitung estimasi titik dari 3 gagal dengan total waktu 6.000 jam.</li>
    <li>Contoh acuan: Hasil: λ̂ = 0,00050/jam dan MTTF̂ = 2.000 jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ̂ = 3 / 6.000 ; MTTF̂ = 6.000 / 3 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh jam hidup unit selamat ikut dijumlahkan.</p>
  <ul>
    <li>Gunakan relasi λ̂ = 3 / 6.000 ; MTTF̂ = 6.000 / 3 sesuai konteks latihan mle λ̂ dan mttf̂ tersensor.</li>
    <li>Jalankan tahap hitung: Pastikan seluruh jam hidup unit selamat ikut dijumlahkan.</li>
    <li>Uji silang hasil numerik: Hasil: λ̂ = 0,00050/jam dan MTTF̂ = 2.000 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: λ̂ = 0,00050/jam dan MTTF̂ = 2.000 jam.</p>
  <ul>
    <li>Hitung ulang jika muncul 1 kegagalan lagi di jam ke-6.500.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup estimasi titik tanpa selang kepercayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke latihan nol kegagalan di 13C.</p>

  </details>

  <details>
  <summary><h3>C. Latihan batas bawah nol kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas bawah R untuk N=20 unit lulus tanpa gagal (CL=90%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan batas bawah nol kegagalan: R_bawah = (1 - 0,90)^{1/20}.</li>
    <li>Menghitung batas bawah R untuk N=20 unit lulus tanpa gagal (CL=90%).</li>
    <li>Contoh acuan: Hasil: R_bawah = 0,8913 (89,13%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_bawah = (1 - 0,90)^{1/20} (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pangkat 0,05 pada kalkulator ilmiah.</p>
  <ul>
    <li>Gunakan relasi R_bawah = (1 - 0,90)^{1/20} sesuai konteks latihan batas bawah nol kegagalan.</li>
    <li>Jalankan tahap hitung: Gunakan pangkat 0,05 pada kalkulator ilmiah.</li>
    <li>Uji silang hasil numerik: Hasil: R_bawah = 0,8913 (89,13%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: R_bawah = 0,8913 (89,13%).</p>
  <ul>
    <li>Tentukan R_bawah bila sampel dinaikkan menjadi N=40.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus skenario lulus-gagal tanpa waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke latihan availability pada 13D.</p>

  </details>

  <details>
  <summary><h3>D. Latihan availability sistem perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung A_i dari MTTF=1.000 jam dan MTTR=20 jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan availability sistem perbaikan: A_i = 1.000 / (1.000 + 20).</li>
    <li>Menghitung A_i dari MTTF=1.000 jam dan MTTR=20 jam.</li>
    <li>Contoh acuan: Hasil: A_i = 98,04%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_i = 1.000 / (1.000 + 20) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan hasilnya dalam persentase dua desimal.</p>
  <ul>
    <li>Gunakan relasi A_i = 1.000 / (1.000 + 20) sesuai konteks latihan availability sistem perbaikan.</li>
    <li>Jalankan tahap hitung: Nyatakan hasilnya dalam persentase dua desimal.</li>
    <li>Uji silang hasil numerik: Hasil: A_i = 98,04%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: A_i = 98,04%.</p>
  <ul>
    <li>Hitung perkiraan jam downtime dalam setahun (8.760 jam).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan waktu tunggu suku cadang.</p>

  <h4>Keterkaitan</h4>
  <p>Rekap audit Bab 13 disajikan di 13E.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi hubungan 1/λ̂ = MTTF̂ dan batas A_i &lt; 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 13: Uji balik perkalian λ̂ × MTTF̂ = 1.</li>
    <li>Memeriksa konsistensi hubungan 1/λ̂ = MTTF̂ dan batas A_i &lt; 1.</li>
    <li>Contoh acuan: Seluruh latihan Bab 13 lulus uji konsistensi matematis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji balik perkalian λ̂ × MTTF̂ = 1 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi semua jawaban berada pada satuan jam yang seragam.</p>
  <ul>
    <li>Gunakan relasi Uji balik perkalian λ̂ × MTTF̂ = 1 sesuai konteks audit kunci bab 13.</li>
    <li>Jalankan tahap hitung: Verifikasi semua jawaban berada pada satuan jam yang seragam.</li>
    <li>Uji silang hasil numerik: Seluruh latihan Bab 13 lulus uji konsistensi matematis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh latihan Bab 13 lulus uji konsistensi matematis.</p>
  <ul>
    <li>Lanjut ke soal cerita penggantian lampu di Bab 14.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 sebelum aplikasi praktis Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar soal cerita jadwal perawatan Bab 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita jadwal penggantian lampu</h2></summary>

<p><strong>Catatan:</strong> Aplikasi keandalan untuk menghitung ekspektasi kegagalan massal dan membandingkan ganti individu vs massal. Rujukan: <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>; <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>.</p>

  <details>
  <summary><h3>A. Menaksir jumlah lampu padam periode awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung berapa dari 100 lampu gagal dalam 200 jam pada λ=0,002/jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir jumlah lampu padam periode awal: E[Gagal] = 100 · (1 - e^{-0,002×200}).</li>
    <li>Menghitung berapa dari 100 lampu gagal dalam 200 jam pada λ=0,002/jam.</li>
    <li>Contoh acuan: Dalam 200 jam pertama diperkirakan 33,0 lampu padam (sekitar 33 lampu).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Gagal] = 100 · (1 - e^{-0,002×200}) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi F(200) terlebih dahulu baru kalikan ukuran populasi 100.</p>
  <ul>
    <li>Gunakan relasi E[Gagal] = 100 · (1 - e^{-0,002×200}) sesuai konteks menaksir jumlah lampu padam periode awal.</li>
    <li>Jalankan tahap hitung: Evaluasi F(200) terlebih dahulu baru kalikan ukuran populasi 100.</li>
    <li>Uji silang hasil numerik: Dalam 200 jam pertama diperkirakan 33,0 lampu padam (sekitar 33 lampu).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 200 jam pertama diperkirakan 33,0 lampu padam (sekitar 33 lampu).</p>
  <ul>
    <li>Hitung ulang jumlah lampu padam bila t = 100 jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi seluruh lampu menyala serentak di t = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Biaya penggantian satuan vs massal dibahas di 14B.</p>

  </details>

  <details>
  <summary><h3>B. Biaya ganti satuan vs ganti massal (group replacement)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya memanggil teknisi tiap satu lampu mati versus mengganti serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya ganti satuan vs ganti massal (group replacement): TC_massal = N·c_m + E[Gagal]·c_i.</li>
    <li>Membandingkan biaya memanggil teknisi tiap satu lampu mati versus mengganti serentak.</li>
    <li>Contoh acuan: Jika ganti satuan Rp50.000 dan ganti massal Rp15.000/lampu, mengganti serentak pada fase awal aus jauh lebih hemat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TC_massal = N·c_m + E[Gagal]·c_i (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total biaya kedua strategi selama satu siklus waktu T.</p>
  <ul>
    <li>Gunakan relasi TC_massal = N·c_m + E[Gagal]·c_i sesuai konteks biaya ganti satuan vs ganti massal (group replacement).</li>
    <li>Jalankan tahap hitung: Hitung total biaya kedua strategi selama satu siklus waktu T.</li>
    <li>Uji silang hasil numerik: Jika ganti satuan Rp50.000 dan ganti massal Rp15.000/lampu, mengganti serentak pada fase awal aus jauh lebih hemat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ganti satuan Rp50.000 dan ganti massal Rp15.000/lampu, mengganti serentak pada fase awal aus jauh lebih hemat.</p>
  <ul>
    <li>Tentukan pada kondisi mana ganti satuan lebih ekonomis daripada massal.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan gangguan estetika cahaya redup.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada penjadwalan stok cadangan di 14C.</p>

  </details>

  <details>
  <summary><h3>C. Merencanakan stok cadangan lampu gudang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan jumlah stok pengaman agar tidak kehabisan lampu sebelum kiriman baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merencanakan stok cadangan lampu gudang: Stok = E[Gagal] + z · √Var[Gagal].</li>
    <li>Menetapkan jumlah stok pengaman agar tidak kehabisan lampu sebelum kiriman baru.</li>
    <li>Contoh acuan: Untuk E[Gagal]=33 dan SD≈4,7, menyimpan 41 lampu menutup lebih dari 95% risiko kehabisan stok.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stok = E[Gagal] + z · √Var[Gagal] (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan penyangga variansi binomial untuk menjaga tingkat layanan.</p>
  <ul>
    <li>Gunakan relasi Stok = E[Gagal] + z · √Var[Gagal] sesuai konteks merencanakan stok cadangan lampu gudang.</li>
    <li>Jalankan tahap hitung: Tambahkan penyangga variansi binomial untuk menjaga tingkat layanan.</li>
    <li>Uji silang hasil numerik: Untuk E[Gagal]=33 dan SD≈4,7, menyimpan 41 lampu menutup lebih dari 95% risiko kehabisan stok.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk E[Gagal]=33 dan SD≈4,7, menyimpan 41 lampu menutup lebih dari 95% risiko kehabisan stok.</p>
  <ul>
    <li>Mengapa menyimpan persis 33 lampu hanya memberi tingkat layanan 50%?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model binomial satu siklus tanpa pemesanan ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan dengan efek keausan lampu di 14D.</p>

  </details>

  <details>
  <summary><h3>D. Keputusan saat lampu berjenis aus (β &gt; 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan keuntungan besar penggantian terjadwal ketika laju gagal naik tajam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan saat lampu berjenis aus (β &gt; 1): Ganti serentak sebelum lutut kurva aus.</li>
    <li>Menunjukkan keuntungan besar penggantian terjadwal ketika laju gagal naik tajam.</li>
    <li>Contoh acuan: Pada lampu filamen ber-β=3, mengganti massal pada 80% umur karakteristik mencegah lonjakan padam massal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ganti serentak sebelum lutut kurva aus (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan puncak kegagalan beruntun jika dibiarkan melebihi umur rata-rata.</p>
  <ul>
    <li>Gunakan relasi Ganti serentak sebelum lutut kurva aus sesuai konteks keputusan saat lampu berjenis aus (β &gt; 1).</li>
    <li>Jalankan tahap hitung: Bandingkan puncak kegagalan beruntun jika dibiarkan melebihi umur rata-rata.</li>
    <li>Uji silang hasil numerik: Pada lampu filamen ber-β=3, mengganti massal pada 80% umur karakteristik mencegah lonjakan padam massal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lampu filamen ber-β=3, mengganti massal pada 80% umur karakteristik mencegah lonjakan padam massal.</p>
  <ul>
    <li>Apakah strategi ini cocok untuk lampu LED ber-λ konstan?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan pergantian otomatis berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar periksa keputusan dirangkum pada 14E.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa jadwal perawatan fasilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum tiga input kunci: sebaran gagal, rasio biaya c_i/c_m, dan risiko downtime.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa jadwal perawatan fasilitas: Sebaran · Rasio Biaya · Risiko Operasional.</li>
    <li>Merangkum tiga input kunci: sebaran gagal, rasio biaya c_i/c_m, dan risiko downtime.</li>
    <li>Contoh acuan: Kombinasi rasio biaya tinggi dan komponen aus membenarkan jadwal penggantian massal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran · Rasio Biaya · Risiko Operasional (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga faktor sebelum mengunci jadwal perawatan tahunan.</p>
  <ul>
    <li>Gunakan relasi Sebaran · Rasio Biaya · Risiko Operasional sesuai konteks daftar periksa jadwal perawatan fasilitas.</li>
    <li>Jalankan tahap hitung: Periksa ketiga faktor sebelum mengunci jadwal perawatan tahunan.</li>
    <li>Uji silang hasil numerik: Kombinasi rasio biaya tinggi dan komponen aus membenarkan jadwal penggantian massal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi rasio biaya tinggi dan komponen aus membenarkan jadwal penggantian massal.</p>
  <ul>
    <li>Lanjut ke teknik menaksir peluang gagal di Bab 15.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum taksiran mental Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan intuisi taksiran cepat pada Bab 15.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir peluang gagal</h2></summary>

<p><strong>Catatan:</strong> Aturan praktis estimasi mental F(t) dan R(t), pembacaan FIT, serta deteksi salah angka. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Aturan mental 1 - e^{-x} ≈ x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir cepat peluang gagal saat perkalian λt di bawah 0,1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan mental 1 - e^{-x} ≈ x: x = λt &lt; 0,1 ⇒ F(t) ≈ x.</li>
    <li>Menaksir cepat peluang gagal saat perkalian λt di bawah 0,1.</li>
    <li>Contoh acuan: Pada λ=0,0002/jam dan t=250 jam (x=0,05), peluang gagal langsung terestimasi ≈ 5% (eksak 4,88%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x = λt di bawah  0,1 ⇒ F(t) ≈ x (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan langsung laju gagal dengan waktu misi untuk saringan cepat.</p>
  <ul>
    <li>Gunakan relasi x = λt &lt; 0,1 ⇒ F(t) ≈ x sesuai konteks aturan mental 1 - e^{-x} ≈ x.</li>
    <li>Jalankan tahap hitung: Kalikan langsung laju gagal dengan waktu misi untuk saringan cepat.</li>
    <li>Uji silang hasil numerik: Pada λ=0,0002/jam dan t=250 jam (x=0,05), peluang gagal langsung terestimasi ≈ 5% (eksak 4,88%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ=0,0002/jam dan t=250 jam (x=0,05), peluang gagal langsung terestimasi ≈ 5% (eksak 4,88%).</p>
  <ul>
    <li>Gunakan aturan mental untuk λ=0,0001 dan t=800 jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya akurat untuk probabilitas gagal rendah (&lt; 10%).</p>

  <h4>Keterkaitan</h4>
  <p>Menaksir R pada misi panjang dibahas di 15B.</p>

  </details>

  <details>
  <summary><h3>B. Patokan kelipatan waktu paruh (0,693·MTTF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat pangkat setengah untuk memperkirakan sisa populasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Patokan kelipatan waktu paruh (0,693·MTTF): Setiap 1 waktu paruh → R terbagi 2.</li>
    <li>Menggunakan sifat pangkat setengah untuk memperkirakan sisa populasi.</li>
    <li>Contoh acuan: Pada λ=0,0005/jam (t_med≈1.386 jam), sesudah 2 waktu paruh R≈0,25 dan sesudah 3 waktu paruh R≈0,125.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap 1 waktu paruh → R terbagi 2 (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berapa kelipatan t_med dalam waktu misi t.</p>
  <ul>
    <li>Gunakan relasi Setiap 1 waktu paruh → R terbagi 2 sesuai konteks patokan kelipatan waktu paruh (0,693·mttf).</li>
    <li>Jalankan tahap hitung: Hitung berapa kelipatan t_med dalam waktu misi t.</li>
    <li>Uji silang hasil numerik: Pada λ=0,0005/jam (t_med≈1.386 jam), sesudah 2 waktu paruh R≈0,25 dan sesudah 3 waktu paruh R≈0,125.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada λ=0,0005/jam (t_med≈1.386 jam), sesudah 2 waktu paruh R≈0,25 dan sesudah 3 waktu paruh R≈0,125.</p>
  <ul>
    <li>Taksir R sesudah 4 waktu paruh.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus distribusi eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Mendeteksi galat unit waktu dibahas di 15C.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi anomali orde besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap kesalahan nol berlebih pada angka FIT atau jam operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi anomali orde besaran: Cek kewajaran t dibanding MTTF.</li>
    <li>Menangkap kesalahan nol berlebih pada angka FIT atau jam operasi.</li>
    <li>Contoh acuan: Jika komponen ber-MTTF 1.000 jam tercatat R(1.000)=0,95, dipastikan ada salah tempat desimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek kewajaran t dibanding MTTF (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Curigai hasil R=0,99999 pada misi yang sama panjangnya dengan MTTF.</p>
  <ul>
    <li>Gunakan relasi Cek kewajaran t dibanding MTTF sesuai konteks deteksi anomali orde besaran.</li>
    <li>Jalankan tahap hitung: Curigai hasil R=0,99999 pada misi yang sama panjangnya dengan MTTF.</li>
    <li>Uji silang hasil numerik: Jika komponen ber-MTTF 1.000 jam tercatat R(1.000)=0,95, dipastikan ada salah tempat desimal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen ber-MTTF 1.000 jam tercatat R(1.000)=0,95, dipastikan ada salah tempat desimal.</p>
  <ul>
    <li>Tandai dua penyebab umum salah orde besaran pada spreadsheet.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada audit kewajaran angka.</p>

  <h4>Keterkaitan</h4>
  <p>Estimasi kasar sistem seri dibahas di 15D.</p>

  </details>

  <details>
  <summary><h3>D. Aproksimasi seri untuk komponen sangat andal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan peluang gagal kecil F_i untuk menaksir peluang gagal sistem seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi seri untuk komponen sangat andal: F_seri ≈ Σ F_i bila semua F_i &lt;&lt; 1.</li>
    <li>Menjumlahkan peluang gagal kecil F_i untuk menaksir peluang gagal sistem seri.</li>
    <li>Contoh acuan: Lima komponen seri masing-masing F=0,002 memiliki F_seri ≈ 0,010 (eksak 0,00996).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_seri ≈ Σ F_i bila semua F_i jauh lebih kecil dari  1 (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan penjumlahan hanya saat total ΣF_i masih di bawah 0,10.</p>
  <ul>
    <li>Gunakan relasi F_seri ≈ Σ F_i bila semua F_i &lt;&lt; 1 sesuai konteks aproksimasi seri untuk komponen sangat andal.</li>
    <li>Jalankan tahap hitung: Gunakan penjumlahan hanya saat total ΣF_i masih di bawah 0,10.</li>
    <li>Uji silang hasil numerik: Lima komponen seri masing-masing F=0,002 memiliki F_seri ≈ 0,010 (eksak 0,00996).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima komponen seri masing-masing F=0,002 memiliki F_seri ≈ 0,010 (eksak 0,00996).</p>
  <ul>
    <li>Kapan pendekatan ΣF_i mulai meleset lebih dari 10%?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada konfigurasi seri berkeandalan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Kalibrasi terhadap eksak ditutup di 15E.</p>

  </details>

  <details>
  <summary><h3>E. Kalibrasi aturan mental terhadap kalkulator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat batas ambang saat rumus eksak wajib menggantikan estimasi cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi aturan mental terhadap kalkulator: Pakai rumus eksak bila λt ≥ 0,1.</li>
    <li>Mencatat batas ambang saat rumus eksak wajib menggantikan estimasi cepat.</li>
    <li>Contoh acuan: Aturan mental efisien untuk diskusi lapangan, namun angka kontrak selalu memakai e^{-λt}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pakai rumus eksak bila λt ≥ 0,1 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan verifikasi penuh sebelum menerbitkan dokumen garansi atau keselamatan.</p>
  <ul>
    <li>Gunakan relasi Pakai rumus eksak bila λt ≥ 0,1 sesuai konteks kalibrasi aturan mental terhadap kalkulator.</li>
    <li>Jalankan tahap hitung: Lakukan verifikasi penuh sebelum menerbitkan dokumen garansi atau keselamatan.</li>
    <li>Uji silang hasil numerik: Aturan mental efisien untuk diskusi lapangan, namun angka kontrak selalu memakai e^{-λt}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan mental efisien untuk diskusi lapangan, namun angka kontrak selalu memakai e^{-λt}.</p>
  <ul>
    <li>Lanjut ke keandalan dan biaya perawatan di Bab 16.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum analisis biaya Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi risiko menuju Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keandalan dan biaya perawatan</h2></summary>

<p><strong>Catatan:</strong> Trade-off ekonomi antara biaya pencegahan, biaya kegagalan mendadak, dan biaya siklus hidup (LCC). Rujukan: <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>; <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>.</p>

  <details>
  <summary><h3>A. Biaya kegagalan tak terencana vs terencana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih kerugian produksi saat perbaikan dilakukan mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya kegagalan tak terencana vs terencana: Rasio biaya = c_korektif / c_preventif.</li>
    <li>Menghitung selisih kerugian produksi saat perbaikan dilakukan mendadak.</li>
    <li>Contoh acuan: Ganti bantalan terencana Rp500.000 dibanding rusak mendadak Rp5.000.000 memberi rasio 10:1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio biaya = c_korektif / c_preventif (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan kerugian berhentinya mesin (downtime) ke biaya korektif.</p>
  <ul>
    <li>Gunakan relasi Rasio biaya = c_korektif / c_preventif sesuai konteks biaya kegagalan tak terencana vs terencana.</li>
    <li>Jalankan tahap hitung: Masukkan kerugian berhentinya mesin (downtime) ke biaya korektif.</li>
    <li>Uji silang hasil numerik: Ganti bantalan terencana Rp500.000 dibanding rusak mendadak Rp5.000.000 memberi rasio 10:1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ganti bantalan terencana Rp500.000 dibanding rusak mendadak Rp5.000.000 memberi rasio 10:1.</p>
  <ul>
    <li>Mengapa rasio biaya besar membenarkan perawatan lebih sering?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model biaya sederhana satu periode.</p>

  <h4>Keterkaitan</h4>
  <p>Total biaya diharapkan dihitung pada 16B.</p>

  </details>

  <details>
  <summary><h3>B. Model biaya harapan perawatan preventif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjumlahkan biaya ganti pasti dan ekspektasi biaya gagal sebelum jadwal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model biaya harapan perawatan preventif: E[C(T)] = c_p · R(T) + c_f · F(T).</li>
    <li>Menjumlahkan biaya ganti pasti dan ekspektasi biaya gagal sebelum jadwal.</li>
    <li>Contoh acuan: Jika c_p=1, c_f=5, dan F(T)=0,05, biaya harapan satu siklus adalah 0,95 + 0,25 = 1,20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[C(T)] = c_p · R(T) + c_f · F(T) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai biaya per satuan waktu E[C(T)] / E[T_siklus].</p>
  <ul>
    <li>Gunakan relasi E[C(T)] = c_p · R(T) + c_f · F(T) sesuai konteks model biaya harapan perawatan preventif.</li>
    <li>Jalankan tahap hitung: Bandingkan nilai biaya per satuan waktu E[C(T)] / E[T_siklus].</li>
    <li>Uji silang hasil numerik: Jika c_p=1, c_f=5, dan F(T)=0,05, biaya harapan satu siklus adalah 0,95 + 0,25 = 1,20.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika c_p=1, c_f=5, dan F(T)=0,05, biaya harapan satu siklus adalah 0,95 + 0,25 = 1,20.</p>
  <ul>
    <li>Hitung E[C(T)] bila F(T) naik menjadi 0,20.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pembaruan penuh setelah setiap penggantian.</p>

  <h4>Keterkaitan</h4>
  <p>Dampak keandalan pada biaya garansi dibahas di 16C.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir cadangan dana garansi produk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalikan volume penjualan N dengan peluang gagal masa garansi dan biaya klaim.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir cadangan dana garansi produk: Cadangan = N · F(t_garansi) · c_klaim.</li>
    <li>Mengalikan volume penjualan N dengan peluang gagal masa garansi dan biaya klaim.</li>
    <li>Contoh acuan: Penjualan 10.000 unit, F(1 thn)=0,02, dan biaya ganti Rp200.000 memerlukan cadangan Rp40 juta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cadangan = N · F(t_garansi) · c_klaim (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kepekaan cadangan apabila λ lapangan 20% lebih buruk dari uji lab.</p>
  <ul>
    <li>Gunakan relasi Cadangan = N · F(t_garansi) · c_klaim sesuai konteks menaksir cadangan dana garansi produk.</li>
    <li>Jalankan tahap hitung: Uji kepekaan cadangan apabila λ lapangan 20% lebih buruk dari uji lab.</li>
    <li>Uji silang hasil numerik: Penjualan 10.000 unit, F(1 thn)=0,02, dan biaya ganti Rp200.000 memerlukan cadangan Rp40 juta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan 10.000 unit, F(1 thn)=0,02, dan biaya ganti Rp200.000 memerlukan cadangan Rp40 juta.</p>
  <ul>
    <li>Berapa penghematan cadangan jika R(1 thn) ditingkatkan dari 0,98 ke 0,99?</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan klaim berulang pada unit pengganti.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep biaya siklus hidup dibahas di 16D.</p>

  </details>

  <details>
  <summary><h3>D. Biaya siklus hidup (Life Cycle Cost)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan harga beli awal terhadap total biaya pemeliharaan selama umur pakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya siklus hidup (Life Cycle Cost): LCC = Harga_beli + Σ Biaya_rawat + Biaya_downtime.</li>
    <li>Membandingkan harga beli awal terhadap total biaya pemeliharaan selama umur pakai.</li>
    <li>Contoh acuan: Mesin A (Rp100 juta, rawat Rp5 juta/thn) lebih murah LCC-nya selama 5 tahun daripada Mesin B (Rp80 juta, rawat Rp12 juta/thn).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LCC = Harga_beli + Σ Biaya_rawat + Biaya_downtime (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan LCC agar tidak terjebak membeli komponen murah yang sering mogok.</p>
  <ul>
    <li>Gunakan relasi LCC = Harga_beli + Σ Biaya_rawat + Biaya_downtime sesuai konteks biaya siklus hidup (life cycle cost).</li>
    <li>Jalankan tahap hitung: Gunakan LCC agar tidak terjebak membeli komponen murah yang sering mogok.</li>
    <li>Uji silang hasil numerik: Mesin A (Rp100 juta, rawat Rp5 juta/thn) lebih murah LCC-nya selama 5 tahun daripada Mesin B (Rp80 juta, rawat Rp12 juta/thn).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin A (Rp100 juta, rawat Rp5 juta/thn) lebih murah LCC-nya selama 5 tahun daripada Mesin B (Rp80 juta, rawat Rp12 juta/thn).</p>
  <ul>
    <li>Hitung titik impas tahun ke berapa Mesin A menyalip penghematan Mesin B.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan nilai waktu uang (diskonto) untuk kesederhanaan.</p>

  <h4>Keterkaitan</h4>
  <p>Ringkasan keputusan perawatan disajikan di 16E.</p>

  </details>

  <details>
  <summary><h3>E. Prioritas investasi peningkatan keandalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalokasikan anggaran ke komponen paling sering gagal dengan dampak biaya tertinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas investasi peningkatan keandalan: Skor prioritas = λ_i × Biaya_downtime_i.</li>
    <li>Mengalokasikan anggaran ke komponen paling sering gagal dengan dampak biaya tertinggi.</li>
    <li>Contoh acuan: Komponen ber-λ sedang namun mematikan jalur produksi utama wajib diprioritaskan di atas komponen ringan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor prioritas = λ_i × Biaya_downtime_i (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan daftar komponen dari risiko biaya terbesar ke terkecil.</p>
  <ul>
    <li>Gunakan relasi Skor prioritas = λ_i × Biaya_downtime_i sesuai konteks prioritas investasi peningkatan keandalan.</li>
    <li>Jalankan tahap hitung: Urutkan daftar komponen dari risiko biaya terbesar ke terkecil.</li>
    <li>Uji silang hasil numerik: Komponen ber-λ sedang namun mematikan jalur produksi utama wajib diprioritaskan di atas komponen ringan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen ber-λ sedang namun mematikan jalur produksi utama wajib diprioritaskan di atas komponen ringan.</p>
  <ul>
    <li>Lanjut ke gabungan keandalan komponen pada Bab 17.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum blok diagram sistem Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan ekonomi untuk redundansi paralel di Bab 17.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan keandalan komponen</h2></summary>

<p><strong>Catatan:</strong> Diagram blok keandalan seri, paralel, seri-paralel, dan sistem redundansi k-out-of-n. Rujukan: <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>; <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>.</p>

  <details>
  <summary><h3>A. Konfigurasi seri n komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung keandalan sistem yang berhenti jika satu saja komponen gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi seri n komponen: R_seri = R_1 × R_2 × ... × R_n.</li>
    <li>Menghitung keandalan sistem yang berhenti jika satu saja komponen gagal.</li>
    <li>Contoh acuan: Tiga komponen seri (0,90; 0,95; 0,98) memberi R_seri = 0,8379.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_seri = R_1 × R_2 × ... × R_n (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk komponen eksponensial seri, jumlahkan laju gagalnya: λ_sys = Σλ_i.</p>
  <ul>
    <li>Gunakan relasi R_seri = R_1 × R_2 × ... × R_n sesuai konteks konfigurasi seri n komponen.</li>
    <li>Jalankan tahap hitung: Untuk komponen eksponensial seri, jumlahkan laju gagalnya: λ_sys = Σλ_i.</li>
    <li>Uji silang hasil numerik: Tiga komponen seri (0,90; 0,95; 0,98) memberi R_seri = 0,8379.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga komponen seri (0,90; 0,95; 0,98) memberi R_seri = 0,8379.</p>
  <ul>
    <li>Hitung R_seri untuk dua komponen identik masing-masing R=0,95.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kegagalan saling independen.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan konfigurasi paralel di 17B.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi paralel m cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan keandalan saat sistem tetap berjalan selama minimal satu cabang hidup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi paralel m cabang: R_par = 1 - Π (1 - R_i).</li>
    <li>Menghitung peningkatan keandalan saat sistem tetap berjalan selama minimal satu cabang hidup.</li>
    <li>Contoh acuan: Dua komponen paralel R=0,90 mengangkat keandalan ke 0,99 (peluang gagal turun 10× lipat).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_par = 1 - Π (1 - R_i) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan peluang gagal seluruh cabang lalu kurangkan dari 1.</p>
  <ul>
    <li>Gunakan relasi R_par = 1 - Π (1 - R_i) sesuai konteks konfigurasi paralel m cabang.</li>
    <li>Jalankan tahap hitung: Kalikan peluang gagal seluruh cabang lalu kurangkan dari 1.</li>
    <li>Uji silang hasil numerik: Dua komponen paralel R=0,90 mengangkat keandalan ke 0,99 (peluang gagal turun 10× lipat).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua komponen paralel R=0,90 mengangkat keandalan ke 0,99 (peluang gagal turun 10× lipat).</p>
  <ul>
    <li>Hitung R_par untuk tiga komponen identik R=0,90.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi redundansi aktif penuh (active parallel).</p>

  <h4>Keterkaitan</h4>
  <p>Gabungan keduanya dibahas di subbab 17C.</p>

  </details>

  <details>
  <summary><h3>C. Reduksi blok seri-paralel campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan jaringan campuran tahap demi tahap dari subsistem terdalam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi blok seri-paralel campuran: Reduksi blok paralel → hitung seri total.</li>
    <li>Menyederhanakan jaringan campuran tahap demi tahap dari subsistem terdalam.</li>
    <li>Contoh acuan: Subsistem paralel (0,90 &amp; 0,90 → 0,99) yang disambung seri dengan kontrol (0,95) memberi R = 0,9405.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi blok paralel → hitung seri total (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti tiap kelompok paralel dengan satu blok ekuivalen sebelum mengalikan seri.</p>
  <ul>
    <li>Gunakan relasi Reduksi blok paralel → hitung seri total sesuai konteks reduksi blok seri-paralel campuran.</li>
    <li>Jalankan tahap hitung: Ganti tiap kelompok paralel dengan satu blok ekuivalen sebelum mengalikan seri.</li>
    <li>Uji silang hasil numerik: Subsistem paralel (0,90 &amp; 0,90 → 0,99) yang disambung seri dengan kontrol (0,95) memberi R = 0,9405.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Subsistem paralel (0,90 &amp; 0,90 → 0,99) yang disambung seri dengan kontrol (0,95) memberi R = 0,9405.</p>
  <ul>
    <li>Bandingkan dengan konfigurasi kebalikannya (dua jalur seri diparalelkan).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup topologi seri-paralel murni.</p>

  <h4>Keterkaitan</h4>
  <p>Model k-out-of-n diulas di 17D.</p>

  </details>

  <details>
  <summary><h3>D. Sistem redundansi k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang minimal k dari n unit identik bekerja menggunakan distribusi binomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem redundansi k-out-of-n: R_{k/n} = Σ_{j=k}^n C(n,j) R^j (1-R)^{n-j}.</li>
    <li>Menghitung peluang minimal k dari n unit identik bekerja menggunakan distribusi binomial.</li>
    <li>Contoh acuan: Sistem 2-out-of-3 dengan R=0,90 memberi keandalan 3(0,81)(0,10) + 0,729 = 0,972.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_{k/n} = Σ_{j=k}^n C(n,j) R^j (1-R)^{n-j} (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan suku binomial dari j = k sampai n.</p>
  <ul>
    <li>Gunakan relasi R_{k/n} = Σ_{j=k}^n C(n,j) R^j (1-R)^{n-j} sesuai konteks sistem redundansi k-out-of-n.</li>
    <li>Jalankan tahap hitung: Jumlahkan suku binomial dari j = k sampai n.</li>
    <li>Uji silang hasil numerik: Sistem 2-out-of-3 dengan R=0,90 memberi keandalan 3(0,81)(0,10) + 0,729 = 0,972.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem 2-out-of-3 dengan R=0,90 memberi keandalan 3(0,81)(0,10) + 0,729 = 0,972.</p>
  <ul>
    <li>Hitung R untuk sistem 2-out-of-3 bila R tiap unit turun ke 0,80.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh n unit identik dan independen.</p>

  <h4>Keterkaitan</h4>
  <p>Ringkasan batas menuju sistem lanjut di 17E.</p>

  </details>

  <details>
  <summary><h3>E. Batas menuju keandalan sistem kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menandai peralihan dari analisis komponen menuju fault tree dan sistem jaringan penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas menuju keandalan sistem kompleks: Komponen (B13) → Sistem &amp; Jaringan Lanjutan.</li>
    <li>Menandai peralihan dari analisis komponen menuju fault tree dan sistem jaringan penuh.</li>
    <li>Contoh acuan: Dua pompa paralel yang memakai satu sumber listrik sama tetap rentan padam serentak saat listrik mati.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen (B13) → Sistem &amp; Jaringan Lanjutan (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat asumsi independensi yang sering dilanggar oleh common-cause failure.</p>
  <ul>
    <li>Gunakan relasi Komponen (B13) → Sistem &amp; Jaringan Lanjutan sesuai konteks batas menuju keandalan sistem kompleks.</li>
    <li>Jalankan tahap hitung: Catat asumsi independensi yang sering dilanggar oleh common-cause failure.</li>
    <li>Uji silang hasil numerik: Dua pompa paralel yang memakai satu sumber listrik sama tetap rentan padam serentak saat listrik mati.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa paralel yang memakai satu sumber listrik sama tetap rentan padam serentak saat listrik mati.</p>
  <ul>
    <li>Lanjut ke kajian kasus pompa air pabrik di Bab 18.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terpadu Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada dua pompa air paralel di Bab 18.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pompa air pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memadukan uji hidup, model eksponensial, redundansi paralel, dan evaluasi biaya perawatan satu sistem pompa pabrik. Rujukan: <a href="https://www.itl.nist.gov/div898/handbook/apr/apr.htm">NIST/SEMATECH (2022)</a>; <a href="https://www.waveland.com/browse.php?t=392">Ebeling (2019)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi operasional dan data lapangan pompa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan misi operasi 500 jam dan data gagal historis pompa tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi operasional dan data lapangan pompa: λ = 0,0004/jam; misi t = 500 jam.</li>
    <li>Mendokumentasikan misi operasi 500 jam dan data gagal historis pompa tunggal.</li>
    <li>Contoh acuan: Satu pompa tunggal memiliki MTTF = 2.500 jam dan R(500) = e^{-0,20} = 0,8187 (belum memenuhi target 95%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ = 0,0004/jam; misi t = 500 jam (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan target minimum keandalan sistem pabrik sebesar 95%.</p>
  <ul>
    <li>Gunakan relasi λ = 0,0004/jam; misi t = 500 jam sesuai konteks spesifikasi operasional dan data lapangan pompa.</li>
    <li>Jalankan tahap hitung: Tetapkan target minimum keandalan sistem pabrik sebesar 95%.</li>
    <li>Uji silang hasil numerik: Satu pompa tunggal memiliki MTTF = 2.500 jam dan R(500) = e^{-0,20} = 0,8187 (belum memenuhi target 95%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu pompa tunggal memiliki MTTF = 2.500 jam dan R(500) = e^{-0,20} = 0,8187 (belum memenuhi target 95%).</p>
  <ul>
    <li>Hitung peluang gagal satu pompa tunggal selama misi 500 jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan laju gagal konstan pada fase operasi stabil.</p>

  <h4>Keterkaitan</h4>
  <p>Data ini memicu usulan penambahan pompa cadangan di 18B.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi penambahan pompa cadangan paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lonjakan keandalan sistem bila dua pompa identik dipasang paralel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi penambahan pompa cadangan paralel: R_sys = 1 - [1 - R_pump(500)]^2.</li>
    <li>Menghitung lonjakan keandalan sistem bila dua pompa identik dipasang paralel.</li>
    <li>Contoh acuan: Dengan dua pompa paralel, R_sys = 1 - (1 - 0,8187)^2 = 0,9671 (96,71%) — melampaui target 95%!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_sys = 1 - [1 - R_pump(500)]^2 (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah sistem paralel berhasil melampaui target pabrik 95%.</p>
  <ul>
    <li>Gunakan relasi R_sys = 1 - [1 - R_pump(500)]^2 sesuai konteks evaluasi penambahan pompa cadangan paralel.</li>
    <li>Jalankan tahap hitung: Uji apakah sistem paralel berhasil melampaui target pabrik 95%.</li>
    <li>Uji silang hasil numerik: Dengan dua pompa paralel, R_sys = 1 - (1 - 0,8187)^2 = 0,9671 (96,71%) — melampaui target 95%!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan dua pompa paralel, R_sys = 1 - (1 - 0,8187)^2 = 0,9671 (96,71%) — melampaui target 95%!</p>
  <ul>
    <li>Hitung R_sys bila misi diperpanjang menjadi 1.000 jam.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kedua pompa memiliki pasokan listrik terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengevaluasi ketersediaan sistem dan downtime di 18C.</p>

  </details>

  <details>
  <summary><h3>C. Analisis ketersediaan dan waktu perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung availability satu pompa apabila rata-rata perbaikan MTTR = 25 jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis ketersediaan dan waktu perbaikan: A_pump = 2.500 / (2.500 + 25).</li>
    <li>Menghitung availability satu pompa apabila rata-rata perbaikan MTTR = 25 jam.</li>
    <li>Contoh acuan: Pompa tunggal mencatat A = 99,01%, sedangkan dua pompa paralel menekan waktu henti total secara drastis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_pump = 2.500 / (2.500 + 25) (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketersediaan pompa tunggal terhadap sistem paralel.</p>
  <ul>
    <li>Gunakan relasi A_pump = 2.500 / (2.500 + 25) sesuai konteks analisis ketersediaan dan waktu perbaikan.</li>
    <li>Jalankan tahap hitung: Bandingkan ketersediaan pompa tunggal terhadap sistem paralel.</li>
    <li>Uji silang hasil numerik: Pompa tunggal mencatat A = 99,01%, sedangkan dua pompa paralel menekan waktu henti total secara drastis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa tunggal mencatat A = 99,01%, sedangkan dua pompa paralel menekan waktu henti total secara drastis.</p>
  <ul>
    <li>Hitung perkiraan jam henti pompa tunggal per tahun (8.760 jam).</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan waktu tunggu suku cadang segel pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis biaya manfaat pompa kedua dilakukan di 18D.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi ekonomi pompa cadangan vs downtime</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya pembelian pompa kedua terhadap kerugian produksi akibat pabrik berhenti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi ekonomi pompa cadangan vs downtime: Layak jika PV(hemat downtime) &gt; Harga pompa ke-2.</li>
    <li>Membandingkan biaya pembelian pompa kedua terhadap kerugian produksi akibat pabrik berhenti.</li>
    <li>Contoh acuan: Jika satu kali pabrik berhenti merugikan Rp100 juta, pemangkasan risiko gagal 14,8% dalam satu siklus sangat bernilai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Layak jika PV(hemat downtime) di atas  Harga pompa ke-2 (NIST/SEMATECH, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pengurangan ekspektasi kegagalan sistem dari 18,1% menjadi 3,3%.</p>
  <ul>
    <li>Gunakan relasi Layak jika PV(hemat downtime) &gt; Harga pompa ke-2 sesuai konteks evaluasi ekonomi pompa cadangan vs downtime.</li>
    <li>Jalankan tahap hitung: Catat pengurangan ekspektasi kegagalan sistem dari 18,1% menjadi 3,3%.</li>
    <li>Uji silang hasil numerik: Jika satu kali pabrik berhenti merugikan Rp100 juta, pemangkasan risiko gagal 14,8% dalam satu siklus sangat bernilai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu kali pabrik berhenti merugikan Rp100 juta, pemangkasan risiko gagal 14,8% dalam satu siklus sangat bernilai.</p>
  <ul>
    <li>Sebutkan satu risiko penyebab gagal bersama (common-cause) yang tetap harus dicegah.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi dilakukan secara kasar satu periode misi.</p>

  <h4>Keterkaitan</h4>
  <p>Kesimpulan terpadu dirangkum di subbab penutup 18E.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi akhir dan penutup Buku 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesis hasil keandalan, availability, dan kelayakan biaya menjadi keputusan teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi akhir dan penutup Buku 13: Rekomendasi: Terapkan 2 pompa paralel + audit listrik.</li>
    <li>Menyintesis hasil keandalan, availability, dan kelayakan biaya menjadi keputusan teknik.</li>
    <li>Contoh acuan: Penambahan pompa kedua mengangkat keandalan misi 500 jam dari 81,87% ke 96,71% sekaligus memenuhi standar keselamatan pabrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi: Terapkan 2 pompa paralel + audit listrik (Ebeling, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkum disiplin pengumpulan data hidup dan pemantauan tren laju gagal.</p>
  <ul>
    <li>Gunakan relasi Rekomendasi: Terapkan 2 pompa paralel + audit listrik sesuai konteks rekomendasi akhir dan penutup buku 13.</li>
    <li>Jalankan tahap hitung: Rangkum disiplin pengumpulan data hidup dan pemantauan tren laju gagal.</li>
    <li>Uji silang hasil numerik: Penambahan pompa kedua mengangkat keandalan misi 500 jam dari 81,87% ke 96,71% sekaligus memenuhi standar keselamatan pabrik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan pompa kedua mengangkat keandalan misi 500 jam dari 81,87% ke 96,71% sekaligus memenuhi standar keselamatan pabrik.</p>
  <ul>
    <li>Tutup Buku 13 dan bersiap beralih ke Buku 14 pada cabang 02.</li>
    <li>Catat perubahan hasil apabila waktu misi t digandakan menjadi dua kali lipat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian materi Buku 13 (Model Keandalan Komponen).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan langsung untuk Buku 14 di cabang Model Pertumbuhan, Populasi, dan Perubahan.</p>

  </details>

</details>
