<h1>Kewellposisan dan Stabilitas Solusi Persamaan Parsial</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> kewellposisan Hadamard, keberadaan, ketunggalan, ketergantungan kontinu terhadap data awal-batas, domain pengaruh, dan stabilitas solusi persamaan parsial; metode penyelesaian persamaan panas, gelombang, serta Laplace menjadi milik Buku 34–36, dan stabilitas sistem nonlinier menjadi milik rumpun 06.</p>

<details>
<summary><h2>Bab 1: Gagasan masalah yang well-posed</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan tiga syarat Hadamard bagi masalah nilai awal-batas PDP klasik.</p>

  <details>
  <summary><h3>A. Definisi kewellposisan Hadamard</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis definisi kewellposisan hadamard dalam konteks gagasan masalah yang well-posed secara sahih (unit 1.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip definisi kewellposisan hadamard pada gagasan masalah yang well-posed dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi definisi kewellposisan hadamard dalam gagasan masalah yang well-posed memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik definisi kewellposisan hadamard: tuliskan persamaan pengatur gagasan masalah yang well-posed, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.1: Syarat Hadamard menuntut solusi ada, tunggal, dan stabil terhadap gangguan kecil data awal-batas pada persamaan panas maju u_t = k u_xx. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Uraian definisi kewellposisan hadamard dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Keterampilan definisi kewellposisan hadamard menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada definisi kewellposisan hadamard: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Menguji keberadaan sebagai syarat pertama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan menguji keberadaan sebagai syarat pertama dalam konteks gagasan masalah yang well-posed secara sahih (unit 1.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menguji keberadaan sebagai syarat pertama pada gagasan masalah yang well-posed dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menguji keberadaan sebagai syarat pertama membedakan pernyataan lokal maupun global agar langkah verifikasi pada gagasan masalah yang well-posed tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa menguji keberadaan sebagai syarat pertama: substitusikan balik solusi ke persamaan gagasan masalah yang well-posed dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.2: Pada persamaan Laplace dalam cakram berbatas data kontinu, keberadaan solusi dijamin rumus integral Poisson. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Uraian menguji keberadaan sebagai syarat pertama dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Alur analisis menguji keberadaan sebagai syarat pertama melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menguji keberadaan sebagai syarat pertama: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>C. Peran ketunggalan pada prediksi fisik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi peran ketunggalan pada prediksi fisik dalam konteks gagasan masalah yang well-posed secara sahih (unit 1.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip peran ketunggalan pada prediksi fisik pada gagasan masalah yang well-posed dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal peran ketunggalan pada prediksi fisik mengacu pada standar baku gagasan masalah yang well-posed dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik peran ketunggalan pada prediksi fisik: tuliskan persamaan pengatur gagasan masalah yang well-posed, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.3: Jika dua profil suhu memenuhi data awal dan batas identik, sistem fisika hanya boleh menghasilkan satu evolusi suhu. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian peran ketunggalan pada prediksi fisik menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep peran ketunggalan pada prediksi fisik memperkuat materi Bab 1 dan langsung dipakai sebagai pijakan pengerjaan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di peran ketunggalan pada prediksi fisik adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>D. Makna ketergantungan kontinu terhadap data ukur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi makna ketergantungan kontinu terhadap data ukur dalam konteks gagasan masalah yang well-posed secara sahih (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip makna ketergantungan kontinu terhadap data ukur pada gagasan masalah yang well-posed dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja makna ketergantungan kontinu terhadap data ukur membedakan pernyataan lokal maupun global agar langkah verifikasi pada gagasan masalah yang well-posed tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi makna ketergantungan kontinu terhadap data ukur: bentuk ketaksamaan pengapit untuk besaran di gagasan masalah yang well-posed sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.4: Derau pengukuran termometer sebesar 0,1°C tidak boleh memicu lonjakan suhu prediksi menjadi jutaan derajat. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Fokus makna ketergantungan kontinu terhadap data ukur terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Alur analisis makna ketergantungan kontinu terhadap data ukur melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik makna ketergantungan kontinu terhadap data ukur, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan well-posed dan ill-posed pada aplikasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan perbedaan well-posed dan ill-posed pada aplikasi dalam konteks gagasan masalah yang well-posed secara sahih (unit 1.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip perbedaan well-posed dan ill-posed pada aplikasi pada gagasan masalah yang well-posed dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik perbedaan well-posed dan ill-posed pada aplikasi, besaran utama didefinisikan eksplisit sesuai konteks gagasan masalah yang well-posed beserta syarat domain dan satuan konsisten (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbedaan well-posed dan ill-posed pada aplikasi pada gagasan masalah yang well-posed: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.5: Persamaan panas maju bersifat well-posed, sedangkan membalik waktu ke masa lalu bersifat ill-posed karena derau meledak. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Fokus perbedaan well-posed dan ill-posed pada aplikasi terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep perbedaan well-posed dan ill-posed pada aplikasi memperkuat materi Bab 1 dan langsung dipakai sebagai pijakan pengerjaan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik perbedaan well-posed dan ill-posed pada aplikasi, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>F. Peta cek cepat tiga syarat pada model PDP</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan peta cek cepat tiga syarat pada model pdp dalam konteks gagasan masalah yang well-posed secara sahih (unit 1.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip peta cek cepat tiga syarat pada model pdp pada gagasan masalah yang well-posed dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis peta cek cepat tiga syarat pada model pdp dikunci di lingkungan gagasan masalah yang well-posed menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik peta cek cepat tiga syarat pada model pdp: tuliskan persamaan pengatur gagasan masalah yang well-posed, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.6: Sebelum menghitung deret, verifikasi apakah syarat awal dan batas sesuai tipe persamaan (eliptik, parabolik, hiperbolik). (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Fokus peta cek cepat tiga syarat pada model pdp terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman peta cek cepat tiga syarat pada model pdp menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam peta cek cepat tiga syarat pada model pdp, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Keberadaan solusi</h2></summary>
<p><strong>Catatan:</strong> Membahas syarat keteraturan data dan domain agar solusi klasik maupun lemah benar-benar ada.</p>

  <details>
  <summary><h3>A. Syarat kompatibilitas batas dan data awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan syarat kompatibilitas batas dan data awal dalam konteks keberadaan solusi secara sahih (unit 2.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip syarat kompatibilitas batas dan data awal pada keberadaan solusi dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi syarat kompatibilitas batas dan data awal mengikuti konvensi keberadaan solusi, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik syarat kompatibilitas batas dan data awal: tuliskan persamaan pengatur keberadaan solusi, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.1: Pada u_t = u_xx di (0, π) dengan u(0,t)=u(π,t)=0, syarat awal f(0)=f(π)=0 menghindari lompatan takkontinu di sudut. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Uraian syarat kompatibilitas batas dan data awal dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Hasil pada syarat kompatibilitas batas dan data awal membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada syarat kompatibilitas batas dan data awal: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>B. Keberadaan solusi klasik C² dari deret Fourier</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keberadaan solusi klasik c² dari deret fourier dalam konteks keberadaan solusi secara sahih (unit 2.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip keberadaan solusi klasik c² dari deret fourier pada keberadaan solusi dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi keberadaan solusi klasik c² dari deret fourier mengikuti konvensi keberadaan solusi, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja keberadaan solusi klasik c² dari deret fourier: (1) identifikasi parameter diketahui, (2) pilih rumus inti keberadaan solusi, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.2: Untuk persamaan panas maju dengan t positif, peluruhan e⁻ⁿ²ᵗ menjamin deret dapat diturunkan berkali-kali. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup keberadaan solusi klasik c² dari deret fourier mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Hasil pada keberadaan solusi klasik c² dari deret fourier membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada keberadaan solusi klasik c² dari deret fourier: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh diskontinuitas sudut pada persamaan gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pengaruh diskontinuitas sudut pada persamaan gelombang dalam konteks keberadaan solusi secara sahih (unit 2.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip pengaruh diskontinuitas sudut pada persamaan gelombang pada keberadaan solusi dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis pengaruh diskontinuitas sudut pada persamaan gelombang dikunci di lingkungan keberadaan solusi menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik pengaruh diskontinuitas sudut pada persamaan gelombang: tuliskan persamaan pengatur keberadaan solusi, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.3: Pada tali yang dipetik berbentuk segitiga, solusi d′Alembert ada sebagai solusi lemah meski turunan kedua melompat. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Fokus pengaruh diskontinuitas sudut pada persamaan gelombang terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep pengaruh diskontinuitas sudut pada persamaan gelombang memperkuat materi Bab 1 dan langsung dipakai sebagai pijakan pengerjaan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi pengaruh diskontinuitas sudut pada persamaan gelombang ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>D. Syarat fluks keliling nol pada Laplace Neumann</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan syarat fluks keliling nol pada laplace neumann dalam konteks keberadaan solusi secara sahih (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip syarat fluks keliling nol pada laplace neumann pada keberadaan solusi dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis syarat fluks keliling nol pada laplace neumann dikunci di lingkungan keberadaan solusi menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik syarat fluks keliling nol pada laplace neumann: tuliskan persamaan pengatur keberadaan solusi, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.4: Masalah u_xx + u_yy = 0 dengan ∂u/∂n = g hanya memiliki solusi bila ∮ g ds = 0 akibat Teorema Divergensi. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan syarat fluks keliling nol pada laplace neumann tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Hasil pada syarat fluks keliling nol pada laplace neumann membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam syarat fluks keliling nol pada laplace neumann, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan keberadaan dengan ruang fungsi data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kaitan keberadaan dengan ruang fungsi data dalam konteks keberadaan solusi secara sahih (unit 2.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip kaitan keberadaan dengan ruang fungsi data pada keberadaan solusi dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal kaitan keberadaan dengan ruang fungsi data mengacu pada standar baku keberadaan solusi dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa kaitan keberadaan dengan ruang fungsi data: substitusikan balik solusi ke persamaan keberadaan solusi dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.5: Data awal f yang kontinu sepotong-sepotong sudah cukup untuk menghasilkan solusi L² yang terdefinisi baik. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kaitan keberadaan dengan ruang fungsi data tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep kaitan keberadaan dengan ruang fungsi data memperkuat materi Bab 1 dan langsung dipakai sebagai pijakan pengerjaan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi kaitan keberadaan dengan ruang fungsi data ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Ketunggalan solusi</h2></summary>
<p><strong>Catatan:</strong> Membuktikan ketunggalan solusi panas, gelombang, dan Laplace memakai metode energi dan prinsip maksimum.</p>

  <details>
  <summary><h3>A. Metode energi pada persamaan panas satu dimensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis metode energi pada persamaan panas satu dimensi dalam konteks ketunggalan solusi secara sahih (unit 3.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip metode energi pada persamaan panas satu dimensi pada ketunggalan solusi dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja metode energi pada persamaan panas satu dimensi membedakan pernyataan lokal maupun global agar langkah verifikasi pada ketunggalan solusi tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi metode energi pada persamaan panas satu dimensi: bentuk ketaksamaan pengapit untuk besaran di ketunggalan solusi sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.1: Untuk selisih w = u₁ − u₂, diperoleh ½ d/dt ∫ w² dx = −k ∫ (w_x)² dx ≤ 0 sehingga w(x,t) = 0 bila w(x,0) = 0. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian metode energi pada persamaan panas satu dimensi menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Hasil pada metode energi pada persamaan panas satu dimensi membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada metode energi pada persamaan panas satu dimensi: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip maksimum untuk ketunggalan panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi prinsip maksimum untuk ketunggalan panas dalam konteks ketunggalan solusi secara sahih (unit 3.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip prinsip maksimum untuk ketunggalan panas pada ketunggalan solusi dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik prinsip maksimum untuk ketunggalan panas, besaran utama didefinisikan eksplisit sesuai konteks ketunggalan solusi beserta syarat domain dan satuan konsisten (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja prinsip maksimum untuk ketunggalan panas: (1) identifikasi parameter diketahui, (2) pilih rumus inti ketunggalan solusi, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.2: Jika dua solusi panas berbagi nilai di batas parabolik, selisih w mencapai maksimum dan minimum 0 di batas sehingga identik. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup prinsip maksimum untuk ketunggalan panas mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Hasil pada prinsip maksimum untuk ketunggalan panas membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi prinsip maksimum untuk ketunggalan panas ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Kekekalan energi untuk ketunggalan gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir kekekalan energi untuk ketunggalan gelombang dalam konteks ketunggalan solusi secara sahih (unit 3.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip kekekalan energi untuk ketunggalan gelombang pada ketunggalan solusi dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal kekekalan energi untuk ketunggalan gelombang mengacu pada standar baku ketunggalan solusi dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi kekekalan energi untuk ketunggalan gelombang: bentuk ketaksamaan pengapit untuk besaran di ketunggalan solusi sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.3: Energi E(t) = ½ ∫ (w_t² + c² w_x²) dx konstan; dengan w(x,0) = w_t(x,0) = 0 diperoleh E(t) = 0 sehingga w identik nol. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup kekekalan energi untuk ketunggalan gelombang mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Alur analisis kekekalan energi untuk ketunggalan gelombang melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada kekekalan energi untuk ketunggalan gelombang: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Prinsip maksimum fungsi harmonik Laplace</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan prinsip maksimum fungsi harmonik laplace dalam konteks ketunggalan solusi secara sahih (unit 3.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip prinsip maksimum fungsi harmonik laplace pada ketunggalan solusi dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi prinsip maksimum fungsi harmonik laplace dalam ketunggalan solusi memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja prinsip maksimum fungsi harmonik laplace: (1) identifikasi parameter diketahui, (2) pilih rumus inti ketunggalan solusi, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.4: Selisih dua solusi Dirichlet Laplace mencapai ekstrem di ∂Ω; karena nol di batas, keduanya identik di interior. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan prinsip maksimum fungsi harmonik laplace tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan prinsip maksimum fungsi harmonik laplace menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik prinsip maksimum fungsi harmonik laplace, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Kegagalan ketunggalan tanpa syarat data lengkap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kegagalan ketunggalan tanpa syarat data lengkap dalam konteks ketunggalan solusi secara sahih (unit 3.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip kegagalan ketunggalan tanpa syarat data lengkap pada ketunggalan solusi dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja kegagalan ketunggalan tanpa syarat data lengkap membedakan pernyataan lokal maupun global agar langkah verifikasi pada ketunggalan solusi tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja kegagalan ketunggalan tanpa syarat data lengkap: (1) identifikasi parameter diketahui, (2) pilih rumus inti ketunggalan solusi, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.5: Persamaan gelombang tanpa kecepatan awal u_t(x,0) memiliki takhingga banyak solusi berbeda untuk posisi awal sama. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja kegagalan ketunggalan tanpa syarat data lengkap menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Temuan kegagalan ketunggalan tanpa syarat data lengkap memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam kegagalan ketunggalan tanpa syarat data lengkap, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Ketergantungan kontinu pada data</h2></summary>
<p><strong>Catatan:</strong> Mengukur respons selisih solusi terhadap gangguan kecil syarat awal dan syarat batas.</p>

  <details>
  <summary><h3>A. Formulasi ε–δ stabilitas pada norma L²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir formulasi ε–δ stabilitas pada norma l² dalam konteks ketergantungan kontinu pada data secara sahih (unit 4.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip formulasi ε–δ stabilitas pada norma l² pada ketergantungan kontinu pada data dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal formulasi ε–δ stabilitas pada norma l² mengacu pada standar baku ketergantungan kontinu pada data dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa formulasi ε–δ stabilitas pada norma l²: substitusikan balik solusi ke persamaan ketergantungan kontinu pada data dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.1: Untuk setiap ε positif, pilih δ = ε sehingga ‖f₁ − f₂‖₂ ≤ δ menjamin ‖u₁(·,t) − u₂(·,t)‖₂ ≤ ε. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja formulasi ε–δ stabilitas pada norma l² menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan formulasi ε–δ stabilitas pada norma l² menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi formulasi ε–δ stabilitas pada norma l² ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>B. Stabilitas norma maksimum persamaan panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji stabilitas norma maksimum persamaan panas dalam konteks ketergantungan kontinu pada data secara sahih (unit 4.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip stabilitas norma maksimum persamaan panas pada ketergantungan kontinu pada data dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal stabilitas norma maksimum persamaan panas mengacu pada standar baku ketergantungan kontinu pada data dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik stabilitas norma maksimum persamaan panas: tuliskan persamaan pengatur ketergantungan kontinu pada data, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.2: Prinsip maksimum memastikan max |u₁ − u₂| ≤ max |g₁ − g₂| pada seluruh domain [0,L] × [0,T]. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Fokus stabilitas norma maksimum persamaan panas terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep stabilitas norma maksimum persamaan panas memperkuat materi Bab 3 dan langsung dipakai sebagai pijakan pengerjaan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam stabilitas norma maksimum persamaan panas, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>C. Estimasi selisih data awal persamaan gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi estimasi selisih data awal persamaan gelombang dalam konteks ketergantungan kontinu pada data secara sahih (unit 4.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip estimasi selisih data awal persamaan gelombang pada ketergantungan kontinu pada data dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja estimasi selisih data awal persamaan gelombang membedakan pernyataan lokal maupun global agar langkah verifikasi pada ketergantungan kontinu pada data tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung estimasi selisih data awal persamaan gelombang: gunakan substitusi baku ketergantungan kontinu pada data, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.3: Dari d′Alembert, gangguan |φ₁ − φ₂| ≤ δ dan |ψ₁ − ψ₂| ≤ η membatasi |u₁ − u₂| ≤ δ + η t/(2c). (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Uraian estimasi selisih data awal persamaan gelombang dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Hasil pada estimasi selisih data awal persamaan gelombang membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam estimasi selisih data awal persamaan gelombang, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>D. Peran konstanta Lipschitz global aliran linear</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan peran konstanta lipschitz global aliran linear dalam konteks ketergantungan kontinu pada data secara sahih (unit 4.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip peran konstanta lipschitz global aliran linear pada ketergantungan kontinu pada data dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal peran konstanta lipschitz global aliran linear mengacu pada standar baku ketergantungan kontinu pada data dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung peran konstanta lipschitz global aliran linear: gunakan substitusi baku ketergantungan kontinu pada data, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.4: Pada masalah panas linear, operator evolusi S(t) bersifat kontraktif dengan norma operator ≤ 1 di ruang L². (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja peran konstanta lipschitz global aliran linear menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Hasil pada peran konstanta lipschitz global aliran linear membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi peran konstanta lipschitz global aliran linear ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan stabilitas norma maksimum vs energi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji perbandingan stabilitas norma maksimum vs energi dalam konteks ketergantungan kontinu pada data secara sahih (unit 4.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip perbandingan stabilitas norma maksimum vs energi pada ketergantungan kontinu pada data dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi perbandingan stabilitas norma maksimum vs energi mengikuti konvensi ketergantungan kontinu pada data, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa perbandingan stabilitas norma maksimum vs energi: substitusikan balik solusi ke persamaan ketergantungan kontinu pada data dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.5: Gangguan sempit beramplitudo besar dapat memiliki norma L² kecil tetapi norma maksimum tetap tinggi. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perbandingan stabilitas norma maksimum vs energi tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Alur analisis perbandingan stabilitas norma maksimum vs energi melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi perbandingan stabilitas norma maksimum vs energi ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>F. Tafsir batas galat pada eksperimen berulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan tafsir batas galat pada eksperimen berulang dalam konteks ketergantungan kontinu pada data secara sahih (unit 4.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip tafsir batas galat pada eksperimen berulang pada ketergantungan kontinu pada data dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi tafsir batas galat pada eksperimen berulang mengikuti konvensi ketergantungan kontinu pada data, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja tafsir batas galat pada eksperimen berulang: (1) identifikasi parameter diketahui, (2) pilih rumus inti ketergantungan kontinu pada data, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.6: Batas selisih menjamin penyimpangan eksperimen terkurung bila ketelitian sensor terus ditingkatkan. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja tafsir batas galat pada eksperimen berulang menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Temuan tafsir batas galat pada eksperimen berulang memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik tafsir batas galat pada eksperimen berulang, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh masalah tidak well-posed</h2></summary>
<p><strong>Catatan:</strong> Menampilkan kasus klasik pelanggaran Hadamard seperti panas mundur dan Cauchy Laplace.</p>

  <details>
  <summary><h3>A. Persamaan panas mundur Hadamard</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji persamaan panas mundur hadamard dalam konteks contoh masalah tidak well-posed secara sahih (unit 5.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip persamaan panas mundur hadamard pada contoh masalah tidak well-posed dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi persamaan panas mundur hadamard mengikuti konvensi contoh masalah tidak well-posed, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur persamaan panas mundur hadamard pada contoh masalah tidak well-posed: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.1: Untuk u_t = −u_xx dengan u_n(x,0) = (1/n) sin(nx), solusi tumbuh (1/n) eⁿ²ᵗ sin(nx); pada n=5, t=0,2 faktornya e⁵ ≈ 148,41. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian persamaan panas mundur hadamard menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterampilan persamaan panas mundur hadamard menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik persamaan panas mundur hadamard, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>B. Masalah Cauchy untuk persamaan Laplace</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan masalah cauchy untuk persamaan laplace dalam konteks contoh masalah tidak well-posed secara sahih (unit 5.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip masalah cauchy untuk persamaan laplace pada contoh masalah tidak well-posed dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi masalah cauchy untuk persamaan laplace mengikuti konvensi contoh masalah tidak well-posed, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik masalah cauchy untuk persamaan laplace: tuliskan persamaan pengatur contoh masalah tidak well-posed, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.2: Pada u_xx + u_yy = 0 dengan u(x,0)=0 dan u_y(x,0)=(1/n) sin(nx), solusi (1/n²) sin(nx) sinh(ny) meledak saat n → ∞. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup masalah cauchy untuk persamaan laplace mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Pemahaman masalah cauchy untuk persamaan laplace menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di masalah cauchy untuk persamaan laplace adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>C. Pertumbuhan eksponensial mode frekuensi tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis pertumbuhan eksponensial mode frekuensi tinggi dalam konteks contoh masalah tidak well-posed secara sahih (unit 5.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip pertumbuhan eksponensial mode frekuensi tinggi pada contoh masalah tidak well-posed dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis pertumbuhan eksponensial mode frekuensi tinggi dikunci di lingkungan contoh masalah tidak well-posed menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik pertumbuhan eksponensial mode frekuensi tinggi: tuliskan persamaan pengatur contoh masalah tidak well-posed, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.3: Semakin tinggi bilangan gelombang n, semakin kecil gangguan awal yang dibutuhkan untuk memicu ledakan takterbatas. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pertumbuhan eksponensial mode frekuensi tinggi tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Pemahaman pertumbuhan eksponensial mode frekuensi tinggi menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi pertumbuhan eksponensial mode frekuensi tinggi ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>D. Dampak ill-posedness terhadap perhitungan komputer</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan dampak ill-posedness terhadap perhitungan komputer dalam konteks contoh masalah tidak well-posed secara sahih (unit 5.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip dampak ill-posedness terhadap perhitungan komputer pada contoh masalah tidak well-posed dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi dampak ill-posedness terhadap perhitungan komputer dalam contoh masalah tidak well-posed memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja dampak ill-posedness terhadap perhitungan komputer: (1) identifikasi parameter diketahui, (2) pilih rumus inti contoh masalah tidak well-posed, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.4: Galat pembulatan mesin sebesar 10⁻¹⁶ otomatis bertindak sebagai derau frekuensi tinggi yang merusak hasil. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja dampak ill-posedness terhadap perhitungan komputer menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Hasil pada dampak ill-posedness terhadap perhitungan komputer membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di dampak ill-posedness terhadap perhitungan komputer adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa pelanggaran satu syarat sudah cukup</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mengapa pelanggaran satu syarat sudah cukup dalam konteks contoh masalah tidak well-posed secara sahih (unit 5.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip mengapa pelanggaran satu syarat sudah cukup pada contoh masalah tidak well-posed dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik mengapa pelanggaran satu syarat sudah cukup, besaran utama didefinisikan eksplisit sesuai konteks contoh masalah tidak well-posed beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mengapa pelanggaran satu syarat sudah cukup pada contoh masalah tidak well-posed: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.5: Meskipun masalah Cauchy Laplace memiliki solusi unik secara analitik (Cauchy–Kowalevski), gagalnya stabilitas membuatnya ill-posed. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup mengapa pelanggaran satu syarat sudah cukup mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Temuan mengapa pelanggaran satu syarat sudah cukup memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di mengapa pelanggaran satu syarat sudah cukup adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Stabilitas solusi panas</h2></summary>
<p><strong>Catatan:</strong> Menganalisis sifat peredaman alami dan penghalusan instan persamaan difusi panas maju.</p>

  <details>
  <summary><h3>A. Peluruhan eksponensial tiap mode Fourier panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan peluruhan eksponensial tiap mode fourier panas dalam konteks stabilitas solusi panas secara sahih (unit 6.1).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip peluruhan eksponensial tiap mode fourier panas pada stabilitas solusi panas dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi peluruhan eksponensial tiap mode fourier panas dalam stabilitas solusi panas memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja peluruhan eksponensial tiap mode fourier panas: (1) identifikasi parameter diketahui, (2) pilih rumus inti stabilitas solusi panas, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.1: Pada u_t = u_xx di (0, π), mode ke-1 meluruh e⁻¹ ≈ 0,3679 sedangkan mode ke-2 meluruh e⁻⁴ ≈ 0,0183 saat t = 1. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup peluruhan eksponensial tiap mode fourier panas mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Alur analisis peluruhan eksponensial tiap mode fourier panas melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik peluruhan eksponensial tiap mode fourier panas, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>B. Efek penghalusan seketika (smoothing effect)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji efek penghalusan seketika (smoothing effect) dalam konteks stabilitas solusi panas secara sahih (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip efek penghalusan seketika (smoothing effect) pada stabilitas solusi panas dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik efek penghalusan seketika (smoothing effect), besaran utama didefinisikan eksplisit sesuai konteks stabilitas solusi panas beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi efek penghalusan seketika (smoothing effect): bentuk ketaksamaan pengapit untuk besaran di stabilitas solusi panas sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.2: Profil awal bergerigi tajam menjadi fungsi mulus takterhingga begitu waktu t melewati nol positif. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan efek penghalusan seketika (smoothing effect) tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Pemahaman efek penghalusan seketika (smoothing effect) menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam efek penghalusan seketika (smoothing effect), kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh nilai difusivitas k pada laju stabilisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pengaruh nilai difusivitas k pada laju stabilisasi dalam konteks stabilitas solusi panas secara sahih (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip pengaruh nilai difusivitas k pada laju stabilisasi pada stabilitas solusi panas dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi pengaruh nilai difusivitas k pada laju stabilisasi mengikuti konvensi stabilitas solusi panas, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja pengaruh nilai difusivitas k pada laju stabilisasi: (1) identifikasi parameter diketahui, (2) pilih rumus inti stabilitas solusi panas, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.3: Menggandakan difusivitas k mempercepat peluruhan eksponensial setiap mode dua kali lipat pada selang waktu sama. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup pengaruh nilai difusivitas k pada laju stabilisasi mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Keterampilan pengaruh nilai difusivitas k pada laju stabilisasi menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam pengaruh nilai difusivitas k pada laju stabilisasi, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>D. Stabilitas asimtotik menuju keadaan tunak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji stabilitas asimtotik menuju keadaan tunak dalam konteks stabilitas solusi panas secara sahih (unit 6.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip stabilitas asimtotik menuju keadaan tunak pada stabilitas solusi panas dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi stabilitas asimtotik menuju keadaan tunak dalam stabilitas solusi panas memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur stabilitas asimtotik menuju keadaan tunak pada stabilitas solusi panas: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.4: Saat t → ∞, seluruh suku transien e⁻ⁿ²ᵏᵗ menuju nol sehingga suhu konvergen ke profil tunak batas. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan stabilitas asimtotik menuju keadaan tunak tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep stabilitas asimtotik menuju keadaan tunak memperkuat materi Bab 5 dan langsung dipakai sebagai pijakan pengerjaan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada stabilitas asimtotik menuju keadaan tunak: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>E. Uji tanda koefisien k negatif sebagai pembalik stabilitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan uji tanda koefisien k negatif sebagai pembalik stabilitas dalam konteks stabilitas solusi panas secara sahih (unit 6.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip uji tanda koefisien k negatif sebagai pembalik stabilitas pada stabilitas solusi panas dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi uji tanda koefisien k negatif sebagai pembalik stabilitas dalam stabilitas solusi panas memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik uji tanda koefisien k negatif sebagai pembalik stabilitas: tuliskan persamaan pengatur stabilitas solusi panas, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.5: Mengubah k menjadi negatif membalik peluruhan menjadi ledakan eksponensial di seluruh frekuensi ruang. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan uji tanda koefisien k negatif sebagai pembalik stabilitas tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Pemahaman uji tanda koefisien k negatif sebagai pembalik stabilitas menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi uji tanda koefisien k negatif sebagai pembalik stabilitas ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Stabilitas solusi gelombang</h2></summary>
<p><strong>Catatan:</strong> Memeriksa kekekalan energi serta sifat takmeredam solusi persamaan gelombang ideal.</p>

  <details>
  <summary><h3>A. Kekekalan energi mekanik total gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kekekalan energi mekanik total gelombang dalam konteks stabilitas solusi gelombang secara sahih (unit 7.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip kekekalan energi mekanik total gelombang pada stabilitas solusi gelombang dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja kekekalan energi mekanik total gelombang membedakan pernyataan lokal maupun global agar langkah verifikasi pada stabilitas solusi gelombang tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung kekekalan energi mekanik total gelombang: gunakan substitusi baku stabilitas solusi gelombang, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.1: Untuk tali berujung tetap u(0,t)=u(L,t)=0, turunan dE/dt = ∫ (u_t u_tt + c² u_x u_xt) dx = 0 sehingga energi konstan. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kekekalan energi mekanik total gelombang tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep kekekalan energi mekanik total gelombang memperkuat materi Bab 6 dan langsung dipakai sebagai pijakan pengerjaan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di kekekalan energi mekanik total gelombang adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Stabilitas netral tanpa peluruhan amplitudo</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji stabilitas netral tanpa peluruhan amplitudo dalam konteks stabilitas solusi gelombang secara sahih (unit 7.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip stabilitas netral tanpa peluruhan amplitudo pada stabilitas solusi gelombang dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi stabilitas netral tanpa peluruhan amplitudo mengikuti konvensi stabilitas solusi gelombang, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa stabilitas netral tanpa peluruhan amplitudo: substitusikan balik solusi ke persamaan stabilitas solusi gelombang dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.2: Berbeda dari panas, gelombang ideal tidak meredam gangguan frekuensi tinggi sehingga derau tetap merambat. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan stabilitas netral tanpa peluruhan amplitudo tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Pemahaman stabilitas netral tanpa peluruhan amplitudo menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam stabilitas netral tanpa peluruhan amplitudo, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>C. Keterbatasan energi terhadap perubahan awal kecepatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan keterbatasan energi terhadap perubahan awal kecepatan dalam konteks stabilitas solusi gelombang secara sahih (unit 7.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip keterbatasan energi terhadap perubahan awal kecepatan pada stabilitas solusi gelombang dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal keterbatasan energi terhadap perubahan awal kecepatan mengacu pada standar baku stabilitas solusi gelombang dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keterbatasan energi terhadap perubahan awal kecepatan pada stabilitas solusi gelombang: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.3: Kenaikan energi awal akibat gangguan kecepatan ψ̃ terbatas oleh penambahan ½∫ (ψ̃ − ψ)² dx. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup keterbatasan energi terhadap perubahan awal kecepatan mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Alur analisis keterbatasan energi terhadap perubahan awal kecepatan melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik keterbatasan energi terhadap perubahan awal kecepatan, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh redaman viskos kecil pada gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pengaruh redaman viskos kecil pada gelombang dalam konteks stabilitas solusi gelombang secara sahih (unit 7.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip pengaruh redaman viskos kecil pada gelombang pada stabilitas solusi gelombang dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi pengaruh redaman viskos kecil pada gelombang mengikuti konvensi stabilitas solusi gelombang, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja pengaruh redaman viskos kecil pada gelombang: (1) identifikasi parameter diketahui, (2) pilih rumus inti stabilitas solusi gelombang, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.4: Penambahan suku −γ u_t (γ positif) menghasilkan dE/dt = −γ ∫ u_t² dx ≤ 0 sehingga stabilitas berubah asimtotik. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian pengaruh redaman viskos kecil pada gelombang menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman pengaruh redaman viskos kecil pada gelombang menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada pengaruh redaman viskos kecil pada gelombang: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa energi total gagal mengontrol lompatan lokal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mengapa energi total gagal mengontrol lompatan lokal dalam konteks stabilitas solusi gelombang secara sahih (unit 7.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip mengapa energi total gagal mengontrol lompatan lokal pada stabilitas solusi gelombang dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi mengapa energi total gagal mengontrol lompatan lokal mengikuti konvensi stabilitas solusi gelombang, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi mengapa energi total gagal mengontrol lompatan lokal: bentuk ketaksamaan pengapit untuk besaran di stabilitas solusi gelombang sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.5: Norma L² gelombang dapat tetap konstan sementara pulsa sempit bergerak dan saling menguatkan saat bertabrakan. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Fokus mengapa energi total gagal mengontrol lompatan lokal terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Hasil pada mengapa energi total gagal mengontrol lompatan lokal membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada mengapa energi total gagal mengontrol lompatan lokal: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>F. Membandingkan stabilitas gelombang dan panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi membandingkan stabilitas gelombang dan panas dalam konteks stabilitas solusi gelombang secara sahih (unit 7.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip membandingkan stabilitas gelombang dan panas pada stabilitas solusi gelombang dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja membandingkan stabilitas gelombang dan panas membedakan pernyataan lokal maupun global agar langkah verifikasi pada stabilitas solusi gelombang tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa membandingkan stabilitas gelombang dan panas: substitusikan balik solusi ke persamaan stabilitas solusi gelombang dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.6: Panas menghaluskan dan meredam amplitudo, sedangkan gelombang ideal mengangkut energi tanpa kehilangan besarannya. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Uraian membandingkan stabilitas gelombang dan panas dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Keterampilan membandingkan stabilitas gelombang dan panas menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam membandingkan stabilitas gelombang dan panas, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Domain pengaruh dan ketergantungan</h2></summary>
<p><strong>Catatan:</strong> Menerangkan propagasi kecepatan hingga c pada gelombang dibandingkan rambat seketika panas.</p>

  <details>
  <summary><h3>A. Menentukan domain ketergantungan lewat d′Alembert</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan menentukan domain ketergantungan lewat d′alembert dalam konteks domain pengaruh dan ketergantungan secara sahih (unit 8.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menentukan domain ketergantungan lewat d′alembert pada domain pengaruh dan ketergantungan dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik menentukan domain ketergantungan lewat d′alembert, besaran utama didefinisikan eksplisit sesuai konteks domain pengaruh dan ketergantungan beserta syarat domain dan satuan konsisten (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menentukan domain ketergantungan lewat d′alembert: (1) identifikasi parameter diketahui, (2) pilih rumus inti domain pengaruh dan ketergantungan, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.1: Solusi di titik (x₀, t₀) hanya bergantung pada nilai data awal di interval [x₀ − ct₀, x₀ + ct₀]. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Fokus menentukan domain ketergantungan lewat d′alembert terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menentukan domain ketergantungan lewat d′alembert menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menentukan domain ketergantungan lewat d′alembert: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>B. Memetakan domain pengaruh gangguan titik awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memetakan domain pengaruh gangguan titik awal dalam konteks domain pengaruh dan ketergantungan secara sahih (unit 8.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memetakan domain pengaruh gangguan titik awal pada domain pengaruh dan ketergantungan dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik memetakan domain pengaruh gangguan titik awal, besaran utama didefinisikan eksplisit sesuai konteks domain pengaruh dan ketergantungan beserta syarat domain dan satuan konsisten (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik memetakan domain pengaruh gangguan titik awal: tuliskan persamaan pengatur domain pengaruh dan ketergantungan, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.2: Perubahan kecil data di x = x₁ hanya menjangkau titik (x, t) yang memenuhi |x − x₁| ≤ ct. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Uraian memetakan domain pengaruh gangguan titik awal dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Hasil pada memetakan domain pengaruh gangguan titik awal membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di memetakan domain pengaruh gangguan titik awal adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>C. Contoh hitung waktu tiba gelombang akustik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan contoh hitung waktu tiba gelombang akustik dalam konteks domain pengaruh dan ketergantungan secara sahih (unit 8.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh hitung waktu tiba gelombang akustik pada domain pengaruh dan ketergantungan dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik contoh hitung waktu tiba gelombang akustik, besaran utama didefinisikan eksplisit sesuai konteks domain pengaruh dan ketergantungan beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur contoh hitung waktu tiba gelombang akustik pada domain pengaruh dan ketergantungan: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.3: Dengan cepat rambat c = 340 m/s, gangguan di sumber x = 0 baru terdeteksi di x = 170 m pada t = 0,5 detik. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian contoh hitung waktu tiba gelombang akustik dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Temuan contoh hitung waktu tiba gelombang akustik memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi contoh hitung waktu tiba gelombang akustik ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan rambat takberhingga persamaan panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kecepatan rambat takberhingga persamaan panas dalam konteks domain pengaruh dan ketergantungan secara sahih (unit 8.4).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip kecepatan rambat takberhingga persamaan panas pada domain pengaruh dan ketergantungan dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik kecepatan rambat takberhingga persamaan panas, besaran utama didefinisikan eksplisit sesuai konteks domain pengaruh dan ketergantungan beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi kecepatan rambat takberhingga persamaan panas: bentuk ketaksamaan pengapit untuk besaran di domain pengaruh dan ketergantungan sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.4: Pulsa suhu positif kecil di satu titik batang langsung menghasilkan suhu positif di seluruh interior untuk t positif. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja kecepatan rambat takberhingga persamaan panas menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Konsep kecepatan rambat takberhingga persamaan panas memperkuat materi Bab 7 dan langsung dipakai sebagai pijakan pengerjaan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik kecepatan rambat takberhingga persamaan panas, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Implikasi kausalitas fisik terhadap batas domain</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan implikasi kausalitas fisik terhadap batas domain dalam konteks domain pengaruh dan ketergantungan secara sahih (unit 8.5).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip implikasi kausalitas fisik terhadap batas domain pada domain pengaruh dan ketergantungan dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi implikasi kausalitas fisik terhadap batas domain mengikuti konvensi domain pengaruh dan ketergantungan, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi implikasi kausalitas fisik terhadap batas domain: bentuk ketaksamaan pengapit untuk besaran di domain pengaruh dan ketergantungan sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.5: Domain pengaruh terbatas pada persamaan gelombang menjaga kausalitas relativistik maupun akustik lokal. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan implikasi kausalitas fisik terhadap batas domain tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Hasil pada implikasi kausalitas fisik terhadap batas domain membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada implikasi kausalitas fisik terhadap batas domain: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kepekaan terhadap syarat awal</h2></summary>
<p><strong>Catatan:</strong> Menguji amplifikasi galat profil awal pada waktu pengamatan singkat maupun panjang.</p>

  <details>
  <summary><h3>A. Sensitivitas panas maju terhadap galat mode rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi sensitivitas panas maju terhadap galat mode rendah dalam konteks kepekaan terhadap syarat awal secara sahih (unit 9.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip sensitivitas panas maju terhadap galat mode rendah pada kepekaan terhadap syarat awal dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik sensitivitas panas maju terhadap galat mode rendah, besaran utama didefinisikan eksplisit sesuai konteks kepekaan terhadap syarat awal beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung sensitivitas panas maju terhadap galat mode rendah: gunakan substitusi baku kepekaan terhadap syarat awal, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.1: Galat awal pada mode n=1 meluruh paling lambat sehingga mendominasi selisih suhu di waktu menengah. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian sensitivitas panas maju terhadap galat mode rendah menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman sensitivitas panas maju terhadap galat mode rendah menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di sensitivitas panas maju terhadap galat mode rendah adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Amplifikasi ekstrem derau pada inversi panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi amplifikasi ekstrem derau pada inversi panas dalam konteks kepekaan terhadap syarat awal secara sahih (unit 9.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip amplifikasi ekstrem derau pada inversi panas pada kepekaan terhadap syarat awal dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal amplifikasi ekstrem derau pada inversi panas mengacu pada standar baku kepekaan terhadap syarat awal dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik amplifikasi ekstrem derau pada inversi panas: tuliskan persamaan pengatur kepekaan terhadap syarat awal, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.2: Derau 10⁻³ pada mode n=10 di t=0,1 detik membesar menjadi 10⁻³ e¹⁰ ≈ 22,03 jika dibalik ke t=0. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Uraian amplifikasi ekstrem derau pada inversi panas dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman amplifikasi ekstrem derau pada inversi panas menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi amplifikasi ekstrem derau pada inversi panas ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh kecepatan awal gelombang pada simpangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pengaruh kecepatan awal gelombang pada simpangan dalam konteks kepekaan terhadap syarat awal secara sahih (unit 9.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip pengaruh kecepatan awal gelombang pada simpangan pada kepekaan terhadap syarat awal dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi pengaruh kecepatan awal gelombang pada simpangan mengikuti konvensi kepekaan terhadap syarat awal, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung pengaruh kecepatan awal gelombang pada simpangan: gunakan substitusi baku kepekaan terhadap syarat awal, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.3: Gangguan konstan ε pada kecepatan awal ψ menghasilkan pergeseran linear εt pada simpangan tali. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Fokus pengaruh kecepatan awal gelombang pada simpangan terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep pengaruh kecepatan awal gelombang pada simpangan memperkuat materi Bab 8 dan langsung dipakai sebagai pijakan pengerjaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik pengaruh kecepatan awal gelombang pada simpangan, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>D. Pengukuran galat relatif dalam norma L²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan pengukuran galat relatif dalam norma l² dalam konteks kepekaan terhadap syarat awal secara sahih (unit 9.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip pengukuran galat relatif dalam norma l² pada kepekaan terhadap syarat awal dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik pengukuran galat relatif dalam norma l², besaran utama didefinisikan eksplisit sesuai konteks kepekaan terhadap syarat awal beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa pengukuran galat relatif dalam norma l²: substitusikan balik solusi ke persamaan kepekaan terhadap syarat awal dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.4: Rasio ‖δu(·,t)‖₂ / ‖δf‖₂ tidak melebihi 1 untuk panas maju tetapi tumbuh takterbatas untuk panas mundur. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian pengukuran galat relatif dalam norma l² menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Alur analisis pengukuran galat relatif dalam norma l² melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di pengukuran galat relatif dalam norma l² adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kepekaan waktu singkat terhadap derau sensor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan evaluasi kepekaan waktu singkat terhadap derau sensor dalam konteks kepekaan terhadap syarat awal secara sahih (unit 9.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip evaluasi kepekaan waktu singkat terhadap derau sensor pada kepekaan terhadap syarat awal dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi evaluasi kepekaan waktu singkat terhadap derau sensor mengikuti konvensi kepekaan terhadap syarat awal, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik evaluasi kepekaan waktu singkat terhadap derau sensor: tuliskan persamaan pengatur kepekaan terhadap syarat awal, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.5: Semakin lama selang difusi T, semakin banyak informasi frekuensi tinggi dari data awal yang hilang. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup evaluasi kepekaan waktu singkat terhadap derau sensor mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Temuan evaluasi kepekaan waktu singkat terhadap derau sensor memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi evaluasi kepekaan waktu singkat terhadap derau sensor ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kepekaan terhadap syarat batas</h2></summary>
<p><strong>Catatan:</strong> Menyelidiki dampak kesalahan suhu tepi dan fluks batas pada interior domain.</p>

  <details>
  <summary><h3>A. Dampak pergeseran konstan suhu batas Dirichlet</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak pergeseran konstan suhu batas dirichlet dalam konteks kepekaan terhadap syarat batas secara sahih (unit 10.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip dampak pergeseran konstan suhu batas dirichlet pada kepekaan terhadap syarat batas dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi dampak pergeseran konstan suhu batas dirichlet dalam kepekaan terhadap syarat batas memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung dampak pergeseran konstan suhu batas dirichlet: gunakan substitusi baku kepekaan terhadap syarat batas, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.1: Jika suhu tepi naik 0,5°C di seluruh batas, prinsip maksimum menjamin kenaikan interior ≤ 0,5°C. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja dampak pergeseran konstan suhu batas dirichlet menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Alur analisis dampak pergeseran konstan suhu batas dirichlet melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada dampak pergeseran konstan suhu batas dirichlet: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Peluruhan cepat derau batas frekuensi tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan peluruhan cepat derau batas frekuensi tinggi dalam konteks kepekaan terhadap syarat batas secara sahih (unit 10.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip peluruhan cepat derau batas frekuensi tinggi pada kepekaan terhadap syarat batas dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis peluruhan cepat derau batas frekuensi tinggi dikunci di lingkungan kepekaan terhadap syarat batas menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik peluruhan cepat derau batas frekuensi tinggi: tuliskan persamaan pengatur kepekaan terhadap syarat batas, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.2: Pada pelat Laplace, gangguan batas sin(nπx) meluruh menuju interior sebanding faktor e⁻ⁿπʸ. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup peluruhan cepat derau batas frekuensi tinggi mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Temuan peluruhan cepat derau batas frekuensi tinggi memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di peluruhan cepat derau batas frekuensi tinggi adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>C. Kepekaan batas Neumann terhadap derau turunan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir kepekaan batas neumann terhadap derau turunan dalam konteks kepekaan terhadap syarat batas secara sahih (unit 10.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip kepekaan batas neumann terhadap derau turunan pada kepekaan terhadap syarat batas dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi kepekaan batas neumann terhadap derau turunan mengikuti konvensi kepekaan terhadap syarat batas, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik kepekaan batas neumann terhadap derau turunan: tuliskan persamaan pengatur kepekaan terhadap syarat batas, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.3: Kesalahan kecil fluks batas ∂u/∂n berpotensi menggeser nilai solusi konstan pada masalah Neumann murni. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Kajian kepekaan batas neumann terhadap derau turunan menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Alur analisis kepekaan batas neumann terhadap derau turunan melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada kepekaan batas neumann terhadap derau turunan: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Batas perambatan gangguan tepi gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas perambatan gangguan tepi gelombang dalam konteks kepekaan terhadap syarat batas secara sahih (unit 10.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip batas perambatan gangguan tepi gelombang pada kepekaan terhadap syarat batas dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis batas perambatan gangguan tepi gelombang dikunci di lingkungan kepekaan terhadap syarat batas menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur batas perambatan gangguan tepi gelombang pada kepekaan terhadap syarat batas: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.4: Gangguan pada ujung tali x = 0 baru memengaruhi titik dalam x pada waktu t ≥ x/c. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan batas perambatan gangguan tepi gelombang tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan batas perambatan gangguan tepi gelombang menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik batas perambatan gangguan tepi gelombang, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Pemisahan galat awal dan galat batas via superposisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pemisahan galat awal dan galat batas via superposisi dalam konteks kepekaan terhadap syarat batas secara sahih (unit 10.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip pemisahan galat awal dan galat batas via superposisi pada kepekaan terhadap syarat batas dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis pemisahan galat awal dan galat batas via superposisi dikunci di lingkungan kepekaan terhadap syarat batas menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung pemisahan galat awal dan galat batas via superposisi: gunakan substitusi baku kepekaan terhadap syarat batas, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.5: Dengan linearitas, masalah galat w = ũ − u dipecah menjadi satu masalah gangguan awal dan satu masalah batas. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Uraian pemisahan galat awal dan galat batas via superposisi dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Hasil pada pemisahan galat awal dan galat batas via superposisi membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam pemisahan galat awal dan galat batas via superposisi, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>F. Audit toleransi alat ukur tepi pada eksperimen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis audit toleransi alat ukur tepi pada eksperimen dalam konteks kepekaan terhadap syarat batas secara sahih (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip audit toleransi alat ukur tepi pada eksperimen pada kepekaan terhadap syarat batas dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis audit toleransi alat ukur tepi pada eksperimen dikunci di lingkungan kepekaan terhadap syarat batas menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa audit toleransi alat ukur tepi pada eksperimen: substitusikan balik solusi ke persamaan kepekaan terhadap syarat batas dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.6: Tetapkan akurasi termokopel tepi setidaknya setara target toleransi ε suhu interior pelat. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus audit toleransi alat ukur tepi pada eksperimen terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Hasil pada audit toleransi alat ukur tepi pada eksperimen membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada audit toleransi alat ukur tepi pada eksperimen: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tafsiran kestabilan bagi pemakaian</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan hasil analisis well-posedness ke dalam keputusan rekayasa dan pemodelan.</p>

  <details>
  <summary><h3>A. Arti fisik stabilitas bagi perancangan termal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi arti fisik stabilitas bagi perancangan termal dalam konteks tafsiran kestabilan bagi pemakaian secara sahih (unit 11.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip arti fisik stabilitas bagi perancangan termal pada tafsiran kestabilan bagi pemakaian dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja arti fisik stabilitas bagi perancangan termal membedakan pernyataan lokal maupun global agar langkah verifikasi pada tafsiran kestabilan bagi pemakaian tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur arti fisik stabilitas bagi perancangan termal pada tafsiran kestabilan bagi pemakaian: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.1: Sistem konduksi pasif yang well-posed aman terhadap fluktuasi suhu ruang sesaat tanpa memicu lonjakan ekstrem. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan arti fisik stabilitas bagi perancangan termal tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Alur analisis arti fisik stabilitas bagi perancangan termal melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada arti fisik stabilitas bagi perancangan termal: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa masalah balik butuh asumsi tambahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa masalah balik butuh asumsi tambahan dalam konteks tafsiran kestabilan bagi pemakaian secara sahih (unit 11.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip mengapa masalah balik butuh asumsi tambahan pada tafsiran kestabilan bagi pemakaian dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal mengapa masalah balik butuh asumsi tambahan mengacu pada standar baku tafsiran kestabilan bagi pemakaian dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik mengapa masalah balik butuh asumsi tambahan: tuliskan persamaan pengatur tafsiran kestabilan bagi pemakaian, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.2: Rekonstruksi sumber panas tak mungkin stabil tanpa membatasi frekuensi atau menerapkan regularisasi. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Uraian mengapa masalah balik butuh asumsi tambahan dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Alur analisis mengapa masalah balik butuh asumsi tambahan melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi mengapa masalah balik butuh asumsi tambahan ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Memilih model fisik yang sesuai kausalitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memilih model fisik yang sesuai kausalitas dalam konteks tafsiran kestabilan bagi pemakaian secara sahih (unit 11.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip memilih model fisik yang sesuai kausalitas pada tafsiran kestabilan bagi pemakaian dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal memilih model fisik yang sesuai kausalitas mengacu pada standar baku tafsiran kestabilan bagi pemakaian dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi memilih model fisik yang sesuai kausalitas: bentuk ketaksamaan pengapit untuk besaran di tafsiran kestabilan bagi pemakaian sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.3: Untuk propagasi bunyi atau gempa, gunakan model hiperbolik agar gangguan tidak merambat seketika. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memilih model fisik yang sesuai kausalitas menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Temuan memilih model fisik yang sesuai kausalitas memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik memilih model fisik yang sesuai kausalitas, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan batas atas galat sebagai margin keamanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi menafsirkan batas atas galat sebagai margin keamanan dalam konteks tafsiran kestabilan bagi pemakaian secara sahih (unit 11.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menafsirkan batas atas galat sebagai margin keamanan pada tafsiran kestabilan bagi pemakaian dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis menafsirkan batas atas galat sebagai margin keamanan dikunci di lingkungan tafsiran kestabilan bagi pemakaian menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menafsirkan batas atas galat sebagai margin keamanan pada tafsiran kestabilan bagi pemakaian: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.4: Gunakan estimasi norma maksimum untuk menetapkan faktor keamanan suhu material terhadap derau batas. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian menafsirkan batas atas galat sebagai margin keamanan menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menafsirkan batas atas galat sebagai margin keamanan menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi menafsirkan batas atas galat sebagai margin keamanan ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>E. Komunikasi ketidakpastian model kepada praktisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis komunikasi ketidakpastian model kepada praktisi dalam konteks tafsiran kestabilan bagi pemakaian secara sahih (unit 11.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip komunikasi ketidakpastian model kepada praktisi pada tafsiran kestabilan bagi pemakaian dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi komunikasi ketidakpastian model kepada praktisi dalam tafsiran kestabilan bagi pemakaian memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi komunikasi ketidakpastian model kepada praktisi: bentuk ketaksamaan pengapit untuk besaran di tafsiran kestabilan bagi pemakaian sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.5: Laporkan rentang kemungkinan solusi berdasarkan toleransi sensor δ, bukan satu angka eksak tunggal. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja komunikasi ketidakpastian model kepada praktisi menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Alur analisis komunikasi ketidakpastian model kepada praktisi melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik komunikasi ketidakpastian model kepada praktisi, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel uji well-posed</h2></summary>
<p><strong>Catatan:</strong> Menyusun daftar periksa lima kolom untuk menguji setiap syarat Hadamard.</p>

  <details>
  <summary><h3>A. Kolom identitas persamaan dan tipe PDE</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kolom identitas persamaan dan tipe pde dalam konteks tabel uji well-posed secara sahih (unit 12.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip kolom identitas persamaan dan tipe pde pada tabel uji well-posed dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal kolom identitas persamaan dan tipe pde mengacu pada standar baku tabel uji well-posed dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik kolom identitas persamaan dan tipe pde: tuliskan persamaan pengatur tabel uji well-posed, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.1: Catat orde, linearitas, serta klasifikasi eliptik, parabolik, atau hiperbolik pada baris uji. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja kolom identitas persamaan dan tipe pde menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Konsep kolom identitas persamaan dan tipe pde memperkuat materi Bab 11 dan langsung dipakai sebagai pijakan pengerjaan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik kolom identitas persamaan dan tipe pde, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>B. Kolom verifikasi keberadaan dan kompatibilitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kolom verifikasi keberadaan dan kompatibilitas dalam konteks tabel uji well-posed secara sahih (unit 12.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip kolom verifikasi keberadaan dan kompatibilitas pada tabel uji well-posed dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik kolom verifikasi keberadaan dan kompatibilitas, besaran utama didefinisikan eksplisit sesuai konteks tabel uji well-posed beserta syarat domain dan satuan konsisten (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa kolom verifikasi keberadaan dan kompatibilitas: substitusikan balik solusi ke persamaan tabel uji well-posed dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.2: Tandai apakah data awal memenuhi syarat batas sudut atau fluks keliling nol Neumann. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja kolom verifikasi keberadaan dan kompatibilitas menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Alur analisis kolom verifikasi keberadaan dan kompatibilitas melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kolom verifikasi keberadaan dan kompatibilitas: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>C. Kolom bukti ketunggalan yang dipakai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kolom bukti ketunggalan yang dipakai dalam konteks tabel uji well-posed secara sahih (unit 12.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip kolom bukti ketunggalan yang dipakai pada tabel uji well-posed dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja kolom bukti ketunggalan yang dipakai membedakan pernyataan lokal maupun global agar langkah verifikasi pada tabel uji well-posed tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa kolom bukti ketunggalan yang dipakai: substitusikan balik solusi ke persamaan tabel uji well-posed dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.3: Catat metode terpilih: prinsip maksimum, integral energi, atau karakteristik d′Alembert. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Uraian kolom bukti ketunggalan yang dipakai dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman kolom bukti ketunggalan yang dipakai menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kolom bukti ketunggalan yang dipakai: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>D. Kolom uji stabilitas norma terhadap gangguan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir kolom uji stabilitas norma terhadap gangguan dalam konteks tabel uji well-posed secara sahih (unit 12.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip kolom uji stabilitas norma terhadap gangguan pada tabel uji well-posed dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi kolom uji stabilitas norma terhadap gangguan mengikuti konvensi tabel uji well-posed, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja kolom uji stabilitas norma terhadap gangguan: (1) identifikasi parameter diketahui, (2) pilih rumus inti tabel uji well-posed, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.4: Evaluasi batas pertumbuhan galat: ≤ 1 (stabil), linear dalam t, atau eksponensial eⁿ²ᵗ (gagal). (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Fokus kolom uji stabilitas norma terhadap gangguan terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Alur analisis kolom uji stabilitas norma terhadap gangguan melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di kolom uji stabilitas norma terhadap gangguan adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Kolom putusan akhir well-posed atau ill-posed</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kolom putusan akhir well-posed atau ill-posed dalam konteks tabel uji well-posed secara sahih (unit 12.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip kolom putusan akhir well-posed atau ill-posed pada tabel uji well-posed dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kolom putusan akhir well-posed atau ill-posed dalam tabel uji well-posed memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung kolom putusan akhir well-posed atau ill-posed: gunakan substitusi baku tabel uji well-posed, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.5: Simpulkan Well-Posed hanya bila ketiga syarat tercentang Lulus tanpa catatan pelanggaran. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup kolom putusan akhir well-posed atau ill-posed mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Pemahaman kolom putusan akhir well-posed atau ill-posed menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di kolom putusan akhir well-posed atau ill-posed adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum kewellposisan</h2></summary>
<p><strong>Catatan:</strong> Mengulas kekeliruan konseptual dan aljabar tersering pada pengujian Hadamard.</p>

  <details>
  <summary><h3>A. Mengira ketunggalan otomatis menjamin stabilitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir mengira ketunggalan otomatis menjamin stabilitas dalam konteks kesalahan umum kewellposisan secara sahih (unit 13.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip mengira ketunggalan otomatis menjamin stabilitas pada kesalahan umum kewellposisan dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik mengira ketunggalan otomatis menjamin stabilitas, besaran utama didefinisikan eksplisit sesuai konteks kesalahan umum kewellposisan beserta syarat domain dan satuan konsisten (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja mengira ketunggalan otomatis menjamin stabilitas: (1) identifikasi parameter diketahui, (2) pilih rumus inti kesalahan umum kewellposisan, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.1: Contoh Cauchy Laplace unik secara analitik namun tetap ill-posed karena gagal stabilitas kontinu. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Uraian mengira ketunggalan otomatis menjamin stabilitas dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Konsep mengira ketunggalan otomatis menjamin stabilitas memperkuat materi Bab 12 dan langsung dipakai sebagai pijakan pengerjaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di mengira ketunggalan otomatis menjamin stabilitas adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Lupa memeriksa suku batas pada integrasi parsial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir lupa memeriksa suku batas pada integrasi parsial dalam konteks kesalahan umum kewellposisan secara sahih (unit 13.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip lupa memeriksa suku batas pada integrasi parsial pada kesalahan umum kewellposisan dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis lupa memeriksa suku batas pada integrasi parsial dikunci di lingkungan kesalahan umum kewellposisan menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa lupa memeriksa suku batas pada integrasi parsial: substitusikan balik solusi ke persamaan kesalahan umum kewellposisan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.2: Menghilangkan [w w_x]₀^L tanpa membuktikan nol merusak bukti energi ketunggalan. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lupa memeriksa suku batas pada integrasi parsial tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Temuan lupa memeriksa suku batas pada integrasi parsial memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada lupa memeriksa suku batas pada integrasi parsial: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>C. Salah memakai panas mundur seperti panas maju</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan salah memakai panas mundur seperti panas maju dalam konteks kesalahan umum kewellposisan secara sahih (unit 13.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip salah memakai panas mundur seperti panas maju pada kesalahan umum kewellposisan dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi salah memakai panas mundur seperti panas maju dalam kesalahan umum kewellposisan memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik salah memakai panas mundur seperti panas maju: tuliskan persamaan pengatur kesalahan umum kewellposisan, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.3: Mengganti tanda t tanpa menyadari mode frekuensi tinggi berbalik tumbuh eksponensial. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian salah memakai panas mundur seperti panas maju menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterampilan salah memakai panas mundur seperti panas maju menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik salah memakai panas mundur seperti panas maju, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>D. Mengabaikan syarat kecepatan awal gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengabaikan syarat kecepatan awal gelombang dalam konteks kesalahan umum kewellposisan secara sahih (unit 13.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip mengabaikan syarat kecepatan awal gelombang pada kesalahan umum kewellposisan dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi mengabaikan syarat kecepatan awal gelombang dalam kesalahan umum kewellposisan memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa mengabaikan syarat kecepatan awal gelombang: substitusikan balik solusi ke persamaan kesalahan umum kewellposisan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.4: Menyimpulkan solusi gelombang tunggal hanya dari simpangan awal u(x,0) adalah keliru. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Uraian mengabaikan syarat kecepatan awal gelombang dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Konsep mengabaikan syarat kecepatan awal gelombang memperkuat materi Bab 12 dan langsung dipakai sebagai pijakan pengerjaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada mengabaikan syarat kecepatan awal gelombang: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>E. Menyamakan konvergensi formal dengan solusi klasik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan menyamakan konvergensi formal dengan solusi klasik dalam konteks kesalahan umum kewellposisan secara sahih (unit 13.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip menyamakan konvergensi formal dengan solusi klasik pada kesalahan umum kewellposisan dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis menyamakan konvergensi formal dengan solusi klasik dikunci di lingkungan kesalahan umum kewellposisan menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menyamakan konvergensi formal dengan solusi klasik pada kesalahan umum kewellposisan: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.5: Deret Fourier yang tidak dapat diturunkan suku-demi-suku belum tentu memenuhi PDP secara klasik. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Fokus menyamakan konvergensi formal dengan solusi klasik terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Hasil pada menyamakan konvergensi formal dengan solusi klasik membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menyamakan konvergensi formal dengan solusi klasik: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>F. Menganggap rambat panas berkecepatan hingga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menganggap rambat panas berkecepatan hingga dalam konteks kesalahan umum kewellposisan secara sahih (unit 13.6).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip menganggap rambat panas berkecepatan hingga pada kesalahan umum kewellposisan dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menganggap rambat panas berkecepatan hingga membedakan pernyataan lokal maupun global agar langkah verifikasi pada kesalahan umum kewellposisan tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menganggap rambat panas berkecepatan hingga: (1) identifikasi parameter diketahui, (2) pilih rumus inti kesalahan umum kewellposisan, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.6: Berbeda dari gelombang, gangguan suhu panas dirasakan di seluruh batang untuk sebarang t positif. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menganggap rambat panas berkecepatan hingga tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menganggap rambat panas berkecepatan hingga menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di menganggap rambat panas berkecepatan hingga adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan uji keberadaan</h2></summary>
<p><strong>Catatan:</strong> Paket soal untuk memverifikasi keberadaan dan ketunggalan solusi dengan metode energi.</p>

  <details>
  <summary><h3>A. Soal kompatibilitas sudut panas Dirichlet</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir soal kompatibilitas sudut panas dirichlet dalam konteks latihan uji keberadaan secara sahih (unit 14.1).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip soal kompatibilitas sudut panas dirichlet pada latihan uji keberadaan dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik soal kompatibilitas sudut panas dirichlet, besaran utama didefinisikan eksplisit sesuai konteks latihan uji keberadaan beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja soal kompatibilitas sudut panas dirichlet: (1) identifikasi parameter diketahui, (2) pilih rumus inti latihan uji keberadaan, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.1: Periksa apakah u(x,0) = cos(πx/L) cocok dengan batas u(0,t) = u(L,t) = 0; tidak cocok di kedua ujung. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Uraian soal kompatibilitas sudut panas dirichlet dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Temuan soal kompatibilitas sudut panas dirichlet memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di soal kompatibilitas sudut panas dirichlet adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Soal syarat fluks Laplace Neumann murni</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis soal syarat fluks laplace neumann murni dalam konteks latihan uji keberadaan secara sahih (unit 14.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip soal syarat fluks laplace neumann murni pada latihan uji keberadaan dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi soal syarat fluks laplace neumann murni mengikuti konvensi latihan uji keberadaan, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung soal syarat fluks laplace neumann murni: gunakan substitusi baku latihan uji keberadaan, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.2: Uji apakah ∂u/∂n = 1 di seluruh tepi persegi satuan memiliki solusi; gagal karena integral keliling = 4 ≠ 0. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Fokus soal syarat fluks laplace neumann murni terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman soal syarat fluks laplace neumann murni menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik soal syarat fluks laplace neumann murni, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>C. Soal ketunggalan panas dengan energi L²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan soal ketunggalan panas dengan energi l² dalam konteks latihan uji keberadaan secara sahih (unit 14.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip soal ketunggalan panas dengan energi l² pada latihan uji keberadaan dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja soal ketunggalan panas dengan energi l² membedakan pernyataan lokal maupun global agar langkah verifikasi pada latihan uji keberadaan tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung soal ketunggalan panas dengan energi l²: gunakan substitusi baku latihan uji keberadaan, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.3: Buktikan w_t = 2 w_xx, w(0,t)=w(π,t)=0, w(x,0)=0 memaksa ∫ w² dx tetap nol sepanjang waktu. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja soal ketunggalan panas dengan energi l² menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Hasil pada soal ketunggalan panas dengan energi l² membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di soal ketunggalan panas dengan energi l² adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>D. Soal ketunggalan gelombang ujung tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan soal ketunggalan gelombang ujung tetap dalam konteks latihan uji keberadaan secara sahih (unit 14.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip soal ketunggalan gelombang ujung tetap pada latihan uji keberadaan dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi soal ketunggalan gelombang ujung tetap mengikuti konvensi latihan uji keberadaan, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa soal ketunggalan gelombang ujung tetap: substitusikan balik solusi ke persamaan latihan uji keberadaan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.4: Gunakan kekekalan energi untuk membuktikan dua solusi tali berujung tetap berdata sama wajib identik. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Fokus soal ketunggalan gelombang ujung tetap terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep soal ketunggalan gelombang ujung tetap memperkuat materi Bab 13 dan langsung dipakai sebagai pijakan pengerjaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di soal ketunggalan gelombang ujung tetap adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Pembahasan dan rubrik verifikasi langkah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis pembahasan dan rubrik verifikasi langkah dalam konteks latihan uji keberadaan secara sahih (unit 14.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip pembahasan dan rubrik verifikasi langkah pada latihan uji keberadaan dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal pembahasan dan rubrik verifikasi langkah mengacu pada standar baku latihan uji keberadaan dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa pembahasan dan rubrik verifikasi langkah: substitusikan balik solusi ke persamaan latihan uji keberadaan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.5: Nilai setiap jawaban berdasarkan ketepatan tanda integral parsial, pemakaian syarat batas, dan simpulan akhir. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja pembahasan dan rubrik verifikasi langkah menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Alur analisis pembahasan dan rubrik verifikasi langkah melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik pembahasan dan rubrik verifikasi langkah, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan uji kestabilan</h2></summary>
<p><strong>Catatan:</strong> Latihan menguji faktor amplifikasi mode Fourier serta batas kepekaan.</p>

  <details>
  <summary><h3>A. Soal faktor peluruhan mode panas maju</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi soal faktor peluruhan mode panas maju dalam konteks latihan uji kestabilan secara sahih (unit 15.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip soal faktor peluruhan mode panas maju pada latihan uji kestabilan dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja soal faktor peluruhan mode panas maju membedakan pernyataan lokal maupun global agar langkah verifikasi pada latihan uji kestabilan tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa soal faktor peluruhan mode panas maju: substitusikan balik solusi ke persamaan latihan uji kestabilan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.1: Hitung rasio peluruhan mode n=3 terhadap n=1 pada u_t = u_xx (L=π, t=1): e⁻⁹ / e⁻¹ = e⁻⁸ ≈ 0,000335. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan soal faktor peluruhan mode panas maju tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Temuan soal faktor peluruhan mode panas maju memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada soal faktor peluruhan mode panas maju: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>B. Soal deteksi ledakan panas mundur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan soal deteksi ledakan panas mundur dalam konteks latihan uji kestabilan secara sahih (unit 15.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip soal deteksi ledakan panas mundur pada latihan uji kestabilan dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik soal deteksi ledakan panas mundur, besaran utama didefinisikan eksplisit sesuai konteks latihan uji kestabilan beserta syarat domain dan satuan konsisten (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik soal deteksi ledakan panas mundur: tuliskan persamaan pengatur latihan uji kestabilan, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.2: Tunjukkan data awal (1/n²) sin(nx) pada u_t = −u_xx tetap tumbuh takterbatas saat n besar untuk setiap t positif. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Fokus soal deteksi ledakan panas mundur terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Alur analisis soal deteksi ledakan panas mundur melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada soal deteksi ledakan panas mundur: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>C. Soal batas gangguan d′Alembert gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi soal batas gangguan d′alembert gelombang dalam konteks latihan uji kestabilan secara sahih (unit 15.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip soal batas gangguan d′alembert gelombang pada latihan uji kestabilan dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal soal batas gangguan d′alembert gelombang mengacu pada standar baku latihan uji kestabilan dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa soal batas gangguan d′alembert gelombang: substitusikan balik solusi ke persamaan latihan uji kestabilan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.3: Hitung batas atas |u₁ − u₂| bila |φ₁ − φ₂| ≤ 0,01 dan ψ₁ = ψ₂; hasilnya ≤ 0,01 di seluruh bidang. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian soal batas gangguan d′alembert gelombang dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Keterampilan soal batas gangguan d′alembert gelombang menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik soal batas gangguan d′alembert gelombang, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>D. Soal perbandingan norma maksimum pada Laplace</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan soal perbandingan norma maksimum pada laplace dalam konteks latihan uji kestabilan secara sahih (unit 15.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip soal perbandingan norma maksimum pada laplace pada latihan uji kestabilan dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi soal perbandingan norma maksimum pada laplace mengikuti konvensi latihan uji kestabilan, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa soal perbandingan norma maksimum pada laplace: substitusikan balik solusi ke persamaan latihan uji kestabilan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.4: Uji selisih suhu interior pelat persegi bila satu sisi digeser 2°C: maksimum interior tetap ≤ 2°C. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup soal perbandingan norma maksimum pada laplace mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Alur analisis soal perbandingan norma maksimum pada laplace melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada soal perbandingan norma maksimum pada laplace: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik audit ketepatan norm dan domain</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rubrik audit ketepatan norm dan domain dalam konteks latihan uji kestabilan secara sahih (unit 15.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip rubrik audit ketepatan norm dan domain pada latihan uji kestabilan dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rubrik audit ketepatan norm dan domain dalam latihan uji kestabilan memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung rubrik audit ketepatan norm dan domain: gunakan substitusi baku latihan uji kestabilan, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.5: Pastikan jenis norma (L² atau maksimum) serta domain ruang-waktu selalu ditulis eksplisit pada hasil akhir. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian rubrik audit ketepatan norm dan domain dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Alur analisis rubrik audit ketepatan norm dan domain melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik rubrik audit ketepatan norm dan domain, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita masalah balik pada pelat</h2></summary>
<p><strong>Catatan:</strong> Studi kasus penentuan suhu awal pelat logam dari pengukuran suhu waktu akhir.</p>

  <details>
  <summary><h3>A. Perumusan matematis masalah balik panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan perumusan matematis masalah balik panas dalam konteks soal cerita masalah balik pada pelat secara sahih (unit 16.1).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip perumusan matematis masalah balik panas pada soal cerita masalah balik pada pelat dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi perumusan matematis masalah balik panas mengikuti konvensi soal cerita masalah balik pada pelat, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa perumusan matematis masalah balik panas: substitusikan balik solusi ke persamaan soal cerita masalah balik pada pelat dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.1: Dari pengukuran suhu pelat pada waktu T, cari profil awal u(x,0) yang memenuhi u_t = k u_xx. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian perumusan matematis masalah balik panas menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterampilan perumusan matematis masalah balik panas menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada perumusan matematis masalah balik panas: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Analisis pengaruh derau sensor 0,01°C</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan analisis pengaruh derau sensor 0,01°c dalam konteks soal cerita masalah balik pada pelat secara sahih (unit 16.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip analisis pengaruh derau sensor 0,01°c pada soal cerita masalah balik pada pelat dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi analisis pengaruh derau sensor 0,01°c dalam soal cerita masalah balik pada pelat memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja analisis pengaruh derau sensor 0,01°c: (1) identifikasi parameter diketahui, (2) pilih rumus inti soal cerita masalah balik pada pelat, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.2: Pada mode ke-8 dengan kT/L² = 0,02, faktor pembalikan adalah e^(64·π²·0,02) ≈ 3,07×10⁵. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan analisis pengaruh derau sensor 0,01°c tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Hasil pada analisis pengaruh derau sensor 0,01°c membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada analisis pengaruh derau sensor 0,01°c: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>C. Uji mengapa pembalikan langsung gagal stabilitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan uji mengapa pembalikan langsung gagal stabilitas dalam konteks soal cerita masalah balik pada pelat secara sahih (unit 16.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip uji mengapa pembalikan langsung gagal stabilitas pada soal cerita masalah balik pada pelat dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal uji mengapa pembalikan langsung gagal stabilitas mengacu pada standar baku soal cerita masalah balik pada pelat dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja uji mengapa pembalikan langsung gagal stabilitas: (1) identifikasi parameter diketahui, (2) pilih rumus inti soal cerita masalah balik pada pelat, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.3: Kesalahan ukur mikroskopis 0,01°C membesar melampaui batas suhu leleh pelat saat ditarik mundur. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan uji mengapa pembalikan langsung gagal stabilitas tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan uji mengapa pembalikan langsung gagal stabilitas menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada uji mengapa pembalikan langsung gagal stabilitas: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>D. Gagasan pemotongan mode frekuensi tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan gagasan pemotongan mode frekuensi tinggi dalam konteks soal cerita masalah balik pada pelat secara sahih (unit 16.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip gagasan pemotongan mode frekuensi tinggi pada soal cerita masalah balik pada pelat dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal gagasan pemotongan mode frekuensi tinggi mengacu pada standar baku soal cerita masalah balik pada pelat dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung gagasan pemotongan mode frekuensi tinggi: gunakan substitusi baku soal cerita masalah balik pada pelat, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.4: Membuang mode n di atas ambang N_c membatasi amplifikasi derau namun mengorbankan ketajaman detail awal. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Uraian gagasan pemotongan mode frekuensi tinggi dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Alur analisis gagasan pemotongan mode frekuensi tinggi melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik gagasan pemotongan mode frekuensi tinggi, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi rekayasa batas resolusi termal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji interpretasi rekayasa batas resolusi termal dalam konteks soal cerita masalah balik pada pelat secara sahih (unit 16.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip interpretasi rekayasa batas resolusi termal pada soal cerita masalah balik pada pelat dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal interpretasi rekayasa batas resolusi termal mengacu pada standar baku soal cerita masalah balik pada pelat dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa interpretasi rekayasa batas resolusi termal: substitusikan balik solusi ke persamaan soal cerita masalah balik pada pelat dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.5: Rincian spasial lebih kecil dari skala difusi √(kT) tidak dapat dipulihkan secara stabil. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja interpretasi rekayasa batas resolusi termal menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Hasil pada interpretasi rekayasa batas resolusi termal membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam interpretasi rekayasa batas resolusi termal, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>F. Evaluasi kualitas rekonstruksi berbasis galat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan evaluasi kualitas rekonstruksi berbasis galat dalam konteks soal cerita masalah balik pada pelat secara sahih (unit 16.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip evaluasi kualitas rekonstruksi berbasis galat pada soal cerita masalah balik pada pelat dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis evaluasi kualitas rekonstruksi berbasis galat dikunci di lingkungan soal cerita masalah balik pada pelat menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik evaluasi kualitas rekonstruksi berbasis galat: tuliskan persamaan pengatur soal cerita masalah balik pada pelat, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.6: Bandingkan selisih profil rekonstruksi terhadap batas pengukuran menggunakan norma L². (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan evaluasi kualitas rekonstruksi berbasis galat tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Pemahaman evaluasi kualitas rekonstruksi berbasis galat menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam evaluasi kualitas rekonstruksi berbasis galat, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir batas kepekaan</h2></summary>
<p><strong>Catatan:</strong> Teknik memperkirakan margin galat solusi akibat ketidakpastian data awal-batas.</p>

  <details>
  <summary><h3>A. Taksiran amplifikasi energi gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan taksiran amplifikasi energi gelombang dalam konteks menaksir batas kepekaan secara sahih (unit 17.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip taksiran amplifikasi energi gelombang pada menaksir batas kepekaan dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis taksiran amplifikasi energi gelombang dikunci di lingkungan menaksir batas kepekaan menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur taksiran amplifikasi energi gelombang pada menaksir batas kepekaan: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.1: Untuk c = 1 dan gangguan kecepatan η = 0,05, batas selisih setelah t = 4 adalah ηt/(2c) = 0,10. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Fokus taksiran amplifikasi energi gelombang terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Keterampilan taksiran amplifikasi energi gelombang menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di taksiran amplifikasi energi gelombang adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Taksiran redaman mode tinggi panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan taksiran redaman mode tinggi panas dalam konteks menaksir batas kepekaan secara sahih (unit 17.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip taksiran redaman mode tinggi panas pada menaksir batas kepekaan dengan bukti terukur (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis taksiran redaman mode tinggi panas dikunci di lingkungan menaksir batas kepekaan menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik taksiran redaman mode tinggi panas: tuliskan persamaan pengatur menaksir batas kepekaan, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.2: Setelah waktu t, setiap mode dengan n²kt melampaui 5 telah meluruh kurang dari e⁻⁵ ≈ 0,0067. (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja taksiran redaman mode tinggi panas menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan taksiran redaman mode tinggi panas menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam taksiran redaman mode tinggi panas, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan waktu pengamatan optimal masalah balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menentukan waktu pengamatan optimal masalah balik dalam konteks menaksir batas kepekaan secara sahih (unit 17.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip menentukan waktu pengamatan optimal masalah balik pada menaksir batas kepekaan dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik menentukan waktu pengamatan optimal masalah balik, besaran utama didefinisikan eksplisit sesuai konteks menaksir batas kepekaan beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menentukan waktu pengamatan optimal masalah balik pada menaksir batas kepekaan: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.3: Pilih t cukup kecil agar faktor amplifikasi eⁿ²ᵏᵗ masih berada di bawah toleransi sensor. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Uraian menentukan waktu pengamatan optimal masalah balik dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menentukan waktu pengamatan optimal masalah balik menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menentukan waktu pengamatan optimal masalah balik: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan kepekaan tepi dan tengah pelat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi membandingkan kepekaan tepi dan tengah pelat dalam konteks menaksir batas kepekaan secara sahih (unit 17.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip membandingkan kepekaan tepi dan tengah pelat pada menaksir batas kepekaan dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja membandingkan kepekaan tepi dan tengah pelat membedakan pernyataan lokal maupun global agar langkah verifikasi pada menaksir batas kepekaan tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membandingkan kepekaan tepi dan tengah pelat pada menaksir batas kepekaan: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.4: Pada pelat Laplace, titik tepat di tengah jauh lebih kebal terhadap derau tepi dibanding titik dekat sudut. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian membandingkan kepekaan tepi dan tengah pelat menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Temuan membandingkan kepekaan tepi dan tengah pelat memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di membandingkan kepekaan tepi dan tengah pelat adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Format pelaporan batas atas galat kuantitatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan format pelaporan batas atas galat kuantitatif dalam konteks menaksir batas kepekaan secara sahih (unit 17.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip format pelaporan batas atas galat kuantitatif pada menaksir batas kepekaan dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal format pelaporan batas atas galat kuantitatif mengacu pada standar baku menaksir batas kepekaan dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja format pelaporan batas atas galat kuantitatif: (1) identifikasi parameter diketahui, (2) pilih rumus inti menaksir batas kepekaan, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.5: Sajikan estimasi dalam bentuk selang [u − ε_max, u + ε_max] beserta norma acuan. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Uraian format pelaporan batas atas galat kuantitatif dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Keterampilan format pelaporan batas atas galat kuantitatif menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di format pelaporan batas atas galat kuantitatif adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rekonstruksi suhu awal</h2></summary>
<p><strong>Catatan:</strong> Sintesis lengkap masalah rekonstruksi suhu awal serta alasan perlunya regularisasi.</p>

  <details>
  <summary><h3>A. Deskripsi data ukur suhu akhir batang logam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan deskripsi data ukur suhu akhir batang logam dalam konteks kajian kasus rekonstruksi suhu awal secara sahih (unit 18.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip deskripsi data ukur suhu akhir batang logam pada kajian kasus rekonstruksi suhu awal dengan bukti terukur (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik deskripsi data ukur suhu akhir batang logam, besaran utama didefinisikan eksplisit sesuai konteks kajian kasus rekonstruksi suhu awal beserta syarat domain dan satuan konsisten (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung deskripsi data ukur suhu akhir batang logam: gunakan substitusi baku kajian kasus rekonstruksi suhu awal, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.1: Pengamatan di T = 0,5 s pada batang sepanjang π memiliki derau acak standar 0,005°C. (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Kajian deskripsi data ukur suhu akhir batang logam menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep deskripsi data ukur suhu akhir batang logam memperkuat materi Bab 17 dan langsung dipakai sebagai pijakan pengerjaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di deskripsi data ukur suhu akhir batang logam adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Bukti ketidakstabilan pembalikan eksak Fourier</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji bukti ketidakstabilan pembalikan eksak fourier dalam konteks kajian kasus rekonstruksi suhu awal secara sahih (unit 18.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip bukti ketidakstabilan pembalikan eksak fourier pada kajian kasus rekonstruksi suhu awal dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal bukti ketidakstabilan pembalikan eksak fourier mengacu pada standar baku kajian kasus rekonstruksi suhu awal dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi bukti ketidakstabilan pembalikan eksak fourier: bentuk ketaksamaan pengapit untuk besaran di kajian kasus rekonstruksi suhu awal sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.2: Membagi koefisien derau dengan faktor e⁻ⁿ²ᵀ menghasilkan ledakan takterhingga pada n ≥ 5. (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian bukti ketidakstabilan pembalikan eksak fourier menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Hasil pada bukti ketidakstabilan pembalikan eksak fourier membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi bukti ketidakstabilan pembalikan eksak fourier ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan dua strategi regularisasi sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perbandingan dua strategi regularisasi sederhana dalam konteks kajian kasus rekonstruksi suhu awal secara sahih (unit 18.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip perbandingan dua strategi regularisasi sederhana pada kajian kasus rekonstruksi suhu awal dengan bukti terukur (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja perbandingan dua strategi regularisasi sederhana membedakan pernyataan lokal maupun global agar langkah verifikasi pada kajian kasus rekonstruksi suhu awal tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi perbandingan dua strategi regularisasi sederhana: bentuk ketaksamaan pengapit untuk besaran di kajian kasus rekonstruksi suhu awal sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.3: Pemotongan spektral (truncation) menjaga stabilitas dengan mengendalikan batas atas norma L². (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Fokus perbandingan dua strategi regularisasi sederhana terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Temuan perbandingan dua strategi regularisasi sederhana memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada perbandingan dua strategi regularisasi sederhana: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan audit kewellposisan terpadu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan menyusun laporan audit kewellposisan terpadu dalam konteks kajian kasus rekonstruksi suhu awal secara sahih (unit 18.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip menyusun laporan audit kewellposisan terpadu pada kajian kasus rekonstruksi suhu awal dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menyusun laporan audit kewellposisan terpadu membedakan pernyataan lokal maupun global agar langkah verifikasi pada kajian kasus rekonstruksi suhu awal tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menyusun laporan audit kewellposisan terpadu: (1) identifikasi parameter diketahui, (2) pilih rumus inti kajian kasus rekonstruksi suhu awal, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.4: Rangkum status tiga syarat Hadamard, kurva amplifikasi mode, dan batas kepercayaan hasil. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian menyusun laporan audit kewellposisan terpadu dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyusun laporan audit kewellposisan terpadu menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menyusun laporan audit kewellposisan terpadu: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>E. Pelajaran penutup mengenai batas inferensi fisika</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan pelajaran penutup mengenai batas inferensi fisika dalam konteks kajian kasus rekonstruksi suhu awal secara sahih (unit 18.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip pelajaran penutup mengenai batas inferensi fisika pada kajian kasus rekonstruksi suhu awal dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pelajaran penutup mengenai batas inferensi fisika dalam kajian kasus rekonstruksi suhu awal memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik pelajaran penutup mengenai batas inferensi fisika: tuliskan persamaan pengatur kajian kasus rekonstruksi suhu awal, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.5: Kewellposisan memastikan model matematika tidak menjanjikan presisi melampaui batas informasi fisik. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Fokus pelajaran penutup mengenai batas inferensi fisika terbatas pada model linear klasik sesuai cakupan Buku 37; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Temuan pelajaran penutup mengenai batas inferensi fisika memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada pelajaran penutup mengenai batas inferensi fisika: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Evans, L. C. (2010). <em>Partial Differential Equations</em> (Edisi ke-2, Graduate Studies in Mathematics, Vol. 19). Providence, RI: American Mathematical Society.</li>
<li>Haberman, R. (2013). <em>Applied Partial Differential Equations with Fourier Series and Boundary Value Problems</em> (Edisi ke-5). Boston, MA: Pearson.</li>
<li>Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (Edisi ke-2). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Teschl, G. (2009). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
</ul>
