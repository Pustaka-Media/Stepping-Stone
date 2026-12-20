<h1>Kewellposisan dan Stabilitas Solusi Persamaan Parsial</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> kewellposisan Hadamard, keberadaan, ketunggalan, ketergantungan kontinu terhadap data awal-batas, domain pengaruh, dan stabilitas solusi persamaan parsial; metode penyelesaian persamaan panas, gelombang, serta Laplace menjadi milik Buku 34–36, dan stabilitas sistem nonlinier menjadi milik rumpun 06.</p>

<details>
<summary><h2>Bab 1: Gagasan masalah yang well-posed</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tiga syarat kewellposisan Hadamard: keberadaan, ketunggalan, dan ketergantungan kontinu pada data.</p>

  <details>
  <summary><h3>A. Ada solusi tunggal dan stabil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan ada solusi tunggal dan stabil pada bahasan gagasan masalah yang well-posed secara tepat dan terukur (unit 1.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip ada solusi tunggal dan stabil dalam konteks gagasan masalah yang well-posed, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian ada solusi tunggal dan stabil mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik ada solusi tunggal dan stabil, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.1: Uji kepekaan rekonstruksi suhu awal: derau ukur 10⁻³ pada mode n = 10 setelah t = 0,1 detik membesar menjadi 10⁻³ e¹⁰ ≈ 22,03 jika dibalik langsung (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ada solusi tunggal dan stabil membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Temuan ada solusi tunggal dan stabil mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada ada solusi tunggal dan stabil ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir contoh kasus pada bahasan gagasan masalah yang well-posed secara tepat dan terukur (unit 1.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip contoh kasus dalam konteks gagasan masalah yang well-posed, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam contoh kasus adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada gagasan masalah yang well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan contoh kasus terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.2: Pada persamaan difusi dengan sumber Q(x,t) tak terbatas di batas, keberadaan solusi klasik C² dapat gagal sehingga perlu ruang solusi lemah (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Simpulan contoh kasus menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Pada contoh kasus, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan memeriksa hasil pada bahasan gagasan masalah yang well-posed secara tepat dan terukur (unit 1.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip memeriksa hasil dalam konteks gagasan masalah yang well-posed, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi memeriksa hasil diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat gagasan masalah yang well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.3: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa hasil melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di memeriksa hasil: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menyimpulkan pada bahasan gagasan masalah yang well-posed secara tepat dan terukur (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks gagasan masalah yang well-posed, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada menyimpulkan berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.4: Pada persamaan panas maju u_t = u_xx pada (0, π), mode ke-1 meluruh e⁻¹ ≈ 0.3679 sedangkan mode ke-2 meluruh e⁻⁴ ≈ 0.0183 saat t = 1 sehingga stabil (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Hasil menyimpulkan mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyimpulkan ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi latihan menguji syarat pada bahasan gagasan masalah yang well-posed secara tepat dan terukur (unit 1.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip latihan menguji syarat dalam konteks gagasan masalah yang well-posed, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam latihan menguji syarat menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik latihan menguji syarat, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.5: Metode energi untuk ketunggalan panas: misalkan w = u₁ − u₂, maka (1/2) d/dt ∫ w² dx = −k ∫ (w_x)² dx ≤ 0 sehingga w = 0 identik bila w(x,0) = 0 (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Pemahaman latihan menguji syarat menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada latihan menguji syarat.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa kepekaan data pada bahasan gagasan masalah yang well-posed secara tepat dan terukur (unit 1.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip memeriksa kepekaan data dalam konteks gagasan masalah yang well-posed, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian memeriksa kepekaan data mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan memeriksa kepekaan data di gagasan masalah yang well-posed.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.6: Menukar tanda koefisien difusi k dari positif menjadi negatif langsung menghancurkan stabilitas karena semua frekuensi tinggi membesar eksponensial (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir memeriksa kepekaan data.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa kepekaan data mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik memeriksa kepekaan data termasuk penalaran keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Keberadaan solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas syarat keteraturan data dan ruang fungsi yang menjamin keberadaan solusi klasik maupun lemah.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah contoh kasus pada bahasan keberadaan solusi secara tepat dan terukur (unit 2.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip contoh kasus dalam konteks keberadaan solusi, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi contoh kasus menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior keberadaan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan contoh kasus terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.1: Contoh Hadamard pada persamaan Laplace u_xx + u_yy = 0 dengan u(x,0) = 0, u_y(x,0) = (1/n) sin(nx) menghasilkan u_n(x,y) = (1/n²) sin(nx) sinh(ny) yang meledak saat n besar (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Gagasan contoh kasus melanjutkan Bab 1 dan memberi dasar verifikasi bagi langkah uji pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada contoh kasus ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan memeriksa hasil pada bahasan keberadaan solusi secara tepat dan terukur (unit 2.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa hasil dalam konteks keberadaan solusi, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian memeriksa hasil mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.2: Metode energi untuk ketunggalan panas: misalkan w = u₁ − u₂, maka (1/2) d/dt ∫ w² dx = −k ∫ (w_x)² dx ≤ 0 sehingga w = 0 identik bila w(x,0) = 0 (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa hasil langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di memeriksa hasil ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menyimpulkan pada bahasan keberadaan solusi secara tepat dan terukur (unit 2.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menyimpulkan dalam konteks keberadaan solusi, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk menyimpulkan apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada keberadaan solusi (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.3: Menukar tanda koefisien difusi k dari positif menjadi negatif langsung menghancurkan stabilitas karena semua frekuensi tinggi membesar eksponensial (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Temuan menyimpulkan mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mencatat hasil pada bahasan keberadaan solusi secara tepat dan terukur (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip mencatat hasil dalam konteks keberadaan solusi, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi mencatat hasil diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat keberadaan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan mencatat hasil terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.4: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Fokus mencatat hasil berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan mencatat hasil persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah memeriksa kepekaan data pada bahasan keberadaan solusi secara tepat dan terukur (unit 2.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa kepekaan data dalam konteks keberadaan solusi, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam memeriksa kepekaan data adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada keberadaan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.5: Jika dua solusi Laplace u₁ dan u₂ memiliki data batas Dirichlet identik pada batas kompak ∂Ω, fungsi selisih w = u₁ − u₂ wajib nol di seluruh Ω (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa kepekaan data membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Simpulan memeriksa kepekaan data menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di memeriksa kepekaan data: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Ketunggalan solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan ketunggalan solusi persamaan panas, gelombang, dan Laplace lewat metode energi serta prinsip maksimum.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan contoh kasus pada bahasan ketunggalan solusi secara tepat dan terukur (unit 3.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip contoh kasus dalam konteks ketunggalan solusi, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada contoh kasus menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas ketunggalan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.1: Uji kepekaan rekonstruksi suhu awal: derau ukur 10⁻³ pada mode n = 10 setelah t = 0,1 detik membesar menjadi 10⁻³ e¹⁰ ≈ 22,03 jika dibalik langsung (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Gagasan contoh kasus melanjutkan Bab 2 dan memberi dasar verifikasi bagi langkah uji pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di contoh kasus: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa hasil pada bahasan ketunggalan solusi secara tepat dan terukur (unit 3.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa hasil dalam konteks ketunggalan solusi, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam memeriksa hasil adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada ketunggalan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.2: Gangguan batas suhu ΔT = 0,5°C pada batang bersuhu tunak memenuhi prinsip maksimum sehingga selisih suhu di seluruh interior tidak melebihi 0,5°C (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa hasil mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan menyimpulkan pada bahasan ketunggalan solusi secara tepat dan terukur (unit 3.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menyimpulkan dalam konteks ketunggalan solusi, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi menyimpulkan diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat ketunggalan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan menyimpulkan di ketunggalan solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.3: Prinsip maksimum lemah untuk persamaan panas pada [0,L] × [0,T] menjamin |u₁ − u₂| ≤ max |g₁ − g₂| pada batas parabolik (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Simpulan menyimpulkan menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Pada menyimpulkan, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji mencatat hasil pada bahasan ketunggalan solusi secara tepat dan terukur (unit 3.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip mencatat hasil dalam konteks ketunggalan solusi, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk mencatat hasil apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada ketunggalan solusi (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan mencatat hasil terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.4: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Simpulan mencatat hasil menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Pada mencatat hasil, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan latihan menguji syarat pada bahasan ketunggalan solusi secara tepat dan terukur (unit 3.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip latihan menguji syarat dalam konteks ketunggalan solusi, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi latihan menguji syarat diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat ketunggalan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan latihan menguji syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.5: Persamaan panas mundur u_t = −u_xx dengan data awal u_n(x,0) = (1/n) sin(nx) tumbuh menjadi u_n(x,t) = (1/n) eⁿ²ᵗ sin(nx); untuk n = 5 dan t = 0,2 faktor tumbuhnya e⁵ ≈ 148.41 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus latihan menguji syarat berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Gagasan latihan menguji syarat melanjutkan Bab 2 dan memberi dasar verifikasi bagi langkah uji pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di latihan menguji syarat: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Ketergantungan kontinu pada data</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengukur ketergantungan kontinu solusi terhadap gangguan kecil pada syarat awal dan syarat batas.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi contoh kasus pada bahasan ketergantungan kontinu pada data secara tepat dan terukur (unit 4.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip contoh kasus dalam konteks ketergantungan kontinu pada data, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi contoh kasus diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat ketergantungan kontinu pada data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.1: Menukar tanda koefisien difusi k dari positif menjadi negatif langsung menghancurkan stabilitas karena semua frekuensi tinggi membesar eksponensial (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Gagasan contoh kasus melanjutkan Bab 3 dan memberi dasar verifikasi bagi langkah uji pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Pada contoh kasus, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa hasil pada bahasan ketergantungan kontinu pada data secara tepat dan terukur (unit 4.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa hasil dalam konteks ketergantungan kontinu pada data, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk memeriksa hasil apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada ketergantungan kontinu pada data (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.2: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa hasil menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di memeriksa hasil ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menyimpulkan pada bahasan ketergantungan kontinu pada data secara tepat dan terukur (unit 4.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menyimpulkan dalam konteks ketergantungan kontinu pada data, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi menyimpulkan diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat ketergantungan kontinu pada data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.3: Perbandingan laju amplifikasi: persamaan panas maju stabil dengan faktor ≤ 1, sedangkan masalah balik panas tidak stabil terhadap derau berapa pun kecilnya (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Penguasaan menyimpulkan memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyimpulkan ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji mencatat hasil pada bahasan ketergantungan kontinu pada data secara tepat dan terukur (unit 4.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip mencatat hasil dalam konteks ketergantungan kontinu pada data, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam mencatat hasil menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan mencatat hasil di ketergantungan kontinu pada data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.4: Uji kepekaan rekonstruksi suhu awal: derau ukur 10⁻³ pada mode n = 10 setelah t = 0,1 detik membesar menjadi 10⁻³ e¹⁰ ≈ 22,03 jika dibalik langsung (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Simpulan mencatat hasil menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik mencatat hasil termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan latihan menguji syarat pada bahasan ketergantungan kontinu pada data secara tepat dan terukur (unit 4.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip latihan menguji syarat dalam konteks ketergantungan kontinu pada data, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian latihan menguji syarat mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan latihan menguji syarat terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.5: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear latihan menguji syarat.</p>
  <h4>Keterkaitan</h4><p>Penguasaan latihan menguji syarat memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada latihan menguji syarat ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa kepekaan data pada bahasan ketergantungan kontinu pada data secara tepat dan terukur (unit 4.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa kepekaan data dalam konteks ketergantungan kontinu pada data, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada memeriksa kepekaan data berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan memeriksa kepekaan data di ketergantungan kontinu pada data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.6: Pada persamaan difusi dengan sumber Q(x,t) tak terbatas di batas, keberadaan solusi klasik C² dapat gagal sehingga perlu ruang solusi lemah (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Gagasan memeriksa kepekaan data melanjutkan Bab 3 dan memberi dasar verifikasi bagi langkah uji pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di memeriksa kepekaan data: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh masalah tidak well-posed</h2></summary>
<p><strong>Catatan:</strong> Bab ini menampilkan contoh klasik masalah tidak well-posed seperti persamaan panas mundur dan masalah Cauchy untuk Laplace.</p>

  <details>
  <summary><h3>A. Masalah balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah masalah balik pada bahasan contoh masalah tidak well-posed secara tepat dan terukur (unit 5.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip masalah balik dalam konteks contoh masalah tidak well-posed, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam masalah balik menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada masalah balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.1: Prinsip maksimum lemah untuk persamaan panas pada [0,L] × [0,T] menjamin |u₁ − u₂| ≤ max |g₁ − g₂| pada batas parabolik (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Hasil masalah balik mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik masalah balik termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan contoh kasus pada bahasan contoh masalah tidak well-posed secara tepat dan terukur (unit 5.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh kasus dalam konteks contoh masalah tidak well-posed, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi contoh kasus menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior contoh masalah tidak well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.2: Pada rumus d′Alembert u(x,t) = [φ(x+ct)+φ(x−ct)]/2 + (1/(2c)) ∫ ψ(s) ds, domain ketergantungan titik (x₀, t₀) adalah segmen [x₀ − ct₀, x₀ + ct₀] (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Kajian contoh kasus melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di contoh kasus: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa hasil pada bahasan contoh masalah tidak well-posed secara tepat dan terukur (unit 5.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip memeriksa hasil dalam konteks contoh masalah tidak well-posed, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi memeriksa hasil diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat contoh masalah tidak well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.3: Jika dua solusi Laplace u₁ dan u₂ memiliki data batas Dirichlet identik pada batas kompak ∂Ω, fungsi selisih w = u₁ − u₂ wajib nol di seluruh Ω (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Fokus memeriksa hasil berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Simpulan memeriksa hasil menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada memeriksa hasil ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan menyimpulkan pada bahasan contoh masalah tidak well-posed secara tepat dan terukur (unit 5.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip menyimpulkan dalam konteks contoh masalah tidak well-posed, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam menyimpulkan adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada contoh masalah tidak well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik menyimpulkan, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.4: Ketergantungan kontinu pada norma L² persamaan panas maju menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ‖f₁ − f₂‖₂ untuk setiap t taknegatif (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyimpulkan mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Temuan menyimpulkan mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik menyimpulkan termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan memeriksa kepekaan data pada bahasan contoh masalah tidak well-posed secara tepat dan terukur (unit 5.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip memeriksa kepekaan data dalam konteks contoh masalah tidak well-posed, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi memeriksa kepekaan data menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior contoh masalah tidak well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.5: Perbandingan laju amplifikasi: persamaan panas maju stabil dengan faktor ≤ 1, sedangkan masalah balik panas tidak stabil terhadap derau berapa pun kecilnya (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear memeriksa kepekaan data.</p>
  <h4>Keterkaitan</h4><p>Temuan memeriksa kepekaan data mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada memeriksa kepekaan data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Stabilitas solusi panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis stabilitas asimtotik serta peredaman gangguan frekuensi tinggi pada persamaan difusi panas.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan contoh kasus pada bahasan stabilitas solusi panas secara tepat dan terukur (unit 6.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh kasus dalam konteks stabilitas solusi panas, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada contoh kasus menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas stabilitas solusi panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan contoh kasus terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.1: Metode energi untuk ketunggalan panas: misalkan w = u₁ − u₂, maka (1/2) d/dt ∫ w² dx = −k ∫ (w_x)² dx ≤ 0 sehingga w = 0 identik bila w(x,0) = 0 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Fokus contoh kasus berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Kajian contoh kasus melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada contoh kasus ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa hasil pada bahasan stabilitas solusi panas secara tepat dan terukur (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa hasil dalam konteks stabilitas solusi panas, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi memeriksa hasil menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior stabilitas solusi panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik memeriksa hasil, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.2: Masalah gelombang tanpa syarat kecepatan awal u_t(x,0) melanggar ketunggalan karena takhingga banyak solusi berbeda dapat berbagi u(x,0) yang sama (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa hasil menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada memeriksa hasil ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan menyimpulkan pada bahasan stabilitas solusi panas secara tepat dan terukur (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip menyimpulkan dalam konteks stabilitas solusi panas, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam menyimpulkan menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.3: Solusi gelombang dengan kecepatan rambat c = 340 m/s tidak merasakan gangguan di titik x = 0 hingga waktu t = |x|/340 detik (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Gagasan menyimpulkan melanjutkan Bab 5 dan memberi dasar verifikasi bagi langkah uji pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan menyimpulkan persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mencatat hasil pada bahasan stabilitas solusi panas secara tepat dan terukur (unit 6.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip mencatat hasil dalam konteks stabilitas solusi panas, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada mencatat hasil berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan mencatat hasil di stabilitas solusi panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.4: Ketergantungan kontinu pada norma L² persamaan panas maju menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ‖f₁ − f₂‖₂ untuk setiap t taknegatif (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Kajian mencatat hasil melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada mencatat hasil ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan latihan menguji syarat pada bahasan stabilitas solusi panas secara tepat dan terukur (unit 6.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip latihan menguji syarat dalam konteks stabilitas solusi panas, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk latihan menguji syarat apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada stabilitas solusi panas (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji latihan menguji syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.5: Pada persamaan difusi dengan sumber Q(x,t) tak terbatas di batas, keberadaan solusi klasik C² dapat gagal sehingga perlu ruang solusi lemah (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian latihan menguji syarat mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Hasil latihan menguji syarat mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada latihan menguji syarat ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Stabilitas solusi gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memeriksa kekekalan energi dan stabilitas solusi gelombang terhadap perturbasi data awal.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi contoh kasus pada bahasan stabilitas solusi gelombang secara tepat dan terukur (unit 7.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip contoh kasus dalam konteks stabilitas solusi gelombang, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk contoh kasus apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada stabilitas solusi gelombang (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.1: Persamaan panas mundur u_t = −u_xx dengan data awal u_n(x,0) = (1/n) sin(nx) tumbuh menjadi u_n(x,t) = (1/n) eⁿ²ᵗ sin(nx); untuk n = 5 dan t = 0,2 faktor tumbuhnya e⁵ ≈ 148.41 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan contoh kasus membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Kajian contoh kasus melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di contoh kasus ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji memeriksa hasil pada bahasan stabilitas solusi gelombang secara tepat dan terukur (unit 7.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip memeriksa hasil dalam konteks stabilitas solusi gelombang, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian memeriksa hasil mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.2: Gangguan batas suhu ΔT = 0,5°C pada batang bersuhu tunak memenuhi prinsip maksimum sehingga selisih suhu di seluruh interior tidak melebihi 0,5°C (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa hasil menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di memeriksa hasil: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan menyimpulkan pada bahasan stabilitas solusi gelombang secara tepat dan terukur (unit 7.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip menyimpulkan dalam konteks stabilitas solusi gelombang, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada menyimpulkan menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas stabilitas solusi gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik menyimpulkan, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.3: Menukar tanda koefisien difusi k dari positif menjadi negatif langsung menghancurkan stabilitas karena semua frekuensi tinggi membesar eksponensial (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyimpulkan membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Simpulan menyimpulkan menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan menyimpulkan persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan mencatat hasil pada bahasan stabilitas solusi gelombang secara tepat dan terukur (unit 7.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mencatat hasil dalam konteks stabilitas solusi gelombang, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi mencatat hasil diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat stabilitas solusi gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.4: Solusi gelombang dengan kecepatan rambat c = 340 m/s tidak merasakan gangguan di titik x = 0 hingga waktu t = |x|/340 detik (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencatat hasil membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Simpulan mencatat hasil menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik mencatat hasil termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan latihan menguji syarat pada bahasan stabilitas solusi gelombang secara tepat dan terukur (unit 7.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip latihan menguji syarat dalam konteks stabilitas solusi gelombang, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada latihan menguji syarat menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas stabilitas solusi gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada latihan menguji syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.5: Masalah gelombang tanpa syarat kecepatan awal u_t(x,0) melanggar ketunggalan karena takhingga banyak solusi berbeda dapat berbagi u(x,0) yang sama (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan latihan menguji syarat.</p>
  <h4>Keterkaitan</h4><p>Gagasan latihan menguji syarat melanjutkan Bab 6 dan memberi dasar verifikasi bagi langkah uji pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada latihan menguji syarat.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji memeriksa kepekaan data pada bahasan stabilitas solusi gelombang secara tepat dan terukur (unit 7.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip memeriksa kepekaan data dalam konteks stabilitas solusi gelombang, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi memeriksa kepekaan data diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat stabilitas solusi gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan memeriksa kepekaan data terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.6: Pada persamaan panas maju u_t = u_xx pada (0, π), mode ke-1 meluruh e⁻¹ ≈ 0.3679 sedangkan mode ke-2 meluruh e⁻⁴ ≈ 0.0183 saat t = 1 sehingga stabil (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir memeriksa kepekaan data.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa kepekaan data langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada memeriksa kepekaan data ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Domain pengaruh dan ketergantungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan domain ketergantungan serta domain pengaruh akibat kecepatan rambat hingga pada persamaan gelombang.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi contoh kasus pada bahasan domain pengaruh dan ketergantungan secara tepat dan terukur (unit 8.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip contoh kasus dalam konteks domain pengaruh dan ketergantungan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi contoh kasus diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat domain pengaruh dan ketergantungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik contoh kasus, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.1: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Konsep contoh kasus langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik contoh kasus termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan memeriksa hasil pada bahasan domain pengaruh dan ketergantungan secara tepat dan terukur (unit 8.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip memeriksa hasil dalam konteks domain pengaruh dan ketergantungan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk memeriksa hasil apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada domain pengaruh dan ketergantungan (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.2: Gangguan batas suhu ΔT = 0,5°C pada batang bersuhu tunak memenuhi prinsip maksimum sehingga selisih suhu di seluruh interior tidak melebihi 0,5°C (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus memeriksa hasil berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa hasil melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik memeriksa hasil termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi menyimpulkan pada bahasan domain pengaruh dan ketergantungan secara tepat dan terukur (unit 8.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip menyimpulkan dalam konteks domain pengaruh dan ketergantungan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam menyimpulkan adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada domain pengaruh dan ketergantungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan menyimpulkan di domain pengaruh dan ketergantungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.3: Metode energi untuk ketunggalan panas: misalkan w = u₁ − u₂, maka (1/2) d/dt ∫ w² dx = −k ∫ (w_x)² dx ≤ 0 sehingga w = 0 identik bila w(x,0) = 0 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Kajian menyimpulkan melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Pada menyimpulkan, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir mencatat hasil pada bahasan domain pengaruh dan ketergantungan secara tepat dan terukur (unit 8.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip mencatat hasil dalam konteks domain pengaruh dan ketergantungan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian mencatat hasil mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.4: Perbandingan laju amplifikasi: persamaan panas maju stabil dengan faktor ≤ 1, sedangkan masalah balik panas tidak stabil terhadap derau berapa pun kecilnya (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di mencatat hasil ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan memeriksa kepekaan data pada bahasan domain pengaruh dan ketergantungan secara tepat dan terukur (unit 8.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip memeriksa kepekaan data dalam konteks domain pengaruh dan ketergantungan, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada memeriksa kepekaan data berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.5: Jika dua solusi Laplace u₁ dan u₂ memiliki data batas Dirichlet identik pada batas kompak ∂Ω, fungsi selisih w = u₁ − u₂ wajib nol di seluruh Ω (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear memeriksa kepekaan data.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa kepekaan data menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada memeriksa kepekaan data, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kepekaan terhadap syarat awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji kepekaan solusi terhadap perubahan kecil profil awal pada norma maksimum maupun norma energi L².</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi contoh kasus pada bahasan kepekaan terhadap syarat awal secara tepat dan terukur (unit 9.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip contoh kasus dalam konteks kepekaan terhadap syarat awal, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada contoh kasus menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas kepekaan terhadap syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan contoh kasus di kepekaan terhadap syarat awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.1: Pada rumus d′Alembert u(x,t) = [φ(x+ct)+φ(x−ct)]/2 + (1/(2c)) ∫ ψ(s) ds, domain ketergantungan titik (x₀, t₀) adalah segmen [x₀ − ct₀, x₀ + ct₀] (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian contoh kasus mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Pemahaman contoh kasus menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada contoh kasus, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa hasil pada bahasan kepekaan terhadap syarat awal secara tepat dan terukur (unit 9.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa hasil dalam konteks kepekaan terhadap syarat awal, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada memeriksa hasil berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik memeriksa hasil, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.2: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa hasil mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Simpulan memeriksa hasil menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan menyimpulkan pada bahasan kepekaan terhadap syarat awal secara tepat dan terukur (unit 9.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip menyimpulkan dalam konteks kepekaan terhadap syarat awal, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi menyimpulkan diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat kepekaan terhadap syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.3: Ketergantungan kontinu pada norma L² persamaan panas maju menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ‖f₁ − f₂‖₂ untuk setiap t taknegatif (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus menyimpulkan berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Temuan menyimpulkan mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada menyimpulkan ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah mencatat hasil pada bahasan kepekaan terhadap syarat awal secara tepat dan terukur (unit 9.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip mencatat hasil dalam konteks kepekaan terhadap syarat awal, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi mencatat hasil menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior kepekaan terhadap syarat awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.4: Ketergantungan kontinu pada norma L² persamaan panas maju menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ‖f₁ − f₂‖₂ untuk setiap t taknegatif (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Penguasaan mencatat hasil memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada mencatat hasil, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi latihan menguji syarat pada bahasan kepekaan terhadap syarat awal secara tepat dan terukur (unit 9.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip latihan menguji syarat dalam konteks kepekaan terhadap syarat awal, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam latihan menguji syarat menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada latihan menguji syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.5: Perbandingan laju amplifikasi: persamaan panas maju stabil dengan faktor ≤ 1, sedangkan masalah balik panas tidak stabil terhadap derau berapa pun kecilnya (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian latihan menguji syarat mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Simpulan latihan menguji syarat menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Pada latihan menguji syarat, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kepekaan terhadap syarat batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelidiki kepekaan solusi terhadap derau pada nilai batas Dirichlet dan Neumann.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi contoh kasus pada bahasan kepekaan terhadap syarat batas secara tepat dan terukur (unit 10.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip contoh kasus dalam konteks kepekaan terhadap syarat batas, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada contoh kasus berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.1: Pada persamaan difusi dengan sumber Q(x,t) tak terbatas di batas, keberadaan solusi klasik C² dapat gagal sehingga perlu ruang solusi lemah (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Fokus contoh kasus berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Penguasaan contoh kasus memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada contoh kasus ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan memeriksa hasil pada bahasan kepekaan terhadap syarat batas secara tepat dan terukur (unit 10.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip memeriksa hasil dalam konteks kepekaan terhadap syarat batas, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada memeriksa hasil berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.2: Perbandingan laju amplifikasi: persamaan panas maju stabil dengan faktor ≤ 1, sedangkan masalah balik panas tidak stabil terhadap derau berapa pun kecilnya (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa hasil langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa hasil, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan menyimpulkan pada bahasan kepekaan terhadap syarat batas secara tepat dan terukur (unit 10.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks kepekaan terhadap syarat batas, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam menyimpulkan adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada kepekaan terhadap syarat batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan menyimpulkan di kepekaan terhadap syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.3: Kekekalan energi gelombang: E(t) = (1/2) ∫ (u_t² + c² u_x²) dx bersifat konstan sepanjang waktu untuk ujung terikat homogen (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyimpulkan mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Penguasaan menyimpulkan memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir mencatat hasil pada bahasan kepekaan terhadap syarat batas secara tepat dan terukur (unit 10.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks kepekaan terhadap syarat batas, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada mencatat hasil menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas kepekaan terhadap syarat batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.4: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Penguasaan mencatat hasil memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan mencatat hasil persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi latihan menguji syarat pada bahasan kepekaan terhadap syarat batas secara tepat dan terukur (unit 10.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip latihan menguji syarat dalam konteks kepekaan terhadap syarat batas, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk latihan menguji syarat apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada kepekaan terhadap syarat batas (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek latihan menguji syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.5: Pada persamaan panas maju u_t = u_xx pada (0, π), mode ke-1 meluruh e⁻¹ ≈ 0.3679 sedangkan mode ke-2 meluruh e⁻⁴ ≈ 0.0183 saat t = 1 sehingga stabil (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Gagasan latihan menguji syarat melanjutkan Bab 9 dan memberi dasar verifikasi bagi langkah uji pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan latihan menguji syarat persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan memeriksa kepekaan data pada bahasan kepekaan terhadap syarat batas secara tepat dan terukur (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip memeriksa kepekaan data dalam konteks kepekaan terhadap syarat batas, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam memeriksa kepekaan data menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.6: Gangguan batas suhu ΔT = 0,5°C pada batang bersuhu tunak memenuhi prinsip maksimum sehingga selisih suhu di seluruh interior tidak melebihi 0,5°C (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir memeriksa kepekaan data.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa kepekaan data melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada memeriksa kepekaan data, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tafsiran kestabilan bagi pemakaian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menafsirkan arti stabilitas dan ketidakstabilan bagi keandalan pemodelan rekayasa serta fisika.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir contoh kasus pada bahasan tafsiran kestabilan bagi pemakaian secara tepat dan terukur (unit 11.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip contoh kasus dalam konteks tafsiran kestabilan bagi pemakaian, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam contoh kasus menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.1: Masalah gelombang tanpa syarat kecepatan awal u_t(x,0) melanggar ketunggalan karena takhingga banyak solusi berbeda dapat berbagi u(x,0) yang sama (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Penguasaan contoh kasus memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada contoh kasus, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan memeriksa hasil pada bahasan tafsiran kestabilan bagi pemakaian secara tepat dan terukur (unit 11.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa hasil dalam konteks tafsiran kestabilan bagi pemakaian, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam memeriksa hasil adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada tafsiran kestabilan bagi pemakaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.2: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa hasil melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada memeriksa hasil ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi menyimpulkan pada bahasan tafsiran kestabilan bagi pemakaian secara tepat dan terukur (unit 11.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip menyimpulkan dalam konteks tafsiran kestabilan bagi pemakaian, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada menyimpulkan menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas tafsiran kestabilan bagi pemakaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan menyimpulkan terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.3: Jika dua solusi Laplace u₁ dan u₂ memiliki data batas Dirichlet identik pada batas kompak ∂Ω, fungsi selisih w = u₁ − u₂ wajib nol di seluruh Ω (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyimpulkan membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Hasil menyimpulkan mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyimpulkan ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mencatat hasil pada bahasan tafsiran kestabilan bagi pemakaian secara tepat dan terukur (unit 11.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip mencatat hasil dalam konteks tafsiran kestabilan bagi pemakaian, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi mencatat hasil menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior tafsiran kestabilan bagi pemakaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.4: Solusi gelombang dengan kecepatan rambat c = 340 m/s tidak merasakan gangguan di titik x = 0 hingga waktu t = |x|/340 detik (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencatat hasil membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Konsep mencatat hasil langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan mencatat hasil persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa kepekaan data pada bahasan tafsiran kestabilan bagi pemakaian secara tepat dan terukur (unit 11.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip memeriksa kepekaan data dalam konteks tafsiran kestabilan bagi pemakaian, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian memeriksa kepekaan data mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.5: Contoh Hadamard pada persamaan Laplace u_xx + u_yy = 0 dengan u(x,0) = 0, u_y(x,0) = (1/n) sin(nx) menghasilkan u_n(x,y) = (1/n²) sin(nx) sinh(ny) yang meledak saat n besar (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa kepekaan data melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa kepekaan data, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel uji well-posed</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tabel audit kewellposisan lima kolom guna menguji setiap syarat Hadamard secara sistematis.</p>

  <details>
  <summary><h3>A. Kolom komponen uji</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kolom komponen uji pada bahasan tabel uji well-posed secara tepat dan terukur (unit 12.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip kolom komponen uji dalam konteks tabel uji well-posed, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi kolom komponen uji menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior tabel uji well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji kolom komponen uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.1: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Temuan kolom komponen uji mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan kolom komponen uji persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>B. Kolom hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kolom hasil pada bahasan tabel uji well-posed secara tepat dan terukur (unit 12.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip kolom hasil dalam konteks tabel uji well-posed, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam kolom hasil menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan kolom hasil terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.2: Ketergantungan kontinu pada norma L² persamaan panas maju menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ‖f₁ − f₂‖₂ untuk setiap t taknegatif (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kolom hasil membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Gagasan kolom hasil melanjutkan Bab 11 dan memberi dasar verifikasi bagi langkah uji pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada kolom hasil ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji contoh pengisian pada bahasan tabel uji well-posed secara tepat dan terukur (unit 12.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh pengisian dalam konteks tabel uji well-posed, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada contoh pengisian menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas tabel uji well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan contoh pengisian terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.3: Prinsip maksimum lemah untuk persamaan panas pada [0,L] × [0,T] menjamin |u₁ − u₂| ≤ max |g₁ − g₂| pada batas parabolik (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan contoh pengisian.</p>
  <h4>Keterkaitan</h4><p>Hasil contoh pengisian mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada contoh pengisian, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan memeriksa hasil pada bahasan tabel uji well-posed secara tepat dan terukur (unit 12.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa hasil dalam konteks tabel uji well-posed, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada memeriksa hasil menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas tabel uji well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.4: Masalah gelombang tanpa syarat kecepatan awal u_t(x,0) melanggar ketunggalan karena takhingga banyak solusi berbeda dapat berbagi u(x,0) yang sama (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa hasil mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Penguasaan memeriksa hasil memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa hasil, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi mencatat hasil pada bahasan tabel uji well-posed secara tepat dan terukur (unit 12.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip mencatat hasil dalam konteks tabel uji well-posed, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi mencatat hasil diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat tabel uji well-posed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.5: Kekekalan energi gelombang: E(t) = (1/2) ∫ (u_t² + c² u_x²) dx bersifat konstan sepanjang waktu untuk ujung terikat homogen (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Penguasaan mencatat hasil memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di mencatat hasil: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum kewellposisan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekeliruan umum seperti mengabaikan syarat stabilitas atau menyamakan keunikan dengan kewellposisan.</p>

  <details>
  <summary><h3>A. Menguji hanya keberadaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah menguji hanya keberadaan pada bahasan kesalahan umum kewellposisan secara tepat dan terukur (unit 13.1).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip menguji hanya keberadaan dalam konteks kesalahan umum kewellposisan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk menguji hanya keberadaan apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada kesalahan umum kewellposisan (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan menguji hanya keberadaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.1: Solusi gelombang dengan kecepatan rambat c = 340 m/s tidak merasakan gangguan di titik x = 0 hingga waktu t = |x|/340 detik (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menguji hanya keberadaan membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Hasil menguji hanya keberadaan mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Pada menguji hanya keberadaan, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>B. Mengabaikan kepekaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi mengabaikan kepekaan pada bahasan kesalahan umum kewellposisan secara tepat dan terukur (unit 13.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip mengabaikan kepekaan dalam konteks kesalahan umum kewellposisan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada mengabaikan kepekaan menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas kesalahan umum kewellposisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada mengabaikan kepekaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.2: Menukar tanda koefisien difusi k dari positif menjadi negatif langsung menghancurkan stabilitas karena semua frekuensi tinggi membesar eksponensial (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan mengabaikan kepekaan.</p>
  <h4>Keterkaitan</h4><p>Kajian mengabaikan kepekaan melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Pada mengabaikan kepekaan, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>C. Salah menafsirkan stabil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan salah menafsirkan stabil pada bahasan kesalahan umum kewellposisan secara tepat dan terukur (unit 13.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip salah menafsirkan stabil dalam konteks kesalahan umum kewellposisan, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada salah menafsirkan stabil berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik salah menafsirkan stabil, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.3: Prinsip maksimum lemah untuk persamaan panas pada [0,L] × [0,T] menjamin |u₁ − u₂| ≤ max |g₁ − g₂| pada batas parabolik (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep salah menafsirkan stabil langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada salah menafsirkan stabil, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan cara memperbaiki pada bahasan kesalahan umum kewellposisan secara tepat dan terukur (unit 13.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip cara memperbaiki dalam konteks kesalahan umum kewellposisan, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi cara memperbaiki menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior kesalahan umum kewellposisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan cara memperbaiki terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.4: Gangguan batas suhu ΔT = 0,5°C pada batang bersuhu tunak memenuhi prinsip maksimum sehingga selisih suhu di seluruh interior tidak melebihi 0,5°C (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian cara memperbaiki mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Gagasan cara memperbaiki melanjutkan Bab 12 dan memberi dasar verifikasi bagi langkah uji pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di cara memperbaiki ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah latihan menguji syarat pada bahasan kesalahan umum kewellposisan secara tepat dan terukur (unit 13.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip latihan menguji syarat dalam konteks kesalahan umum kewellposisan, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi latihan menguji syarat menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior kesalahan umum kewellposisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan latihan menguji syarat di kesalahan umum kewellposisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.5: Masalah gelombang tanpa syarat kecepatan awal u_t(x,0) melanggar ketunggalan karena takhingga banyak solusi berbeda dapat berbagi u(x,0) yang sama (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear latihan menguji syarat.</p>
  <h4>Keterkaitan</h4><p>Konsep latihan menguji syarat langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik latihan menguji syarat termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa kepekaan data pada bahasan kesalahan umum kewellposisan secara tepat dan terukur (unit 13.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip memeriksa kepekaan data dalam konteks kesalahan umum kewellposisan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian memeriksa kepekaan data mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.6: Ketergantungan kontinu pada norma L² persamaan panas maju menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ‖f₁ − f₂‖₂ untuk setiap t taknegatif (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa kepekaan data mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Penguasaan memeriksa kepekaan data memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di memeriksa kepekaan data ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan uji keberadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan membuktikan keberadaan dan ketunggalan menggunakan integral energi.</p>

  <details>
  <summary><h3>A. Soal panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan soal panas pada bahasan latihan uji keberadaan secara tepat dan terukur (unit 14.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip soal panas dalam konteks latihan uji keberadaan, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada soal panas menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas latihan uji keberadaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada soal panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.1: Ketergantungan kontinu pada norma L² persamaan panas maju menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ‖f₁ − f₂‖₂ untuk setiap t taknegatif (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Simpulan soal panas menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada soal panas, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>B. Soal gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan soal gelombang pada bahasan latihan uji keberadaan secara tepat dan terukur (unit 14.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip soal gelombang dalam konteks latihan uji keberadaan, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam soal gelombang adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada latihan uji keberadaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek soal gelombang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.2: Pada rumus d′Alembert u(x,t) = [φ(x+ct)+φ(x−ct)]/2 + (1/(2c)) ∫ ψ(s) ds, domain ketergantungan titik (x₀, t₀) adalah segmen [x₀ − ct₀, x₀ + ct₀] (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan soal gelombang membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Hasil soal gelombang mendukung pengisian tabel uji Hadamard (Bab 12) serta pencegahan kekeliruan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di soal gelombang ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi soal campuran pada bahasan latihan uji keberadaan secara tepat dan terukur (unit 14.3).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip soal campuran dalam konteks latihan uji keberadaan, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam soal campuran menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan soal campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.3: Kekekalan energi gelombang: E(t) = (1/2) ∫ (u_t² + c² u_x²) dx bersifat konstan sepanjang waktu untuk ujung terikat homogen (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Gagasan soal campuran melanjutkan Bab 13 dan memberi dasar verifikasi bagi langkah uji pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa menyertakan kecepatan awal u_t(x,0) dalam uji ketunggalan soal campuran persamaan gelombang orde dua.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir pembahasan pada bahasan latihan uji keberadaan secara tepat dan terukur (unit 14.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip pembahasan dalam konteks latihan uji keberadaan, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk pembahasan apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada latihan uji keberadaan (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada pembahasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.4: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan pembahasan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman pembahasan menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada pembahasan ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa kepekaan data pada bahasan latihan uji keberadaan secara tepat dan terukur (unit 14.5).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip memeriksa kepekaan data dalam konteks latihan uji keberadaan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi memeriksa kepekaan data menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior latihan uji keberadaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.5: Menukar tanda koefisien difusi k dari positif menjadi negatif langsung menghancurkan stabilitas karena semua frekuensi tinggi membesar eksponensial (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa kepekaan data mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Gagasan memeriksa kepekaan data melanjutkan Bab 13 dan memberi dasar verifikasi bagi langkah uji pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik memeriksa kepekaan data termasuk penalaran keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan uji kestabilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pengujian kestabilan dan amplifikasi galat mode Fourier pada persamaan panas maupun gelombang.</p>

  <details>
  <summary><h3>A. Soal data awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan soal data awal pada bahasan latihan uji kestabilan secara tepat dan terukur (unit 15.1).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip soal data awal dalam konteks latihan uji kestabilan, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam soal data awal adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada latihan uji kestabilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada soal data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.1: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan soal data awal membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Pemahaman soal data awal menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada soal data awal.</p>
  </details>

  <details>
  <summary><h3>B. Soal data batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan soal data batas pada bahasan latihan uji kestabilan secara tepat dan terukur (unit 15.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip soal data batas dalam konteks latihan uji kestabilan, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian soal data batas mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik soal data batas, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.2: Solusi gelombang dengan kecepatan rambat c = 340 m/s tidak merasakan gangguan di titik x = 0 hingga waktu t = |x|/340 detik (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Fokus soal data batas berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Pemahaman soal data batas menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di soal data batas ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan soal campuran pada bahasan latihan uji kestabilan secara tepat dan terukur (unit 15.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip soal campuran dalam konteks latihan uji kestabilan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi soal campuran diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat latihan uji kestabilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan memakai mode Fourier w_n = a_n(t) sin(nπx/L) dan evaluasi apakah faktor pertumbuhan membesar saat n menuju takhingga pada soal campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.3: Contoh Hadamard pada persamaan Laplace u_xx + u_yy = 0 dengan u(x,0) = 0, u_y(x,0) = (1/n) sin(nx) menghasilkan u_n(x,y) = (1/n²) sin(nx) sinh(ny) yang meledak saat n besar (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir soal campuran.</p>
  <h4>Keterkaitan</h4><p>Konsep soal campuran langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada soal campuran, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji pembahasan pada bahasan latihan uji kestabilan secara tepat dan terukur (unit 15.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip pembahasan dalam konteks latihan uji kestabilan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas kontinu dalam pembahasan menuntut setiap toleransi ε memiliki batas δ sehingga gangguan data ≤ δ menjaga selisih solusi ≤ ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji pembahasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.4: Batas kepekaan energi gelombang terhadap gangguan kecepatan awal ψ − ψ̃ berlipat sebesar t/(2c) dalam norma maksimum satu dimensi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir pembahasan.</p>
  <h4>Keterkaitan</h4><p>Temuan pembahasan mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik pembahasan termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan mencatat hasil pada bahasan latihan uji kestabilan secara tepat dan terukur (unit 15.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip mencatat hasil dalam konteks latihan uji kestabilan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian mencatat hasil mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.5: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Gagasan mencatat hasil melanjutkan Bab 14 dan memberi dasar verifikasi bagi langkah uji pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada mencatat hasil, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita masalah balik pada pelat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan masalah balik penentuan sumber panas pada pelat logam yang sensitif terhadap derau ukur.</p>

  <details>
  <summary><h3>A. Membaca masalah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi membaca masalah pada bahasan soal cerita masalah balik pada pelat secara tepat dan terukur (unit 16.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip membaca masalah dalam konteks soal cerita masalah balik pada pelat, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada membaca masalah berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada membaca masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.1: Contoh Hadamard pada persamaan Laplace u_xx + u_yy = 0 dengan u(x,0) = 0, u_y(x,0) = (1/n) sin(nx) menghasilkan u_n(x,y) = (1/n²) sin(nx) sinh(ny) yang meledak saat n besar (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan solusi nonlinear seperti persamaan Burgers berkejut tidak dibahas dalam kerangka linear membaca masalah.</p>
  <h4>Keterkaitan</h4><p>Simpulan membaca masalah menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di membaca masalah ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>B. Menguji</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi menguji pada bahasan soal cerita masalah balik pada pelat secara tepat dan terukur (unit 16.2).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip menguji dalam konteks soal cerita masalah balik pada pelat, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian menguji mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek menguji.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.2: Pada persamaan difusi dengan sumber Q(x,t) tak terbatas di batas, keberadaan solusi klasik C² dapat gagal sehingga perlu ruang solusi lemah (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir menguji.</p>
  <h4>Keterkaitan</h4><p>Penguasaan menguji memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik menguji termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menyimpulkan pada bahasan soal cerita masalah balik pada pelat secara tepat dan terukur (unit 16.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks soal cerita masalah balik pada pelat, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain pengaruh pada kajian menyimpulkan mencakup seluruh titik ruang-waktu yang dapat dipengaruhi oleh perubahan data di sekitar satu titik awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan menyimpulkan terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.3: Perbandingan laju amplifikasi: persamaan panas maju stabil dengan faktor ≤ 1, sedangkan masalah balik panas tidak stabil terhadap derau berapa pun kecilnya (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyimpulkan membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Kajian menyimpulkan melengkapi analisis domain ketergantungan karakteristik gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di menyimpulkan: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan memeriksa pada bahasan soal cerita masalah balik pada pelat secara tepat dan terukur (unit 16.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa dalam konteks soal cerita masalah balik pada pelat, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi memeriksa diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat soal cerita masalah balik pada pelat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji memeriksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.4: Uji kepekaan rekonstruksi suhu awal: derau ukur 10⁻³ pada mode n = 10 setelah t = 0,1 detik membesar menjadi 10⁻³ e¹⁰ ≈ 22,03 jika dibalik langsung (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji syarat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi latihan menguji syarat pada bahasan soal cerita masalah balik pada pelat secara tepat dan terukur (unit 16.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip latihan menguji syarat dalam konteks soal cerita masalah balik pada pelat, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi latihan menguji syarat diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat soal cerita masalah balik pada pelat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan latihan menguji syarat di soal cerita masalah balik pada pelat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.5: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Gagasan latihan menguji syarat melanjutkan Bab 15 dan memberi dasar verifikasi bagi langkah uji pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik latihan menguji syarat termasuk penalaran keliru.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa kepekaan data pada bahasan soal cerita masalah balik pada pelat secara tepat dan terukur (unit 16.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip memeriksa kepekaan data dalam konteks soal cerita masalah balik pada pelat, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada memeriksa kepekaan data menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas soal cerita masalah balik pada pelat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan selisih w = u₁ − u₂ dengan w lalu integralkan parsial terhadap ruang untuk memeriksa tanda turunan energi pada memeriksa kepekaan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.6: Kekekalan energi gelombang: E(t) = (1/2) ∫ (u_t² + c² u_x²) dx bersifat konstan sepanjang waktu untuk ujung terikat homogen (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa kepekaan data menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di memeriksa kepekaan data: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir batas kepekaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaksir batas amplifikasi kepekaan galat awal-batas melalui norma L² dan prinsip maksimum.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan contoh pembanding pada bahasan menaksir batas kepekaan secara tepat dan terukur (unit 17.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip contoh pembanding dalam konteks menaksir batas kepekaan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk contoh pembanding apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada menaksir batas kepekaan (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji contoh pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.1: Prinsip maksimum lemah untuk persamaan panas pada [0,L] × [0,T] menjamin |u₁ − u₂| ≤ max |g₁ − g₂| pada batas parabolik (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir contoh pembanding.</p>
  <h4>Keterkaitan</h4><p>Gagasan contoh pembanding melanjutkan Bab 16 dan memberi dasar verifikasi bagi langkah uji pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di contoh pembanding ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan memeriksa kewajaran pada bahasan menaksir batas kepekaan secara tepat dan terukur (unit 17.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa kewajaran dalam konteks menaksir batas kepekaan, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi memeriksa kewajaran menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior menaksir batas kepekaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masalah balik memeriksa kewajaran, evaluasi faktor amplifikasi eⁿ²ᵀ terhadap tingkat derau pengukuran guna menentukan apakah regularisasi diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.2: Kekekalan energi gelombang: E(t) = (1/2) ∫ (u_t² + c² u_x²) dx bersifat konstan sepanjang waktu untuk ujung terikat homogen (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Fokus memeriksa kewajaran berada pada PDP linear klasik orde dua; stabilitas sistem PDB nonlinier dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa kewajaran langsung terpakai dalam latihan ketunggalan energi (Bab 14–15) dan kasus rekonstruksi suhu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rambat gangguan persamaan panas terbatas seperti gelombang adalah kekeliruan fisis pada memeriksa kewajaran.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah menyimpulkan pada bahasan menaksir batas kepekaan secara tepat dan terukur (unit 17.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menyimpulkan dalam konteks menaksir batas kepekaan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada menyimpulkan menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas menaksir batas kepekaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan maksimum mutlak selisih data di batas parabolik guna menerapkan prinsip maksimum pada persoalan menyimpulkan di menaksir batas kepekaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.3: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Simpulan menyimpulkan menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyimpulkan ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mencatat hasil pada bahasan menaksir batas kepekaan secara tepat dan terukur (unit 17.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks menaksir batas kepekaan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan dalam mencatat hasil adalah himpunan titik data awal yang benar-benar memengaruhi nilai solusi di satu titik (x₀, t₀) pada menaksir batas kepekaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.4: Solusi gelombang dengan kecepatan rambat c = 340 m/s tidak merasakan gangguan di titik x = 0 hingga waktu t = |x|/340 detik (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis syarat kestabilan skema beda hingga CFL untuk komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mencatat hasil menjelaskan mengapa deret pemisahan variabel (Buku 36) dapat diandalkan secara fisis.</p>
  <h4>Kesalahan umum</h4><p>Pada mencatat hasil, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kepekaan data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa kepekaan data pada bahasan menaksir batas kepekaan secara tepat dan terukur (unit 17.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip memeriksa kepekaan data dalam konteks menaksir batas kepekaan, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada memeriksa kepekaan data berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan memeriksa kepekaan data terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.5: Kekekalan energi gelombang: E(t) = (1/2) ∫ (u_t² + c² u_x²) dx bersifat konstan sepanjang waktu untuk ujung terikat homogen (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa kepekaan data membatasi ruang dimensi pada satu atau dua variabel ruang ditambah waktu.</p>
  <h4>Keterkaitan</h4><p>Gagasan memeriksa kepekaan data melanjutkan Bab 16 dan memberi dasar verifikasi bagi langkah uji pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa kepekaan data, mengabaikan pemilihan norma (L² vs maksimum) dapat mengaburkan makna batas kepekaan data awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rekonstruksi suhu awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan kajian kasus rekonstruksi suhu awal serta alasan perlunya regularisasi data.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah membaca data pada bahasan kajian kasus rekonstruksi suhu awal secara tepat dan terukur (unit 18.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip membaca data dalam konteks kajian kasus rekonstruksi suhu awal, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah balik (inverse problem) pada membaca data berupaya memulihkan data awal atau parameter fisik dari pengamatan solusi di waktu kemudian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung interval [x₀ − ct₀, x₀ + ct₀] dari karakteristik x ± ct = konstan untuk memetakan domain pengaruh aspek membaca data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.1: Pada pelat persegi panjang dengan data batas derau frekuensi tinggi, bagian interior pelat meredam derau lebih cepat dibandingkan tepi (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Sobolev dan keberadaan solusi lemah umum tingkat pascasarjana berada di luar cakupan membaca data.</p>
  <h4>Keterkaitan</h4><p>Penguasaan membaca data memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim di membaca data: menerapkan metode energi tanpa memeriksa apakah suku batas saat integrasi parsial bernilai nol.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkritisi menganalisis pada bahasan kajian kasus rekonstruksi suhu awal secara tepat dan terukur (unit 18.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip menganalisis dalam konteks kajian kasus rekonstruksi suhu awal, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang pada menganalisis menggabungkan suku kinetik ½∫u_t² dx dan potensial ½c²∫u_x² dx sebagai ukuran stabilitas kajian kasus rekonstruksi suhu awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji menganalisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.2: Perbandingan laju amplifikasi: persamaan panas maju stabil dengan faktor ≤ 1, sedangkan masalah balik panas tidak stabil terhadap derau berapa pun kecilnya (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Teknik eksplisit menyusun deret solusi panas dan gelombang dirujuk kembali ke Buku 34–36.</p>
  <h4>Keterkaitan</h4><p>Gagasan menganalisis melanjutkan Bab 17 dan memberi dasar verifikasi bagi langkah uji pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada menganalisis, menyimpulkan bahwa semua masalah nilai batas Laplace bersifat well-posed termasuk masalah Cauchy.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan menyimpulkan pada bahasan kajian kasus rekonstruksi suhu awal secara tepat dan terukur (unit 18.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks kajian kasus rekonstruksi suhu awal, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum bagi menyimpulkan menyatakan ekstrem fungsi harmonik atau solusi panas dicapai di batas daerah, bukan semata di titik interior kajian kasus rekonstruksi suhu awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga pos secara berurutan: keberadaan solusi, bukti ketunggalan, lalu estimasi norma galat guna merampungkan uji menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.3: Persamaan panas mundur u_t = −u_xx dengan data awal u_n(x,0) = (1/n) sin(nx) tumbuh menjadi u_n(x,t) = (1/n) eⁿ²ᵗ sin(nx); untuk n = 5 dan t = 0,2 faktor tumbuhnya e⁵ ≈ 148.41 (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyimpulkan mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Temuan menyimpulkan mendasari perhitungan batas kepekaan kuantitatif (Bab 17) bagi data ukur berderau.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada menyimpulkan ialah menganggap bukti ketunggalan otomatis menjamin kestabilan terhadap derau data.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi menyusun laporan pada bahasan kajian kasus rekonstruksi suhu awal secara tepat dan terukur (unit 18.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip menyusun laporan dalam konteks kajian kasus rekonstruksi suhu awal, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma energi L² bagi menyusun laporan diukur oleh ‖w(·,t)‖₂ = √(∫ |w(x,t)|² dx) guna memantau pertumbuhan atau peluruhan galat kajian kasus rekonstruksi suhu awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai norma maksimum dan norma L² pada data awal serta solusi agar kepekaan menyusun laporan terukur secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.4: Menukar tanda koefisien difusi k dari positif menjadi negatif langsung menghancurkan stabilitas karena semua frekuensi tinggi membesar eksponensial (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyusun laporan mengasumsikan koefisien fisik konstan dan batas daerah mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Simpulan menyusun laporan menjadi penutup teoretis rumpun 08 sebelum beralih ke aplikasi klasik pada rumpun 09.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyusun laporan ketika memakai persamaan panas mundur seolah stabil hanya karena rumusnya mirip versi maju.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mencatat hasil pada bahasan kajian kasus rekonstruksi suhu awal secara tepat dan terukur (unit 18.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mencatat hasil dalam konteks kajian kasus rekonstruksi suhu awal, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas disebut well-posed Hadamard untuk mencatat hasil apabila solusinya ada, tunggal, serta bergantung kontinu terhadap data pada kajian kasus rekonstruksi suhu awal (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertidaksamaan energi E(t) ≤ E(0) untuk menyimpulkan bahwa galat awal kecil tidak pernah meledak pada bahasan mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.5: Pada rumus d′Alembert u(x,t) = [φ(x+ct)+φ(x−ct)]/2 + (1/(2c)) ∫ ψ(s) ds, domain ketergantungan titik (x₀, t₀) adalah segmen [x₀ − ct₀, x₀ + ct₀] (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi regularisasi Tikhonov lanjutan hanya disinggung secara konseptual pada akhir mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Penguasaan mencatat hasil memperjelas perbedaan sifat peredaman panas (Bab 6) dan kekekalan gelombang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan solusi formal sebagai deret dengan jaminan konvergensi klasik mencatat hasil termasuk penalaran keliru.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Evans, L. C. (2010). <em>Partial Differential Equations</em> (Edisi ke-2, Graduate Studies in Mathematics, Vol. 19). Providence, RI: American Mathematical Society.</li>
<li>Haberman, R. (2013). <em>Applied Partial Differential Equations with Fourier Series and Boundary Value Problems</em> (Edisi ke-5). Boston, MA: Pearson.</li>
<li>Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (Edisi ke-2). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Teschl, G. (2009). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
</ul>
