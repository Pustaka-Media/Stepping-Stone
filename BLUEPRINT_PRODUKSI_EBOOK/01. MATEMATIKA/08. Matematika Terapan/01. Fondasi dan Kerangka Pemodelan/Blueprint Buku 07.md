<h1>Validasi Model, Ketepatan, dan Iterasi Perbaikan</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Buku 07 membahas validasi hasil model terhadap pengamatan beserta ukuran ketepatan, analisis kepekaan, tabel uji validasi, dan iterasi perbaikan; klasifikasi jenis model menjadi milik Buku 01, sedangkan studi kasus pemodelan lintas bidang menjadi milik Buku 08.</p>

<p><strong>Pustaka Rujukan Utama:</strong> Giordano, Fox, & Horton (2014); Meerschaert (2013); Dym (2004); Albright & Fox (2019).</p>

<details>
<summary><h2>Bab 1: Gagasan validasi</h2></summary>

<p><strong>Catatan:</strong> Membuka prinsip bahwa setiap model matematika adalah penyederhanaan realitas yang wajib diuji secara sistematis sebelum dipercaya untuk mengambil keputusan.</p>

  <details>
  <summary><h3>A. Model harus diuji bukan dipercaya</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 1.A membahas 'model harus diuji bukan dipercaya' secara praktis dalam rangkaian Bab 1: Gagasan validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan epistemologis mengapa model yang konsisten secara aljabar tetap dapat menghasilkan prediksi yang salah di dunia nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan verifikasi internal (kode/aljabar benar) dan validasi eksternal (sesuai pengamatan).</li>
    <li>Keterbatasan asumsi penyederhanaan seperti linearitas, keseragaman, dan bebas hambatan.</li>
    <li>Bahaya ekstrapolasi di luar rentang data tempat model dibangun.</li>
    <li>Siklus iteratif: bangun, uji, diagnosis galat, perbaiki, lalu uji ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi model adalah proses pengujian apakah keluaran model cukup akurat dan wajar untuk tujuan penggunaannya dibandingkan data pengamatan independen (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat prediksi pada titik uji ke-k didefinisikan sebagai e_k = y_pred,k - y_obs,k. Jika e_k sistematis satu tanda (bias != 0), maka terdapat struktur fisik yang belum tertangkap oleh model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model waktu tempuh M1: t = 6 + 1,6*d (menit, d dalam km). Pada data latih (5-25 km), galat mutlak rata-rata hanya 0,50 menit. Namun, ketika dipakai tanpa uji pada rute lebih padat (12-35 km), galat rata-rata melonjak menjadi 3,67 menit dengan bias -3,67 menit. Latihan terarah (Bab 1.A): terapkan perhitungan 'model harus diuji bukan dipercaya' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 1, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 1.A berhenti pada aspek 'model harus diuji bukan dipercaya'; konsep pendahulunya berada di formulasi dasar model pada Buku 01 hingga Buku 06, sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 1.B (Contoh kasus).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan tahap pencocokan parameter pada Buku 06 menuju pengujian kelayakan pakai.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai R^2 tinggi pada data latih sudah cukup membuktikan model siap dipakai di lapangan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 1.B membahas 'contoh kasus' secara praktis dalam rangkaian Bab 1: Gagasan validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan skenario uji validasi pertama menggunakan dataset waktu tempuh angkutan kota sebagai contoh kanonik buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan model dasar M1 beserta asumsi kondisi lalu lintas stabil.</li>
    <li>Menyusun pasangan pengamatan jarak d dan waktu aktual t.</li>
    <li>Menghitung selisih prediksi vs pengamatan di setiap titik.</li>
    <li>Menandai titik dengan galat terbesar sebagai petunjuk awal kekurangan model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus uji kanonik menyediakan satu rujukan angka bersama agar setiap teknik validasi di Bab 2 sampai Bab 10 dapat dibandingkan secara langsung (Meerschaert, 2013; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel uji minimum memuat lima kolom: d (km), y_obs (menit), y_pred (menit), e = y_pred - y_obs, dan |e|/y_obs (untuk y_obs != 0) (%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rute d = 35 km, M1 memprediksi 6 + 1,6(35) = 62,00 menit, sedangkan waktu aktual adalah 70,00 menit (galat -8,00 menit atau 11,43%). Latihan terarah (Bab 1.B): terapkan perhitungan 'contoh kasus' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 1, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 1.B berhenti pada aspek 'contoh kasus'; konsep pendahulunya berada di subbab Bab 1.A (Model harus diuji bukan dipercaya), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 1.C (Memeriksa hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Data d_train dan d_test ini dipakai kembali secara konsisten pada Bab 2, Bab 8, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat galat tanpa tanda positif/negatif sehingga bias sistematis tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 1.C membahas 'memeriksa hasil' secara praktis dalam rangkaian Bab 1: Gagasan validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keluaran uji dasar dengan empat metrik ringkas: MAE, RMSE, MAPE, dan bias.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung MAE untuk melihat besar penyimpangan rata-rata tanpa pengaruh tanda.</li>
    <li>Menghitung RMSE untuk memberi bobot lebih besar pada galat ekstrem.</li>
    <li>Menghitung MAPE untuk menilai galat relatif dalam persen.</li>
    <li>Menghitung bias rata-rata untuk mendeteksi prediksi yang terlalu rendah atau terlalu tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik agregat merangkum kinerja model pada banyak pengamatan menjadi beberapa angka yang mudah dibandingkan antar versi model (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>MAE = (1/m)*sum|e_k|; RMSE = sqrt((1/m)*sum(e_k^2)); MAPE = (1/m)*sum|e_k/y_obs,k| (untuk y_obs,k != 0); Bias = (1/m)*sum(e_k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk M1 pada data uji: MAE = 3,67 mnt, RMSE = 4,61 mnt, MAPE = 6,70%, dan Bias = -3,67 mnt. Perbedaan RMSE &gt; MAE menandakan adanya satu titik dengan galat jauh lebih besar. Latihan terarah (Bab 1.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa hasil' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 1.C berhenti pada aspek 'memeriksa hasil'; konsep pendahulunya berada di subbab Bab 1.B (Contoh kasus), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 1.D (Menyimpulkan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani penilaian teknis menuju ambang kelayakan pemakai di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan MAPE ketika ada pengamatan y_obs = 0 sehingga terjadi pembagian dengan nol.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 1.D membahas 'menyimpulkan' secara praktis dalam rangkaian Bab 1: Gagasan validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan putusan awal validasi dalam tiga kategori operasional: lulus, lulus bersyarat, atau tolak untuk revisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai apakah bias dan galat maksimum memenuhi kebutuhan praktis.</li>
    <li>Menyimpulkan domain jarak atau kondisi di mana model masih aman digunakan.</li>
    <li>Menetapkan apakah model cukup direvisi parameternya atau perlu diubah strukturnya.</li>
    <li>Menulis satu kalimat kesimpulan tegas tanpa kalimat mengambang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Putusan validasi adalah jembatan antara angka evaluasi dan keputusan apakah model boleh dipakai, dibatasi, atau diperbaiki (Dym, 2004; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria umum: Lulus jika semua uji satuan/kewajaran lolos dan MAE/galat maks di bawah ambang; Tolak/Revisi jika terdapat bias sistematis atau pelanggaran batas fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Putusan untuk M1: Ditolak untuk rute di atas 25 km karena galat mencapai 8,00 menit dan seluruh titik uji menunjukkan bias negatif (-3,67 menit). Lulus terbatas untuk rute pendek 5-20 km. Latihan terarah (Bab 1.D): terapkan perhitungan 'menyimpulkan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 1, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 1.D berhenti pada aspek 'menyimpulkan'; konsep pendahulunya berada di subbab Bab 1.C (Memeriksa hasil), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 1.E (Latihan menguji model).</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas menjadi kerangka keputusan pemakaian penuh di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan model 'cukup bagus' tanpa menyebut batas domain berlakunya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji model</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 1.E membahas 'latihan menguji model' secara praktis dalam rangkaian Bab 1: Gagasan validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih evaluasi cepat model garis lurus sederhana terhadap tiga titik pengamatan baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung prediksi model untuk setiap masukan uji.</li>
    <li>Menghitung selisih e_k, |e_k|, dan bias rata-rata.</li>
    <li>Menentukan apakah galat bersifat acak atau berpola.</li>
    <li>Menuliskan saran perbaikan satu kalimat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini menanamkan kebiasaan menguji setiap rumus baru sebelum menggunakannya untuk prediksi lanjutan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model uji y = 2*x + 5 pada titik (4, 14), (8, 22), (12, 33).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prediksi berturut-turut: 13, 21, 29. Galat e_k: -1, -1, -4. MAE = 2,00 dan Bias = -2,00. Pola seluruh galat negatif mengindikasikan kemiringan atau konstanta terlalu kecil. Latihan terarah (Bab 1.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'latihan menguji model' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 1.E berhenti pada aspek 'latihan menguji model'; konsep pendahulunya berada di subbab Bab 1.D (Menyimpulkan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 1.F (Memeriksa ketepatan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pemanasan menuju bank soal validasi data baru di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan galat -4 pada x = 12 hanyalah kebetulan tanpa mengecek apakah suku non-linear mulai bekerja.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 1.F membahas 'memeriksa ketepatan' secara praktis dalam rangkaian Bab 1: Gagasan validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan bahwa perbaikan rumus tidak sekadar menghafal titik lama melainkan benar-benar mengecilkan galat di luar sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan galat latih vs galat uji secara berdampingan.</li>
    <li>Mewaspadai rasio RMSE_uji / RMSE_latih yang melonjak tajam.</li>
    <li>Mengecek tanda bias setelah perbaikan parameter.</li>
    <li>Mencatat batas toleransi yang masih dapat diterima pengguna.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan luar sampel (out-of-sample accuracy) adalah bukti utama bahwa model menangkap hubungan nyata, bukan kebetulan sampel (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio degradasi rho = RMSE_uji / RMSE_latih. Jika rho &gt; 2,0, selidiki kemungkinan overfitting atau pergeseran rezim data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M1: RMSE_latih = 0,67 mnt dan RMSE_uji = 4,61 mnt, sehingga rho = 6,88 (sinyal kuat perlunya uji data baru dan revisi struktur). Latihan terarah (Bab 1.F): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa ketepatan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 1.F berhenti pada aspek 'memeriksa ketepatan'; konsep pendahulunya berada di subbab Bab 1.E (Latihan menguji model), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 2 (Validasi dengan data baru).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep rasio degradasi ini dibahas langsung dalam pemisahan data di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai ketepatan hanya dari RMSE data latih sehingga lonjakan galat di data baru tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Validasi dengan data baru</h2></summary>

<p><strong>Catatan:</strong> Membahas prinsip pemisahan data latih dan uji (hold-out validation) untuk mencegah ilusi ketepatan akibat overfitting.</p>

  <details>
  <summary><h3>A. Memisahkan data latih dan uji</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 2.A membahas 'memisahkan data latih dan uji' secara praktis dalam rangkaian Bab 2: Validasi dengan data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembagian dataset menjadi bagian pelatihan (training) dan pengujian (testing) yang bebas kebocoran informasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proporsi umum 70/30 atau 80/20 untuk data berukuran kecil hingga menengah.</li>
    <li>Pemisahan kronologis untuk data deret waktu (uji pada periode paling baru).</li>
    <li>Larangan menggunakan data uji saat menyetel parameter model.</li>
    <li>Stratifikasi bila data mencakup beberapa rezim atau kategori berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi data baru (hold-out validation) memisahkan pengamatan menjadi himpunan kalibrasi parameter dan himpunan evaluasi independen (Meerschaert, 2013; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan irisan D_latih cap D_uji = himpunan kosong dan setiap statistik normalisasi dihitung hanya dari D_latih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus waktu tempuh, 5 titik (5-25 km) dipakai membangun M1, sementara 4 titik baru (12, 18, 28, 35 km) disimpan khusus sebagai data uji yang tidak disentuh saat menentukan konstanta 6 dan 1,6. Latihan terarah (Bab 2.A): terapkan perhitungan 'memisahkan data latih dan uji' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 2, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 2.A berhenti pada aspek 'memisahkan data latih dan uji'; konsep pendahulunya berada di Bab 1 (Gagasan validasi), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 2.B (Contoh kasus).</p>

  <h4>Keterkaitan</h4>
  <p>Teknik validasi silang (k-fold) dasar sudah diperkenalkan di Buku 06; di sini fokusnya adalah protokol uji independen.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pemisahan acak pada data deret waktu sehingga masa depan ikut melatih prediksi masa lalu.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 2.B membahas 'contoh kasus' secara praktis dalam rangkaian Bab 2: Validasi dengan data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kinerja model M1 dan model M2 pada dataset uji baru yang mencakup jarak lebih panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung prediksi M1 dan M2 pada keempat titik uji baru.</li>
    <li>Menyusun tabel perbandingan galat per titik.</li>
    <li>Menghitung MAE, RMSE, MAPE, dan Bias untuk kedua model.</li>
    <li>Menentukan model mana yang lebih unggul secara objektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan dua kandidat model pada data uji identik mengungkap apakah penambahan kompleksitas benar-benar meningkatkan kemampuan generalisasi (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M2 menambahkan suku kuadratik kemacetan: t = 6 + 1,5*d + 0,009*d^2. Evaluasi dilakukan pada himpunan uji yang persis sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data uji: M1 memberi MAE = 3,67 mnt dan RMSE = 4,61 mnt; M2 menurunkan MAE menjadi 0,45 mnt dan RMSE menjadi 0,52 mnt (penurunan RMSE sekitar 88,8%). Latihan terarah (Bab 2.B): terapkan perhitungan 'contoh kasus' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 2, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 2.B berhenti pada aspek 'contoh kasus'; konsep pendahulunya berada di subbab Bab 2.A (Memisahkan data latih dan uji), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 2.C (Memeriksa hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil perbandingan ini mendasari langkah iterasi perbaikan dua putaran di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan MAE M1 pada data uji dengan MAE M2 pada data latih.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 2.C membahas 'memeriksa hasil' secara praktis dalam rangkaian Bab 2: Validasi dengan data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi stabilitas galat di seluruh rentang nilai masukan data uji untuk mendeteksi kegagalan lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa apakah galat terbesar terkonsentrasi pada rentang tertentu.</li>
    <li>Menguji ada tidaknya pola residu berbentuk U atau melengkung.</li>
    <li>Memastikan tidak ada satu titik pun yang mengalami galat tak wajar.</li>
    <li>Memeriksa apakah tanda bias sudah mendekati nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat rata-rata yang kecil dapat menyembunyikan kegagalan besar pada satu segmen input apabila tidak diperiksa per titik (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek max_k |e_k| dan bandingkan dengan MAE; bila max|e_k| &gt; 2,5 * MAE, periksa titik tersebut sebagai kandidat outlier atau batas domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M2 data uji, galat maksimum adalah 0,70 mnt dan bias hanya -0,43 mnt. Rasio max|e|/MAE = 1,55, menunjukkan galat merata dan sehat. Latihan terarah (Bab 2.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa hasil' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 2.C berhenti pada aspek 'memeriksa hasil'; konsep pendahulunya berada di subbab Bab 2.B (Contoh kasus), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 2.D (Menyimpulkan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengisian kolom putusan pada tabel uji validasi Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan MAE tanpa menyebutkan besar galat terburuk di data uji.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 2.D membahas 'menyimpulkan' secara praktis dalam rangkaian Bab 2: Validasi dengan data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kesimpulan kelayakan generalisasi model berdasarkan bukti data baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model layak dipakai jika kinerja data uji tetap di bawah ambang batas.</li>
    <li>Jika model kompleks hanya menang tipis di data uji, pilih model yang lebih sederhana (prinsip parsimoni).</li>
    <li>Catat rentang jarak/waktu tempat data uji dikumpulkan sebagai batas klaim.</li>
    <li>Jadwalkan pengumpulan data uji baru secara berkala bila sistem berubah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip parsimoni (Occam's razor) memilih model paling sederhana yang mampu mencapai ketepatan yang dibutuhkan pada data baru (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan parameter baru hanya jika penurunan RMSE_uji signifikan relatif terhadap variabilitas pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena M2 hanya menambah 1 parameter namun memangkas RMSE_uji dari 4,61 menjadi 0,52 menit, penambahan suku kuadratik terbukti dibenarkan secara empiris. Latihan terarah (Bab 2.D): terapkan perhitungan 'menyimpulkan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 2, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 2.D berhenti pada aspek 'menyimpulkan'; konsep pendahulunya berada di subbab Bab 2.C (Memeriksa hasil), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 2.E (Memeriksa ketepatan).</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip parsimoni ini diuji kembali dalam kasus perbandingan model di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan polinomial derajat tinggi hanya karena galat data latihnya mendekati nol.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa ketepatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 2.E membahas 'memeriksa ketepatan' secara praktis dalam rangkaian Bab 2: Validasi dengan data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji sensitivitas kesimpulan validasi terhadap perubahan pemilihan titik uji pada dataset kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami variabilitas skor akibat sedikitnya sampel uji.</li>
    <li>Menghindari penarikan kesimpulan besar dari 1-2 titik saja.</li>
    <li>Melaporkan rentang galat minimum dan maksimum di samping rata-rata.</li>
    <li>Menyarankan pengumpulan tambahan data bila rentang ketidakpastian terlalu lebar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dataset kecil, satu pengamatan ekstrem dapat menggeser nilai MAE atau RMSE secara drastis (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan MAE penuh dengan MAE tanpa satu titik ekstrem (trimmed check) untuk mengetahui apakah skor didominasi satu pengamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M1 data uji, menghapus titik d = 35 km (galat 8,00 mnt) menurunkan MAE dari 3,67 menjadi 2,23 menit; hal ini membuktikan bahwa titik jarak jauh sangat menentukan kesimpulan. Latihan terarah (Bab 2.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa ketepatan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 2.E berhenti pada aspek 'memeriksa ketepatan'; konsep pendahulunya berada di subbab Bab 2.D (Menyimpulkan), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 3 (Validasi dengan kewajaran).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kewaspadaan sebelum memasuki uji kewajaran dan kasus ekstrem di Bab 3 sampai Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fakta bahwa sampel uji kecil sehingga terlalu percaya diri pada ketepatan dua angka di belakang koma.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Validasi dengan kewajaran</h2></summary>

<p><strong>Catatan:</strong> Menggunakan logika fisik, tanda matematis, dan keterbatasan nyata untuk menyaring model yang melanggar akal sehat sebelum uji statistik lanjut.</p>

  <details>
  <summary><h3>A. Tanda hasil masuk akal</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 3.A membahas 'tanda hasil masuk akal' secara praktis dalam rangkaian Bab 3: Validasi dengan kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah tanda (positif/negatif) dan arah perubahan keluaran model sesuai dengan hukum sebab-akibat sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kemonotonan: jarak bertambah tidak boleh membuat waktu tempuh berkurang.</li>
    <li>Uji tanda koefisien terhadap mekanisme fisik atau ekonomi.</li>
    <li>Uji simetri atau batas konservasi (jumlah bagian = keseluruhan).</li>
    <li>Identifikasi anomali arah yang muncul akibat overfitting.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kewajaran tanda (sign & monotonicity check) memeriksa apakah turunan parsial model memiliki arah yang konsisten dengan pengetahuan domain (Dym, 2004; Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk model waktu tempuh t(d), syarat kewajaran fisik adalah t(d) &gt; 0 dan dt/dd &gt; 0 pada seluruh domain d &ge; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M2: dt/dd = 1,5 + 0,018*d. Untuk semua d &ge; 0, turunannya selalu bernilai positif (&ge; 1,5 menit/km), sehingga penambahan jarak selalu menambah waktu tempuh secara masuk akal. Latihan terarah (Bab 3.A): terapkan perhitungan 'tanda hasil masuk akal' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 3, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 3.A berhenti pada aspek 'tanda hasil masuk akal'; konsep pendahulunya berada di Bab 2 (Validasi dengan data baru), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 3.B (Contoh hasil negatif).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemeriksaan empiris Bab 2 dengan saringan logika struktural.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima model regresi polinomial dengan koefisien negatif yang memprediksi jarak makin jauh waktu makin cepat.</p>

  </details>

  <details>
  <summary><h3>B. Contoh hasil negatif</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 3.B membahas 'contoh hasil negatif' secara praktis dalam rangkaian Bab 3: Validasi dengan kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi dan mendiagnosis kasus di mana model matematika menghasilkan nilai negatif yang mustahil secara fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali besaran non-negatif: populasi, jarak, waktu, konsentrasi, harga.</li>
    <li>Menemukan titik nol (x_0) tempat model linear berubah tanda menjadi negatif.</li>
    <li>Menjelaskan penyebab umum: konstanta potong (intersep) negatif atau laju penurunan berlebih.</li>
    <li>Merancang perbaikan berupa pembatasan domain atau transformasi fungsi eksponensial/logistik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran negatif pada besaran yang secara fisik tidak mungkin negatif adalah bukti langsung pelanggaran domain model (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk model linear y = a + b*x dengan b &lt; 0, batas aman non-negatifnya adalah x &le; -a/b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model pendinginan/penyusutan suhu linear memprediksi T(t) = 80 - 6*t (derajat C), maka pada t = 15 menit diperoleh T = -10 C pada ruang bersuhu 25 C. Model linear wajib diganti model peluruhan eksponensial yang asimtotik ke suhu ruang. Latihan terarah (Bab 3.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'contoh hasil negatif' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 3.B berhenti pada aspek 'contoh hasil negatif'; konsep pendahulunya berada di subbab Bab 3.A (Tanda hasil masuk akal), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 3.C (Memeriksa hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan analisis kasus ekstrem di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka negatif sekadar 'nol' tanpa menyadari bahwa laju perubahan modelnya juga ikut keliru.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 3.C membahas 'memeriksa hasil' secara praktis dalam rangkaian Bab 3: Validasi dengan kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kewajaran orde besaran (order of magnitude) menggunakan taksiran cepat Fermi dan batas teoritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membulatkan parameter ke satu angka penting untuk hitungan mental cepat.</li>
    <li>Membandingkan keluaran model dengan nilai acuan historis atau standar industri.</li>
    <li>Mendeteksi salah koma atau salah skala ribuan/jutaan dalam hitungan detik.</li>
    <li>Mencatat batas atas/bawah fisik yang tidak boleh dilewati.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan orde besaran memvalidasi bahwa keluaran berada dalam rentang realistis fenomena yang dimodelkan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rute kota dengan kecepatan rata-rata 30-45 km/jam (1,33-2,0 menit/km), waktu tempuh wajar untuk 20 km berkisar 27-40 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M1 memprediksi 6 + 1,6(20) = 38 menit (masuk rentang wajar). Bila sebuah kesalahan rumus memberi hasil 3,8 menit atau 380 menit, uji orde besaran langsung menolaknya. Latihan terarah (Bab 3.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa hasil' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 3.C berhenti pada aspek 'memeriksa hasil'; konsep pendahulunya berada di subbab Bab 3.B (Contoh hasil negatif), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 3.D (Menyimpulkan).</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan uji taksiran kelayakan model di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai keluaran komputer tanpa membandingkannya dengan kecepatan atau skala nyata lapangan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 3.D membahas 'menyimpulkan' secara praktis dalam rangkaian Bab 3: Validasi dengan kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan catatan batas aman (validity envelope) berdasarkan hasil uji kewajaran tanda dan orde besaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan rentang masukan aman [x_min, x_max].</li>
    <li>Mencantumkan syarat lingkungan saat asumsi model berlaku.</li>
    <li>Menandai kondisi pemicu yang mewajibkan pengguna berhenti memakai model.</li>
    <li>Menuliskan catatan ini berdampingan dengan rumus utama model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Amplop validitas (validity envelope) mencegah pemakai di kemudian hari menerapkan model pada situasi yang melanggar asumsi awalnya (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format pernyataan: Model valid untuk [rentang x], [satuan], dengan asumsi [daftar kondisi].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Amplop validitas M2: berlaku untuk jarak d dalam [0, 40] km pada kondisi lalu lintas perkotaan normal tanpa penutupan jalan total. Latihan terarah (Bab 3.D): terapkan perhitungan 'menyimpulkan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 3, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 3.D berhenti pada aspek 'menyimpulkan'; konsep pendahulunya berada di subbab Bab 3.C (Memeriksa hasil), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 3.E (Mencatat hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian wajib laporan akhir pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan rumus tanpa menyatakan rentang masukan tempat rumus tersebut wajar.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 3.E membahas 'mencatat hasil' secara praktis dalam rangkaian Bab 3: Validasi dengan kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa kewajaran ringkas sebagai lampiran standar setiap verifikasi model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris uji tanda keluaran dan arah turunan.</li>
    <li>Baris uji non-negatif dan batas atas fisik.</li>
    <li>Baris uji orde besaran (Fermi).</li>
    <li>Kolom status (Lolos/Gagal) dan catatan tindak lanjut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa kewajaran mengubah intuisi seorang pemodel berpengalaman menjadi prosedur yang dapat diulang siapa saja (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap baris daftar periksa harus memiliki bukti angka uji konkret, bukan sekadar tanda centang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: Uji kemonotonan M2 | d: 10->30 km | t: 21,9->59,1 mnt | Naik wajar | LOLOS. Latihan terarah (Bab 3.E): terapkan perhitungan 'mencatat hasil' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 3, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 3.E berhenti pada aspek 'mencatat hasil'; konsep pendahulunya berada di subbab Bab 3.D (Menyimpulkan), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 4 (Validasi satuan dan dimensi).</p>

  <h4>Keterkaitan</h4>
  <p>Dipadukan ke dalam format Tabel Uji Validasi di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'semua wajar' tanpa mencantumkan satu pun contoh nilai uji.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Validasi satuan dan dimensi</h2></summary>

<p><strong>Catatan:</strong> Memastikan setiap suku dalam persamaan model memiliki dimensi fisik dan satuan yang konsisten (homogenitas dimensi).</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 4.A membahas 'contoh kasus' secara praktis dalam rangkaian Bab 4: Validasi satuan dan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pemeriksaan homogenitas dimensi pada persamaan aliran banjir rasional Q = C*I*A/3,6.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi dimensi dasar: panjang [L], waktu [T], massa [M].</li>
    <li>Menurunkan dimensi tiap variabel dan konstanta pengubah satuan.</li>
    <li>Memastikan dimensi ruas kiri sama persis dengan ruas kanan.</li>
    <li>Menemukan asal konstanta konversi seperti angka 3,6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Homogenitas dimensi mensyaratkan hanya besaran berdimensi sama yang dapat dijumlahkan, dikurangkan, atau disamakan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C tak berdimensi, I dalam mm/jam (= 10^(-3) m / 3600 s), A dalam km^2 (= 10^6 m^2). Produk I*A = (10^3 / 3600) m^3/s = (1 / 3,6) m^3/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan I = 80 mm/jam, A = 2,4 km^2, C = 0,65: Q = 0,65 * 80 * 2,4 / 3,6 = 34,67 m^3/s. Tanpa pembagi 3,6, hasil meleset menjadi 124,8 (salah skala satuan). Latihan terarah (Bab 4.A): terapkan perhitungan 'contoh kasus' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 4, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 4.A berhenti pada aspek 'contoh kasus'; konsep pendahulunya berada di Bab 3 (Validasi dengan kewajaran), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 4.B (Memeriksa hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar dimensi ini krusial saat membahas kajian kasus banjir kota di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan luas A dalam hektar ke rumus dengan pembagi 3,6 (khusus km^2), padahal untuk hektar pembaginya adalah 360.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 4.B membahas 'memeriksa hasil' secara praktis dalam rangkaian Bab 4: Validasi satuan dan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi satuan koefisien empiris pada model regresi atau model waktu tempuh M1 dan M2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan satuan masing-masing koefisien a, b, dan c pada t = a + b*d + c*d^2.</li>
    <li>Memastikan hasil kali koefisien dengan variabel menghasilkan satuan waktu (menit).</li>
    <li>Menghindari penjumlahan langsung antara kilometer dan menit.</li>
    <li>Memeriksa apakah satuan tetap konsisten saat beralih dari km ke mil atau jam ke menit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap koefisien dalam model terapan memiliki satuan tersendiri yang menjelaskan makna fisiknya (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada M2 (t dalam menit, d dalam km): a bersatuan [menit], b bersatuan [menit/km], dan c bersatuan [menit/km^2].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jarak d diberikan dalam 5.000 meter (5 km), angka 5.000 tidak boleh langsung dimasukkan ke t = 6 + 1,6*d; konversikan dahulu ke km sehingga t = 6 + 1,6(5) = 14 menit. Latihan terarah (Bab 4.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa hasil' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 4.B berhenti pada aspek 'memeriksa hasil'; konsep pendahulunya berada di subbab Bab 4.A (Contoh kasus), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 4.C (Menyimpulkan).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah satuan yang juga dibahas sebagai kesalahan umum validasi di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien regresi b dan c adalah angka murni tanpa satuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 4.C membahas 'menyimpulkan' secara praktis dalam rangkaian Bab 4: Validasi satuan dan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan aturan baku pelabelan satuan pada setiap rumus, tabel, dan grafik dalam proyek pemodelan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu cantumkan satuan di dalam tanda kurung pada tajuk kolom tabel.</li>
    <li>Sertakan faktor konversi eksplisit di bawah setiap rumus empiris.</li>
    <li>Gunakan sistem satuan tunggal (SI) secara konsisten di seluruh perhitungan internal.</li>
    <li>Lakukan konversi ke satuan lokal pengguna hanya pada tahap pelaporan akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin satuan mengurangi risiko kegagalan sistem yang mahal akibat pencampuran unit seperti meter vs kaki atau jam vs detik (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas: hitung selalu dalam satu sistem satuan baku, lalu konversi di keluaran akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model rasional Q = C*I*A/3,6, tulis tegas: Q [m^3/s], I [mm/jam], A [km^2], C [tak berdimensi]. Latihan terarah (Bab 4.C): terapkan perhitungan 'menyimpulkan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 4, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 4.C berhenti pada aspek 'menyimpulkan'; konsep pendahulunya berada di subbab Bab 4.B (Memeriksa hasil), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 4.D (Mencatat hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Aturan ini menjadi syarat wajib dalam laporan kasus Bab 14 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis konstanta ajaib seperti '/3,6' atau '*0,278' tanpa menuliskan satuan masukan yang disyaratkan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 4.D membahas 'mencatat hasil' secara praktis dalam rangkaian Bab 4: Validasi satuan dan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel kamus variabel yang mencantumkan simbol, arti fisik, dimensi, satuan, dan rentang nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima kolom standar: Simbol, Deskripsi, Dimensi [M,L,T], Satuan, Domain.</li>
    <li>Memisahkan parameter konstan dari variabel bebas dan variabel terikat.</li>
    <li>Mencatat sumber faktor konversi bila tidak standar.</li>
    <li>Memastikan simbol yang sama tidak dipakai untuk dua makna berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kamus variabel adalah referensi pusat untuk mengaudit konsistensi dimensi lintas bab dan lintas tim (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap simbol dalam persamaan utama terdaftar tepat satu kali dalam kamus variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris kamus M2: d | Jarak tempuh rute | [L] | km | 0 &le; d &le; 40; t | Waktu tempuh total | [T] | menit | t &ge; 6. Latihan terarah (Bab 4.D): terapkan perhitungan 'mencatat hasil' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 4, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 4.D berhenti pada aspek 'mencatat hasil'; konsep pendahulunya berada di subbab Bab 4.C (Menyimpulkan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 4.E (Latihan menguji model).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung dokumentasi tabel uji validasi di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol 'd' untuk jarak sekaligus untuk selisih galat dalam satu dokumen yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menguji model</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 4.E membahas 'latihan menguji model' secara praktis dalam rangkaian Bab 4: Validasi satuan dan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih deteksi kesalahan dimensi pada tiga rumus rekayasa dan fisika sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa dimensi argumen fungsi transenden (exp, ln, sin) harus tak berdimensi.</li>
    <li>Memeriksa penjumlahan suku dengan pangkat panjang berbeda.</li>
    <li>Memperbaiki faktor konversi yang hilang.</li>
    <li>Memverifikasi kembali dimensi ruas kiri dan kanan setelah perbaikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Argumen fungsi eksponensial, logaritma, dan trigonometri wajib tak berdimensi agar deret Taylornya sah secara matematis (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam exp(-k*t), karena t berdimensi [T], konstanta peluruhan k wajib berdimensi [T^(-1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah model menulis P(t) = P_0 * exp(-r*t) dengan t dalam tahun dan r diberikan dalam satuan '% per bulan', maka satuan harus disamakan dulu (r_tahunan = 12 * r_bulanan) sebelum dikalikan t. Latihan terarah (Bab 4.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'latihan menguji model' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 4.E berhenti pada aspek 'latihan menguji model'; konsep pendahulunya berada di subbab Bab 4.D (Mencatat hasil), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 4.F (Memeriksa ketepatan).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan analisis dimensi sebelum uji ekstrem di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan argumen bersatuan ke dalam exp() atau ln() tanpa memastikan konstanta pasangannya membatalkan satuan tersebut.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 4.F membahas 'memeriksa ketepatan' secara praktis dalam rangkaian Bab 4: Validasi satuan dan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji invariansi hasil fisik ketika satuan pengukuran diganti secara konsisten (misal km ke meter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengonversi seluruh masukan ke satuan alternatif.</li>
    <li>Menyesuaikan satuan koefisien yang bersangkutan.</li>
    <li>Menghitung ulang keluaran dan mengonversinya balik ke satuan asal.</li>
    <li>Memastikan hasil akhir identik 100%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji invariansi satuan memastikan bahwa perilaku model tidak bergantung pada pilihan alat ukur manusia (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: t = 6 + 1,6*d (km) setara dengan t = 6 + 0,0016*d_m (meter).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 20 km = 20.000 m: 6 + 1,6(20) = 38 menit, dan 6 + 0,0016(20.000) = 38 menit. Hasil identik membuktikan konsistensi konversi. Latihan terarah (Bab 4.F): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa ketepatan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 4.F berhenti pada aspek 'memeriksa ketepatan'; konsep pendahulunya berada di subbab Bab 4.E (Latihan menguji model), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 5 (Validasi kasus ekstrem).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab dimensi sebelum menguji perilaku batas ekstrem di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengonversi jarak dari km ke meter tetapi lupa membagi koefisien b dengan 1.000.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Validasi kasus ekstrem</h2></summary>

<p><strong>Catatan:</strong> Menguji ketahanan model pada masukan batas seperti nol, nilai sangat besar, dan kondisi degenerasi untuk mengungkap cacat struktural tersembunyi.</p>

  <details>
  <summary><h3>A. Masukan nol</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 5.A membahas 'masukan nol' secara praktis dalam rangkaian Bab 5: Validasi kasus ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi perilaku model ketika satu atau lebih variabel masukan disetel menjadi nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan nol yang menghasilkan nilai konstan tetap (biaya tetap/waktu tunggu).</li>
    <li>Memastikan hasil saat masukan nol sesuai logika sistem (misal curah hujan 0 -> debit banjir 0).</li>
    <li>Mendeteksi risiko pembagian dengan nol atau ln(0).</li>
    <li>Memverifikasi kontinuitas saat masukan mendekati nol dari kanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji masukan nol (zero-input test) memeriksa apakah model mematuhi kondisi batas alamiah saat pemicu eksternal hilang (Dym, 2004; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan x = 0 ke rumus dan periksa limit lim_{x -> 0^+} f(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model banjir rasional Q = C*I*A/3,6: saat I = 0, diperoleh Q = 0 m^3/s (benar secara fisik). Pada model waktu tempuh M2: saat d = 0, diperoleh t = 6 menit (waktu naik-turun dan lampu merah dasar). Latihan terarah (Bab 5.A): terapkan perhitungan 'masukan nol' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 5, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 5.A berhenti pada aspek 'masukan nol'; konsep pendahulunya berada di Bab 4 (Validasi satuan dan dimensi), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 5.B (Masukan sangat besar).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi saringan tanda fisik di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap t(0) = 6 menit pasti salah, padahal intersep menggambarkan waktu tetap awal perjalanan.</p>

  </details>

  <details>
  <summary><h3>B. Masukan sangat besar</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 5.B membahas 'masukan sangat besar' secara praktis dalam rangkaian Bab 5: Validasi kasus ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perilaku asimtotik model ketika masukan tumbuh sangat besar (x -> tak hingga).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi pertumbuhan tak terbatas pada model linear/kuadratik.</li>
    <li>Membandingkannya dengan batas jenuh fisik (kapasitas jalan, daya dukung lingkungan).</li>
    <li>Menilai pada titik berapa model berhenti mencerminkan kenyataan.</li>
    <li>Merancang alternatif asimtotik bila prediksi jarak jauh diperlukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji asimtotik (large-input test) menguji apakah model meledak secara tidak realistis saat masukan diperbesar jauh melampaui data kalibrasi (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi lim_{x -> infinity} f(x) dan laju pertumbuhan relatif f(x)/x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M2 (t = 6 + 1,5*d + 0,009*d^2), jika diekstrapolasi ke d = 200 km, suku kuadratik memberi 0,009*(40.000) = 360 menit sendiri sehingga total 666 menit (>11 jam), jelas tidak realistis untuk jalan tol luar kota. Latihan terarah (Bab 5.B): terapkan perhitungan 'masukan sangat besar' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 5, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 5.B berhenti pada aspek 'masukan sangat besar'; konsep pendahulunya berada di subbab Bab 5.A (Masukan nol), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 5.C (Contoh kasus).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa amplop validitas (Bab 3D) wajib dicantumkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi model lokal kemacetan kota langsung ke perjalanan antarkota ratusan kilometer.</p>

  </details>

  <details>
  <summary><h3>C. Contoh kasus</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 5.C membahas 'contoh kasus' secara praktis dalam rangkaian Bab 5: Validasi kasus ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan uji kasus ekstrem terstruktur pada model kapasitas drainase dan model waktu tempuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: I = 0 mm/jam (musim kemarau).</li>
    <li>Uji 2: C = 0 (tanah serap sempurna) dan C = 1 (beton kedap total).</li>
    <li>Uji 3: I = 300 mm/jam (hujan ekstrem langka).</li>
    <li>Mencatat respons dan batas desain setiap uji.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kasus ekstrem menguji sudut-sudut ruang parameter untuk menemukan titik patah model sebelum sistem dibangun di lapangan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap parameter p dalam [p_min, p_max], hitung f(p_min) dan f(p_max) secara terpisah maupun bersamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = 2,4 km^2, I = 80 mm/jam: saat C = 0, Q = 0 m^3/s; saat C = 1, Q = 80*2,4/3,6 = 53,33 m^3/s. Kedua batas ekstrem sesuai hukum konservasi massa air. Latihan terarah (Bab 5.C): terapkan perhitungan 'contoh kasus' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 5, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 5.C berhenti pada aspek 'contoh kasus'; konsep pendahulunya berada di subbab Bab 5.B (Masukan sangat besar), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 5.D (Menyimpulkan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian inti pengujian kajian kasus banjir kota di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji nilai rata-rata tanpa pernah melihat respons saat parameter berada di batas maksimum.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 5.D membahas 'menyimpulkan' secara praktis dalam rangkaian Bab 5: Validasi kasus ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan tingkat ketahanan (robustness) model berdasarkan keberhasilan melewati uji batas ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model dinyatakan tangguh jika tetap berperilaku logis pada seluruh sudut domain yang relevan.</li>
    <li>Jika meledak di luar domain, wajib diberi pengaman peringatan (guardrail).</li>
    <li>Catat nilai batas atas yang memicu kebutuhan penggantian model struktural.</li>
    <li>Dokumentasikan risiko terburuk apabila pengguna salah memasukkan data ekstrem.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketahanan ekstrem memastikan model gagal secara aman (fail gracefully) alih-alih memberi angka menyesatkan secara diam-diam (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan peringatan otomatis: jika d &gt; 40 km, tampilkan pesan 'Di luar rentang validasi'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model M2 aman di [0, 40] km dan gagal melambung di d &gt; 100 km; oleh karena itu guardrail d &le; 40 km wajib ditanam dalam perangkat lunak pengguna. Latihan terarah (Bab 5.D): terapkan perhitungan 'menyimpulkan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 5, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 5.D berhenti pada aspek 'menyimpulkan'; konsep pendahulunya berada di subbab Bab 5.C (Contoh kasus), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 5.E (Memeriksa ketepatan).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan kriteria kesiapan pemakaian pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna memasukkan angka berapa pun tanpa batas peringatan sistem.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa ketepatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 5.E membahas 'memeriksa ketepatan' secara praktis dalam rangkaian Bab 5: Validasi kasus ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil ekstrem model dengan rumus khusus analitik yang sudah diketahui kebenarannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyederhanakan model umum menjadi kasus khusus klasik saat satu parameter dihilangkan.</li>
    <li>Memastikan hasil numerik cocok persis dengan solusi eksak kasus khusus tersebut.</li>
    <li>Menggunakan cek degenerasi sebagai alat pelacak bug implementasi.</li>
    <li>Mencatat bahwa lulus kasus khusus adalah syarat perlu, bukan syarat cukup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji reduksi ke kasus khusus memverifikasi bahwa model yang lebih rumit tetap mengandung model sederhana sebagai subkasusnya (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada M2, menyetel koefisien kuadratik c = 0 harus mereduksi model kembali tepat menjadi model garis lurus M1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat c = 0 dan b = 1,6 pada M2, waktu tempuh untuk d = 20 km kembali tepat ke 38,00 menit (sama dengan M1). Latihan terarah (Bab 5.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa ketepatan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 5.E berhenti pada aspek 'memeriksa ketepatan'; konsep pendahulunya berada di subbab Bab 5.D (Menyimpulkan), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 6 (Ketepatan dan ketelitian).</p>

  <h4>Keterkaitan</h4>
  <p>Teknik verifikasi ini melengkapi uji akurasi numerik di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus pemeriksaan degenerasi setelah menambahkan suku baru ke dalam persamaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ketepatan dan ketelitian</h2></summary>

<p><strong>Catatan:</strong> Membedakan secara tegas ketepatan (accuracy/rendah bias) dari ketelitian (precision/rendah sebaran) serta merancang strategi perbaikan yang sesuai.</p>

  <details>
  <summary><h3>A. Beda kedua istilah</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 6.A membahas 'beda kedua istilah' secara praktis dalam rangkaian Bab 6: Ketepatan dan ketelitian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ketepatan (akurasi) dan ketelitian (presisi) beserta hubungannya dengan galat sistematis dan galat acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketepatan (accuracy): kedekatan rata-rata hasil terhadap nilai sebenarnya (bebas bias).</li>
    <li>Ketelitian (precision): kedekatan pengulangan hasil satu sama lain (varians kecil).</li>
    <li>Galat sistematis menggeser ketepatan; galat acak merusak ketelitian.</li>
    <li>Empat kuadran: tepat & teliti, tidak tepat tapi teliti, tepat tapi tidak teliti, tidak tepat & tidak teliti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi mengukur seberapa dekat prediksi terhadap kebenaran (bias kecil), sedangkan presisi mengukur konsistensi pengulangan atau sebaran residu (simpangan baku kecil) (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dekomposisi galat kuadrat rata-rata: MSE = Bias^2 + Varians. Menurunkan varians tidak otomatis menghapus bias.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M1 data uji: seluruh galat negatif (-0,80 s.d. -8,00 mnt), memberi Bias = -3,67 mnt. Artinya bias kuadrat menyumbang 13,51 dari MSE = 21,29 (63,4% dari total galat!). Latihan terarah (Bab 6.A): terapkan perhitungan 'beda kedua istilah' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 6, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 6.A berhenti pada aspek 'beda kedua istilah'; konsep pendahulunya berada di Bab 5 (Validasi kasus ekstrem), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 6.B (Contoh pengukuran).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan diagnosis penyebab galat sebelum iterasi perbaikan di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan 6 angka di belakang koma (presisi tampilan tinggi) lalu menganggap modelnya pasti akurat.</p>

  </details>

  <details>
  <summary><h3>B. Contoh pengukuran</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 6.B membahas 'contoh pengukuran' secara praktis dalam rangkaian Bab 6: Ketepatan dan ketelitian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dua alat ukur atau dua model prediksi yang memiliki bias dan simpangan baku berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan Model A (rata-rata tepat, sebaran lebar) vs Model B (rata-rata meleset, sebaran sempit).</li>
    <li>Menghitung RMSE masing-masing untuk melihat kombinasi bias dan varians.</li>
    <li>Mengidentifikasi apakah perbaikan membutuhkan kalibrasi ulang atau pengurangan derau.</li>
    <li>Memilih perbaikan yang paling hemat biaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan Bias^2 dan Varians memungkinkan pemodel memilih tindakan koreksi yang tepat sasaran (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Varians residu = (1/m) * sum (e_k - Bias)^2, sehingga RMSE = sqrt(Bias^2 + Varians).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Model A memiliki Bias = 0 dan SD = 3,0, maka RMSE = 3,0. Jika Model B memiliki Bias = 4,0 dan SD = 1,0, maka RMSE = sqrt(16+1) = 4,12. Mengkalibrasi konstanta Model B agar bias nol akan langsung memangkas RMSE-nya menjadi 1,0 (unggul jauh atas A!). Latihan terarah (Bab 6.B): terapkan perhitungan 'contoh pengukuran' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 6, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 6.B berhenti pada aspek 'contoh pengukuran'; konsep pendahulunya berada di subbab Bab 6.A (Beda kedua istilah), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 6.C (Memeriksa hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep dekomposisi MSE dipakai kembali pada pemilihan perbaikan di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap model bersebaran sempit (Model B) lebih buruk secara permanen tanpa memeriksa apakah biasnya konstan dan mudah dikoreksi.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 6.C membahas 'memeriksa hasil' secara praktis dalam rangkaian Bab 6: Ketepatan dan ketelitian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit jumlah angka signifikan dalam laporan agar presisi penulisan tidak melebihi ketelitian data asli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan angka signifikan berdasarkan ketidakpastian alat ukur.</li>
    <li>Menghindari presisi palsu (false precision) seperti menulis '34,66667 m^3/s' saat I hanya diukur ke puluhan terdekat.</li>
    <li>Membulatkan hasil akhir sesuai ketidakpastian terbesar masukan.</li>
    <li>Mempertahankan presisi tinggi hanya selama perhitungan antara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian pelaporan yang melebihi ketelitian data masukan disebut presisi palsu (false precision) dan menyesatkan pengambil keputusan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kesalahan pengukuran data input sebesar +-5%, laporkan hasil akhir maksimal 2-3 angka signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk debit banjir yang koefisien C-nya ditaksir +-0,05, menulis Q = 34,7 m^3/s (atau sekitar 35 m^3/s) jauh lebih jujur secara ilmiah daripada menulis 34,6666667 m^3/s. Latihan terarah (Bab 6.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memeriksa hasil' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 6.C berhenti pada aspek 'memeriksa hasil'; konsep pendahulunya berada di subbab Bab 6.B (Contoh pengukuran), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 6.D (Menyimpulkan).</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan standar pembulatan pada ambang ketepatan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh digit keluaran spreadsheet ke dalam laporan eksekutif tanpa mempertimbangkan galat ukur.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 6.D membahas 'menyimpulkan' secara praktis dalam rangkaian Bab 6: Ketepatan dan ketelitian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan prioritas perbaikan antara menghapus bias (memperbaiki struktur model) dan memperkecil varians (menambah data/prediktor).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas pertama: hapus bias sistematis jika Bias^2 &gt; 50% dari MSE.</li>
    <li>Prioritas kedua: kumpulkan data lebih bersih atau tambah fitur relevan bila Varians dominan.</li>
    <li>Pastikan kedua dimensi (ketepatan dan ketelitian) dicatat terpisah.</li>
    <li>Evaluasi kembali apakah peningkatan sudah melampaui ambang pemakai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi perbaikan efisien selalu menyerang komponen galat yang menyumbang porsi terbesar terhadap MSE (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fraksi bias f_B = Bias^2 / MSE. Bila f_B &ge; 0,5, fokus pada kalibrasi atau bentuk fungsional model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M1 data uji, f_B = 63,43%, sehingga prioritas mutlak adalah memperbaiki bentuk fungsional (menjadi M2), bukan sekadar menambah jumlah data latih berjarak pendek. Latihan terarah (Bab 6.D): terapkan perhitungan 'menyimpulkan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 6, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 6.D berhenti pada aspek 'menyimpulkan'; konsep pendahulunya berada di subbab Bab 6.C (Memeriksa hasil), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 6.E (Mencatat hasil).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi langkah diagnosis Bab 10A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu menambah data tanpa memperbaiki rumus model ketika bias sistematis sangat dominan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 6.E membahas 'mencatat hasil' secara praktis dalam rangkaian Bab 6: Ketepatan dan ketelitian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan metrik Bias, SD residu, MSE, dan RMSE secara berdampingan untuk setiap versi model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyertakan kolom: Versi, Bias, SD Residu, RMSE, Fraksi Bias (%), Angka Signifikan.</li>
    <li>Menjaga perbandingan antar versi tetap memakai himpunan uji yang sama.</li>
    <li>Menambahkan satu kalimat interpretasi pada setiap baris versi.</li>
    <li>Mengarsipkan catatan untuk pelaporan akhir proyek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekam jejak metrik yang lengkap membuktikan peningkatan kualitas model dari iterasi ke iterasi secara kuantitatif (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek ulang identitas Bias^2 + SD^2 = RMSE^2 pada setiap baris tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M2 data uji: Bias = -0,43 mnt, RMSE = 0,52 mnt, sehingga porsi Bias^2 turun drastis dibandingkan M1. Latihan terarah (Bab 6.E): terapkan perhitungan 'mencatat hasil' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 6, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 6.E berhenti pada aspek 'mencatat hasil'; konsep pendahulunya berada di subbab Bab 6.D (Menyimpulkan), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 7 (Ambang ketepatan yang cukup).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar penilaian kecukupan ambang ketepatan di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan metrik model versi lama sehingga bukti perbaikan tidak bisa ditunjukkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ambang ketepatan yang cukup</h2></summary>

<p><strong>Catatan:</strong> Menetapkan batas toleransi galat berdasarkan biaya keputusan dan kebutuhan pengguna sebelum mengevaluasi apakah model layak dipakai.</p>

  <details>
  <summary><h3>A. Menetapkan toleransi keputusan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 7.A membahas 'menetapkan toleransi keputusan' secara praktis dalam rangkaian Bab 7: Ambang ketepatan yang cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas galat maksimum yang masih dapat diterima sesuai konteks pemakaian dan risiko keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan ketepatan matematis ideal dengan ketepatan yang cukup untuk mengambil keputusan nyata.</li>
    <li>Mengidentifikasi pihak terdampak jika prediksi meleset terlalu tinggi atau terlalu rendah.</li>
    <li>Menyusun kriteria lolos berbasis metrik MAE, RMSE, MAPE, atau galat maksimum.</li>
    <li>Mendokumentasikan ambang sebelum melihat skor akhir data uji agar objektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang ketepatan (tolerance threshold) adalah batas atas galat yang disepakati pengguna agar keluaran model tetap bermanfaat bagi keputusan operasional (Dym, 2004; Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kelayakan dasar: metrik galat uji &le; ambang keputusan (misalnya MAPE_uji &le; 5% atau galat maksimum &le; 3,0 menit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pengelola kurir kota menetapkan batas MAPE &le; 5,0%, maka M1 pada data uji (MAPE = 6,70%) belum memenuhi ambang, sedangkan M2 (MAPE = 1,27%) lolos dengan margin aman. Latihan terarah (Bab 7.A): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menetapkan toleransi keputusan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 7.A berhenti pada aspek 'menetapkan toleransi keputusan'; konsep pendahulunya berada di Bab 6 (Ketepatan dan ketelitian), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 7.B (Biaya galat yang tidak simetris).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemisahan ketepatan dan ketelitian di Bab 6 serta menjadi kriteria lulus pada tabel uji Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah ambang toleransi setelah melihat hasil uji agar model yang buruk tampak lolos.</p>

  </details>

  <details>
  <summary><h3>B. Biaya galat yang tidak simetris</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 7.B membahas 'biaya galat yang tidak simetris' secara praktis dalam rangkaian Bab 7: Ambang ketepatan yang cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan situasi ketika meramal terlalu rendah berdampak jauh lebih mahal daripada meramal terlalu tinggi, atau sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi risiko kekurangan kapasitas (under-prediction) vs kelebihan kapasitas (over-prediction).</li>
    <li>Menghitung penalti rata-rata dengan bobot asimetris untuk dua arah galat.</li>
    <li>Menyesuaikan margin keamanan (safety buffer) saat keputusan berisiko tinggi.</li>
    <li>Memilih metrik pelengkap seperti galat maksimum atau persentil ke-95.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi biaya asimetris memberi bobot berbeda pada galat positif (e bernilai lebih dari 0) dan galat negatif (e bernilai kurang dari 0) sesuai dampak ekonomis maupun keselamatan (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya rata-rata = (1/n) * jumlah[w_+ * max(e_i, 0) + w_- * max(-e_i, 0)], dengan w_- &gt; w_+ jika under-prediction lebih berbahaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perencanaan drainase banjir, taksiran debit terlalu rendah 2 m^3/s berisiko meluap dan merusak jalan, sehingga bobot penalti negatif jauh lebih besar daripada kelebihan desain 2 m^3/s. Latihan terarah (Bab 7.B): terapkan perhitungan 'biaya galat yang tidak simetris' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 7, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 7.B berhenti pada aspek 'biaya galat yang tidak simetris'; konsep pendahulunya berada di subbab Bab 7.A (Menetapkan toleransi keputusan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 7.C (Ambang bertingkat untuk pemakaian).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan metrik bias Bab 6 dengan analisis keputusan pemakaian di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai MAE simetris saja untuk kasus keselamatan yang menuntut pencegahan under-prediction.</p>

  </details>

  <details>
  <summary><h3>C. Ambang bertingkat untuk pemakaian</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 7.C membahas 'ambang bertingkat untuk pemakaian' secara praktis dalam rangkaian Bab 7: Ambang ketepatan yang cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tiga kategori kelayakan model: layak penuh, layak bersyarat, dan perlu perbaikan ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun zona hijau (layak operasional), kuning (layak untuk estimasi awal), dan merah (ditolak).</li>
    <li>Menentukan tindak lanjut berbeda untuk masing-masing zona agar tim cepat mengambil sikap.</li>
    <li>Mencantumkan syarat batas rentang masukan pada zona hijau dan kuning.</li>
    <li>Mengaitkan kategori kelayakan dengan jadwal peninjauan ulang model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi ambang bertingkat mencegah keputusan hitam-putih yang kaku dan memungkinkan model sederhana tetap berguna secara terkendali (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh aturan: MAPE &le; 3% layak penuh; 3% &lt; MAPE &le; 8% layak bersyarat (hanya estimasi awal); MAPE &gt; 8% wajib iterasi perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan kriteria ini, M1 pada data uji (MAPE = 6,70%) masuk zona kuning (layak bersyarat), sedangkan M2 (MAPE = 1,27%) naik ke zona hijau (layak penuh). Latihan terarah (Bab 7.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'ambang bertingkat untuk pemakaian' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 7.C berhenti pada aspek 'ambang bertingkat untuk pemakaian'; konsep pendahulunya berada di subbab Bab 7.B (Biaya galat yang tidak simetris), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 7.D (Membandingkan galat dengan biaya penyempurnaan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format keputusan standar pada Bab 15 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap model yang berada di zona kuning aman dipakai untuk otomatisasi tanpa pengawasan.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan galat dengan biaya penyempurnaan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 7.D membahas 'membandingkan galat dengan biaya penyempurnaan' secara praktis dalam rangkaian Bab 7: Ambang ketepatan yang cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan perbaikan tambahan tidak lagi sepadan dengan biaya pengumpulan data atau kerumitan rumus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan penurunan galat marjinal dengan tambahan waktu komputasi dan pemeliharaan.</li>
    <li>Mengidentifikasi fenomena hasil yang makin menurun (diminishing returns).</li>
    <li>Menetapkan titik henti iterasi ketika ambang keputusan sudah tercapai stabil.</li>
    <li>Mendokumentasikan alasan menghentikan penyempurnaan pada laporan model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip parsimoni (parsimony) menganjurkan pemilihan model paling sederhana yang sudah melampaui ambang ketepatan yang dibutuhkan (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio manfaat = (penurunan RMSE) / (tambahan jumlah parameter atau biaya data per iterasi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan dari M1 ke M2 hanya menambah 1 koefisien kuadratik tetapi memangkas RMSE data uji dari 4,61 mnt menjadi 0,52 mnt, sehingga sangat sepadan. Latihan terarah (Bab 7.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'membandingkan galat dengan biaya penyempurnaan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 7.D berhenti pada aspek 'membandingkan galat dengan biaya penyempurnaan'; konsep pendahulunya berada di subbab Bab 7.C (Ambang bertingkat untuk pemakaian), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 7.E (Mencatat kriteria kelulusan tertulis).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengarah penghentian siklus iterasi pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menambah parameter rumit demi memangkas galat 0,05 menit yang tidak berpengaruh pada keputusan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat kriteria kelulusan tertulis</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 7.E membahas 'mencatat kriteria kelulusan tertulis' secara praktis dalam rangkaian Bab 7: Ambang ketepatan yang cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lembar kriteria validasi ringkas yang memuat metrik target, rentang uji, dan batas risiko.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan semua metrik wajib beserta batas angkanya secara tegas dan terukur.</li>
    <li>Mencantumkan jumlah titik data uji minimum dan satuan fisik yang digunakan.</li>
    <li>Menyatakan syarat lolos tanpa pengecualian untuk uji dimensi dan kewajaran.</li>
    <li>Menyimpan lembar kriteria bersama log eksperimen agar bisa diaudit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontrak kriteria validasi tertulis menjaga konsistensi evaluasi lintas anggota tim dan antar revisi model (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur tabel: Aspek Uji | Metrik | Batas Lulus | Rentang Data | Penanggung Jawab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model waktu tempuh: uji dimensi wajib LULUS, bias absolut &le; 1,5 mnt, MAPE uji &le; 5,0%, dan galat maksimum &le; 3,0 mnt pada rute 5-35 km. Latihan terarah (Bab 7.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'mencatat kriteria kelulusan tertulis' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 7.E berhenti pada aspek 'mencatat kriteria kelulusan tertulis'; konsep pendahulunya berada di subbab Bab 7.D (Membandingkan galat dengan biaya penyempurnaan), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 8 (Analisis kepekaan sederhana).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung sebagai kepala kolom pada tabel uji validasi di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kriteria kabur seperti 'model harus cukup akurat' tanpa satuan dan angka.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Analisis kepekaan sederhana</h2></summary>

<p><strong>Catatan:</strong> Mengukur seberapa besar keluaran model berubah ketika satu parameter atau asumsi digeser dalam rentang yang wajar.</p>

  <details>
  <summary><h3>A. Gagasan perubahan satu parameter</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 8.A membahas 'gagasan perubahan satu parameter' secara praktis dalam rangkaian Bab 8: Analisis kepekaan sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami prinsip one-at-a-time (OAT) untuk mengidentifikasi parameter yang paling menggerakkan keluaran model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggeser satu parameter pada nilai rendah, dasar, dan tinggi sambil menahan parameter lain tetap.</li>
    <li>Membandingkan rentang keluaran (output swing) antar parameter.</li>
    <li>Membedakan parameter pengungkit utama (high sensitivity) dari parameter tumpul (low sensitivity).</li>
    <li>Menentukan prioritas pengukuran ulang data lapangan berdasarkan kepekaan tertinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis kepekaan satu-per-satu (OAT) menguji dampak perubahan kecil pada satu masukan p terhadap keluaran y ketika semua masukan lain ditahan konstan (Meerschaert, 2013; Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang dampak: Delta y = y(p_tinggi) - y(p_rendah); koefisien kepekaan elastis S = (Delta y / y_0) / (Delta p / p_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M1 (t = 6 + 1,6d) di d = 25 km (t_0 = 46,00 mnt), menggeser kemiringan b sebesar +-10% (1,44 hingga 1,76) menghasilkan t = 42,00 hingga 50,00 mnt (rentang 8,00 mnt). Latihan terarah (Bab 8.A): terapkan perhitungan 'gagasan perubahan satu parameter' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 8, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 8.A berhenti pada aspek 'gagasan perubahan satu parameter'; konsep pendahulunya berada di Bab 7 (Ambang ketepatan yang cukup), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 8.B (Kepekaan relatif dan elastisitas).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan dasar komputasi yang dilatih kembali secara mendalam pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah dua parameter sekaligus lalu mengira seluruh perubahan berasal dari salah satunya.</p>

  </details>

  <details>
  <summary><h3>B. Kepekaan relatif dan elastisitas</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 8.B membahas 'kepekaan relatif dan elastisitas' secara praktis dalam rangkaian Bab 8: Analisis kepekaan sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung elastisitas tanpa satuan agar parameter dengan satuan berbeda dapat dibandingkan secara adil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah selisih parameter dan selisih keluaran menjadi rasio persen.</li>
    <li>Menafsirkan |S| &gt; 1 sebagai peka (elastis) dan |S| &lt; 1 sebagai kurang peka (inelastis).</li>
    <li>Memperhatikan tanda positif atau negatif sebagai arah pengaruh.</li>
    <li>Menyusun peringkat parameter dari |S| terbesar ke terkecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepekaan relatif (elastisitas) S(y, p) = (dy/dp) * (p/y) (dengan p != 0 dan y != 0) menyatakan persen perubahan keluaran untuk setiap 1% perubahan parameter (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan numerik diskret: S approx ((y_+ - y_-) / (2 * y_0)) / ((p_+ - p_-) / (2 * p_0)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M1 di d = 25 km (t_0 = 46,00 mnt), elastisitas terhadap b sebesar S_b = 40/46 = 0,87, sedangkan terhadap intersep a hanya S_a = 6/46 = 0,13 (rentang 45,40-46,60 mnt). Latihan terarah (Bab 8.B): terapkan perhitungan 'kepekaan relatif dan elastisitas' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 8, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 8.B berhenti pada aspek 'kepekaan relatif dan elastisitas'; konsep pendahulunya berada di subbab Bab 8.A (Gagasan perubahan satu parameter), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 8.C (Memilih rentang uji yang realistis).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep dimensi di Bab 4 dengan perbandingan bebas satuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan turunan mentah dy/dp dari dua parameter yang memiliki satuan berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Memilih rentang uji yang realistis</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 8.C membahas 'memilih rentang uji yang realistis' secara praktis dalam rangkaian Bab 8: Analisis kepekaan sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan besar pergeseran parameter berdasarkan ketidakpastian pengukuran atau variasi data historis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai simpangan baku sampel atau rentang kepercayaan bila data tersedia.</li>
    <li>Menggunakan skenario persentase simetris (misalnya +-5% atau +-10%) untuk uji awal.</li>
    <li>Menghindari rentang uji yang mustahil secara fisik seperti koefisien negatif pada massa.</li>
    <li>Mencatat sumber setiap batas rendah dan tinggi agar bisa ditelusuri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang uji parameter harus mencerminkan ketidakpastian nyata di lapangan agar peringkat kepekaan tidak bias oleh pilihan batas yang sembarang (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang empiris lazim: [p_rata - 2*s_p, p_rata + 2*s_p] atau batas bawah-atas berdasarkan catatan operasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model debit banjir (Bab 18), koefisien limpasan C bervariasi realistis antara 0,60 hingga 0,78 seiring perubahan tutupan lahan perkotaan. Latihan terarah (Bab 8.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'memilih rentang uji yang realistis' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 8.C berhenti pada aspek 'memilih rentang uji yang realistis'; konsep pendahulunya berada di subbab Bab 8.B (Kepekaan relatif dan elastisitas), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 8.D (Tabel dan grafik tornado sederhana).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan uji kasus ekstrem Bab 5 yang menguji batas luar rentang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji parameter A pada rentang +-50% dan parameter B pada +-2% lalu menyimpulkan A pasti lebih dominan.</p>

  </details>

  <details>
  <summary><h3>D. Tabel dan grafik tornado sederhana</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 8.D membahas 'tabel dan grafik tornado sederhana' secara praktis dalam rangkaian Bab 8: Analisis kepekaan sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil analisis kepekaan dalam bentuk tabel peringkat dan urutan batang horizontal dari terlebar ke tersempit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun baris tabel berdasarkan parameter yang paling memengaruhi keluaran.</li>
    <li>Menampilkan nilai keluaran rendah, dasar, tinggi, dan selisih absolut/persen.</li>
    <li>Menggunakan garis tengah nilai dasar untuk memudahkan pembacaan deviasi.</li>
    <li>Menyoroti dua sampai tiga parameter teratas sebagai prioritas pemantauan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram tornado merangkum hasil uji OAT secara visual dengan mengurutkan lebar rentang keluaran dari terbesar di atas ke terkecil di bawah (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom wajib: Parameter | Nilai Dasar | Batas Rendah-Tinggi | Keluaran Rendah | Keluaran Tinggi | Lebar Rentang | Elastisitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M1 (d = 25 km), lebar rentang parameter b (8,00 mnt) hampir tujuh kali lebih besar daripada lebar rentang parameter a (1,20 mnt), sehingga b berada di puncak tabel tornado. Latihan terarah (Bab 8.D): terapkan perhitungan 'tabel dan grafik tornado sederhana' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 8, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 8.D berhenti pada aspek 'tabel dan grafik tornado sederhana'; konsep pendahulunya berada di subbab Bab 8.C (Memilih rentang uji yang realistis), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 8.E (Kepekaan interaksi dan batas uji OAT).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bukti visual untuk pembahasan risiko pada Bab 15 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan banyak parameter tanpa mengurutkannya dari dampak terbesar ke terkecil.</p>

  </details>

  <details>
  <summary><h3>E. Kepekaan interaksi dan batas uji OAT</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 8.E membahas 'kepekaan interaksi dan batas uji oat' secara praktis dalam rangkaian Bab 8: Analisis kepekaan sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari keterbatasan metode satu-per-satu ketika dua parameter berinteraksi secara perkalian atau nonlinier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali bentuk rumus perkalian seperti Q = C*I*A/3,6 yang menggandakan efek serentak.</li>
    <li>Menguji skenario kombinasi ekstrem (kasus terbaik dan terburuk) sebagai pelengkap OAT.</li>
    <li>Memeriksa apakah efek perubahan 10% naik sama besarnya dengan 10% turun.</li>
    <li>Mencatat asumsi independensi antar parameter bila pengujian tetap memakai OAT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji skenario gabungan (scenario stress test) menutupi kelemahan OAT dengan mengubah beberapa parameter pengungkit secara bersamaan pada arah yang saling menguatkan (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji gabungan: bandingkan y(p1_tinggi, p2_tinggi) terhadap jumlah perubahan tunggal y_0 + Delta y1 + Delta y2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika C naik +10% dan I naik +10% secara serentak pada rumus rasional banjir, debit Q naik 1,10 x 1,10 = 1,21 (+21%), melampaui jumlah naiknya secara tunggal (+20%). Latihan terarah (Bab 8.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'kepekaan interaksi dan batas uji oat' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 8.E berhenti pada aspek 'kepekaan interaksi dan batas uji oat'; konsep pendahulunya berada di subbab Bab 8.D (Tabel dan grafik tornado sederhana), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 9 (Tabel uji validasi).</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca menuju kajian kasus banjir terpadu di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh risiko sistem sudah tertangkap hanya dari perubahan satu parameter pada satu waktu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel uji validasi</h2></summary>

<p><strong>Catatan:</strong> Menyatukan semua pemeriksaan validasi dalam satu tabel matriks terstruktur agar keputusan lulus atau revisi dapat diaudit secara cepat.</p>

  <details>
  <summary><h3>A. Merancang struktur tabel uji lengkap</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 9.A membahas 'merancang struktur tabel uji lengkap' secara praktis dalam rangkaian Bab 9: Tabel uji validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kolom wajib dalam tabel uji validasi yang merangkum uji data baru, kewajaran, dimensi, ekstrem, dan kepekaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencantumkan identitas versi model, jenis uji, dan kriteria lulus pada setiap baris.</li>
    <li>Menyediakan kolom hasil aktual, deviasi terhadap ambang, status (LULUS/GAGAL), dan catatan.</li>
    <li>Memisahkan baris uji wajib keras (hard gate) dari uji diagnostik tambahan.</li>
    <li>Menjaga penomoran baris tetap stabil agar perbandingan antar versi mudah dilakukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel uji validasi (validation matrix) adalah lembar kendali mutu terpusat yang menghubungkan setiap syarat pemodelan dengan bukti pengujian konkret (Dym, 2004; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format kolom inti: Kode Uji | Jenis Pemeriksaan | Target/Ambang | Nilai Aktual | Status | Tindak Lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris U1 (Dimensi): LULUS; U2 (Ekstrem d=0): 6,0 mnt LULUS; U3 (MAPE Uji M1): 6,70% GAGAL terhadap ambang 5,0%. Latihan terarah (Bab 9.A): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'merancang struktur tabel uji lengkap' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 9.A berhenti pada aspek 'merancang struktur tabel uji lengkap'; konsep pendahulunya berada di Bab 8 (Analisis kepekaan sederhana), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 9.B (Mengisi bukti numerik yang dapat diulang).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan hasil dari Bab 2 hingga Bab 8 ke dalam satu dokumen ringkas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil uji sebagai paragraf panjang terpisah sehingga sulit dibandingkan antar versi.</p>

  </details>

  <details>
  <summary><h3>B. Mengisi bukti numerik yang dapat diulang</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 9.B membahas 'mengisi bukti numerik yang dapat diulang' secara praktis dalam rangkaian Bab 9: Tabel uji validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap angka pada tabel uji berasal dari perhitungan yang dapat direproduksi oleh pihak lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyertakan referensi himpunan data (latih atau uji) dan jumlah titik data n.</li>
    <li>Menjaga konsistensi jumlah angka desimal dan satuan fisik di seluruh kolom.</li>
    <li>Menyertakan rumus atau referensi sel lembar kerja bagi metrik agregat.</li>
    <li>Menghindari memasukkan angka hasil perkiraan lisan tanpa verifikasi perhitungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reproduksibilitas audit menuntut keterlacakan penuh dari data mentah hingga angka ringkas di tabel validasi (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap baris metrik memuat catatan singkat: sumber data, n titik, rumus metrik, dan tanggal pengujian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris U3 mencatat: data uji 4 rute baru (d = 12, 18, 28, 35 km), MAPE = 6,70%, RMSE = 4,61 mnt, Bias = -3,67 mnt. Latihan terarah (Bab 9.B): terapkan perhitungan 'mengisi bukti numerik yang dapat diulang' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 9, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 9.B berhenti pada aspek 'mengisi bukti numerik yang dapat diulang'; konsep pendahulunya berada di subbab Bab 9.A (Merancang struktur tabel uji lengkap), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 9.C (Mengenali pola kegagalan dari matriks).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi silang antar revisi model di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur hasil data latih dan data uji dalam satu kolom tanpa label pembeda.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali pola kegagalan dari matriks</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 9.C membahas 'mengenali pola kegagalan dari matriks' secara praktis dalam rangkaian Bab 9: Tabel uji validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca kombinasi status GAGAL di beberapa baris tabel untuk mendiagnosis akar masalah model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa apakah kegagalan terpusat pada kasus ekstrem, rentang atas, atau satuan.</li>
    <li>Membedakan kegagalan akibat kesalahan hitung (bug rumus) dari kegagalan asumsi konseptual.</li>
    <li>Menandai uji dimensi gagal sebagai penghenti darurat yang harus diperbaiki pertama kali.</li>
    <li>Mengelompokkan gejala serupa agar satu iterasi perbaikan dapat menyelesaikan akar masalah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola kegagalan matriks menunjukkan lapisan mana dalam siklus pemodelan yang perlu dikoreksi terlebih dahulu (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan perbaikan baku: (1) uji dimensi & satuan, (2) kewajaran & ekstrem, (3) bias sistematis, (4) keragaman/presisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika M1 lulus dimensi dan rute pendek namun GAGAL di rute 28 km dan 35 km dengan bias negatif, pola ini menunjuk kuat pada absennya suku kemacetan nonlinier. Latihan terarah (Bab 9.C): terapkan perhitungan 'mengenali pola kegagalan dari matriks' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 9, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 9.C berhenti pada aspek 'mengenali pola kegagalan dari matriks'; konsep pendahulunya berada di subbab Bab 9.B (Mengisi bukti numerik yang dapat diulang), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 9.D (Perbandingan versi berdampingan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil pengujian menuju siklus perbaikan di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti semua data hanya karena satu baris uji batas ekstrem gagal.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan versi berdampingan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 9.D membahas 'perbandingan versi berdampingan' secara praktis dalam rangkaian Bab 9: Tabel uji validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel komparasi sebelum dan sesudah revisi untuk membuktikan bahwa perubahan benar-benar memperbaiki model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menempatkan kolom M1 (awal) dan M2 (revisi) berdampingan dengan kolom perubahan (Delta).</li>
    <li>Memastikan tidak ada uji yang sebelumnya lulus menjadi gagal (uji regresi).</li>
    <li>Menghitung persentase penurunan galat untuk setiap metrik utama.</li>
    <li>Menandai baris yang masih memerlukan perhatian atau pemantauan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji regresi model (regression check) menjamin iterasi perbaikan tidak merusak perilaku model pada kasus dasar yang sudah benar sebelumnya (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Delta metrik = Nilai_M2 - Nilai_M1; perbaikan positif jika MAE, RMSE, dan MAPE turun serta uji regresi tetap LULUS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data uji rute baru: MAE turun dari 3,67 menjadi 0,45 mnt, RMSE turun dari 4,61 menjadi 0,52 mnt, dan MAPE turun dari 6,70% ke 1,27%. Latihan terarah (Bab 9.D): terapkan perhitungan 'perbandingan versi berdampingan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 9, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 9.D berhenti pada aspek 'perbandingan versi berdampingan'; konsep pendahulunya berada di subbab Bab 9.C (Mengenali pola kegagalan dari matriks), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 9.E (Ringkasan status siap pakai).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai bukti utama penutupan iterasi pada Bab 10 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya metrik yang membaik sambil menyembunyikan metrik lain yang memburuk.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan status siap pakai</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 9.E membahas 'ringkasan status siap pakai' secara praktis dalam rangkaian Bab 9: Tabel uji validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan isi tabel validasi menjadi satu keputusan tegas beserta syarat batas operasionalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan status akhir: Layak Penuh, Layak Bersyarat, atau Ditolak.</li>
    <li>Menuliskan daftar batasan rentang masukan yang diizinkan.</li>
    <li>Mencantumkan tanggal evaluasi ulang atau pemicu pembaruan model.</li>
    <li>Menjaga ringkasan cukup pendek agar terbaca dalam satu menit oleh pengambil keputusan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan ringkas validasi mengonversi seluruh bukti teknis menjadi panduan pemakaian yang dapat ditindaklanjuti segera (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format baku: Status | Dasar Skor Utama | Batas Operasi | Tindak Lanjut Berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M2 dinyatakan Layak Penuh untuk rute 5-35 km karena seluruh 5 uji wajib LULUS dan MAPE uji turun di bawah batas 5,0%. Latihan terarah (Bab 9.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'ringkasan status siap pakai' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 9.E berhenti pada aspek 'ringkasan status siap pakai'; konsep pendahulunya berada di subbab Bab 9.D (Perbandingan versi berdampingan), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 10 (Iterasi perbaikan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat laporan penutup pada Bab 16 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup tabel tanpa satu kalimat keputusan yang jelas mengenai boleh atau tidaknya model dipakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Iterasi perbaikan</h2></summary>

<p><strong>Catatan:</strong> Menjalankan siklus diagnosis, perumusan hipotesis revisi, perubahan terkendali, dan pengujian ulang hingga model memenuhi ambang.</p>

  <details>
  <summary><h3>A. Diagnosis akar masalah dari galat</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 10.A membahas 'diagnosis akar masalah dari galat' secara praktis dalam rangkaian Bab 10: Iterasi perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyebab galat berupa bias sistematis, missing variable, noise data, atau kesalahan implementasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa grafik residu terhadap variabel masukan untuk melihat pola lengkung atau kipas.</li>
    <li>Memeriksa tanda bias rata-rata dan fraksi bias^2 / MSE.</li>
    <li>Memverifikasi kembali kode rumus dan satuan sebelum menyalahkan konsep model.</li>
    <li>Menyusun satu kalimat pernyataan diagnosis yang spesifik dan teruji.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagnosis model adalah langkah menerjemahkan pola statistik residu menjadi kelemahan struktural atau asumsi tertentu yang dapat diperbaiki (Giordano et al., 2014; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peta cepat: residu melengkung -> tambah suku nonlinier; bias konstan -> kalibrasi intersep; residu acak lebar -> periksa peubah baru atau kualitas data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M1 mencatat bias uji -3,67 mnt dengan galat makin negatif pada d = 28 km dan 35 km, menandakan perlunya tambahan efek kemacetan kuadratik terhadap jarak. Latihan terarah (Bab 10.A): terapkan perhitungan 'diagnosis akar masalah dari galat' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 10, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 10.A berhenti pada aspek 'diagnosis akar masalah dari galat'; konsep pendahulunya berada di Bab 9 (Tabel uji validasi), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 10.B (Merumuskan revisi minimal yang terarah).</p>

  <h4>Keterkaitan</h4>
  <p>Mengambil masukan langsung dari Bab 6D dan pola matriks Bab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah banyak fitur acak tanpa memahami pola residu yang muncul.</p>

  </details>

  <details>
  <summary><h3>B. Merumuskan revisi minimal yang terarah</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 10.B membahas 'merumuskan revisi minimal yang terarah' secara praktis dalam rangkaian Bab 10: Iterasi perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih satu perubahan struktural atau kalibrasi paling kecil yang langsung menjawab diagnosis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah satu komponen utama per iterasi agar dampak sebab-akibat jelas.</li>
    <li>Mempertahankan kejelasan makna fisis pada setiap parameter baru yang ditambahkan.</li>
    <li>Menghitung ulang dimensi dan satuan setiap suku baru sebelum implementasi.</li>
    <li>Menentukan ekspektasi perubahan metrik sebelum menjalankan pengujian ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan terkendali (controlled iteration) membatasi modifikasi pada satu hipotesis revisi per putaran sehingga sumber perbaikan dapat dibuktikan secara pasti (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk revisi M2: t = a + b*d + c*d^2, dengan c &gt; 0 bernilai kecil berdimensi menit/km^2 untuk menangkap efek perlambatan pada jarak jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambah suku 0,009*d^2 dengan b disesuaikan ke 1,50 menit/km langsung mempertahankan makna fisis jarak dasar sekaligus memodelkan kenaikan kemacetan. Latihan terarah (Bab 10.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'merumuskan revisi minimal yang terarah' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 10.B berhenti pada aspek 'merumuskan revisi minimal yang terarah'; konsep pendahulunya berada di subbab Bab 10.A (Diagnosis akar masalah dari galat), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 10.C (Kalibrasi ulang tanpa mengintip data uji).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat prinsip parsimoni yang dibahas pada Bab 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah rumus, dataset, dan metode evaluasi secara bersamaan dalam satu iterasi.</p>

  </details>

  <details>
  <summary><h3>C. Kalibrasi ulang tanpa mengintip data uji</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 10.C membahas 'kalibrasi ulang tanpa mengintip data uji' secara praktis dalam rangkaian Bab 10: Iterasi perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga integritas evaluasi dengan hanya mengestimasi parameter baru menggunakan data latih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melakukan estimasi ulang parameter pada data latih atau validasi silang.</li>
    <li>Menahan himpunan data uji akhir tetap bersih untuk memverifikasi generasi baru model.</li>
    <li>Mencatat setiap versi model yang gagal maupun berhasil agar tidak mengulang jalan buntu.</li>
    <li>Mengantisipasi kebocoran data (data leakage) jika ambang atau fitur dihitung dari seluruh dataset.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin pemisahan latih-uji mencegah bias seleksi akibat terlalu sering mengoptimalkan parameter pada himpunan uji yang sama (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur ketat: Diagnosis -> Revisi pada data latih -> Kunci parameter -> Uji ulang pada data uji -> Catat di tabel Bab 9.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah parameter M2 dikunci (a = 6, b = 1,5, c = 0,009), baru seluruh 4 rute uji dievaluasi ulang untuk memperoleh skor objektif. Latihan terarah (Bab 10.C): terapkan perhitungan 'kalibrasi ulang tanpa mengintip data uji' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 10, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 10.C berhenti pada aspek 'kalibrasi ulang tanpa mengintip data uji'; konsep pendahulunya berada di subbab Bab 10.B (Merumuskan revisi minimal yang terarah), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 10.D (Verifikasi ulang semua gerbang validasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi aturan data baru sejak Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel koefisien c sampai galat di 4 titik uji persis nol sehingga model gagal di rute baru berikutnya.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi ulang semua gerbang validasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 10.D membahas 'verifikasi ulang semua gerbang validasi' secara praktis dalam rangkaian Bab 10: Iterasi perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan ulang seluruh daftar uji dari Bab 3 sampai Bab 8 pada model versi terbaru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan suku baru tidak melanggar konsistensi satuan dan kasus ekstrem.</li>
    <li>Mengecek ulang kelogisan perilaku model di batas bawah dan batas atas rentang.</li>
    <li>Memperbarui analisis kepekaan bila terdapat parameter baru.</li>
    <li>Membandingkan seluruh metrik versi terbaru terhadap versi sebelumnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi ulang penuh (full re-validation) memastikan perbaikan pada satu metrik tidak menimbulkan cacat tersembunyi di aspek lain (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan cek berurutan: satuan -> d=0 -> d=50 (batas atas) -> MAPE/RMSE/Bias uji -> kepekaan parameter c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M2 memperbaiki MAPE uji dari 6,70% menjadi 1,27% dan Bias dari -3,67 menjadi -0,43 mnt, serta tetap wajar pada d = 0 (6,0 mnt). Latihan terarah (Bab 10.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'verifikasi ulang semua gerbang validasi' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 10.D berhenti pada aspek 'verifikasi ulang semua gerbang validasi'; konsep pendahulunya berada di subbab Bab 10.C (Kalibrasi ulang tanpa mengintip data uji), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 10.E (Kriteria berhenti dan pencatatan versi).</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan baris pembanding baru pada tabel validasi Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek ulang metrik yang gagal dan lupa menguji dimensi serta kasus ekstrem suku baru.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria berhenti dan pencatatan versi</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 10.E membahas 'kriteria berhenti dan pencatatan versi' secara praktis dalam rangkaian Bab 10: Iterasi perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan iterasi harus dihentikan dan bagaimana menyimpan jejak perubahan antar versi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghentikan iterasi ketika semua uji wajib lulus dan ambang ketepatan tercapai.</li>
    <li>Menghentikan sementara bila perbaikan tambahan membutuhkan data baru yang belum tersedia.</li>
    <li>Memberi nomor versi yang jelas (M1, M2, M3) beserta ringkasan perubahan utama.</li>
    <li>Menyimpan versi terakhir yang lulus sebagai dasar operasional dan dokumentasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengelolaan versi model (model versioning) memungkinkan tim melacak alasan setiap keputusan desain dan kembali ke versi stabil jika diperlukan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan stop: (semua uji wajib LULUS AND MAPE &le; ambang) OR (biaya revisi &gt; nilai manfaat perbaikan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Iterasi dihentikan di versi M2 karena galat maksimum sudah sangat kecil, semua gerbang lulus, dan penambahan suku pangkat tiga tidak lagi relevan secara fisik. Latihan terarah (Bab 10.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'kriteria berhenti dan pencatatan versi' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 10.E berhenti pada aspek 'kriteria berhenti dan pencatatan versi'; konsep pendahulunya berada di subbab Bab 10.D (Verifikasi ulang semua gerbang validasi), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 11 (Kesalahan umum validasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus iterasi yang kelak digabung menyeluruh pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa berkas model lama tanpa menyimpan riwayat versi dan alasan revisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum validasi</h2></summary>

<p><strong>Catatan:</strong> Mengenali jebakan konseptual dan prosedural yang paling sering membuat hasil validasi tampak bagus padahal rapuh di lapangan.</p>

  <details>
  <summary><h3>A. Overfitting dan hafalan data latih</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 11.A membahas 'overfitting dan hafalan data latih' secara praktis dalam rangkaian Bab 11: Kesalahan umum validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi model yang terlalu rumit sehingga mengikuti derau acak data latih dan buruk di data baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan celah antara galat latih dan galat uji secara langsung.</li>
    <li>Waspada bila jumlah parameter mendekati jumlah titik pengamatan.</li>
    <li>Memeriksa perilaku osilasi ekstrem di antara dua titik data latih.</li>
    <li>Menyederhanakan bentuk fungsional bila celah generalisasi melebar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overfitting terjadi ketika model menangkap variasi acak pada sampel latih sebagai pola sejati sehingga kinerja pada data baru merosot tajam (Giordano et al., 2014; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator awal: rasio RMSE_uji / RMSE_latih >> 1,5 disertai bentuk kurva bergelombang tidak wajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghubungkan 5 titik latih rute dengan polinomial derajat 4 menghasilkan galat latih 0,00 mnt tetapi prediksi di d = 35 km bisa melenceng puluhan menit. Latihan terarah (Bab 11.A): terapkan perhitungan 'overfitting dan hafalan data latih' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 11, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 11.A berhenti pada aspek 'overfitting dan hafalan data latih'; konsep pendahulunya berada di Bab 10 (Iterasi perbaikan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 11.B (Kebocoran data ke proses pelatihan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi antitesis prinsip parsimoni pada Bab 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Merayakan skor R^2 = 1,00 pada data latih tanpa memeriksa performa di luar sampel.</p>

  </details>

  <details>
  <summary><h3>B. Kebocoran data ke proses pelatihan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 11.B membahas 'kebocoran data ke proses pelatihan' secara praktis dalam rangkaian Bab 11: Kesalahan umum validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah informasi dari masa depan atau data uji ikut masuk ke dalam penyetelan parameter maupun fitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan pembagian data latih dan uji dilakukan sebelum perhitungan statistik ringkas.</li>
    <li>Memisahkan urutan waktu pada data deret waktu (latih = masa lalu, uji = masa depan).</li>
    <li>Menghindari penormalan seluruh dataset sebelum memotong bagian uji.</li>
    <li>Memeriksa apakah variabel masukan benar-benar tersedia pada saat prediksi dibuat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebocoran data (data leakage) membuat estimasi kinerja uji menjadi terlalu optimistis dan tidak mungkin tercapai saat model dipakai nyata (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol aman: Split dulu -> hitung parameter/rata-rata hanya di data latih -> terapkan transformasi itu ke data uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model banjir memakai data tinggi muka air hilir jam t+1 untuk memprediksi debit jam t, skor uji tampak tinggi tetapi tidak dapat dipakai untuk peringatan dini. Latihan terarah (Bab 11.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'kebocoran data ke proses pelatihan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 11.B berhenti pada aspek 'kebocoran data ke proses pelatihan'; konsep pendahulunya berada di subbab Bab 11.A (Overfitting dan hafalan data latih), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 11.C (Mengabaikan uji dimensi dan batas fisik).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur pengujian data baru di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengacak data deret waktu sehingga hari esok dipakai untuk melatih model yang menguji hari ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan uji dimensi dan batas fisik</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 11.C membahas 'mengabaikan uji dimensi dan batas fisik' secara praktis dalam rangkaian Bab 11: Kesalahan umum validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahaya hanya mengandalkan skor numerik rendah sementara rumus sebenarnya tidak konsisten secara fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mewaspadai korelasi kebetulan pada rumus yang mencampur satuan berbeda.</li>
    <li>Memeriksa potensi nilai keluaran negatif untuk besaran waktu, debit, atau jarak.</li>
    <li>Memastikan konstanta empiris memiliki satuan penyeimbang yang jelas.</li>
    <li>Menjadikan uji dimensi sebagai gerbang awal sebelum mengevaluasi skor metrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validitas struktural menuntut keselarasan dimensi dan hukum fisik agar model tidak gagal total saat lingkungan berubah (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist singkat: periksa satuan tiap suku, cek tanda keluaran, cek perilaku di titik nol dan batas atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rumus empiris yang memberi prediksi debit -4,2 m^3/s saat hujan ringan jelas cacat struktural walaupun MAE rata-ratanya mungkin tampak sedang. Latihan terarah (Bab 11.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'mengabaikan uji dimensi dan batas fisik' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 11.C berhenti pada aspek 'mengabaikan uji dimensi dan batas fisik'; konsep pendahulunya berada di subbab Bab 11.B (Kebocoran data ke proses pelatihan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 11.D (Bias konfirmasi dan pemilihan metrik sepihak).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum risiko kegagalan yang dicegah oleh Bab 4 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai persamaan regresi perangkat lunak tanpa mengecek kewajaran fisiknya.</p>

  </details>

  <details>
  <summary><h3>D. Bias konfirmasi dan pemilihan metrik sepihak</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 11.D membahas 'bias konfirmasi dan pemilihan metrik sepihak' secara praktis dalam rangkaian Bab 11: Kesalahan umum validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kecenderungan memilih hanya titik uji atau metrik yang mendukung model favorit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan metrik dan himpunan uji sebelum perbandingan model dimulai.</li>
    <li>Melaporkan minimal dua metrik berbeda (misalnya MAE dan galat maksimum atau RMSE).</li>
    <li>Menjaga pencatatan jujur atas pencilan dan kasus ketika model gagal.</li>
    <li>Meminta tinjauan silang rekan untuk memeriksa asumsi yang terlewat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metrik selektif (cherry-picking) menutupi risiko operasional pada kelompok kasus ekstrem atau subkelompok tertentu (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standar pelaporan: selalu tampilkan Bias, MAE, RMSE, MAPE, dan Galat Maksimum bersama-sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model bisa memiliki MAPE rendah karena dominasi rute panjang, padahal meleset besar secara relatif pada rute pendek 5 km. Latihan terarah (Bab 11.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'bias konfirmasi dan pemilihan metrik sepihak' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 11.D berhenti pada aspek 'bias konfirmasi dan pemilihan metrik sepihak'; konsep pendahulunya berada di subbab Bab 11.C (Mengabaikan uji dimensi dan batas fisik), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 11.E (Daftar periksa anti-jebakan validasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga objektivitas lembar kriteria tertulis pada Bab 7E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus satu titik data yang meleset besar dari laporan akhir hanya karena 'mengganggu rata-rata'.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa anti-jebakan validasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 11.E membahas 'daftar periksa anti-jebakan validasi' secara praktis dalam rangkaian Bab 11: Kesalahan umum validasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa cepat 5 butir yang harus ditinjau sebelum hasil validasi dinyatakan selesai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data uji benar-benar terpisah dan tidak pernah dipakai menyetel parameter.</li>
    <li>Semua suku rumus lolos uji satuan dan dimensi.</li>
    <li>Kasus ekstrem dan kewajaran sudah diperiksa secara eksplisit.</li>
    <li>Laporan memuat metrik bias, rata-rata, dan maksimum sekaligus.</li>
    <li>Versi, tanggal, dan batasan rentang pemakaian terdokumentasi rapi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa pra-rilis menurunkan risiko kesalahan manusia yang berulang pada tahapan akhir validasi (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri status centang [OK] atau [PERBAIKI] pada setiap butir sebelum lanjut ke keputusan pemakaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada evaluasi M2, kelima butir anti-jebakan terpenuhi sebelum model disetujui untuk estimasi waktu tempuh kurir. Latihan terarah (Bab 11.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'daftar periksa anti-jebakan validasi' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 11.E berhenti pada aspek 'daftar periksa anti-jebakan validasi'; konsep pendahulunya berada di subbab Bab 11.D (Bias konfirmasi dan pemilihan metrik sepihak), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 12 (Latihan uji data baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi persiapan terakhir menuju latihan uji terapan di Bab 12 hingga Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan validasi selesai hanya berdasarkan satu angka akurasi tanpa meninjau daftar periksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan uji data baru</h2></summary>

<p><strong>Catatan:</strong> Memandu latihan perhitungan penuh menguji model pada dataset baru dari residu, bias, MAE, RMSE, hingga MAPE dan kesimpulan kelayakan.</p>

  <details>
  <summary><h3>A. Menyiapkan lembar hitung data uji</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 12.A membahas 'menyiapkan lembar hitung data uji' secara praktis dalam rangkaian Bab 12: Latihan uji data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel kosong terstruktur berisi nilai masukan, pengamatan aktual, prediksi model, dan kolom galat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan kolom pengamatan aktual (y_i) dan keluaran model (y_hat_i) dengan satuan jelas.</li>
    <li>Menambahkan kolom turunan: e_i, |e_i|, e_i^2, dan |e_i|/y_i.</li>
    <li>Memastikan urutan baris jelas dan setiap nilai diberi penanda sumber pengukuran.</li>
    <li>Menghindari pembulatan terlalu dini pada kolom antara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kerja residu meminimalkan kesalahan hitung aritmetika dan mempercepat pengecekan ulang setiap metrik validasi (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisi baku: e_i = y_hat_i - y_i (positif = terlalu tinggi, negatif = terlalu rendah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat rute uji baru: d = [12, 18, 28, 35] km dengan waktu aktual y = [26,0; 36,5; 55,0; 70,0] menit. Latihan terarah (Bab 12.A): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menyiapkan lembar hitung data uji' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 12.A berhenti pada aspek 'menyiapkan lembar hitung data uji'; konsep pendahulunya berada di Bab 11 (Kesalahan umum validasi), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 12.B (Menghitung prediksi dan residu model awal).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan prosedur evaluasi data baru dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan setiap residu ke bilangan bulat sebelum dikuadratkan untuk RMSE.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung prediksi dan residu model awal</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 12.B membahas 'menghitung prediksi dan residu model awal' secara praktis dalam rangkaian Bab 12: Latihan uji data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan perhitungan langkah demi langkah model M1 pada keempat rute uji baru dan membaca polanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan setiap nilai d ke rumus M1: t = 6 + 1,6d.</li>
    <li>Menghitung selisih e_i = y_hat_i - y_i pada tiap baris.</li>
    <li>Mengamati perubahan tanda dan besar galat seiring bertambahnya jarak d.</li>
    <li>Menandai titik dengan galat terbesar untuk diinvestigasi lebih lanjut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan residu per titik mengungkap informasi struktural yang tidak terlihat dalam satu angka rata-rata (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi langsung: pada d=12 -> 25,20; d=18 -> 34,80; d=28 -> 50,80; d=35 -> 62,00 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Residu M1: [-0,80; -1,70; -4,20; -8,00] menit; seluruhnya bertanda negatif dan membesar cepat saat d &ge; 28 km. Latihan terarah (Bab 12.B): terapkan perhitungan 'menghitung prediksi dan residu model awal' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 12, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 12.B berhenti pada aspek 'menghitung prediksi dan residu model awal'; konsep pendahulunya berada di subbab Bab 12.A (Menyiapkan lembar hitung data uji), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 12.C (Menghitung metrik ringkas M1).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi bukti empiris untuk diagnosis bias pada Bab 6 dan Bab 10A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan pengurangan (aktual - prediksi) tanpa mengubah interpretasi tanda bias.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung metrik ringkas M1</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 12.C membahas 'menghitung metrik ringkas m1' secara praktis dalam rangkaian Bab 12: Latihan uji data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai Bias, MAE, RMSE, MAPE, dan Galat Maksimum model M1 dari kolom tabel kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjumlahkan nilai e_i, |e_i|, e_i^2, dan |e_i|/y_i lalu membagi dengan n = 4.</li>
    <li>Mengambil akar kuadrat dari MSE untuk memperoleh RMSE.</li>
    <li>Mengonversi MAPE ke format persen dengan ketelitian dua angka desimal.</li>
    <li>Memeriksa kewajaran urutan: MAE &le; RMSE &le; Galat Maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan urutan MAE &le; RMSE &le; |e|_max menjadi uji cepat anti-kesalahan hitung manual (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung: Bias = sum(e_i)/n; MAE = sum(|e_i|)/n; RMSE = sqrt(sum(e_i^2)/n); MAPE = (1/n)*sum(|e_i|/y_i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil M1 pada data uji: Bias = -3,67 mnt, MAE = 3,67 mnt, RMSE = 4,61 mnt, MAPE = 6,70%, Galat Maks = 8,00 mnt. Latihan terarah (Bab 12.C): terapkan perhitungan 'menghitung metrik ringkas m1' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 12, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 12.C berhenti pada aspek 'menghitung metrik ringkas m1'; konsep pendahulunya berada di subbab Bab 12.B (Menghitung prediksi dan residu model awal), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 12.D (Menguji model revisi M2 pada data yang sama).</p>

  <h4>Keterkaitan</h4>
  <p>Mengisi baris data uji pada matriks validasi Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menarik akar kuadrat sehingga melaporkan nilai MSE sebagai RMSE.</p>

  </details>

  <details>
  <summary><h3>D. Menguji model revisi M2 pada data yang sama</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 12.D membahas 'menguji model revisi m2 pada data yang sama' secara praktis dalam rangkaian Bab 12: Latihan uji data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulangi seluruh perhitungan residu dan metrik untuk model revisi M2 agar perbandingan bersifat setara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengevaluasi M2: t = 6 + 1,5d + 0,009d^2 pada keempat rute yang persis sama.</li>
    <li>Menghitung residu, Bias, MAE, RMSE, MAPE, dan Galat Maksimum M2.</li>
    <li>Menghitung persentase penurunan galat dari M1 ke M2.</li>
    <li>Memastikan seluruh metrik tetap mengikuti urutan wajar MAE &le; RMSE &le; |e|_max.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan berpasangan pada himpunan uji identik memastikan perbedaan skor murni berasal dari kualitas model (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi M2: pada d=12 -> 25,30; d=18 -> 35,92; d=28 -> 55,06; d=35 -> 69,53 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil M2 pada data uji: Bias = -0,43 mnt, MAE = 0,45 mnt, RMSE = 0,52 mnt, MAPE = 1,27%, Galat Maks = 0,70 mnt. Latihan terarah (Bab 12.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menguji model revisi m2 pada data yang sama' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 12.D berhenti pada aspek 'menguji model revisi m2 pada data yang sama'; konsep pendahulunya berada di subbab Bab 12.C (Menghitung metrik ringkas M1), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 12.E (Menyusun putusan latihan data baru).</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan efektivitas revisi nonlinier yang dibahas di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai subset data uji berbeda untuk M2 karena satu titik sulit diprediksi.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun putusan latihan data baru</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 12.E membahas 'menyusun putusan latihan data baru' secara praktis dalam rangkaian Bab 12: Latihan uji data baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum perbandingan M1 vs M2 dalam satu simpulan singkat yang menjawab apakah model memenuhi ambang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan setiap metrik terhadap ambang keputusan (MAPE &le; 5,0%, maks &le; 3,0 mnt).</li>
    <li>Menjelaskan secara fisik mengapa M2 berhasil mengurangi bias negatif.</li>
    <li>Mencatat batas rentang validitas (5-35 km) yang didukung data.</li>
    <li>Menyarankan satu titik data uji tambahan yang layak dikumpulkan berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan validasi ditutup dengan keputusan teknis berbasis angka dan rekomendasi pengumpulan data lanjutan (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpulan memuat: versi terbaik, bukti metrik kunci, status terhadap ambang, dan batas rentang berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M2 dipilih karena memangkas RMSE sebesar 88,82% dan membawa MAPE turun jauh di bawah 5,0% pada rute 12-35 km. Latihan terarah (Bab 12.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menyusun putusan latihan data baru' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 12.E berhenti pada aspek 'menyusun putusan latihan data baru'; konsep pendahulunya berada di subbab Bab 12.D (Menguji model revisi M2 pada data yang sama), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 13 (Latihan kepekaan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi latihan kepekaan pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan dua tabel angka tanpa menyimpulkan model mana yang harus dipilih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan kepekaan</h2></summary>

<p><strong>Catatan:</strong> Mempraktikkan perhitungan perubahan satu parameter, elastisitas, peringkat tornado, dan uji skenario gabungan pada model waktu tempuh dan banjir.</p>

  <details>
  <summary><h3>A. Menyusun titik dasar dan variasi parameter</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 13.A membahas 'menyusun titik dasar dan variasi parameter' secara praktis dalam rangkaian Bab 13: Latihan kepekaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi acuan (baseline) dan variasi persen yang simetris untuk setiap parameter uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan satu titik masukan acuan yang mewakili operasi harian normal.</li>
    <li>Menghitung nilai rendah (-10%) dan tinggi (+10%) bagi setiap parameter.</li>
    <li>Memastikan hanya satu parameter yang berubah pada setiap baris perhitungan OAT.</li>
    <li>Mencatat satuan tiap parameter agar interpretasi tidak tertukar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik dasar analisis kepekaan bertindak sebagai jangkar perbandingan agar besar dampak pergeseran parameter terukur objektif (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p_rendah = p_0 * (1 - 0,10); p_tinggi = p_0 * (1 + 0,10).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model banjir Q = C*I*A/3,6 di titik dasar C = 0,65, I = 80 mm/jam, A = 2,4 km^2, diperoleh Q_0 = 34,67 m^3/s. Latihan terarah (Bab 13.A): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menyusun titik dasar dan variasi parameter' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 13.A berhenti pada aspek 'menyusun titik dasar dan variasi parameter'; konsep pendahulunya berada di Bab 12 (Latihan uji data baru), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 13.B (Menghitung dampak parameter satu per satu).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka kepekaan Bab 8 ke latihan hitung terpandu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan titik dasar yang tidak berada di dalam rentang operasi wajar.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung dampak parameter satu per satu</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 13.B membahas 'menghitung dampak parameter satu per satu' secara praktis dalam rangkaian Bab 13: Latihan kepekaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keluaran model pada batas bawah dan batas atas untuk setiap parameter secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung y_rendah dan y_tinggi untuk parameter pertama sambil mengunci parameter lain.</li>
    <li>Mengulangi langkah yang sama untuk parameter kedua dan ketiga.</li>
    <li>Menghitung rentang dampak Delta y = y_tinggi - y_rendah.</li>
    <li>Memeriksa apakah deviasi atas dan bawah bersifat simetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji satu-per-satu mengisolasi kontribusi masing-masing parameter terhadap ketidakpastian keluaran akhir (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada M1 (d = 25 km, t_0 = 46,00 mnt): Delta t(b +-10%) = 4,00 mnt * 2 = 8,00 mnt; Delta t(a +-10%) = 0,60 mnt * 2 = 1,20 mnt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rentang keluaran M1: b menghasilkan [42,00; 50,00] mnt (lebar 8,00 mnt), sedangkan a menghasilkan [45,40; 46,60] mnt (lebar 1,20 mnt). Latihan terarah (Bab 13.B): terapkan perhitungan 'menghitung dampak parameter satu per satu' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 13, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 13.B berhenti pada aspek 'menghitung dampak parameter satu per satu'; konsep pendahulunya berada di subbab Bab 13.A (Menyusun titik dasar dan variasi parameter), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 13.C (Menghitung elastisitas tanpa satuan).</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan bahan baku numerik untuk penyusunan peringkat tornado.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan parameter pertama ke nilai dasar saat mulai menguji parameter kedua.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung elastisitas tanpa satuan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 13.C membahas 'menghitung elastisitas tanpa satuan' secara praktis dalam rangkaian Bab 13: Latihan kepekaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi rentang keluaran menjadi elastisitas S sehingga sensitivitas antar parameter dapat diurutkan langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rasio perubahan relatif keluaran dibagi rasio perubahan relatif parameter.</li>
    <li>Mengidentifikasi parameter dengan |S| = 1 pada model perkalian murni.</li>
    <li>Membandingkan elastisitas antar jarak pendek dan jarak jauh pada M2.</li>
    <li>Menyimpulkan parameter mana yang paling perlu dijaga presisi pengukurannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model linear t = a + b*d, elastisitas bergantung pada lokasi titik uji d; sedangkan pada model perkalian murni Q = C*I*A/3,6, elastisitas tiap faktor bernilai tetap 1,00 (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Elastisitas diskret: S = ((y_tinggi - y_rendah) / (2*y_0)) / 0,10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk M1 di d = 25 km: S_b = 0,87, S_a = 0,13. Untuk model banjir Q, S_C = S_I = S_A = 1,00. Latihan terarah (Bab 13.C): terapkan perhitungan 'menghitung elastisitas tanpa satuan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 13, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 13.C berhenti pada aspek 'menghitung elastisitas tanpa satuan'; konsep pendahulunya berada di subbab Bab 13.B (Menghitung dampak parameter satu per satu), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 13.D (Menguji skenario gabungan terburuk).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa prioritas pengumpulan data harus berbasis elastisitas lokal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap elastisitas pada d = 25 km akan tetap sama pada d = 5 km.</p>

  </details>

  <details>
  <summary><h3>D. Menguji skenario gabungan terburuk</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 13.D membahas 'menguji skenario gabungan terburuk' secara praktis dalam rangkaian Bab 13: Latihan kepekaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan perhitungan kombinasi ketika semua parameter pengungkit bergeser ke arah yang paling berisiko.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih kombinasi nilai ekstrem yang meningkatkan risiko operasional.</li>
    <li>Membandingkan hasil skenario gabungan terhadap jumlah dampak tunggal.</li>
    <li>Menilai apakah keluaran gabungan melampaui batas kapasitas infrastruktur.</li>
    <li>Mendokumentasikan margin cadangan yang diperlukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skenario gabungan mengungkap efek penggandaan (multiplicative amplification) yang tersembunyi pada analisis satu-per-satu (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh banjir (+10% pada C dan I serentak): Q_gab = (0,65*1,1)*(80*1,1)*2,4/3,6 = 41,95 m^3/s (+21,0%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan 10% pada koefisien limpasan C bersama hujan 10% lebih deras menaikkan debit puncak dari 34,67 menjadi 41,95 m^3/s, melampaui penjumlahan dua dampak tunggal (+6,93 m^3/s). Latihan terarah (Bab 13.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menguji skenario gabungan terburuk' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 13.D berhenti pada aspek 'menguji skenario gabungan terburuk'; konsep pendahulunya berada di subbab Bab 13.C (Menghitung elastisitas tanpa satuan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 13.E (Menarik prioritas pengukuran lapangan).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi latihan OAT sebelum diterapkan pada kasus angkutan Bab 14 dan banjir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dampak persen tunggal secara naif (+10% + 10% = +20%) pada rumus perkalian.</p>

  </details>

  <details>
  <summary><h3>E. Menarik prioritas pengukuran lapangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 13.E membahas 'menarik prioritas pengukuran lapangan' secara praktis dalam rangkaian Bab 13: Latihan kepekaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan hasil peringkat kepekaan menjadi rencana perbaikan data yang hemat biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memfokuskan anggaran survei pada parameter dengan elastisitas dan ketidakpastian terbesar.</li>
    <li>Memakai nilai rata-rata standar untuk parameter berelastisitas rendah.</li>
    <li>Menyusun rekomendasi satu paragraf bagi tim pengumpul data.</li>
    <li>Menyimpan tabel sensitivitas bersama dokumentasi versi model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai praktis analisis kepekaan adalah mengarahkan sumber daya pengukuran terbatas ke parameter yang paling menentukan ketepatan keputusan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skor prioritas kualitatif = Elastisitas Relatif x Tingkat Ketidakpastian Data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model waktu tempuh jarak jauh, memperbaiki estimasi kemiringan b dan suku kemacetan c jauh lebih berdampak daripada mengukur ulang waktu tetap a. Latihan terarah (Bab 13.E): terapkan perhitungan 'menarik prioritas pengukuran lapangan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 13, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 13.E berhenti pada aspek 'menarik prioritas pengukuran lapangan'; konsep pendahulunya berada di subbab Bab 13.D (Menguji skenario gabungan terburuk), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 14 (Soal cerita menguji model angkutan).</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke soal cerita pengujian model angkutan pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu besar memperketat parameter yang elastisitasnya kurang dari 0,15.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita menguji model angkutan</h2></summary>

<p><strong>Catatan:</strong> Menyelesaikan rangkaian soal cerita nyata tentang estimasi waktu tempuh angkutan kota menggunakan seluruh langkah validasi.</p>

  <details>
  <summary><h3>A. Memahami konteks dan klaim model angkutan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 14.A membahas 'memahami konteks dan klaim model angkutan' secara praktis dalam rangkaian Bab 14: Soal cerita menguji model angkutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca deskripsi masalah angkutan kota untuk mengekstrak variabel, asumsi, dan janji kinerja model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi tujuan operasional (penjadwalan keberangkatan dan janji tiba).</li>
    <li>Mencatat batas klaim model yang diajukan pengembang.</li>
    <li>Menyusun daftar data pengamatan independen yang tersedia untuk pengujian.</li>
    <li>Menentukan ambang ketepatan yang relevan bagi penumpang dan operator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian soal cerita dimulai dengan memisahkan fakta pengamatan lapangan dari asumsi penyederhanaan yang dipakai pembuat model (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komponen masalah: Model M1 (t = 6 + 1,6d), target layanan MAPE &le; 5,0%, data uji 4 rute baru (12-35 km).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator logistik mengklaim M1 akurat untuk semua rute dalam kota; uji independen pada 4 rute baru langsung menguji klaim tersebut di rentang jarak panjang. Latihan terarah (Bab 14.A): terapkan perhitungan 'memahami konteks dan klaim model angkutan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 14, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 14.A berhenti pada aspek 'memahami konteks dan klaim model angkutan'; konsep pendahulunya berada di Bab 13 (Latihan kepekaan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 14.B (Uji kewajaran, dimensi, dan ekstrem rute).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh konsep Bab 2 hingga Bab 12 dalam satu skenario angkutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung angka tanpa memeriksa apakah satuan jarak (km) dan waktu (menit) seragam.</p>

  </details>

  <details>
  <summary><h3>B. Uji kewajaran, dimensi, dan ekstrem rute</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 14.B membahas 'uji kewajaran, dimensi, dan ekstrem rute' secara praktis dalam rangkaian Bab 14: Soal cerita menguji model angkutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kesehatan struktural rumus waktu tempuh angkutan sebelum melihat skor galat statistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memverifikasi satuan suku intersep (menit) dan suku jarak (menit/km x km = menit).</li>
    <li>Mengevaluasi perilaku model pada d = 0 km (waktu persiapan/tunggu minimum).</li>
    <li>Mengecek kelogisan kecepatan rata-rata implisit v = d / (t/60) pada rute 25 km.</li>
    <li>Memastikan waktu tempuh selalu bertambah secara monoton saat jarak meningkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan kecepatan implisit menguji apakah parameter matematis sesuai dengan realitas lalu lintas kota (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada M1 di d = 25 km: t = 46,00 mnt, sehingga kecepatan rata-rata termasuk tunggu = 25 / (46/60) = 32,6 km/jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada d = 0 km, M1 memberi 6,0 menit (wajar sebagai waktu muat awal); dimensi konsisten dan kecepatan 32,6 km/jam masuk akal untuk jalan kota biasa. Latihan terarah (Bab 14.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'uji kewajaran, dimensi, dan ekstrem rute' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 14.B berhenti pada aspek 'uji kewajaran, dimensi, dan ekstrem rute'; konsep pendahulunya berada di subbab Bab 14.A (Memahami konteks dan klaim model angkutan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 14.C (Menemukan kelemahan M1 di rute panjang).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin Bab 3, Bab 4, dan Bab 5 pada kasus transportasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek kewajaran kecepatan sehingga tidak sadar bila kecepatan implisit mencapai 180 km/jam.</p>

  </details>

  <details>
  <summary><h3>C. Menemukan kelemahan M1 di rute panjang</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 14.C membahas 'menemukan kelemahan m1 di rute panjang' secara praktis dalam rangkaian Bab 14: Soal cerita menguji model angkutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis residu rute baru dan menemukan bukti sistematis kemacetan pada jarak di atas 25 km.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan prediksi M1 terhadap catatan waktu aktual di rute 12, 18, 28, dan 35 km.</li>
    <li>Mengidentifikasi pertumbuhan galat negatif dari -0,80 mnt hingga -8,00 mnt.</li>
    <li>Menghitung RMSE, MAPE, dan Bias untuk membuktikan pelanggaran ambang.</li>
    <li>Menyusun hipotesis penyebab fisik berupa kemacetan kumulatif rute arteri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika galat selalu membesar satu arah seiring kenaikan masukan, pola itu mengisyaratkan adanya komponen struktural yang belum dimodelkan (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M1 data uji: Bias = -3,67 mnt, MAE = 3,67 mnt, RMSE = 4,61 mnt, MAPE = 6,70%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelanggaran ambang MAPE 5,0% dan galat -8,00 mnt pada rute 35 km cukup kuat untuk menolak pemakaian M1 pada rute panjang tanpa perbaikan. Latihan terarah (Bab 14.C): terapkan perhitungan 'menemukan kelemahan m1 di rute panjang' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 14, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 14.C berhenti pada aspek 'menemukan kelemahan m1 di rute panjang'; konsep pendahulunya berada di subbab Bab 14.B (Uji kewajaran, dimensi, dan ekstrem rute), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 14.D (Menguji perbaikan M2 dan kepekaan rute).</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang diagnosis residu Bab 10A dalam konteks soal cerita.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap keterlambatan 8 menit sebagai 'kebetulan lalu lintas' padahal tren negatifnya konsisten.</p>

  </details>

  <details>
  <summary><h3>D. Menguji perbaikan M2 dan kepekaan rute</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 14.D membahas 'menguji perbaikan m2 dan kepekaan rute' secara praktis dalam rangkaian Bab 14: Soal cerita menguji model angkutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan model kuadratik M2 pada soal cerita yang sama serta menilai kestabilan jadwalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ulang prediksi, residu, dan seluruh metrik pada M2.</li>
    <li>Membandingkan penurunan MAPE dan galat maksimum terhadap syarat layanan.</li>
    <li>Memeriksa apakah waktu tempuh M2 tetap wajar pada d = 0 km dan d = 35 km.</li>
    <li>Melakukan cek cepat dampak perubahan koefisien kemacetan c sebesar +-10%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model revisi hanya boleh menggantikan model awal jika lolos uji ketepatan sekaligus tetap wajar dan stabil terhadap variasi kecil parameter (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M2 data uji: Bias = -0,43 mnt, MAE = 0,45 mnt, RMSE = 0,52 mnt, MAPE = 1,27%, Maks = 0,70 mnt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan c sebesar +-10% pada d = 35 km hanya menggeser waktu tempuh +-1,10 menit, sehingga jadwal M2 tergolong stabil dan aman dipakai. Latihan terarah (Bab 14.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menguji perbaikan m2 dan kepekaan rute' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 14.D berhenti pada aspek 'menguji perbaikan m2 dan kepekaan rute'; konsep pendahulunya berada di subbab Bab 14.C (Menemukan kelemahan M1 di rute panjang), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 14.E (Menulis rekomendasi untuk operator angkutan).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penaksiran kelayakan menyeluruh pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan M2 pada rute antar-kota 120 km di mana suku kuadratik mulai meledak tidak realistis.</p>

  </details>

  <details>
  <summary><h3>E. Menulis rekomendasi untuk operator angkutan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 14.E membahas 'menulis rekomendasi untuk operator angkutan' secara praktis dalam rangkaian Bab 14: Soal cerita menguji model angkutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyampaikan hasil validasi dalam bahasa non-teknis yang langsung dapat dipakai pengelola armada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan model mana yang dipakai dan rentang jarak yang disetujui (5-35 km).</li>
    <li>Menyertakan batas cadangan waktu (buffer) praktis untuk jam sibuk.</li>
    <li>Menjelaskan kapan operator wajib mengevaluasi ulang model (misal saat pembukaan tol baru).</li>
    <li>Menyajikan perbandingan satu kalimat antara sebelum dan sesudah perbaikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komunikasi hasil validasi yang jernih menjembatani ketepatan matematis dengan keputusan bisnis sehari-hari (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format pesan: Status | Rekomendasi | Batas Berlaku | Pemicu Evaluasi Ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan M2 untuk estimasi rute 5-35 km dengan buffer 2 menit; evaluasi ulang setiap enam bulan atau ketika muncul jalur alternatif utama. Latihan terarah (Bab 14.E): terapkan perhitungan 'menulis rekomendasi untuk operator angkutan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 14, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 14.E berhenti pada aspek 'menulis rekomendasi untuk operator angkutan'; konsep pendahulunya berada di subbab Bab 14.D (Menguji perbaikan M2 dan kepekaan rute), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 15 (Menaksir kelayakan model).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan komunikasi sebelum Bab 16 membahas keputusan pemakaian formal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan rumus dan angka mentah tanpa menjelaskan batas jarak yang aman dipakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir kelayakan model</h2></summary>

<p><strong>Catatan:</strong> Menilai kelayakan menyeluruh sebuah model dengan menggabungkan skor ketepatan, stabilitas kepekaan, kesederhanaan, dan risiko batas data.</p>

  <details>
  <summary><h3>A. Rubrik penilaian empat pilar kelayakan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 15.A membahas 'rubrik penilaian empat pilar kelayakan' secara praktis dalam rangkaian Bab 15: Menaksir kelayakan model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rubrik evaluasi seimbang berbasis akurasi, validitas fisik, stabilitas, dan kemudahan pemakaian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memberi bobot proporsional pada setiap pilar sesuai tingkat kekritisan aplikasi.</li>
    <li>Menetapkan skor 1 sampai 3 (Gagal, Bersyarat, Layak) dengan indikator objektif.</li>
    <li>Menjadikan gagal pada pilar validitas fisik sebagai pemutus otomatis (veto).</li>
    <li>Menghitung skor akhir berbobot sebagai panduan rapat keputusan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rubrik multi-pilar mencegah satu metrik akurasi menutupi kelemahan di sisi stabilitas atau interpretabilitas (Dym, 2004; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat pilar: (1) Akurasi data baru, (2) Dimensi & kewajaran, (3) Stabilitas kepekaan, (4) Parsimoni & kemudahan audit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M2 memperoleh status Layak pada keempat pilar untuk rentang 5-35 km; M1 berstatus Bersyarat karena gagal pada pilar akurasi rute panjang. Latihan terarah (Bab 15.A): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'rubrik penilaian empat pilar kelayakan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 15.A berhenti pada aspek 'rubrik penilaian empat pilar kelayakan'; konsep pendahulunya berada di Bab 14 (Soal cerita menguji model angkutan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 15.B (Menilai keandalan di luar domain data).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan matriks teknis Bab 9 menjadi alat penilaian manajerial.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan skor rata-rata untuk meloloskan model yang jelas gagal uji dimensi.</p>

  </details>

  <details>
  <summary><h3>B. Menilai keandalan di luar domain data</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 15.B membahas 'menilai keandalan di luar domain data' secara praktis dalam rangkaian Bab 15: Menaksir kelayakan model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa batas ekstrapolasi model agar pengguna tidak mengira rumus akurat di segala kondisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi rentang minimum dan maksimum data yang pernah diuji.</li>
    <li>Menguji secara konseptual apakah pola fungsional masih berlaku jika masukan naik dua kali lipat.</li>
    <li>Memberi label peringatan keras untuk penggunaan di luar domain terverifikasi.</li>
    <li>Menentukan jarak aman untuk estimasi sementara sebelum data baru tersedia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain validitas (domain of validity) adalah wilayah masukan tempat bukti pengujian secara sah mendukung keandalan model (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan domain secara eksplisit: contoh 5 km &le; d &le; 35 km pada kondisi lalu lintas perkotaan normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun M2 akurat di 12-35 km, mengekstrapolasi suku 0,009*d^2 ke d = 150 km memberi tambahan 202,5 menit hanya dari kemacetan, yang jelas melampaui domain validitas. Latihan terarah (Bab 15.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menilai keandalan di luar domain data' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 15.B berhenti pada aspek 'menilai keandalan di luar domain data'; konsep pendahulunya berada di subbab Bab 15.A (Rubrik penilaian empat pilar kelayakan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 15.C (Membandingkan model sederhana vs kompleks).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat peringatan kasus ekstrem dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut model 'berlaku umum' tanpa mencantumkan batas minimum dan maksimum data uji.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan model sederhana vs kompleks</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 15.C membahas 'membandingkan model sederhana vs kompleks' secara praktis dalam rangkaian Bab 15: Menaksir kelayakan model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menimbang keuntungan akurasi tambahan terhadap risiko overfitting dan kesulitan pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjajarkan jumlah parameter, skor uji, dan kemudahan penjelasan di satu tabel.</li>
    <li>Menanyakan apakah model yang sedikit lebih rumit memang lolos ambang baru.</li>
    <li>Menilai apakah pengguna akhir dapat mengoperasikan dan mengecek model secara mandiri.</li>
    <li>Memilih model paling sederhana bila selisih kinerja tidak berarti bagi keputusan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterpahaman dan kestabilan jangka panjang sering lebih berharga daripada perbaikan kecil pada satu sampel uji (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan: delta RMSE, delta MAPE, tambahan jumlah parameter, dan risiko ekstrapolasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M2 hanya menambah 1 parameter dibandingkan M1 namun memangkas RMSE uji sebesar 88,82%, sehingga tambahan kompleksitasnya sangat terjustifikasi. Latihan terarah (Bab 15.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'membandingkan model sederhana vs kompleks' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 15.C berhenti pada aspek 'membandingkan model sederhana vs kompleks'; konsep pendahulunya berada di subbab Bab 15.B (Menilai keandalan di luar domain data), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 15.D (Mendeteksi kerapuhan terhadap pergeseran data).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kembali prinsip parsimoni Bab 7D pada tahap seleksi akhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih model dengan 10 parameter ketika model 3 parameter sudah melampaui semua ambang keputusan.</p>

  </details>

  <details>
  <summary><h3>D. Mendeteksi kerapuhan terhadap pergeseran data</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 15.D membahas 'mendeteksi kerapuhan terhadap pergeseran data' secara praktis dalam rangkaian Bab 15: Menaksir kelayakan model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah kinerja model akan cepat turun jika kondisi lapangan berubah musiman atau struktural.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi faktor eksternal yang dapat menggeser parameter (misal perubahan tata guna lahan atau cuaca).</li>
    <li>Menghubungkan parameter yang paling peka dengan risiko perubahan di dunia nyata.</li>
    <li>Menetapkan indikator peringatan dini (early warning trigger) untuk kalibrasi ulang.</li>
    <li>Menjadwalkan pemeriksaan berkala terhadap data pengamatan terbaru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model yang layak pakai selalu disertai rencana pemantauan agar penurunan ketepatan akibat pergeseran data (data drift) segera terdeteksi (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemicu revisi contoh: bila MAPE tiga bulan berturut-turut melampaui ambang 5,0%, mulai siklus validasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model drainase kota (Bab 18), peningkatan kawasan kedap air akan menaikkan koefisien limpasan C sehingga memerlukan kalibrasi berkala setiap beberapa tahun. Latihan terarah (Bab 15.D): terapkan perhitungan 'mendeteksi kerapuhan terhadap pergeseran data' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 15, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 15.D berhenti pada aspek 'mendeteksi kerapuhan terhadap pergeseran data'; konsep pendahulunya berada di subbab Bab 15.C (Membandingkan model sederhana vs kompleks), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 15.E (Menyusun kartu kelayakan satu halaman).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani penilaian kelayakan menuju tata kelola pemakaian di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap model yang lulus sekali akan tetap akurat selamanya tanpa pemantauan ulang.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun kartu kelayakan satu halaman</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 15.E membahas 'menyusun kartu kelayakan satu halaman' secara praktis dalam rangkaian Bab 15: Menaksir kelayakan model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh bukti kelayakan dalam satu lembar ringkas untuk memudahkan tinjauan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencantumkan nama versi, tujuan, dan domain validitas di bagian atas.</li>
    <li>Memasukkan tabel ringkas metrik uji utama dan status empat pilar.</li>
    <li>Menuliskan risiko utama yang diketahui serta batas larangan pemakaian.</li>
    <li>Menambahkan jadwal tinjauan ulang dan pemilik tanggung jawab model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lembar ringkasan validasi model mendokumentasikan kemampuan dan keterbatasan model secara transparan bagi pengambil keputusan maupun pengguna baru (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lima blok wajib: Identitas & Tujuan | Bukti Uji | Domain Berlaku | Batas & Risiko | Rencana Pemantauan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kartu kelayakan M2 menegaskan status Layak Penuh untuk rute 5-35 km, melarang ekstrapolasi &gt; 45 km, dan menjadwalkan audit ulang semesteran. Latihan terarah (Bab 15.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menyusun kartu kelayakan satu halaman' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 15.E berhenti pada aspek 'menyusun kartu kelayakan satu halaman'; konsep pendahulunya berada di subbab Bab 15.D (Mendeteksi kerapuhan terhadap pergeseran data), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 16 (Validasi dan keputusan pemakaian).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dokumen pendukung langsung bagi keputusan pemakaian di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil kelayakan hanya dalam obrolan tanpa catatan tertulis yang bisa dirujuk ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Validasi dan keputusan pemakaian</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan bukti validasi dengan pilihan keputusan nyata: pakai penuh, pakai bersyarat dengan pengaman, atau tunda untuk revisi.</p>

  <details>
  <summary><h3>A. Tiga pilihan keputusan pemakaian</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 16.A membahas 'tiga pilihan keputusan pemakaian' secara praktis dalam rangkaian Bab 16: Validasi dan keputusan pemakaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami struktur keputusan praktis berdasarkan tingkat risiko dan bukti kelayakan model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan opsi Go (pakai penuh), Conditional Go (pakai bersyarat), dan No-Go (tunda/revisi).</li>
    <li>Menyesuaikan tingkat pengawasan manusia pada setiap opsi keputusan.</li>
    <li>Menentukan syarat objektif agar model Conditional Go bisa naik kelas menjadi Go.</li>
    <li>Memastikan semua pihak memahami konsekuensi tiap pilihan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi bukan tujuan akhir, melainkan dasar rasional untuk memutuskan tingkat kepercayaan operasional yang pantas diberikan pada model (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan: Go jika semua uji wajib LULUS & risiko terkendali; Conditional Go jika galat sedang namun masih aman dengan batas operasi; No-Go jika uji fisik gagal atau galat kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M1 cocok diberi status Conditional Go hanya untuk rute &le; 18 km, sedangkan M2 dapat diberi status Go pada rentang 5-35 km. Latihan terarah (Bab 16.A): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'tiga pilihan keputusan pemakaian' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 16.A berhenti pada aspek 'tiga pilihan keputusan pemakaian'; konsep pendahulunya berada di Bab 15 (Menaksir kelayakan model), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 16.B (Merancang pengaman operasional).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan ambang bertingkat dari Bab 7C ke tata kelola nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan pemakaian penuh model No-Go hanya karena tenggat waktu proyek sudah dekat.</p>

  </details>

  <details>
  <summary><h3>B. Merancang pengaman operasional</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 16.B membahas 'merancang pengaman operasional' secara praktis dalam rangkaian Bab 16: Validasi dan keputusan pemakaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan langkah mitigasi teknis maupun prosedural saat model dipakai dengan syarat tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan margin cadangan (safety factor) untuk keputusan berisiko asimetris.</li>
    <li>Memasang batas peringatan otomatis jika nilai masukan keluar dari domain validitas.</li>
    <li>Menyertakan mekanisme tinjauan manual untuk kasus bernilai ekstrem.</li>
    <li>Menyusun prosedur cadangan (fallback) bila keluaran model tampak tidak wajar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas kendali operasional menjaga agar keterbatasan model yang sudah diketahui tidak berubah menjadi kegagalan lapangan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh guardrail: jika d &gt; 35 km, tampilkan peringatan 'di luar rentang uji' dan aktifkan estimasi manual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem peringatan banjir, ambang kapasitas saluran dikurangi margin cadangan 15% untuk mengantisipasi ketidakpastian koefisien limpasan C. Latihan terarah (Bab 16.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'merancang pengaman operasional' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 16.B berhenti pada aspek 'merancang pengaman operasional'; konsep pendahulunya berada di subbab Bab 16.A (Tiga pilihan keputusan pemakaian), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 16.C (Mengomunikasikan ketidakpastian secara jujur).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis biaya asimetris Bab 7B dengan praktik lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan keterbatasan model dari operator yang menjalankan sistem setiap hari.</p>

  </details>

  <details>
  <summary><h3>C. Mengomunikasikan ketidakpastian secara jujur</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 16.C membahas 'mengomunikasikan ketidakpastian secara jujur' secara praktis dalam rangkaian Bab 16: Validasi dan keputusan pemakaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan prediksi dalam bentuk rentang yang bermakna, bukan angka tunggal yang terkesan pasti mutlak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah prediksi titik menjadi interval sederhana berbasis MAE atau RMSE uji.</li>
    <li>Menyesuaikan bahasa penyampaian agar mudah dimengerti pengambil keputusan awam.</li>
    <li>Membedakan ketidakpastian pengukuran data dari ketidakpastian rumus model.</li>
    <li>Menghindari klaim ketepatan berlebihan seperti 'pasti tepat 100%'.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan ketidakpastian membangun kepercayaan jangka panjang karena pengguna dapat merencanakan cadangan secara realistis (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interval sederhana: prediksi +- 1,5 * RMSE_uji (atau +- galat maksimum uji untuk batas konservatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan M2 (RMSE uji = 0,52 mnt), prediksi rute 28 km sebaiknya disampaikan sebagai 'sekitar 55 menit (rentang 54-56 menit)', bukan angka kaku '55,06 menit'. Latihan terarah (Bab 16.C): terapkan perhitungan 'mengomunikasikan ketidakpastian secara jujur' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 16, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 16.C berhenti pada aspek 'mengomunikasikan ketidakpastian secara jujur'; konsep pendahulunya berada di subbab Bab 16.B (Merancang pengaman operasional), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 16.D (Menyusun rencana pemantauan pasca-rilis).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan prinsip angka signifikan Bab 6C ke komunikasi keputusan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan 4 angka di belakang koma untuk memberi kesan palsu bahwa prediksi bebas galat.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun rencana pemantauan pasca-rilis</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 16.D membahas 'menyusun rencana pemantauan pasca-rilis' secara praktis dalam rangkaian Bab 16: Validasi dan keputusan pemakaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan metrik apa yang dicatat setelah model dipakai untuk memastikan ketepatan tetap terjaga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih sampel rutin pengamatan aktual untuk dibandingkan dengan prediksi model.</li>
    <li>Menghitung bias dan MAPE berjalan setiap bulan atau triwulan.</li>
    <li>Menentukan ambang pemicu agar model dikembalikan ke tahap revisi.</li>
    <li>Menetapkan siapa yang berwenang menghentikan sementara pemakaian model.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemantauan berkelanjutan menutup siklus validasi dengan umpan balik nyata dari dunia operasional (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur: Prediksi lapangan -> catat aktual -> hitung residu bulanan -> bandingkan dengan ambang -> putuskan lanjut atau revisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika operator mencatat rata-rata keterlambatan &gt; 3 menit selama dua minggu berturut-turut, model segera masuk antrean kalibrasi ulang. Latihan terarah (Bab 16.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menyusun rencana pemantauan pasca-rilis' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 16.D berhenti pada aspek 'menyusun rencana pemantauan pasca-rilis'; konsep pendahulunya berada di subbab Bab 16.C (Mengomunikasikan ketidakpastian secara jujur), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 16.E (Dokumentasi keputusan resmi).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan gagasan deteksi pergeseran data dari Bab 15D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan validasi satu kali saat peluncuran lalu tidak pernah membandingkannya lagi dengan realitas.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi keputusan resmi</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 16.E membahas 'dokumentasi keputusan resmi' secara praktis dalam rangkaian Bab 16: Validasi dan keputusan pemakaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat putusan pemakaian, alasan, batas berlaku, dan tanda bukti validasi dalam satu catatan ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merujuk langsung pada tabel uji validasi dan kartu kelayakan versi terpilih.</li>
    <li>Menuliskan syarat pengecualian secara tegas bila statusnya Conditional Go.</li>
    <li>Mencatat alternatif model yang ditolak beserta alasan penolakannya.</li>
    <li>Mengarsipkan dokumen agar mudah diakses pada audit periode berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejak keputusan terdokumentasi melindungi organisasi dari kehilangan pengetahuan saat tim berganti (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi minimum: Versi | Status (Go/Conditional/No-Go) | Dasar Metrik | Batas Domain | Jadwal Audit Ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan keputusan mencatat M2 sebagai model resmi rute 5-35 km per evaluasi tahun berjalan, menggantikan M1 yang melanggar ambang rute panjang. Latihan terarah (Bab 16.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'dokumentasi keputusan resmi' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 16.E berhenti pada aspek 'dokumentasi keputusan resmi'; konsep pendahulunya berada di subbab Bab 16.D (Menyusun rencana pemantauan pasca-rilis), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 17 (Gabungan uji dan perbaikan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penutup sebelum latihan sintesis penuh di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan lisan tanpa mencatat versi model mana yang sebenarnya disetujui.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan uji dan perbaikan</h2></summary>

<p><strong>Catatan:</strong> Merangkai seluruh rangkaian uji validasi dan iterasi perbaikan menjadi satu alur kerja end-to-end yang teruji dari versi awal hingga final.</p>

  <details>
  <summary><h3>A. Peta alur kerja validasi end-to-end</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 17.A membahas 'peta alur kerja validasi end-to-end' secara praktis dalam rangkaian Bab 17: Gabungan uji dan perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan langkah kerja terpadu mulai dari penetapan kriteria, pengujian awal, diagnosis, revisi, hingga putusan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menempatkan uji dimensi, kewajaran, dan ekstrem sebagai saringan tahap pertama.</li>
    <li>Melanjutkan ke uji data baru dan dekomposisi bias-varians.</li>
    <li>Menjalankan analisis kepekaan untuk menguji ketahanan parameter.</li>
    <li>Menutup putaran dengan matriks perbandingan versi dan keputusan pemakaian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja terpadu mencegah langkah terlewat dan memastikan setiap iterasi bergerak maju secara disiplin (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan 6 langkah: Kriteria -> Uji Struktural -> Uji Data Baru -> Diagnosis & Revisi -> Uji Ulang & Kepekaan -> Putusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada latihan model angkutan, mengikuti keenam langkah tersebut membawa kinerja dari M1 (belum layak penuh) ke M2 (layak penuh) hanya dalam satu putaran terarah.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 17.A berhenti pada aspek 'peta alur kerja validasi end-to-end'; konsep pendahulunya berada di Bab 16 (Validasi dan keputusan pemakaian), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 17.B (Mengelola dua putaran iterasi berurutan).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh bab teknis Buku 07 menjadi satu kerangka operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan analisis kepekaan pada model yang belum lulus uji satuan dan data baru.</p>

  </details>

  <details>
  <summary><h3>B. Mengelola dua putaran iterasi berurutan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 17.B membahas 'mengelola dua putaran iterasi berurutan' secara praktis dalam rangkaian Bab 17: Gabungan uji dan perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan pencatatan log iterasi saat perbaikan pertama belum sepenuhnya memenuhi seluruh ambang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat versi M0 (baseline), M1 (revisi pertama), dan M2 (revisi kedua) secara konsisten.</li>
    <li>Menuliskan hipotesis yang diubah dan perubahan metrik di setiap putaran.</li>
    <li>Mengevaluasi kapan satu putaran gagal dan harus dibatalkan (rollback).</li>
    <li>Menjaga agar setiap putaran selalu diuji ulang pada himpunan uji yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log iterasi bertahap memperjelas nilai tambah setiap perubahan desain dan mencegah pengulangan eksperimen gagal (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel log: Versi | Perubahan Utama | Bias | MAE | RMSE | MAPE | Keputusan Lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika M1 memperbaiki bias namun menaikkan galat ekstrem pada batas atas, catatan log memandu tim merancang M2 yang menjaga kedua aspek seimbang. Latihan terarah (Bab 17.B): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'mengelola dua putaran iterasi berurutan' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 17.B berhenti pada aspek 'mengelola dua putaran iterasi berurutan'; konsep pendahulunya berada di subbab Bab 17.A (Peta alur kerja validasi end-to-end), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 17.C (Uji regresi sebelum mengunci versi final).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas disiplin pengelolaan versi dari Bab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan iterasi yang gagal sehingga tim berikutnya mengulangi kesalahan yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Uji regresi sebelum mengunci versi final</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 17.C membahas 'uji regresi sebelum mengunci versi final' secara praktis dalam rangkaian Bab 17: Gabungan uji dan perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan versi terbaik tidak menimbulkan kemunduran di kasus-kasus yang sebelumnya sudah benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjalankan kembali daftar uji dasar: titik nol, rentang rendah, rentang sedang, dan satuan.</li>
    <li>Membandingkan setiap baris status pada matriks versi baru vs versi sebelumnya.</li>
    <li>Memeriksa apakah rentang kepekaan tetap terkendali pada parameter baru.</li>
    <li>Menangguhkan rilis bila muncul satu saja regresi pada uji wajib.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji regresi menjamin kemajuan bersih (net improvement) tanpa mengorbankan keandalan dasar model (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kunci final: nol regresi pada uji wajib AND semua metrik utama lebih baik atau sama dengan versi sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M2 lulus uji regresi penuh: d = 0 tetap 6,0 mnt, dimensi tetap konsisten, dan semua 4 titik uji memiliki galat absolut jauh lebih rendah dari M1. Latihan terarah (Bab 17.C): terapkan perhitungan 'uji regresi sebelum mengunci versi final' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 17, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 17.C berhenti pada aspek 'uji regresi sebelum mengunci versi final'; konsep pendahulunya berada di subbab Bab 17.B (Mengelola dua putaran iterasi berurutan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 17.D (Menyiapkan ringkasan audit untuk peninjau).</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil akhir sebelum masuk ke studi kasus puncak Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penurunan rata-rata RMSE sudah cukup tanpa memeriksa apakah titik terburuk justru memburuk.</p>

  </details>

  <details>
  <summary><h3>D. Menyiapkan ringkasan audit untuk peninjau</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 17.D membahas 'menyiapkan ringkasan audit untuk peninjau' secara praktis dalam rangkaian Bab 17: Gabungan uji dan perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun laporan uji-dan-perbaikan singkat yang mudah diperiksa ulang oleh pihak independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyertakan ringkasan data latih dan uji beserta jumlah titik n.</li>
    <li>Menampilkan perbandingan tabel versi awal dan final berdampingan.</li>
    <li>Menjelaskan secara ringkas satu alasan fisik di balik revisi yang berhasil.</li>
    <li>Mencantumkan batasan domain dan status keputusan pemakaian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan audit yang ringkas dan dapat direproduksi memungkinkan peninjau memvalidasi klaim mutu model dalam hitungan menit (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur 4 bagian: Tujuan & Ambang | Ringkasan Data | Tabel Komparasi Versi | Putusan & Batas Berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peninjau dapat mengulang 4 substitusi rumus M1 dan M2 di Bab 12 untuk memverifikasi seluruh klaim angka penurunan RMSE dan MAPE. Latihan terarah (Bab 17.D): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'menyiapkan ringkasan audit untuk peninjau' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 17.D berhenti pada aspek 'menyiapkan ringkasan audit untuk peninjau'; konsep pendahulunya berada di subbab Bab 17.C (Uji regresi sebelum mengunci versi final), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 17.E (Daftar periksa kesiapan sebelum kajian kasus).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format pelaporan standar yang dipakai langsung pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis laporan yang penuh istilah rumit tanpa menyertakan angka pembanding yang dapat diverifikasi.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa kesiapan sebelum kajian kasus</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 17.E membahas 'daftar periksa kesiapan sebelum kajian kasus' secara praktis dalam rangkaian Bab 17: Gabungan uji dan perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh alat konseptual dan komputasi telah siap sebelum diterapkan pada model banjir kota.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami cara menghitung Bias, MAE, RMSE, MAPE, dan Galat Maksimum.</li>
    <li>Mampu menjalankan uji kewajaran, dimensi, dan ekstrem.</li>
    <li>Mampu menyusun tabel kepekaan OAT dan elastisitas.</li>
    <li>Mampu mendiagnosis bias sistematis dan merumuskan satu revisi minimal.</li>
    <li>Mampu menuangkan hasil ke keputusan Go/Conditional Go/No-Go.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan lima kompetensi inti ini menjamin pembaca siap menganalisis model dunia nyata secara mandiri (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek mandiri: setiap butir harus dapat dilakukan ulang dengan kalkulator atau lembar kerja tanpa melihat kunci.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima keterampilan tersebut langsung digunakan serentak untuk menguji dan memperbaiki model debit banjir perkotaan di Bab 18. Latihan terarah (Bab 17.E): terapkan perhitungan 'daftar periksa kesiapan sebelum kajian kasus' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 17, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 17.E berhenti pada aspek 'daftar periksa kesiapan sebelum kajian kasus'; konsep pendahulunya berada di subbab Bab 17.D (Menyiapkan ringkasan audit untuk peninjau), sedangkan tindak lanjut pengembangannya diserahkan ke Bab 18 (Kajian kasus model banjir kota).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persiapan sintesis dan membuka kajian kasus akhir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat ke kajian kasus kompleks tanpa menguasai hitungan dasar metrik dan dimensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus model banjir kota</h2></summary>

<p><strong>Catatan:</strong> Menerapkan seluruh rangkaian validasi, kepekaan, diagnosis bias, iterasi perbaikan, dan keputusan pemakaian pada model debit limpasan banjir perkotaan.</p>

  <details>
  <summary><h3>A. Deskripsi masalah dan model rasional awal</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 18.A membahas 'deskripsi masalah dan model rasional awal' secara praktis dalam rangkaian Bab 18: Kajian kasus model banjir kota.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan kajian kasus drainase kota dan memeriksa struktur fisis metode rasional Q = C*I*A/3,6.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan konteks perencanaan saluran drainase untuk daerah tangkapan perkotaan A = 2,4 km^2.</li>
    <li>Mengidentifikasi parameter koefisien limpasan awal C = 0,65 dan intensitas hujan I (mm/jam).</li>
    <li>Memeriksa satuan dan faktor konversi 3,6 untuk menghasilkan debit Q dalam m^3/s.</li>
    <li>Menetapkan ambang ketepatan perencanaan: MAPE &le; 6,0% dan bias tidak boleh terlalu negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode rasional Q = (C * I * A) / 3,6 adalah model klasik hidrologi perkotaan yang memetakan intensitas hujan menjadi debit puncak limpasan (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dimensi: (1) * (mm/jam) * (km^2) = (10^-3 m / 3600 s) * (10^6 m^2) = (10^3 / 3600) m^3/s = (1/3,6) m^3/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada I = 80 mm/jam, C = 0,65, dan A = 2,4 km^2, model awal Q_M1 memprediksi debit puncak sebesar 34,67 m^3/s. Latihan terarah (Bab 18.A): terapkan perhitungan 'deskripsi masalah dan model rasional awal' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 18, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 18.A berhenti pada aspek 'deskripsi masalah dan model rasional awal'; konsep pendahulunya berada di Bab 17 (Gabungan uji dan perbaikan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 18.B (Uji kewajaran, ekstrem, dan data pengamatan).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan uji dimensi Bab 4 dengan kasus nyata infrastruktur publik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor konversi 3,6 ketika luas daerah tangkapan masih dalam satuan hektare (seharusnya dibagi 360 untuk ha).</p>

  </details>

  <details>
  <summary><h3>B. Uji kewajaran, ekstrem, dan data pengamatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 18.B membahas 'uji kewajaran, ekstrem, dan data pengamatan' secara praktis dalam rangkaian Bab 18: Kajian kasus model banjir kota.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji Q_M1 pada empat kejadian hujan nyata serta mengecek perilaku pada batas ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengevaluasi I = 0 mm/jam (harus menghasilkan Q = 0 m^3/s).</li>
    <li>Membandingkan prediksi Q_M1 terhadap debit terukur Q_obs = [18,2; 26,5; 37,8; 46,0] m^3/s pada I = [40, 60, 80, 100] mm/jam.</li>
    <li>Menghitung residu, Bias, MAE, RMSE, dan MAPE model awal.</li>
    <li>Mengidentifikasi tanda bias negatif sistematis pada seluruh kejadian hujan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian serentak pada titik ekstrem dan data pengamatan nyata mengungkap apakah rumus sah secara fisik sekaligus cukup akurat bagi kondisi kota terbaru (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prediksi Q_M1: [17,33; 26,00; 34,67; 43,33] m^3/s; Bias = -1,79 m^3/s; MAE = 1,79 m^3/s; RMSE = 2,12 m^3/s; MAPE = 5,18%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun Q(I=0) = 0 wajar dan MAPE (5,18%) masih di bawah batas 6,0%, model awal gagal pada syarat bias karena terus meramal terlalu rendah di keempat kejadian hujan dengan bias sistematis -1,79 m^3/s (berisiko membuat saluran meluap). Latihan terarah (Bab 18.B): terapkan perhitungan 'uji kewajaran, ekstrem, dan data pengamatan' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 18, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 18.B berhenti pada aspek 'uji kewajaran, ekstrem, dan data pengamatan'; konsep pendahulunya berada di subbab Bab 18.A (Deskripsi masalah dan model rasional awal), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 18.C (Diagnosis dan iterasi kalibrasi koefisien C).</p>

  <h4>Keterkaitan</h4>
  <p>Menjalankan prosedur pengujian Bab 2, Bab 5, dan Bab 6 pada kasus hidrologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bias negatif pada perencanaan banjir yang justru berisiko menyebabkan saluran meluap.</p>

  </details>

  <details>
  <summary><h3>C. Diagnosis dan iterasi kalibrasi koefisien C</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 18.C membahas 'diagnosis dan iterasi kalibrasi koefisien c' secara praktis dalam rangkaian Bab 18: Kajian kasus model banjir kota.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan bias negatif konsisten dengan pertumbuhan kawasan kedap air dan memperbarui koefisien limpasan menjadi C = 0,72.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan secara fisik mengapa C lama (0,65) tidak lagi mewakili tutupan aspal dan beton baru.</li>
    <li>Mempertahankan bentuk rumus rasional agar tetap sederhana dan teruji secara dimensi.</li>
    <li>Menguji model revisi Q_M2 dengan C = 0,72 pada keempat kejadian hujan yang sama.</li>
    <li>Membandingkan penurunan galat dan pergeseran bias antara Q_M1 dan Q_M2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi ulang satu parameter bermakna fisis menjaga prinsip parsimoni sekaligus memperbaiki keselarasan model dengan perubahan lapangan (Dym, 2004; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prediksi Q_M2 (C=0,72): [19,20; 28,80; 38,40; 48,00] m^3/s; Bias = 1,47 m^3/s; MAE = 1,47 m^3/s; RMSE = 1,63 m^3/s; MAPE = 5,03%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembaruan C ke 0,72 memangkas MAE dari 1,79 menjadi 1,47 m^3/s dan membawa MAPE turun dari 5,18% ke 5,03%, lolos ambang 6,0%. Latihan terarah (Bab 18.C): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'diagnosis dan iterasi kalibrasi koefisien c' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 18.C berhenti pada aspek 'diagnosis dan iterasi kalibrasi koefisien c'; konsep pendahulunya berada di subbab Bab 18.B (Uji kewajaran, ekstrem, dan data pengamatan), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 18.D (Analisis kepekaan dan skenario hujan ekstrem).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan iterasi perbaikan minimal yang efektif sesuai Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan banyak suku empiris tanpa satuan yang jelas hanya untuk mengejar galat nol di 4 titik.</p>

  </details>

  <details>
  <summary><h3>D. Analisis kepekaan dan skenario hujan ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 18.D membahas 'analisis kepekaan dan skenario hujan ekstrem' secara praktis dalam rangkaian Bab 18: Kajian kasus model banjir kota.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai sensitivitas Q_M2 terhadap perubahan C dan I serta menguji skenario gabungan untuk keamanan desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung elastisitas S_C, S_I, dan S_A pada model rasional perkalian.</li>
    <li>Menguji dampak kenaikan +10% pada C dan I secara terpisah lalu serentak.</li>
    <li>Menghitung kebutuhan margin cadangan keamanan (safety factor) bagi saluran utama.</li>
    <li>Mencatat batas domain intensitas hujan dan luas daerah tangkapan yang berlaku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model perkalian murni, ketidakpastian relatif tiap parameter terakumulasi dan berlipat saat terjadi skenario gabungan ekstrem (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada I = 80 mm/jam dengan C = 0,72: Q_0 = 38,40 m^3/s. Jika C naik +10% (0,792) dan I naik +10% (88 mm/jam) serentak, Q = 46,46 m^3/s (+21,0%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil skenario gabungan ini memberi dasar kuantitatif untuk merancang kapasitas saluran dengan margin aman terhadap pertumbuhan kota dan hujan ekstrem. Latihan terarah (Bab 18.D): terapkan perhitungan 'analisis kepekaan dan skenario hujan ekstrem' pada satu pasangan data baru di luar contoh utama (uji satu kasus ekstrem atas dan satu bawah), bandingkan hasilnya terhadap ambang keputusan Bab 18, lalu simpulkan tindakan perbaikan model.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 18.D berhenti pada aspek 'analisis kepekaan dan skenario hujan ekstrem'; konsep pendahulunya berada di subbab Bab 18.C (Diagnosis dan iterasi kalibrasi koefisien C), sedangkan tindak lanjut pengembangannya diserahkan ke subbab Bab 18.E (Keputusan akhir dan penutupan Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung latihan kepekaan gabungan Bab 13D.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang saluran pas-pasan pada nilai rata-rata tanpa memeriksa skenario hujan dan limpasan ekstrem.</p>

  </details>

  <details>
  <summary><h3>E. Keputusan akhir dan penutupan Buku 07</h3></summary>

  <p><strong>Catatan:</strong> Subbab Bab 18.E membahas 'keputusan akhir dan penutupan buku 07' secara praktis dalam rangkaian Bab 18: Kajian kasus model banjir kota.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan putusan kelayakan final bagi Q_M2 dan merangkum pelajaran kunci Buku 07 sebelum melangkah ke Buku 08.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel ringkas komparasi Q_M1 vs Q_M2 untuk pengambil keputusan drainase kota.</li>
    <li>Menetapkan status Go (dengan jadwal pemantauan tutupan lahan dan hujan tahunan).</li>
    <li>Menyatakan secara tegas batas berlakunya metode rasional untuk daerah tangkapan kecil-menengah.</li>
    <li>Menegaskan transisi dari teknik validasi Buku 07 menuju studi kasus pemodelan lintas bidang Buku 08.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan kajian kasus mengikat seluruh bukti numerik, dimensi, sensitivitas, dan risiko menjadi satu rekomendasi kebijakan yang bertanggung jawab (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format putusan: Q_M2 (C = 0,72) -> Layak Penuh (Go) untuk A = 2,4 km^2 dan I &le; 100 mm/jam; tinjau ulang bila tutupan lahan kedap air bertambah &gt; 10%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kajian banjir kota menutup seluruh siklus validasi Buku 07: dari model awal yang bias negatif menjadi model terkalibrasi, teruji, dan dilengkapi margin keamanan operasional. Latihan terarah (Bab 18.E): buat daftar periksa singkat berisi tiga butir verifikasi untuk 'keputusan akhir dan penutupan buku 07' pada studi kasus baru (misalnya model pendinginan suhu atau laju pertumbuhan penduduk), sertakan satu bukti pendukung dari data pengamatan, dan nyatakan status lulus atau perlu revisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan Bab 18.E berhenti pada aspek 'keputusan akhir dan penutupan buku 07'; konsep pendahulunya berada di subbab Bab 18.D (Analisis kepekaan dan skenario hujan ekstrem), sedangkan tindak lanjut pengembangannya diserahkan ke integrasi studi kasus lintas bidang penuh pada Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung menuju studi kasus lintas bidang pada Buku 08.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan model drainase baru tanpa mencantumkan batas luas tangkapan dan pemicu kalibrasi ulang.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Albright, B., &amp; Fox, W. P. (2019). <em>Mathematical Modeling with Excel</em> (2nd ed.). CRC Press. ISBN 978-1-138-59707-5.</li>
  <li>Dym, C. L. (2004). <em>Principles of Mathematical Modeling</em> (2nd ed.). Academic Press / Elsevier. ISBN 978-0-12-226551-8.</li>
  <li>Giordano, F. R., Fox, W. P., &amp; Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (5th ed.). Cengage Learning / Brooks Cole. ISBN 978-1-285-05090-4.</li>
  <li>Meerschaert, M. M. (2013). <em>Mathematical Modeling</em> (4th ed.). Academic Press / Elsevier. ISBN 978-0-12-386912-8.</li>
</ul>
