<h1>ANOVA Faktorial dan Interaksi</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> ANOVA dua faktor, efek utama, efek interaksi, grafik profil, tabel ANOVA seimbang, uji F, dan tindak lanjut efek sederhana secara ringkas. ANOVA satu arah menjadi milik Buku 25, prinsip dasar perancangan menjadi milik Buku 24, dan rancangan tingkat lanjut (pecahan, permukaan respons) tidak dibahas di sini.</p>

<details>
<summary><h2>Bab 1: Gagasan ANOVA dua faktor</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan rancangan faktorial dua faktor untuk menguji dua peubah bebas sekaligus beserta interaksinya.</p>

  <details>
  <summary><h3>A. Keunggulan faktorial dibanding uji satu-per-satu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan faktorial dibanding uji satu-per-satu dalam konteks gagasan anova dua faktor secara sahih (unit 1.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip keunggulan faktorial dibanding uji satu-per-satu pada gagasan anova dua faktor dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi keunggulan faktorial dibanding uji satu-per-satu dalam gagasan anova dua faktor membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Montgomery, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja keunggulan faktorial dibanding uji satu-per-satu: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.1: Rancangan 2×2 menguji suhu dan lama proses serentak sehingga efek sinergi langsung terlihat tanpa menambah dua eksperimen terpisah. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Fokus keunggulan faktorial dibanding uji satu-per-satu terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan keunggulan faktorial dibanding uji satu-per-satu menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Pada praktik keunggulan faktorial dibanding uji satu-per-satu, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>B. Struktur data sel Y_ijk dalam rancangan seimbang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan struktur data sel y_ijk dalam rancangan seimbang dalam konteks gagasan anova dua faktor secara sahih (unit 1.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip struktur data sel y_ijk dalam rancangan seimbang pada gagasan anova dua faktor dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi struktur data sel y_ijk dalam rancangan seimbang mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada gagasan anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja struktur data sel y_ijk dalam rancangan seimbang: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.2: Dua suhu (a = 2), dua waktu (b = 2), dan tiga ulangan per sel (n = 3) menghasilkan total N = 12 pengamatan. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Fokus struktur data sel y_ijk dalam rancangan seimbang terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Konsep struktur data sel y_ijk dalam rancangan seimbang memperkuat materi Bab 1 dan langsung dipakai sebagai pijakan pengerjaan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada struktur data sel y_ijk dalam rancangan seimbang: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>C. Model linear efek tetap dua faktor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan model linear efek tetap dua faktor dalam konteks gagasan anova dua faktor secara sahih (unit 1.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip model linear efek tetap dua faktor pada gagasan anova dua faktor dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi model linear efek tetap dua faktor dalam gagasan anova dua faktor membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Moore et al., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca model linear efek tetap dua faktor: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan gagasan anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.3: Tulis Y_ijk = μ + α_i + β_j + (αβ)_ij + ε_ijk dengan galat ε_ijk berdistribusi normal homogen bebas. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik model linear efek tetap dua faktor menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Temuan model linear efek tetap dua faktor memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada model linear efek tetap dua faktor: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>D. Tiga hipotesis nol yang diuji bersamaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji tiga hipotesis nol yang diuji bersamaan dalam konteks gagasan anova dua faktor secara sahih (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip tiga hipotesis nol yang diuji bersamaan pada gagasan anova dua faktor dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis tiga hipotesis nol yang diuji bersamaan menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada gagasan anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tiga hipotesis nol yang diuji bersamaan: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat gagasan anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.4: Uji H₀ untuk efek utama A (semua α_i = 0), efek utama B (semua β_j = 0), dan interaksi AB (semua (αβ)_ij = 0). (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik tiga hipotesis nol yang diuji bersamaan menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Hasil pada tiga hipotesis nol yang diuji bersamaan membantu membedah kesalahan umum faktorial (Bab 12) serta soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada tiga hipotesis nol yang diuji bersamaan: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa replikasi sel mutlak diperlukan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan mengapa replikasi sel mutlak diperlukan dalam konteks gagasan anova dua faktor secara sahih (unit 1.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mengapa replikasi sel mutlak diperlukan pada gagasan anova dua faktor dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja mengapa replikasi sel mutlak diperlukan menekankan pemisahan efek marjinal dan efek sederhana dalam konteks gagasan anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung mengapa replikasi sel mutlak diperlukan: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai gagasan anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.5: Dengan n = 1 ulangan per sel, derajat kebebasan galat menjadi nol sehingga interaksi tak terpisah dari galat acak. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat mengapa replikasi sel mutlak diperlukan dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Temuan mengapa replikasi sel mutlak diperlukan memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik mengapa replikasi sel mutlak diperlukan, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>F. Peta pembacaan keluaran ANOVA dua faktor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji peta pembacaan keluaran anova dua faktor dalam konteks gagasan anova dua faktor secara sahih (unit 1.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip peta pembacaan keluaran anova dua faktor pada gagasan anova dua faktor dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja peta pembacaan keluaran anova dua faktor menekankan pemisahan efek marjinal dan efek sederhana dalam konteks gagasan anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang peta pembacaan keluaran anova dua faktor: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam gagasan anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.6: Selalu periksa baris interaksi AB terlebih dahulu sebelum menafsirkan efek utama A atau B. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik peta pembacaan keluaran anova dua faktor menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Temuan peta pembacaan keluaran anova dua faktor memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di peta pembacaan keluaran anova dua faktor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Efek utama</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan arti dan perhitungan rata-rata marjinal bagi masing-masing faktor A dan B.</p>

  <details>
  <summary><h3>A. Pengertian rata-rata marjinal faktor A</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pengertian rata-rata marjinal faktor a dalam konteks efek utama secara sahih (unit 2.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip pengertian rata-rata marjinal faktor a pada efek utama dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja pengertian rata-rata marjinal faktor a menekankan pemisahan efek marjinal dan efek sederhana dalam konteks efek utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca pengertian rata-rata marjinal faktor a: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.1: Pada studi suhu × waktu, rata-rata marjinal suhu rendah 76.0 dan suhu tinggi 86.0 menghasilkan efek utama A = +10.0. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian pengertian rata-rata marjinal faktor a memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Hasil pada pengertian rata-rata marjinal faktor a membantu membedah kesalahan umum faktorial (Bab 12) serta soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di pengertian rata-rata marjinal faktor a adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Pengertian rata-rata marjinal faktor B</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi pengertian rata-rata marjinal faktor b dalam konteks efek utama secara sahih (unit 2.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip pengertian rata-rata marjinal faktor b pada efek utama dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis pengertian rata-rata marjinal faktor b menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada efek utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang pengertian rata-rata marjinal faktor b: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.2: Rata-rata marjinal waktu singkat 74.0 dan waktu lama 88.0 menghasilkan efek utama B = +14.0. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pengertian rata-rata marjinal faktor b tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Keterampilan pengertian rata-rata marjinal faktor b menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di pengertian rata-rata marjinal faktor b adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Mengukur perubahan rata-rata ketika interaksi nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan mengukur perubahan rata-rata ketika interaksi nol dalam konteks efek utama secara sahih (unit 2.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip mengukur perubahan rata-rata ketika interaksi nol pada efek utama dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis mengukur perubahan rata-rata ketika interaksi nol menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada efek utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mengukur perubahan rata-rata ketika interaksi nol: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.3: Bila dua garis profil sejajar sempurna, efek utama A mencerminkan kenaikan seragam di setiap taraf B. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Fokus mengukur perubahan rata-rata ketika interaksi nol terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Temuan mengukur perubahan rata-rata ketika interaksi nol memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di mengukur perubahan rata-rata ketika interaksi nol.</p>
  </details>

  <details>
  <summary><h3>D. Kapan efek utama menyesatkan untuk dilaporkan sendiri</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan kapan efek utama menyesatkan untuk dilaporkan sendiri dalam konteks efek utama secara sahih (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip kapan efek utama menyesatkan untuk dilaporkan sendiri pada efek utama dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal kapan efek utama menyesatkan untuk dilaporkan sendiri mengacu pada model efek tetap dua faktor seimbang di ruang bahasan efek utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang kapan efek utama menyesatkan untuk dilaporkan sendiri: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.4: Jika interaksi kuat, angka rata-rata marjinal menyembunyikan lonjakan atau pembalikan arah antar sel. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kapan efek utama menyesatkan untuk dilaporkan sendiri tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Temuan kapan efek utama menyesatkan untuk dilaporkan sendiri memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kapan efek utama menyesatkan untuk dilaporkan sendiri: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>E. Syarat jumlah efek utama nol (sum-to-zero)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi syarat jumlah efek utama nol (sum-to-zero) dalam konteks efek utama secara sahih (unit 2.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip syarat jumlah efek utama nol (sum-to-zero) pada efek utama dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja syarat jumlah efek utama nol (sum-to-zero) menekankan pemisahan efek marjinal dan efek sederhana dalam konteks efek utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung syarat jumlah efek utama nol (sum-to-zero): periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.5: Dalam model efek tetap seimbang berlaku Σ α_i = 0 dan Σ β_j = 0 terhadap rata-rata keseluruhan μ. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian syarat jumlah efek utama nol (sum-to-zero) memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Alur analisis syarat jumlah efek utama nol (sum-to-zero) melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di syarat jumlah efek utama nol (sum-to-zero).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Efek interaksi</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan interaksi sebagai perbedaan dampak satu faktor bergantung pada taraf faktor lainnya.</p>

  <details>
  <summary><h3>A. Makna fisis interaksi sinergis positif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi makna fisis interaksi sinergis positif dalam konteks efek interaksi secara sahih (unit 3.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip makna fisis interaksi sinergis positif pada efek interaksi dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi makna fisis interaksi sinergis positif mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja makna fisis interaksi sinergis positif: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.1: Kenaikan waktu menambah rendemen +8 pada suhu rendah (80−72) tetapi +20 pada suhu tinggi (96−76); efek interaksi AB = +6.0. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Fokus makna fisis interaksi sinergis positif terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman makna fisis interaksi sinergis positif mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik makna fisis interaksi sinergis positif, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>B. Interaksi antagonis dan pembalikan arah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan interaksi antagonis dan pembalikan arah dalam konteks efek interaksi secara sahih (unit 3.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip interaksi antagonis dan pembalikan arah pada efek interaksi dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis interaksi antagonis dan pembalikan arah menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur interaksi antagonis dan pembalikan arah: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.2: Pupuk A dapat unggul pada tanah asam namun kalah dari Pupuk B pada tanah basa sehingga urutan pemenang berbalik. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat interaksi antagonis dan pembalikan arah dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Hasil pada interaksi antagonis dan pembalikan arah membantu membedah kesalahan umum faktorial (Bab 12) serta soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada interaksi antagonis dan pembalikan arah: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>C. Rumus komponen interaksi sel (αβ)_ij</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir rumus komponen interaksi sel (αβ)_ij dalam konteks efek interaksi secara sahih (unit 3.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip rumus komponen interaksi sel (αβ)_ij pada efek interaksi dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal rumus komponen interaksi sel (αβ)_ij mengacu pada model efek tetap dua faktor seimbang di ruang bahasan efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur rumus komponen interaksi sel (αβ)_ij: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.3: Pada sel (suhu tinggi, waktu lama): ȳ₁₁ − ȳ₁· − ȳ·₁ + ȳ·· = 96 − 86 − 88 + 81 = +3,0. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik rumus komponen interaksi sel (αβ)_ij menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Alur analisis rumus komponen interaksi sel (αβ)_ij melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di rumus komponen interaksi sel (αβ)_ij.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan aditivitas murni dan non-aditivitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan perbedaan aditivitas murni dan non-aditivitas dalam konteks efek interaksi secara sahih (unit 3.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip perbedaan aditivitas murni dan non-aditivitas pada efek interaksi dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik perbedaan aditivitas murni dan non-aditivitas, validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung perbedaan aditivitas murni dan non-aditivitas: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.4: Model bersifat aditif sempurna hanya ketika seluruh komponen (αβ)_ij sama dengan nol. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perbedaan aditivitas murni dan non-aditivitas tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Konsep perbedaan aditivitas murni dan non-aditivitas memperkuat materi Bab 2 dan langsung dipakai sebagai pijakan pengerjaan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik perbedaan aditivitas murni dan non-aditivitas, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>E. Peran penting replikasi untuk mendeteksi interaksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran penting replikasi untuk mendeteksi interaksi dalam konteks efek interaksi secara sahih (unit 3.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip peran penting replikasi untuk mendeteksi interaksi pada efek interaksi dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi peran penting replikasi untuk mendeteksi interaksi mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja peran penting replikasi untuk mendeteksi interaksi: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.5: Tiga ulangan per sel menyediakan MSE = 4,0 sebagai pembanding statistik bagi MSAB = 108,0. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat peran penting replikasi untuk mendeteksi interaksi dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Alur analisis peran penting replikasi untuk mendeteksi interaksi melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada peran penting replikasi untuk mendeteksi interaksi: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Membaca interaksi pada grafik</h2></summary>
<p><strong>Catatan:</strong> Menggunakan diagram interaksi (profile plot) untuk mendiagnosis pola paralel, mengembang, atau bersilang.</p>

  <details>
  <summary><h3>A. Menyusun sumbu grafik profil rata-rata sel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan menyusun sumbu grafik profil rata-rata sel dalam konteks membaca interaksi pada grafik secara sahih (unit 4.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menyusun sumbu grafik profil rata-rata sel pada membaca interaksi pada grafik dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menyusun sumbu grafik profil rata-rata sel menekankan pemisahan efek marjinal dan efek sederhana dalam konteks membaca interaksi pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat menyusun sumbu grafik profil rata-rata sel: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada membaca interaksi pada grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.1: Letakkan taraf waktu pada sumbu mendatar, rata-rata hasil pada sumbu tegak, dan pisahkan garis untuk tiap suhu. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyusun sumbu grafik profil rata-rata sel tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menyusun sumbu grafik profil rata-rata sel menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di menyusun sumbu grafik profil rata-rata sel.</p>
  </details>

  <details>
  <summary><h3>B. Pola garis sejajar tanda tanpa interaksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pola garis sejajar tanda tanpa interaksi dalam konteks membaca interaksi pada grafik secara sahih (unit 4.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip pola garis sejajar tanda tanpa interaksi pada membaca interaksi pada grafik dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis pola garis sejajar tanda tanpa interaksi menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada membaca interaksi pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang pola garis sejajar tanda tanpa interaksi: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam membaca interaksi pada grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.2: Selisih vertikal antara garis suhu tinggi dan suhu rendah tetap sama di seluruh taraf waktu. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pola garis sejajar tanda tanpa interaksi tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Temuan pola garis sejajar tanda tanpa interaksi memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada pola garis sejajar tanda tanpa interaksi: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>C. Pola garis divergen (mengembang) sinergis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji pola garis divergen (mengembang) sinergis dalam konteks membaca interaksi pada grafik secara sahih (unit 4.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip pola garis divergen (mengembang) sinergis pada membaca interaksi pada grafik dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pola garis divergen (mengembang) sinergis dalam membaca interaksi pada grafik membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Montgomery, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang pola garis divergen (mengembang) sinergis: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam membaca interaksi pada grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.3: Jarak vertikal melebar dari 4 satuan (76−72) di waktu singkat menjadi 16 satuan (96−80) di waktu lama. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat pola garis divergen (mengembang) sinergis dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Alur analisis pola garis divergen (mengembang) sinergis melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada pola garis divergen (mengembang) sinergis: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>D. Pola garis bersilang (crossover interaction)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pola garis bersilang (crossover interaction) dalam konteks membaca interaksi pada grafik secara sahih (unit 4.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip pola garis bersilang (crossover interaction) pada membaca interaksi pada grafik dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik pola garis bersilang (crossover interaction), validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di membaca interaksi pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca pola garis bersilang (crossover interaction): bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan membaca interaksi pada grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.4: Perpotongan kedua garis menandakan pilihan faktor terbaik berganti total bergantung pada taraf faktor pasangan. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat pola garis bersilang (crossover interaction) dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Keterampilan pola garis bersilang (crossover interaction) menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam pola garis bersilang (crossover interaction), tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

  <details>
  <summary><h3>E. Membedakan selisih sampel kecil vs interaksi nyata</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung membedakan selisih sampel kecil vs interaksi nyata dalam konteks membaca interaksi pada grafik secara sahih (unit 4.5).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip membedakan selisih sampel kecil vs interaksi nyata pada membaca interaksi pada grafik dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja membedakan selisih sampel kecil vs interaksi nyata menekankan pemisahan efek marjinal dan efek sederhana dalam konteks membaca interaksi pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja membedakan selisih sampel kecil vs interaksi nyata: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.5: Garis sedikit tidak sejajar tetap perlu diuji dengan statistik F interaksi agar tidak tertipu fluktuasi acak. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat membedakan selisih sampel kecil vs interaksi nyata dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Keterampilan membedakan selisih sampel kecil vs interaksi nyata menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada membedakan selisih sampel kecil vs interaksi nyata: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa konsistensi pembacaan dua versi grafik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan memeriksa konsistensi pembacaan dua versi grafik dalam konteks membaca interaksi pada grafik secara sahih (unit 4.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa konsistensi pembacaan dua versi grafik pada membaca interaksi pada grafik dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik memeriksa konsistensi pembacaan dua versi grafik, validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di membaca interaksi pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memeriksa konsistensi pembacaan dua versi grafik: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat membaca interaksi pada grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.6: Menukar faktor pada sumbu mendatar tidak mengubah kesimpulan keberadaan interaksi statistik. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Uraian memeriksa konsistensi pembacaan dua versi grafik memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan memeriksa konsistensi pembacaan dua versi grafik menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada memeriksa konsistensi pembacaan dua versi grafik: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menghitung jumlah kuadrat dua faktor</h2></summary>
<p><strong>Catatan:</strong> Memecah variabilitas total SST menjadi SSA, SSB, SSAB, dan galat murni SSE.</p>

  <details>
  <summary><h3>A. Persamaan dekomposisi SST = SSA + SSB + SSAB + SSE</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan dekomposisi sst = ssa + ssb + ssab + sse dalam konteks menghitung jumlah kuadrat dua faktor secara sahih (unit 5.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip persamaan dekomposisi sst = ssa + ssb + ssab + sse pada menghitung jumlah kuadrat dua faktor dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi persamaan dekomposisi sst = ssa + ssb + ssab + sse mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada menghitung jumlah kuadrat dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat persamaan dekomposisi sst = ssa + ssb + ssab + sse: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada menghitung jumlah kuadrat dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.1: Pada contoh 2×2 (N = 12): 300.0 + 588.0 + 108.0 + 32.0 = 1028.0. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian persamaan dekomposisi sst = ssa + ssb + ssab + sse memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Konsep persamaan dekomposisi sst = ssa + ssb + ssab + sse memperkuat materi Bab 4 dan langsung dipakai sebagai pijakan pengerjaan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di persamaan dekomposisi sst = ssa + ssb + ssab + sse.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung SSA dan SSB dari rata-rata marjinal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung menghitung ssa dan ssb dari rata-rata marjinal dalam konteks menghitung jumlah kuadrat dua faktor secara sahih (unit 5.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menghitung ssa dan ssb dari rata-rata marjinal pada menghitung jumlah kuadrat dua faktor dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis menghitung ssa dan ssb dari rata-rata marjinal menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada menghitung jumlah kuadrat dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca menghitung ssa dan ssb dari rata-rata marjinal: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan menghitung jumlah kuadrat dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.2: Dengan grand mean 81.0, diperoleh SSA = 6[(76−81)²+(86−81)²] = 300.0 dan SSB = 6[(74−81)²+(88−81)²] = 588.0. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menghitung ssa dan ssb dari rata-rata marjinal tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Alur analisis menghitung ssa dan ssb dari rata-rata marjinal melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di menghitung ssa dan ssb dari rata-rata marjinal adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung SSAB dari sisa sel terhadap model aditif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi menghitung ssab dari sisa sel terhadap model aditif dalam konteks menghitung jumlah kuadrat dua faktor secara sahih (unit 5.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menghitung ssab dari sisa sel terhadap model aditif pada menghitung jumlah kuadrat dua faktor dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menghitung ssab dari sisa sel terhadap model aditif menekankan pemisahan efek marjinal dan efek sederhana dalam konteks menghitung jumlah kuadrat dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang menghitung ssab dari sisa sel terhadap model aditif: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam menghitung jumlah kuadrat dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.3: Selisih interaksi (±3,0) dikuadratkan dan dikali n = 3 memberi SSAB = 3×4×9 = 108.0. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menghitung ssab dari sisa sel terhadap model aditif tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Konsep menghitung ssab dari sisa sel terhadap model aditif memperkuat materi Bab 4 dan langsung dipakai sebagai pijakan pengerjaan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menghitung ssab dari sisa sel terhadap model aditif: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung SSE dari variasi dalam tiap sel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan menghitung sse dari variasi dalam tiap sel dalam konteks menghitung jumlah kuadrat dua faktor secara sahih (unit 5.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menghitung sse dari variasi dalam tiap sel pada menghitung jumlah kuadrat dua faktor dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik menghitung sse dari variasi dalam tiap sel, validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di menghitung jumlah kuadrat dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat menghitung sse dari variasi dalam tiap sel: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada menghitung jumlah kuadrat dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.4: Setiap sel berulangan [m−2, m, m+2] menyumbang kuadrat simpangan 8; empat sel memberi SSE = 32.0. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Fokus menghitung sse dari variasi dalam tiap sel terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Alur analisis menghitung sse dari variasi dalam tiap sel melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menghitung sse dari variasi dalam tiap sel: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi silang SST langsung dari data mentah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir verifikasi silang sst langsung dari data mentah dalam konteks menghitung jumlah kuadrat dua faktor secara sahih (unit 5.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip verifikasi silang sst langsung dari data mentah pada menghitung jumlah kuadrat dua faktor dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal verifikasi silang sst langsung dari data mentah mengacu pada model efek tetap dua faktor seimbang di ruang bahasan menghitung jumlah kuadrat dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja verifikasi silang sst langsung dari data mentah: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.5: Menjumlahkan (Y_ijk − 81)² untuk seluruh 12 pengamatan tepat menghasilkan SST = 1028.0. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat verifikasi silang sst langsung dari data mentah dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Keterampilan verifikasi silang sst langsung dari data mentah menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam verifikasi silang sst langsung dari data mentah, tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Derajat kebebasan faktorial</h2></summary>
<p><strong>Catatan:</strong> Menentukan derajat kebebasan (df) untuk setiap sumber variasi pada rancangan a×b dengan n ulangan.</p>

  <details>
  <summary><h3>A. Rumus df faktor utama A dan B</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir rumus df faktor utama a dan b dalam konteks derajat kebebasan faktorial secara sahih (unit 6.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip rumus df faktor utama a dan b pada derajat kebebasan faktorial dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rumus df faktor utama a dan b dalam derajat kebebasan faktorial membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Moore et al., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja rumus df faktor utama a dan b: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.1: Pada rancangan 2×2 diperoleh df_A = a − 1 = 1 dan df_B = b − 1 = 1. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat rumus df faktor utama a dan b dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Temuan rumus df faktor utama a dan b memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di rumus df faktor utama a dan b adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Rumus df interaksi AB</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rumus df interaksi ab dalam konteks derajat kebebasan faktorial secara sahih (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip rumus df interaksi ab pada derajat kebebasan faktorial dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal rumus df interaksi ab mengacu pada model efek tetap dua faktor seimbang di ruang bahasan derajat kebebasan faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat rumus df interaksi ab: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada derajat kebebasan faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.2: Interaksi memiliki df_AB = (a − 1)(b − 1) = 1×1 = 1; untuk 2×3 diperoleh df_AB = 2. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Kajian rumus df interaksi ab mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Temuan rumus df interaksi ab memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada rumus df interaksi ab: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>C. Rumus df galat dalam sel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan rumus df galat dalam sel dalam konteks derajat kebebasan faktorial secara sahih (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip rumus df galat dalam sel pada derajat kebebasan faktorial dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik rumus df galat dalam sel, validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di derajat kebebasan faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat rumus df galat dalam sel: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada derajat kebebasan faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.3: Dengan n = 3 ulangan pada 4 sel, diperoleh df_E = ab(n − 1) = 4×2 = 8. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik rumus df galat dalam sel menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Pemahaman rumus df galat dalam sel mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik rumus df galat dalam sel, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan identitas penjumlahan df total</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pemeriksaan identitas penjumlahan df total dalam konteks derajat kebebasan faktorial secara sahih (unit 6.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip pemeriksaan identitas penjumlahan df total pada derajat kebebasan faktorial dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja pemeriksaan identitas penjumlahan df total menekankan pemisahan efek marjinal dan efek sederhana dalam konteks derajat kebebasan faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung pemeriksaan identitas penjumlahan df total: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai derajat kebebasan faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.4: Verifikasi 1 + 1 + 1 + 8 = 11 tepat sama dengan N − 1 = 12 − 1. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pemeriksaan identitas penjumlahan df total tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Pemahaman pemeriksaan identitas penjumlahan df total mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik pemeriksaan identitas penjumlahan df total, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>E. Dampak rancangan tanpa replikasi (n = 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dampak rancangan tanpa replikasi (n = 1) dalam konteks derajat kebebasan faktorial secara sahih (unit 6.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip dampak rancangan tanpa replikasi (n = 1) pada derajat kebebasan faktorial dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi dampak rancangan tanpa replikasi (n = 1) mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada derajat kebebasan faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung dampak rancangan tanpa replikasi (n = 1): periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai derajat kebebasan faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.5: Saat n = 1, df_E = ab(0) = 0 sehingga F untuk efek utama maupun interaksi tidak dapat dihitung langsung. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian dampak rancangan tanpa replikasi (n = 1) memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Alur analisis dampak rancangan tanpa replikasi (n = 1) melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam dampak rancangan tanpa replikasi (n = 1), tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Uji F untuk tiap sumber</h2></summary>
<p><strong>Catatan:</strong> Menghitung kuadrat tengah (MS) dan rasio F untuk menguji signifikansi A, B, dan AB.</p>

  <details>
  <summary><h3>A. Menghitung MS dari pembagian SS terhadap df</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan menghitung ms dari pembagian ss terhadap df dalam konteks uji f untuk tiap sumber secara sahih (unit 7.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip menghitung ms dari pembagian ss terhadap df pada uji f untuk tiap sumber dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menghitung ms dari pembagian ss terhadap df menekankan pemisahan efek marjinal dan efek sederhana dalam konteks uji f untuk tiap sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang menghitung ms dari pembagian ss terhadap df: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam uji f untuk tiap sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.1: Diperoleh MSA = 300.0, MSB = 588.0, MSAB = 108.0, dan MSE = 4.0. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Fokus menghitung ms dari pembagian ss terhadap df terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menghitung ms dari pembagian ss terhadap df menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di menghitung ms dari pembagian ss terhadap df adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Statistik uji F interaksi AB terlebih dahulu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis statistik uji f interaksi ab terlebih dahulu dalam konteks uji f untuk tiap sumber secara sahih (unit 7.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip statistik uji f interaksi ab terlebih dahulu pada uji f untuk tiap sumber dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja statistik uji f interaksi ab terlebih dahulu menekankan pemisahan efek marjinal dan efek sederhana dalam konteks uji f untuk tiap sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung statistik uji f interaksi ab terlebih dahulu: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai uji f untuk tiap sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.2: Nilai F_AB = MSAB / MSE = 108.0 / 4.0 = 27.00 jauh melampaui F_kritis(0,05; 1, 8) = 5,32. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik statistik uji f interaksi ab terlebih dahulu menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Alur analisis statistik uji f interaksi ab terlebih dahulu melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada statistik uji f interaksi ab terlebih dahulu: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>C. Statistik uji F untuk efek utama A dan B</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan statistik uji f untuk efek utama a dan b dalam konteks uji f untuk tiap sumber secara sahih (unit 7.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip statistik uji f untuk efek utama a dan b pada uji f untuk tiap sumber dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal statistik uji f untuk efek utama a dan b mengacu pada model efek tetap dua faktor seimbang di ruang bahasan uji f untuk tiap sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja statistik uji f untuk efek utama a dan b: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.3: Diperoleh F_A = 75.00 dan F_B = 147.00 dengan pembagi MSE = 4.0 pada df = (1, 8). (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat statistik uji f untuk efek utama a dan b dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Hasil pada statistik uji f untuk efek utama a dan b membantu membedah kesalahan umum faktorial (Bab 12) serta soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam statistik uji f untuk efek utama a dan b, tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan nilai F kritis dari tabel distribusi F</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menentukan nilai f kritis dari tabel distribusi f dalam konteks uji f untuk tiap sumber secara sahih (unit 7.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menentukan nilai f kritis dari tabel distribusi f pada uji f untuk tiap sumber dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis menentukan nilai f kritis dari tabel distribusi f menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada uji f untuk tiap sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menentukan nilai f kritis dari tabel distribusi f: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.4: Pada α = 0,05 dengan df₁ = 1 dan df₂ = 8, batas penolakan H₀ adalah 5,32. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menentukan nilai f kritis dari tabel distribusi f tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Hasil pada menentukan nilai f kritis dari tabel distribusi f membantu membedah kesalahan umum faktorial (Bab 12) serta soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menentukan nilai f kritis dari tabel distribusi f: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>E. Asumsi normalitas dan kehomogenan ragam galat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir asumsi normalitas dan kehomogenan ragam galat dalam konteks uji f untuk tiap sumber secara sahih (unit 7.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip asumsi normalitas dan kehomogenan ragam galat pada uji f untuk tiap sumber dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi asumsi normalitas dan kehomogenan ragam galat dalam uji f untuk tiap sumber membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Moore et al., 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja asumsi normalitas dan kehomogenan ragam galat: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.5: Pastikan sisaan antar sel memiliki varians serupa serta kira-kira berdistribusi normal sebelum membaca p-value. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Fokus asumsi normalitas dan kehomogenan ragam galat terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Konsep asumsi normalitas dan kehomogenan ragam galat memperkuat materi Bab 6 dan langsung dipakai sebagai pijakan pengerjaan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam asumsi normalitas dan kehomogenan ragam galat, tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

  <details>
  <summary><h3>F. Mengapa MSE menjadi penyebut bersama model tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji mengapa mse menjadi penyebut bersama model tetap dalam konteks uji f untuk tiap sumber secara sahih (unit 7.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip mengapa mse menjadi penyebut bersama model tetap pada uji f untuk tiap sumber dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal mengapa mse menjadi penyebut bersama model tetap mengacu pada model efek tetap dua faktor seimbang di ruang bahasan uji f untuk tiap sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mengapa mse menjadi penyebut bersama model tetap: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat uji f untuk tiap sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.6: Pada model efek tetap kedua faktor, harapan kuadrat tengah A, B, dan AB sama-sama berbasis σ² saat H₀ benar. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Uraian mengapa mse menjadi penyebut bersama model tetap memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Konsep mengapa mse menjadi penyebut bersama model tetap memperkuat materi Bab 6 dan langsung dipakai sebagai pijakan pengerjaan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik mengapa mse menjadi penyebut bersama model tetap, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Tabel ANOVA dua faktor</h2></summary>
<p><strong>Catatan:</strong> Menyusun seluruh komponen SS, df, MS, dan F ke dalam tabel ANOVA standar yang rapi.</p>

  <details>
  <summary><h3>A. Urutan baku baris tabel ANOVA faktorial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung urutan baku baris tabel anova faktorial dalam konteks tabel anova dua faktor secara sahih (unit 8.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip urutan baku baris tabel anova faktorial pada tabel anova dua faktor dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja urutan baku baris tabel anova faktorial menekankan pemisahan efek marjinal dan efek sederhana dalam konteks tabel anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur urutan baku baris tabel anova faktorial: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat tabel anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.1: Susun baris berturut-turut: Faktor A, Faktor B, Interaksi AB, Galat (Error), dan Total. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian urutan baku baris tabel anova faktorial memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Alur analisis urutan baku baris tabel anova faktorial melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada urutan baku baris tabel anova faktorial: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>B. Mengisi tabel lengkap kasus suhu × waktu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan mengisi tabel lengkap kasus suhu × waktu dalam konteks tabel anova dua faktor secara sahih (unit 8.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip mengisi tabel lengkap kasus suhu × waktu pada tabel anova dua faktor dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis mengisi tabel lengkap kasus suhu × waktu menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada tabel anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung mengisi tabel lengkap kasus suhu × waktu: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai tabel anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.2: A(SS=300, df=1, F=75.00), B(SS=588, df=1, F=147.00), AB(SS=108, df=1, F=27.00), E(SS=32, df=8, MS=4). (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Fokus mengisi tabel lengkap kasus suhu × waktu terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan mengisi tabel lengkap kasus suhu × waktu menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada mengisi tabel lengkap kasus suhu × waktu: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>C. Mengecek keseimbangan penjumlahan SS dan df</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mengecek keseimbangan penjumlahan ss dan df dalam konteks tabel anova dua faktor secara sahih (unit 8.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mengecek keseimbangan penjumlahan ss dan df pada tabel anova dua faktor dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal mengecek keseimbangan penjumlahan ss dan df mengacu pada model efek tetap dua faktor seimbang di ruang bahasan tabel anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat mengecek keseimbangan penjumlahan ss dan df: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada tabel anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.3: Pastikan jumlah seluruh SS sumber + SSE sama dengan SST dan seluruh df sama dengan N − 1. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Kajian mengecek keseimbangan penjumlahan ss dan df mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mengecek keseimbangan penjumlahan ss dan df mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di mengecek keseimbangan penjumlahan ss dan df.</p>
  </details>

  <details>
  <summary><h3>D. Membaca kolom p-value dan keputusan α = 0,05</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi membaca kolom p-value dan keputusan α = 0,05 dalam konteks tabel anova dua faktor secara sahih (unit 8.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip membaca kolom p-value dan keputusan α = 0,05 pada tabel anova dua faktor dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi membaca kolom p-value dan keputusan α = 0,05 dalam tabel anova dua faktor membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Walpole et al., 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung membaca kolom p-value dan keputusan α = 0,05: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai tabel anova dua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.4: Seluruh F ≥ 75 jauh melampaui 5,32 sehingga p-value seluruh sumber sangat kecil (kurang dari 0,001). (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat membaca kolom p-value dan keputusan α = 0,05 dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Pemahaman membaca kolom p-value dan keputusan α = 0,05 mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di membaca kolom p-value dan keputusan α = 0,05.</p>
  </details>

  <details>
  <summary><h3>E. Pelaporan ringkas tabel dalam naskah ilmiah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan pelaporan ringkas tabel dalam naskah ilmiah dalam konteks tabel anova dua faktor secara sahih (unit 8.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip pelaporan ringkas tabel dalam naskah ilmiah pada tabel anova dua faktor dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi pelaporan ringkas tabel dalam naskah ilmiah mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada tabel anova dua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja pelaporan ringkas tabel dalam naskah ilmiah: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.5: Sertakan notasi F(df₁, df₂) bersama ukuran efek atau rata-rata tiap sel pendukung. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Kajian pelaporan ringkas tabel dalam naskah ilmiah mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Keterampilan pelaporan ringkas tabel dalam naskah ilmiah menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di pelaporan ringkas tabel dalam naskah ilmiah adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tafsiran interaksi yang berarti</h2></summary>
<p><strong>Catatan:</strong> Memaknai hasil uji interaksi signifikan secara statistik sekaligus substantif.</p>

  <details>
  <summary><h3>A. Mengapa interaksi menang atas efek utama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan mengapa interaksi menang atas efek utama dalam konteks tafsiran interaksi yang berarti secara sahih (unit 9.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip mengapa interaksi menang atas efek utama pada tafsiran interaksi yang berarti dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja mengapa interaksi menang atas efek utama menekankan pemisahan efek marjinal dan efek sederhana dalam konteks tafsiran interaksi yang berarti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja mengapa interaksi menang atas efek utama: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.1: Ketika F_AB signifikan, efek suhu tidak lagi tunggal melainkan wajib dirinci per taraf lama proses. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Fokus mengapa interaksi menang atas efek utama terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mengapa interaksi menang atas efek utama mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada mengapa interaksi menang atas efek utama: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>B. Membedakan signifikansi statistik dan makna praktis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji membedakan signifikansi statistik dan makna praktis dalam konteks tafsiran interaksi yang berarti secara sahih (unit 9.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip membedakan signifikansi statistik dan makna praktis pada tafsiran interaksi yang berarti dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis membedakan signifikansi statistik dan makna praktis menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada tafsiran interaksi yang berarti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang membedakan signifikansi statistik dan makna praktis: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam tafsiran interaksi yang berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.2: Pada n sangat besar, interaksi kecil 0,1 unit bisa signifikan statistik tetapi tidak berarti secara operasional. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat membedakan signifikansi statistik dan makna praktis dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Alur analisis membedakan signifikansi statistik dan makna praktis melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di membedakan signifikansi statistik dan makna praktis.</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan interaksi tanpa persilangan (ordinal)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menafsirkan interaksi tanpa persilangan (ordinal) dalam konteks tafsiran interaksi yang berarti secara sahih (unit 9.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menafsirkan interaksi tanpa persilangan (ordinal) pada tafsiran interaksi yang berarti dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis menafsirkan interaksi tanpa persilangan (ordinal) menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada tafsiran interaksi yang berarti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung menafsirkan interaksi tanpa persilangan (ordinal): periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai tafsiran interaksi yang berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.3: Suhu tinggi selalu mengalahkan suhu rendah di kedua waktu, namun selisih keunggulannya melonjak empat kali saat waktu lama. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Fokus menafsirkan interaksi tanpa persilangan (ordinal) terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Konsep menafsirkan interaksi tanpa persilangan (ordinal) memperkuat materi Bab 8 dan langsung dipakai sebagai pijakan pengerjaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di menafsirkan interaksi tanpa persilangan (ordinal).</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan interaksi bersilangan (disordinal)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menafsirkan interaksi bersilangan (disordinal) dalam konteks tafsiran interaksi yang berarti secara sahih (unit 9.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip menafsirkan interaksi bersilangan (disordinal) pada tafsiran interaksi yang berarti dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik menafsirkan interaksi bersilangan (disordinal), validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di tafsiran interaksi yang berarti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menafsirkan interaksi bersilangan (disordinal): (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.4: Rekomendasi terbaik berubah sepenuhnya bergantung pada kondisi faktor pendamping yang dipilih. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Uraian menafsirkan interaksi bersilangan (disordinal) memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Konsep menafsirkan interaksi bersilangan (disordinal) memperkuat materi Bab 8 dan langsung dipakai sebagai pijakan pengerjaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menafsirkan interaksi bersilangan (disordinal): mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>E. Komunikasi hasil interaksi kepada pemangku kebijakan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan komunikasi hasil interaksi kepada pemangku kebijakan dalam konteks tafsiran interaksi yang berarti secara sahih (unit 9.5).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip komunikasi hasil interaksi kepada pemangku kebijakan pada tafsiran interaksi yang berarti dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis komunikasi hasil interaksi kepada pemangku kebijakan menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada tafsiran interaksi yang berarti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca komunikasi hasil interaksi kepada pemangku kebijakan: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan tafsiran interaksi yang berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.5: Tampilkan grafik garis rata-rata sel bersama tabel perbandingan sehingga pesan sinergi mudah dipahami. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan komunikasi hasil interaksi kepada pemangku kebijakan tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Temuan komunikasi hasil interaksi kepada pemangku kebijakan memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik komunikasi hasil interaksi kepada pemangku kebijakan, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tindak lanjut pada interaksi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan analisis efek sederhana (simple effects) dan perbandingan sel saat interaksi signifikan.</p>

  <details>
  <summary><h3>A. Pengertian uji efek sederhana pada tiap taraf</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis pengertian uji efek sederhana pada tiap taraf dalam konteks tindak lanjut pada interaksi secara sahih (unit 10.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip pengertian uji efek sederhana pada tiap taraf pada tindak lanjut pada interaksi dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pengertian uji efek sederhana pada tiap taraf dalam tindak lanjut pada interaksi membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Box et al., 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung pengertian uji efek sederhana pada tiap taraf: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai tindak lanjut pada interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.1: Hitung efek waktu terpisah di suhu rendah (80−72 = +8) dan di suhu tinggi (96−76 = +20). (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Fokus pengertian uji efek sederhana pada tiap taraf terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Temuan pengertian uji efek sederhana pada tiap taraf memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik pengertian uji efek sederhana pada tiap taraf, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan kombinasi sel terbaik terhadap lain</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan membandingkan kombinasi sel terbaik terhadap lain dalam konteks tindak lanjut pada interaksi secara sahih (unit 10.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip membandingkan kombinasi sel terbaik terhadap lain pada tindak lanjut pada interaksi dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis membandingkan kombinasi sel terbaik terhadap lain menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada tindak lanjut pada interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang membandingkan kombinasi sel terbaik terhadap lain: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam tindak lanjut pada interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.2: Kombinasi (suhu tinggi, waktu lama) mencapai rata-rata 96, unggul 16 poin dari (suhu rendah, waktu lama). (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat membandingkan kombinasi sel terbaik terhadap lain dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Konsep membandingkan kombinasi sel terbaik terhadap lain memperkuat materi Bab 9 dan langsung dipakai sebagai pijakan pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam membandingkan kombinasi sel terbaik terhadap lain, tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

  <details>
  <summary><h3>C. Mengontrol laju galat keluarga dengan uji Tukey</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mengontrol laju galat keluarga dengan uji tukey dalam konteks tindak lanjut pada interaksi secara sahih (unit 10.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip mengontrol laju galat keluarga dengan uji tukey pada tindak lanjut pada interaksi dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja mengontrol laju galat keluarga dengan uji tukey menekankan pemisahan efek marjinal dan efek sederhana dalam konteks tindak lanjut pada interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat mengontrol laju galat keluarga dengan uji tukey: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada tindak lanjut pada interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.3: Saat membandingkan seluruh pasangan sel, pakai penyesuaian Tukey HSD agar peluang salah tolak tidak membengkak. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian mengontrol laju galat keluarga dengan uji tukey memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan mengontrol laju galat keluarga dengan uji tukey menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada mengontrol laju galat keluarga dengan uji tukey: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>D. Tindak lanjut ketika interaksi tidak signifikan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir tindak lanjut ketika interaksi tidak signifikan dalam konteks tindak lanjut pada interaksi secara sahih (unit 10.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip tindak lanjut ketika interaksi tidak signifikan pada tindak lanjut pada interaksi dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja tindak lanjut ketika interaksi tidak signifikan menekankan pemisahan efek marjinal dan efek sederhana dalam konteks tindak lanjut pada interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca tindak lanjut ketika interaksi tidak signifikan: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan tindak lanjut pada interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.4: Jika H₀ interaksi gagal ditolak, kembali uji dan laporkan perbandingan efek utama A serta B secara langsung. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Kajian tindak lanjut ketika interaksi tidak signifikan mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Temuan tindak lanjut ketika interaksi tidak signifikan memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik tindak lanjut ketika interaksi tidak signifikan, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>E. Menyederhanakan model ke aditif jika pantas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung menyederhanakan model ke aditif jika pantas dalam konteks tindak lanjut pada interaksi secara sahih (unit 10.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menyederhanakan model ke aditif jika pantas pada tindak lanjut pada interaksi dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menyederhanakan model ke aditif jika pantas mengacu pada model efek tetap dua faktor seimbang di ruang bahasan tindak lanjut pada interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menyederhanakan model ke aditif jika pantas: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat tindak lanjut pada interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.5: Penggabungan SSAB ke galat hanya dipertimbangkan hati-hati bila bukti teoretis dan p-value sangat tinggi mendukung. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyederhanakan model ke aditif jika pantas mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Konsep menyederhanakan model ke aditif jika pantas memperkuat materi Bab 9 dan langsung dipakai sebagai pijakan pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di menyederhanakan model ke aditif jika pantas.</p>
  </details>

  <details>
  <summary><h3>F. Menentukan rekomendasi setelan optimal kombinasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis menentukan rekomendasi setelan optimal kombinasi dalam konteks tindak lanjut pada interaksi secara sahih (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip menentukan rekomendasi setelan optimal kombinasi pada tindak lanjut pada interaksi dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menentukan rekomendasi setelan optimal kombinasi menekankan pemisahan efek marjinal dan efek sederhana dalam konteks tindak lanjut pada interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menentukan rekomendasi setelan optimal kombinasi: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.6: Pilih sel dengan rata-rata tertinggi sambil mempertimbangkan biaya energi waktu lama dan suhu tinggi. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik menentukan rekomendasi setelan optimal kombinasi menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Konsep menentukan rekomendasi setelan optimal kombinasi memperkuat materi Bab 9 dan langsung dipakai sebagai pijakan pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di menentukan rekomendasi setelan optimal kombinasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel efek dan interaksi</h2></summary>
<p><strong>Catatan:</strong> Merancang tabel kontras tanda (+/−) untuk menghitung efek utama dan interaksi secara sistematis.</p>

  <details>
  <summary><h3>A. Matriks tanda (+1/−1) rancangan 2²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks tanda (+1/−1) rancangan 2² dalam konteks tabel efek dan interaksi secara sahih (unit 11.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip matriks tanda (+1/−1) rancangan 2² pada tabel efek dan interaksi dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi matriks tanda (+1/−1) rancangan 2² mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada tabel efek dan interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang matriks tanda (+1/−1) rancangan 2²: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam tabel efek dan interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.1: Tulis empat baris sel (−,−), (+,−), (−,+), (+,+) lengkap dengan kolom perkalian interaksi AB. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik matriks tanda (+1/−1) rancangan 2² menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Alur analisis matriks tanda (+1/−1) rancangan 2² melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di matriks tanda (+1/−1) rancangan 2² adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung efek dari kombinasi linear rata-rata sel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menghitung efek dari kombinasi linear rata-rata sel dalam konteks tabel efek dan interaksi secara sahih (unit 11.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip menghitung efek dari kombinasi linear rata-rata sel pada tabel efek dan interaksi dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menghitung efek dari kombinasi linear rata-rata sel mengacu pada model efek tetap dua faktor seimbang di ruang bahasan tabel efek dan interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung menghitung efek dari kombinasi linear rata-rata sel: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai tabel efek dan interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.2: Dengan vektor rata-rata [72, 76, 80, 96], efek A = 10.0, efek B = 14.0, dan efek AB = 6.0. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik menghitung efek dari kombinasi linear rata-rata sel menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Temuan menghitung efek dari kombinasi linear rata-rata sel memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menghitung efek dari kombinasi linear rata-rata sel: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>C. Membaca setengah efek vs efek penuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung membaca setengah efek vs efek penuh dalam konteks tabel efek dan interaksi secara sahih (unit 11.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip membaca setengah efek vs efek penuh pada tabel efek dan interaksi dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis membaca setengah efek vs efek penuh menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada tabel efek dan interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja membaca setengah efek vs efek penuh: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.3: Literatur Montgomery mendefinisikan efek penuh (selisih rata-rata taraf + dan −), sedangkan parameter model α₁ bernilai setengahnya. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Kajian membaca setengah efek vs efek penuh mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Konsep membaca setengah efek vs efek penuh memperkuat materi Bab 10 dan langsung dipakai sebagai pijakan pengerjaan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik membaca setengah efek vs efek penuh, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>D. Menautkan langsung kuadrat efek dengan SS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menautkan langsung kuadrat efek dengan ss dalam konteks tabel efek dan interaksi secara sahih (unit 11.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip menautkan langsung kuadrat efek dengan ss pada tabel efek dan interaksi dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi menautkan langsung kuadrat efek dengan ss dalam tabel efek dan interaksi membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Kutner et al., 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang menautkan langsung kuadrat efek dengan ss: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam tabel efek dan interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.4: Pada 2² dengan n ulangan, berlaku SS = (n × Efek²); cek AB: 3 × (6)² = 108 tepat. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat menautkan langsung kuadrat efek dengan ss dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Temuan menautkan langsung kuadrat efek dengan ss memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menautkan langsung kuadrat efek dengan ss: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>E. Audit keortogonalan kolom tabel tanda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji audit keortogonalan kolom tabel tanda dalam konteks tabel efek dan interaksi secara sahih (unit 11.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip audit keortogonalan kolom tabel tanda pada tabel efek dan interaksi dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis audit keortogonalan kolom tabel tanda menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada tabel efek dan interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca audit keortogonalan kolom tabel tanda: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan tabel efek dan interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.5: Hasil kali titik sebarang dua kolom tanda berbeda selalu bernilai nol sehingga efek terukur saling bebas. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian audit keortogonalan kolom tabel tanda memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Konsep audit keortogonalan kolom tabel tanda memperkuat materi Bab 10 dan langsung dipakai sebagai pijakan pengerjaan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di audit keortogonalan kolom tabel tanda adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum faktorial</h2></summary>
<p><strong>Catatan:</strong> Membedah lima kekeliruan tersering saat merancang, menghitung, dan menafsirkan ANOVA dua faktor.</p>

  <details>
  <summary><h3>A. Menafsirkan efek utama sambil mengabaikan interaksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan menafsirkan efek utama sambil mengabaikan interaksi dalam konteks kesalahan umum faktorial secara sahih (unit 12.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menafsirkan efek utama sambil mengabaikan interaksi pada kesalahan umum faktorial dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menafsirkan efek utama sambil mengabaikan interaksi mengacu pada model efek tetap dua faktor seimbang di ruang bahasan kesalahan umum faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menafsirkan efek utama sambil mengabaikan interaksi: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.1: Menyebut suhu tinggi selalu naik +10 unit menyesatkan ketika pada waktu lama kenaikannya sebenarnya +16 unit. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian menafsirkan efek utama sambil mengabaikan interaksi memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menafsirkan efek utama sambil mengabaikan interaksi mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik menafsirkan efek utama sambil mengabaikan interaksi, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>B. Menjalankan faktorial 2×2 tanpa replikasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan menjalankan faktorial 2×2 tanpa replikasi dalam konteks kesalahan umum faktorial secara sahih (unit 12.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menjalankan faktorial 2×2 tanpa replikasi pada kesalahan umum faktorial dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi menjalankan faktorial 2×2 tanpa replikasi mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada kesalahan umum faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca menjalankan faktorial 2×2 tanpa replikasi: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan kesalahan umum faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.2: Tanpa ulangan sel (n = 1), tak ada estimasi MSE murni untuk menguji signifikansi efek. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat menjalankan faktorial 2×2 tanpa replikasi dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Konsep menjalankan faktorial 2×2 tanpa replikasi memperkuat materi Bab 11 dan langsung dipakai sebagai pijakan pengerjaan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di menjalankan faktorial 2×2 tanpa replikasi.</p>
  </details>

  <details>
  <summary><h3>C. Memakai rumus jumlah kuadrat seimbang pada data takseimbang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan memakai rumus jumlah kuadrat seimbang pada data takseimbang dalam konteks kesalahan umum faktorial secara sahih (unit 12.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip memakai rumus jumlah kuadrat seimbang pada data takseimbang pada kesalahan umum faktorial dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik memakai rumus jumlah kuadrat seimbang pada data takseimbang, validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di kesalahan umum faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja memakai rumus jumlah kuadrat seimbang pada data takseimbang: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.3: Bila ukuran sel n_ij berbeda, SS standar tidak lagi ortogonal dan butuh metode regresi (Tipe III). (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Fokus memakai rumus jumlah kuadrat seimbang pada data takseimbang terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Temuan memakai rumus jumlah kuadrat seimbang pada data takseimbang memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di memakai rumus jumlah kuadrat seimbang pada data takseimbang adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Lupa memverifikasi asumsi kesamaan varians sel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis lupa memverifikasi asumsi kesamaan varians sel dalam konteks kesalahan umum faktorial secara sahih (unit 12.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip lupa memverifikasi asumsi kesamaan varians sel pada kesalahan umum faktorial dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja lupa memverifikasi asumsi kesamaan varians sel menekankan pemisahan efek marjinal dan efek sederhana dalam konteks kesalahan umum faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat lupa memverifikasi asumsi kesamaan varians sel: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada kesalahan umum faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.4: Sel bervarians jauh lebih besar dapat memicu rasio F palsu; periksa residual vs nilai prediksi. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat lupa memverifikasi asumsi kesamaan varians sel dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Konsep lupa memverifikasi asumsi kesamaan varians sel memperkuat materi Bab 11 dan langsung dipakai sebagai pijakan pengerjaan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik lupa memverifikasi asumsi kesamaan varians sel, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>E. Menyamakan interaksi statistik kecil dengan ketiadaan sinergi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan menyamakan interaksi statistik kecil dengan ketiadaan sinergi dalam konteks kesalahan umum faktorial secara sahih (unit 12.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menyamakan interaksi statistik kecil dengan ketiadaan sinergi pada kesalahan umum faktorial dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis menyamakan interaksi statistik kecil dengan ketiadaan sinergi menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada kesalahan umum faktorial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca menyamakan interaksi statistik kecil dengan ketiadaan sinergi: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan kesalahan umum faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.5: Uji berdaya rendah (n terlalu kecil) sering gagal mendeteksi interaksi penting secara praktis. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyamakan interaksi statistik kecil dengan ketiadaan sinergi tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menyamakan interaksi statistik kecil dengan ketiadaan sinergi menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menyamakan interaksi statistik kecil dengan ketiadaan sinergi: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan dua kali dua</h2></summary>
<p><strong>Catatan:</strong> Paket soal berhitung penuh untuk rancangan faktorial 2² dengan tiga ulangan per sel.</p>

  <details>
  <summary><h3>A. Soal menghitung rata-rata sel dan marjinal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan soal menghitung rata-rata sel dan marjinal dalam konteks latihan dua kali dua secara sahih (unit 13.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip soal menghitung rata-rata sel dan marjinal pada latihan dua kali dua dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja soal menghitung rata-rata sel dan marjinal menekankan pemisahan efek marjinal dan efek sederhana dalam konteks latihan dua kali dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja soal menghitung rata-rata sel dan marjinal: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.1: Untuk sel [72, 76, 80, 96], verifikasi grand mean 81,0 serta marjinal A [76, 86] dan B [74, 88]. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan soal menghitung rata-rata sel dan marjinal tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Alur analisis soal menghitung rata-rata sel dan marjinal melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada soal menghitung rata-rata sel dan marjinal: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>B. Soal menghitung efek utama dan interaksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan soal menghitung efek utama dan interaksi dalam konteks latihan dua kali dua secara sahih (unit 13.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip soal menghitung efek utama dan interaksi pada latihan dua kali dua dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis soal menghitung efek utama dan interaksi menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada latihan dua kali dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur soal menghitung efek utama dan interaksi: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat latihan dua kali dua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.2: Hitung efek penuh A = 10, B = 14, dan interaksi AB = 6 memakai tabel tanda (+/−). (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Kajian soal menghitung efek utama dan interaksi mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Pemahaman soal menghitung efek utama dan interaksi mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di soal menghitung efek utama dan interaksi.</p>
  </details>

  <details>
  <summary><h3>C. Soal melengkapi SS, df, dan MS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan soal melengkapi ss, df, dan ms dalam konteks latihan dua kali dua secara sahih (unit 13.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip soal melengkapi ss, df, dan ms pada latihan dua kali dua dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik soal melengkapi ss, df, dan ms, validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di latihan dua kali dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja soal melengkapi ss, df, dan ms: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.3: Lengkapi SSA=300, SSB=588, SSAB=108, SSE=32 dengan df [1, 1, 1, 8]. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Fokus soal melengkapi ss, df, dan ms terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Konsep soal melengkapi ss, df, dan ms memperkuat materi Bab 12 dan langsung dipakai sebagai pijakan pengerjaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik soal melengkapi ss, df, dan ms, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>D. Soal uji F dan putusan pada α = 0,05</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis soal uji f dan putusan pada α = 0,05 dalam konteks latihan dua kali dua secara sahih (unit 13.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip soal uji f dan putusan pada α = 0,05 pada latihan dua kali dua dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis soal uji f dan putusan pada α = 0,05 menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada latihan dua kali dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja soal uji f dan putusan pada α = 0,05: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.4: Bandingkan F_A=75, F_B=147, F_AB=27 terhadap F_kritis=5,32 lalu tarik kesimpulan. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat soal uji f dan putusan pada α = 0,05 dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Konsep soal uji f dan putusan pada α = 0,05 memperkuat materi Bab 12 dan langsung dipakai sebagai pijakan pengerjaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di soal uji f dan putusan pada α = 0,05 adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Soal menggambar dan membaca grafik interaksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan soal menggambar dan membaca grafik interaksi dalam konteks latihan dua kali dua secara sahih (unit 13.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip soal menggambar dan membaca grafik interaksi pada latihan dua kali dua dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis soal menggambar dan membaca grafik interaksi menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada latihan dua kali dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat soal menggambar dan membaca grafik interaksi: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada latihan dua kali dua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.5: Sketsa dua garis dari 72→80 dan 76→96 lalu identifikasi tipe interaksi divergen. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik soal menggambar dan membaca grafik interaksi menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Pemahaman soal menggambar dan membaca grafik interaksi mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada soal menggambar dan membaca grafik interaksi: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>F. Rubrik pemeriksaan keseimbangan dan tafsir sel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis rubrik pemeriksaan keseimbangan dan tafsir sel dalam konteks latihan dua kali dua secara sahih (unit 13.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip rubrik pemeriksaan keseimbangan dan tafsir sel pada latihan dua kali dua dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis rubrik pemeriksaan keseimbangan dan tafsir sel menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada latihan dua kali dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung rubrik pemeriksaan keseimbangan dan tafsir sel: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai latihan dua kali dua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.6: Pastikan jumlah SS tepat 1.028 dan tafsir menyertakan efek sederhana per taraf. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Kajian rubrik pemeriksaan keseimbangan dan tafsir sel mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Temuan rubrik pemeriksaan keseimbangan dan tafsir sel memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di rubrik pemeriksaan keseimbangan dan tafsir sel adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan dua kali tiga</h2></summary>
<p><strong>Catatan:</strong> Latihan memperluas rumus df, SS, dan pembacaan interaksi pada rancangan 2×3.</p>

  <details>
  <summary><h3>A. Menentukan df pada rancangan 2×3 (n = 4)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menentukan df pada rancangan 2×3 (n = 4) dalam konteks latihan dua kali tiga secara sahih (unit 14.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip menentukan df pada rancangan 2×3 (n = 4) pada latihan dua kali tiga dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik menentukan df pada rancangan 2×3 (n = 4), validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di latihan dua kali tiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat menentukan df pada rancangan 2×3 (n = 4): padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada latihan dua kali tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.1: Dengan a=2, b=3, n=4 (N=24): df_A=1, df_B=2, df_AB=2, df_E=18, dan df_T=23. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Kajian menentukan df pada rancangan 2×3 (n = 4) mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Konsep menentukan df pada rancangan 2×3 (n = 4) memperkuat materi Bab 13 dan langsung dipakai sebagai pijakan pengerjaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di menentukan df pada rancangan 2×3 (n = 4) adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Mengidentifikasi perbedaan interaksi 2 df</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mengidentifikasi perbedaan interaksi 2 df dalam konteks latihan dua kali tiga secara sahih (unit 14.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip mengidentifikasi perbedaan interaksi 2 df pada latihan dua kali tiga dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi mengidentifikasi perbedaan interaksi 2 df mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada latihan dua kali tiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung mengidentifikasi perbedaan interaksi 2 df: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai latihan dua kali tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.2: Interaksi 2 df berarti pola selisih antar dua taraf A diuji di tiga titik taraf B sekaligus. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian mengidentifikasi perbedaan interaksi 2 df memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mengidentifikasi perbedaan interaksi 2 df mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di mengidentifikasi perbedaan interaksi 2 df adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Latihan perbandingan berpasangan efek sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji latihan perbandingan berpasangan efek sederhana dalam konteks latihan dua kali tiga secara sahih (unit 14.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip latihan perbandingan berpasangan efek sederhana pada latihan dua kali tiga dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis latihan perbandingan berpasangan efek sederhana menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada latihan dua kali tiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca latihan perbandingan berpasangan efek sederhana: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan latihan dua kali tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.3: Bila F_AB signifikan pada α=0,05, uji selisih taraf A terpisah pada B₁, B₂, dan B₃. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Fokus latihan perbandingan berpasangan efek sederhana terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Konsep latihan perbandingan berpasangan efek sederhana memperkuat materi Bab 13 dan langsung dipakai sebagai pijakan pengerjaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam latihan perbandingan berpasangan efek sederhana, tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

  <details>
  <summary><h3>D. Latihan membaca grafik tiga titik taraf B</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan latihan membaca grafik tiga titik taraf b dalam konteks latihan dua kali tiga secara sahih (unit 14.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip latihan membaca grafik tiga titik taraf b pada latihan dua kali tiga dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja latihan membaca grafik tiga titik taraf b menekankan pemisahan efek marjinal dan efek sederhana dalam konteks latihan dua kali tiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang latihan membaca grafik tiga titik taraf b: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam latihan dua kali tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.4: Kenali kemungkinan garis sejajar di B₁–B₂ tetapi menyilang tajam pada titik B₃. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat latihan membaca grafik tiga titik taraf b dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Pemahaman latihan membaca grafik tiga titik taraf b mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di latihan membaca grafik tiga titik taraf b.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik konsistensi pembagi n dan b×n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji rubrik konsistensi pembagi n dan b×n dalam konteks latihan dua kali tiga secara sahih (unit 14.5).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip rubrik konsistensi pembagi n dan b×n pada latihan dua kali tiga dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi rubrik konsistensi pembagi n dan b×n dalam latihan dua kali tiga membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Montgomery, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung rubrik konsistensi pembagi n dan b×n: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai latihan dua kali tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.5: Pastikan rata-rata marjinal A dibagi 3×4=12 pengamatan sedangkan B dibagi 2×4=8 pengamatan. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Uraian rubrik konsistensi pembagi n dan b×n memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan rubrik konsistensi pembagi n dan b×n menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada rubrik konsistensi pembagi n dan b×n: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita dua jenis pupuk dan dua varietas</h2></summary>
<p><strong>Catatan:</strong> Studi kasus pertanian untuk membandingkan kinerja sinergi pupuk dan varietas tanaman.</p>

  <details>
  <summary><h3>A. Deskripsi data hasil panen (ton/ha)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan deskripsi data hasil panen (ton/ha) dalam konteks soal cerita dua jenis pupuk dan dua varietas secara sahih (unit 15.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip deskripsi data hasil panen (ton/ha) pada soal cerita dua jenis pupuk dan dua varietas dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi deskripsi data hasil panen (ton/ha) mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur deskripsi data hasil panen (ton/ha): susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.1: Rata-rata sel: (P1,V1)=4,0; (P1,V2)=5,0; (P2,V1)=4,2; (P2,V2)=6,8 ton/ha. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat deskripsi data hasil panen (ton/ha) dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Temuan deskripsi data hasil panen (ton/ha) memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di deskripsi data hasil panen (ton/ha) adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung efek utama pupuk dan varietas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan menghitung efek utama pupuk dan varietas dalam konteks soal cerita dua jenis pupuk dan dua varietas secara sahih (unit 15.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menghitung efek utama pupuk dan varietas pada soal cerita dua jenis pupuk dan dua varietas dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menghitung efek utama pupuk dan varietas menekankan pemisahan efek marjinal dan efek sederhana dalam konteks soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat menghitung efek utama pupuk dan varietas: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.2: Diperoleh efek utama pupuk = +1.00 ton/ha dan varietas = +1.80 ton/ha. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Fokus menghitung efek utama pupuk dan varietas terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menghitung efek utama pupuk dan varietas mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik menghitung efek utama pupuk dan varietas, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung dan menafsirkan efek interaksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan menghitung dan menafsirkan efek interaksi dalam konteks soal cerita dua jenis pupuk dan dua varietas secara sahih (unit 15.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip menghitung dan menafsirkan efek interaksi pada soal cerita dua jenis pupuk dan dua varietas dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menghitung dan menafsirkan efek interaksi mengacu pada model efek tetap dua faktor seimbang di ruang bahasan soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca menghitung dan menafsirkan efek interaksi: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.3: Efek interaksi AB = +0.80 ton/ha menunjukkan varietas V2 merespons pupuk P2 jauh lebih kuat. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Kajian menghitung dan menafsirkan efek interaksi mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menghitung dan menafsirkan efek interaksi menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menghitung dan menafsirkan efek interaksi: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan kenaikan pada masing-masing varietas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi membandingkan kenaikan pada masing-masing varietas dalam konteks soal cerita dua jenis pupuk dan dua varietas secara sahih (unit 15.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip membandingkan kenaikan pada masing-masing varietas pada soal cerita dua jenis pupuk dan dua varietas dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis membandingkan kenaikan pada masing-masing varietas menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja membandingkan kenaikan pada masing-masing varietas: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.4: Pupuk P2 hanya menambah +0,2 ton/ha pada V1 tetapi melonjak +1,8 ton/ha pada V2. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik membandingkan kenaikan pada masing-masing varietas menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Konsep membandingkan kenaikan pada masing-masing varietas memperkuat materi Bab 14 dan langsung dipakai sebagai pijakan pengerjaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik membandingkan kenaikan pada masing-masing varietas, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>E. Rekomendasi tanam berbasis sinergi dan biaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rekomendasi tanam berbasis sinergi dan biaya dalam konteks soal cerita dua jenis pupuk dan dua varietas secara sahih (unit 15.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip rekomendasi tanam berbasis sinergi dan biaya pada soal cerita dua jenis pupuk dan dua varietas dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi rekomendasi tanam berbasis sinergi dan biaya mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung rekomendasi tanam berbasis sinergi dan biaya: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai soal cerita dua jenis pupuk dan dua varietas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.5: Jangan buang anggaran pupuk P2 pada varietas V1; pasangkan P2 khusus untuk varietas V2. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Fokus rekomendasi tanam berbasis sinergi dan biaya terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan rekomendasi tanam berbasis sinergi dan biaya menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Pada praktik rekomendasi tanam berbasis sinergi dan biaya, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir efek interaksi</h2></summary>
<p><strong>Catatan:</strong> Teknik cepat menaksir besaran efek interaksi dan selang kepercayaannya.</p>

  <details>
  <summary><h3>A. Rumus selang kepercayaan efek interaksi 2²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan rumus selang kepercayaan efek interaksi 2² dalam konteks menaksir efek interaksi secara sahih (unit 16.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip rumus selang kepercayaan efek interaksi 2² pada menaksir efek interaksi dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis rumus selang kepercayaan efek interaksi 2² menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada menaksir efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung rumus selang kepercayaan efek interaksi 2²: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai menaksir efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.1: Galat baku efek ialah SE = √(4 MSE / N); untuk MSE=4 dan N=12 didapat SE = √(16/12) ≈ 1,155. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat rumus selang kepercayaan efek interaksi 2² dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Pemahaman rumus selang kepercayaan efek interaksi 2² mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik rumus selang kepercayaan efek interaksi 2², lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan selang 95% bagi efek AB</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menentukan selang 95% bagi efek ab dalam konteks menaksir efek interaksi secara sahih (unit 16.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menentukan selang 95% bagi efek ab pada menaksir efek interaksi dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi menentukan selang 95% bagi efek ab mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada menaksir efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menentukan selang 95% bagi efek ab: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat menaksir efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.2: Dengan t(0,025; 8) = 2,306, margin galat ≈ 2,66 sehingga efek AB = 6,0 berada di [3,34; 8,66]. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Uraian menentukan selang 95% bagi efek ab memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Temuan menentukan selang 95% bagi efek ab memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menentukan selang 95% bagi efek ab: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>C. Arti selang yang tidak memuat angka nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan arti selang yang tidak memuat angka nol dalam konteks menaksir efek interaksi secara sahih (unit 16.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip arti selang yang tidak memuat angka nol pada menaksir efek interaksi dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik arti selang yang tidak memuat angka nol, validitas inferensi menuntut replikasi bebas serta kesamaan varians antar sel di menaksir efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung arti selang yang tidak memuat angka nol: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai menaksir efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.3: Selang [3,34; 8,66] seluruhnya positif mengonfirmasi interaksi sinergis signifikan pada α = 0,05. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik arti selang yang tidak memuat angka nol menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Pemahaman arti selang yang tidak memuat angka nol mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam arti selang yang tidak memuat angka nol, tanpa ulangan sel (n = 1) tidak ada MSE murni untuk menguji signifikansi.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir kebutuhan jumlah ulangan minimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menaksir kebutuhan jumlah ulangan minimum dalam konteks menaksir efek interaksi secara sahih (unit 16.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menaksir kebutuhan jumlah ulangan minimum pada menaksir efek interaksi dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi menaksir kebutuhan jumlah ulangan minimum dalam menaksir efek interaksi membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Montgomery, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa cepat menaksir kebutuhan jumlah ulangan minimum: padankan tanda positif/negatif matriks kontras dengan selisih rata-rata sel pada menaksir efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.4: Memperbesar ulangan dari n=3 ke n=12 memotong setengah galat baku estimasi efek. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengacakan dan pengendalian lingkungan percobaan di balik menaksir kebutuhan jumlah ulangan minimum menjadi milik Buku 24.</p>
  <h4>Keterkaitan</h4><p>Temuan menaksir kebutuhan jumlah ulangan minimum memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada menaksir kebutuhan jumlah ulangan minimum: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>E. Uji kewajaran ukuran efek terhadap variasi galat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis uji kewajaran ukuran efek terhadap variasi galat dalam konteks menaksir efek interaksi secara sahih (unit 16.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip uji kewajaran ukuran efek terhadap variasi galat pada menaksir efek interaksi dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal uji kewajaran ukuran efek terhadap variasi galat mengacu pada model efek tetap dua faktor seimbang di ruang bahasan menaksir efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji kewajaran ukuran efek terhadap variasi galat: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat menaksir efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.5: Efek interaksi 6,0 setara tiga kali simpangan baku galat (√4 = 2,0), tergolong sangat besar. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat uji kewajaran ukuran efek terhadap variasi galat dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Hasil pada uji kewajaran ukuran efek terhadap variasi galat membantu membedah kesalahan umum faktorial (Bab 12) serta soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di uji kewajaran ukuran efek terhadap variasi galat.</p>
  </details>

  <details>
  <summary><h3>F. Format ringkas pelaporan taksiran efek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir format ringkas pelaporan taksiran efek dalam konteks menaksir efek interaksi secara sahih (unit 16.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip format ringkas pelaporan taksiran efek pada menaksir efek interaksi dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja format ringkas pelaporan taksiran efek menekankan pemisahan efek marjinal dan efek sederhana dalam konteks menaksir efek interaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca format ringkas pelaporan taksiran efek: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan menaksir efek interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.6: Laporkan estimasi titik beserta batas bawah-atas selang kepercayaan 95% dan satuan asli. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat format ringkas pelaporan taksiran efek dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Pemahaman format ringkas pelaporan taksiran efek mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada format ringkas pelaporan taksiran efek: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Faktorial dan keputusan budidaya</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan tabel ANOVA faktorial menjadi keputusan operasional berbiaya efisien.</p>

  <details>
  <summary><h3>A. Menimbang keuntungan ekstra vs tambahan biaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menimbang keuntungan ekstra vs tambahan biaya dalam konteks faktorial dan keputusan budidaya secara sahih (unit 17.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip menimbang keuntungan ekstra vs tambahan biaya pada faktorial dan keputusan budidaya dengan angka terverifikasi (Moore et al., 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menimbang keuntungan ekstra vs tambahan biaya menekankan pemisahan efek marjinal dan efek sederhana dalam konteks faktorial dan keputusan budidaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baca menimbang keuntungan ekstra vs tambahan biaya: bandingkan F hitung terhadap nilai F kritis pada α = 0,05 sebelum menarik putusan faktorial dan keputusan budidaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.1: Kenaikan +1,8 ton/ha dari pupuk P2 pada V2 menguntungkan bila nilainya melebihi selisih harga pupuk. (Moore et al., 2021).</p>
  <h4>Batas Cakupan</h4><p>Fokus menimbang keuntungan ekstra vs tambahan biaya terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menimbang keuntungan ekstra vs tambahan biaya menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Pada praktik menimbang keuntungan ekstra vs tambahan biaya, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>B. Strategi menghindari kombinasi sinergi negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis strategi menghindari kombinasi sinergi negatif dalam konteks faktorial dan keputusan budidaya secara sahih (unit 17.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip strategi menghindari kombinasi sinergi negatif pada faktorial dan keputusan budidaya dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal strategi menghindari kombinasi sinergi negatif mengacu pada model efek tetap dua faktor seimbang di ruang bahasan faktorial dan keputusan budidaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja strategi menghindari kombinasi sinergi negatif: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.2: Data faktorial mencegah pemakaian pasangan perlakuan yang saling melemahkan performa. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Fokus strategi menghindari kombinasi sinergi negatif terbatas pada model efek tetap dua faktor seimbang; rancangan acak dan campuran berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Alur analisis strategi menghindari kombinasi sinergi negatif melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik strategi menghindari kombinasi sinergi negatif, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>C. Menetapkan standar operasi terpisah per kondisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan menetapkan standar operasi terpisah per kondisi dalam konteks faktorial dan keputusan budidaya secara sahih (unit 17.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menetapkan standar operasi terpisah per kondisi pada faktorial dan keputusan budidaya dengan angka terverifikasi (Montgomery, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menetapkan standar operasi terpisah per kondisi mengacu pada model efek tetap dua faktor seimbang di ruang bahasan faktorial dan keputusan budidaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung menetapkan standar operasi terpisah per kondisi: periksa interaksi AB lebih dulu, lalu hitung SS, df, MS, dan rasio F sesuai faktorial dan keputusan budidaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.3: Jika interaksi bersilang nyata, buat panduan rekomendasi khusus untuk tiap jenis lahan atau varietas. (Montgomery, 2020).</p>
  <h4>Batas Cakupan</h4><p>Uraian menetapkan standar operasi terpisah per kondisi memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Temuan menetapkan standar operasi terpisah per kondisi memperjelas hubungan antara efek interaksi dan selang kepercayaan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa membandingkan nilai efek sederhana dengan biaya operasional sebelum menentukan pilihan terbaik di menetapkan standar operasi terpisah per kondisi.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi risiko variabilitas antar ulangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan evaluasi risiko variabilitas antar ulangan dalam konteks faktorial dan keputusan budidaya secara sahih (unit 17.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip evaluasi risiko variabilitas antar ulangan pada faktorial dan keputusan budidaya dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal evaluasi risiko variabilitas antar ulangan mengacu pada model efek tetap dua faktor seimbang di ruang bahasan faktorial dan keputusan budidaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi risiko variabilitas antar ulangan: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat faktorial dan keputusan budidaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.4: Selain rata-rata tertinggi, perhatikan apakah suatu kombinasi menghasilkan variasi panen terlalu lebar. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan evaluasi risiko variabilitas antar ulangan tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Alur analisis evaluasi risiko variabilitas antar ulangan melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada evaluasi risiko variabilitas antar ulangan: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

  <details>
  <summary><h3>E. Kapan melakukan eksperimen lanjutan di luar 2²</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir kapan melakukan eksperimen lanjutan di luar 2² dalam konteks faktorial dan keputusan budidaya secara sahih (unit 17.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip kapan melakukan eksperimen lanjutan di luar 2² pada faktorial dan keputusan budidaya dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja kapan melakukan eksperimen lanjutan di luar 2² menekankan pemisahan efek marjinal dan efek sederhana dalam konteks faktorial dan keputusan budidaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja kapan melakukan eksperimen lanjutan di luar 2²: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.5: Jika efek utama dan interaksi sangat kuat, perluas ke rancangan bertaraf lebih rapat untuk mencari titik puncak. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat kapan melakukan eksperimen lanjutan di luar 2² dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Pemahaman kapan melakukan eksperimen lanjutan di luar 2² mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kapan melakukan eksperimen lanjutan di luar 2²: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus dua suhu dan dua lama proses</h2></summary>
<p><strong>Catatan:</strong> Sintesis lengkap tabel ANOVA 2×2 untuk optimasi rendemen proses produksi.</p>

  <details>
  <summary><h3>A. Deskripsi data eksperimen rendemen (N = 12)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan deskripsi data eksperimen rendemen (n = 12) dalam konteks kajian kasus dua suhu dan dua lama proses secara sahih (unit 18.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip deskripsi data eksperimen rendemen (n = 12) pada kajian kasus dua suhu dan dua lama proses dengan angka terverifikasi (Walpole et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja deskripsi data eksperimen rendemen (n = 12) menekankan pemisahan efek marjinal dan efek sederhana dalam konteks kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang deskripsi data eksperimen rendemen (n = 12): pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.1: Suhu rendah [70,72,74] dan [78,80,82]; suhu tinggi [74,76,78] dan [94,96,98]. (Walpole et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Kajian deskripsi data eksperimen rendemen (n = 12) mengasumsikan sel memiliki ukuran ulangan sama (n_ij = n) agar dekomposisi tetap ortogonal.</p>
  <h4>Keterkaitan</h4><p>Pemahaman deskripsi data eksperimen rendemen (n = 12) mendukung pengambilan keputusan budidaya dan operasional di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik deskripsi data eksperimen rendemen (n = 12), lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>B. Ringkasan lengkap tabel ANOVA terhitung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan ringkasan lengkap tabel anova terhitung dalam konteks kajian kasus dua suhu dan dua lama proses secara sahih (unit 18.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip ringkasan lengkap tabel anova terhitung pada kajian kasus dua suhu dan dua lama proses dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis ringkasan lengkap tabel anova terhitung menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang ringkasan lengkap tabel anova terhitung: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.2: SSA=300, SSB=588, SSAB=108, SSE=32, SST=1028; F_AB=27.00 (p kurang dari 0,001). (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>ANOVA satu arah dasar sebagai prasyarat ringkasan lengkap tabel anova terhitung dirujuk kembali ke Buku 25 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Alur analisis ringkasan lengkap tabel anova terhitung melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di ringkasan lengkap tabel anova terhitung adalah memaksakan rumus ANOVA seimbang pada data dengan banyak ulangan sel berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi asumsi sisaan dan pola grafik profil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan evaluasi asumsi sisaan dan pola grafik profil dalam konteks kajian kasus dua suhu dan dua lama proses secara sahih (unit 18.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip evaluasi asumsi sisaan dan pola grafik profil pada kajian kasus dua suhu dan dua lama proses dengan angka terverifikasi (Kutner et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis evaluasi asumsi sisaan dan pola grafik profil menetapkan batas antara variasi akibat perlakuan, interaksi, dan galat acak pada kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja evaluasi asumsi sisaan dan pola grafik profil: (1) petakan taraf faktor, (2) gambar grafik profil, (3) evaluasi tabel ANOVA, (4) tafsirkan efek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.3: Simpangan dalam setiap sel seragam [−2, 0, +2] dan grafik memperlihatkan sinergi divergen tajam. (Kutner et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian evaluasi asumsi sisaan dan pola grafik profil memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Alur analisis evaluasi asumsi sisaan dan pola grafik profil melengkapi keseluruhan rumpun 06 mengenai perancangan eksperimen dasar.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik evaluasi asumsi sisaan dan pola grafik profil, lupa memeriksa homogenitas ragam antar sel dapat menghasilkan rasio F menyesatkan.</p>
  </details>

  <details>
  <summary><h3>D. Analisis efek sederhana per tingkat suhu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji analisis efek sederhana per tingkat suhu dalam konteks kajian kasus dua suhu dan dua lama proses secara sahih (unit 18.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip analisis efek sederhana per tingkat suhu pada kajian kasus dua suhu dan dua lama proses dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi analisis efek sederhana per tingkat suhu dalam kajian kasus dua suhu dan dua lama proses membedakan taraf faktor a dan b, jumlah ulangan n, serta rata-rata sel ȳ_ij secara konsisten (Box et al., 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis efek sederhana per tingkat suhu: susun tabel rata-rata sel, hitung rata-rata marjinal, dan verifikasi keseimbangan jumlah kuadrat kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.4: Di suhu rendah, waktu lama menaikkan +8 unit; di suhu tinggi, waktu lama menaikkan +20 unit. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Uraian analisis efek sederhana per tingkat suhu memprioritaskan intuisi grafik dan ketepatan perhitungan tangan transparan.</p>
  <h4>Keterkaitan</h4><p>Hasil pada analisis efek sederhana per tingkat suhu membantu membedah kesalahan umum faktorial (Bab 12) serta soal latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada analisis efek sederhana per tingkat suhu: mengira garis sedikit tidak sejajar di grafik otomatis membuktikan interaksi statistik.</p>
  </details>

  <details>
  <summary><h3>E. Rekomendasi teknis setelan proses optimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rekomendasi teknis setelan proses optimal dalam konteks kajian kasus dua suhu dan dua lama proses secara sahih (unit 18.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip rekomendasi teknis setelan proses optimal pada kajian kasus dua suhu dan dua lama proses dengan angka terverifikasi (Box et al., 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi rekomendasi teknis setelan proses optimal mengikuti konvensi dekomposisi jumlah kuadrat ANOVA standar pada kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang rekomendasi teknis setelan proses optimal: pastikan SSA + SSB + SSAB + SSE tepat sama dengan SST dalam kajian kasus dua suhu dan dua lama proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.5: Tetapkan suhu tinggi dengan waktu lama (rendemen rata-rata 96) sepanjang biaya energi masih layak secara ekonomis. (Box et al., 2005).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rekomendasi teknis setelan proses optimal tidak mencakup rancangan faktorial pecahan maupun metodologi permukaan respons.</p>
  <h4>Keterkaitan</h4><p>Keterampilan rekomendasi teknis setelan proses optimal menjadi bekal langsung bagi kasus pupuk-varietas (Bab 15) dan optimasi suhu-waktu (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada rekomendasi teknis setelan proses optimal: langsung menafsirkan efek utama ketika interaksi AB sangat signifikan.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Box, G. E. P., Hunter, J. S., &amp; Hunter, W. G. (2005). <em>Statistics for Experimenters: Design, Innovation, and Discovery</em> (Edisi ke-2). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Kutner, M. H., Nachtsheim, C. J., Neter, J., &amp; Li, W. (2005). <em>Applied Linear Statistical Models</em> (Edisi ke-5). Boston, MA: McGraw-Hill Irwin.</li>
<li>Montgomery, D. C. (2020). <em>Design and Analysis of Experiments</em> (Edisi ke-10). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). New York: W. H. Freeman.</li>
<li>Walpole, R. E., Myers, R. H., Myers, S. L., &amp; Ye, K. (2012). <em>Probability &amp; Statistics for Engineers &amp; Scientists</em> (Edisi ke-9). Boston, MA: Pearson.</li>
</ul>
