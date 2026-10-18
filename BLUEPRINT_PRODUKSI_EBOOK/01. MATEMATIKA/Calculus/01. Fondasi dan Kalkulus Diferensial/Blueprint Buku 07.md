# Buku 07 — Diferensiasi Implisit dan Fungsi Invers

**Catatan:** Batas: teknik diferensiasi lanjutan satu peubah (implisit, logaritmik, fungsi invers); aturan dasar menjadi milik Buku 04, hampiran dan teorema nilai rata-rata menjadi milik Buku 08.

# DAFTAR BAB BUKU 07

<details>
<summary><strong>Bab 1: Diferensiasi Implisit: Dasar Aturan dan Notasi dy/dx</strong></summary>

**Catatan:** Bab ini menetapkan cara menurunkan persamaan yang mengikat x dan y tanpa memisalkan y lebih dulu, beserta notasi turunan hasil implisit. Bab ini berangkat dari dasar diferensiasi implisit yang sudah diperkenalkan Buku 04 Bab 9 dan hanya memakainya tanpa mengulang aturan dasarnya, sehingga fokusnya pada notasi hasil implisit dan penerapan lanjutannya.

</details>

<details>
<summary><strong>Bab 2: Restriksi Domain, Syarat Kebalikan Fungsi, dan Pengantar Invers</strong></summary>

**Catatan:** Bab ini membahas restriksi domain yang muncul dari hasil eliminasi persamaan implisit serta syarat sebuah fungsi agar memiliki invers. Bab ini mengulang syarat kebalikan dan sifat cermin grafik terhadap garis y = x sebagai persiapan turunan invers.

</details>

<details>
<summary><strong>Bab 3: Garis Singgung Tegak dan Uji Garis Vertikal</strong></summary>

**Catatan:** Bab ini menangani garis singgung tegak pada titik reguler umum F = 0 dengan Fy = 0 dan Fx ≠ 0, membedakannya dari kegagalan uji garis vertikal, serta menandai kasus singular tempat Fx = Fy = 0 yang memerlukan analisis tersendiri.

</details>

<details>
<summary><strong>Bab 4: Turunan Orde Tinggi secara Implisit</strong></summary>

**Catatan:** Bab ini menghitung turunan kedua dan seterusnya dari persamaan implisit dengan tetap mengganti turunan orde sebelumnya yang sudah diketahui.

</details>

<details>
<summary><strong>Bab 5: Turunan Implisit pada Ekspresi Majemuk dan Campuran</strong></summary>

**Catatan:** Bab ini menerapkan aturan rantai, hasil kali, dan hasil bagi pada ekspresi yang mengikat dua peubah tanpa bentuk eksplisit.

</details>

<details>
<summary><strong>Bab 6: Titik Singular dan Geometri Kurva Implisit</strong></summary>

**Catatan:** Bab ini mengenali titik pada kurva implisit yang turunannya tidak ada atau tidak tunggal, beserta bentuk geometrinya seperti simpul dan puncak tajam (cusp).

</details>

<details>
<summary><strong>Bab 7: Audit Cabang Implisit: Titik Uji, Singularitas, dan Keluaran Baru</strong></summary>

**Catatan:** Bab ini mengaudit relasi implisit yang cabangnya tidak tunggal: memilih cabang dari titik uji, menandai singularitas, dan menyusun keluaran periksa yang tidak selesai pada contoh dasar, dengan dasar diferensiasi dan rumus invers diterima dari Buku 04 Bab 9 sampai Bab 10.

</details>

<details>
<summary><strong>Bab 8: Cabang Utama Invers Trigonometri dan Pemilihannya</strong></summary>

**Catatan:** Bab ini memilih cabang utama arcsin, arccos, dan arctan dengan logika pemisahan cabang yang sama seperti fungsi invers lain.

</details>

<details>
<summary><strong>Bab 9: Turunan Fungsi Invers melalui Aturan Rantai</strong></summary>

**Catatan:** Bab ini menurunkan rumus turunan invers umum dari persamaan f(g(x)) = x dan membuktikannya lewat aturan rantai. Pembuktian syarat invers serta analisis cabang yang tidak selesai pada contoh dasar Buku 04 Bab 10 digarap tuntas di sini, dengan batas: rumus invers dasar diterima dari sana.

</details>

<details>
<summary><strong>Bab 10: Turunan Invers Trigonometri Dasar</strong></summary>

**Catatan:** Bab ini mengembangkan turunan arcsin, arccos, dan arctan dari rumus invers umum beserta bentuk penyederhanaannya. Turunan invers trigonometri dibangun dari rumus invers umum yang sudah dibuktikan pada Bab 9, bukan dari pengantar Buku 04 Bab 10, sehingga batas perkenalan hitung tetap menjadi milik sana.

</details>

<details>
<summary><strong>Bab 11: Turunan arccot, arcsec, dan arccsc</strong></summary>

**Catatan:** Bab ini menghitung turunan arccot, arcsec, dan arccsc, membandingkan tanda hasilnya dengan kelompok dasar, serta menegaskan konvensi cabang dan pemakaian nilai mutlak pada turunan sekan invers.

</details>

<details>
<summary><strong>Bab 12: Komposisi Berlapis dengan Fungsi Invers</strong></summary>

**Catatan:** Bab ini menangani rantai komposisi yang memuat fungsi invers di tengah, termasuk penggabungan dengan aturan rantai biasa.

</details>

<details>
<summary><strong>Bab 13: Aplikasi Turunan Invers dalam Persamaan Transenden</strong></summary>

**Catatan:** Bab ini memakai turunan invers untuk menganalisis persamaan yang memuat logaritma, arktangen, dan eksponen.

</details>

<details>
<summary><strong>Bab 14: Aplikasi Implisit dalam Model Fisika dan Ekonomi</strong></summary>

**Catatan:** Bab ini memodelkan besaran yang saling terikat persamaan seperti kurva indiferen dan lintasan, lalu menurunkannya secara implisit.

</details>

<details>
<summary><strong>Bab 15: Kekonkavan dan Titik Belok pada Kurva Implisit</strong></summary>

**Catatan:** Bab ini menghitung turunan kedua persamaan implisit untuk menguji kecekungan dan menemukan titik belok kurva.

</details>

<details>
<summary><strong>Bab 16: Turunan Implisit melalui Turunan Parsial</strong></summary>

**Catatan:** Bab ini memperkenalkan rumus dy/dx = −(Fx/Fy) sebagai jalan pintas untuk persamaan F(x, y) = 0 dengan mendefinisikan turunan parsial Fx dan Fy secara lokal di bawah syarat F ∈ C¹ dan Fy ≠ 0, tanpa pembuktian panjang yang menjadi milik Buku 16 Bab 10. Batas: pratinjau yang menerima turunan parsial dari luar; definisi, sifat, dan pembuktian panjangnya dirujuk ke Buku 16 Bab 10 dan Buku 17.

</details>

<details>
<summary><strong>Bab 17: Identitas Implisit dan Pembuktian Sifat Fungsi Invers</strong></summary>

**Catatan:** Bab ini memakai diferensiasi implisit untuk membuktikan identitas dan sifat invers tanpa menuliskan invers secara eksplisit.

</details>

<details>
<summary><strong>Bab 18: Kesalahan Umum Diferensiasi Implisit dan Turunan Invers</strong></summary>

**Catatan:** Bab ini menghimpun kesalahan lazim seperti lupa menurunkan faktor peubah kedua dan salah memilih cabang invers.

</details>

<details>
<summary><strong>Bab 19: Kasus Batas pada Fungsi Invers: Titik Ujung dan Asimtot</strong></summary>

**Catatan:** Bab ini membahas perilaku invers di batas domainnya, termasuk asimtot yang mewarisi perilaku ujung fungsi asal.

</details>

<details>
<summary><strong>Bab 20: Aplikasi Terpadu: Persamaan Implisit dalam Geometri dan Fisika</strong></summary>

**Catatan:** Bab ini merangkum penggunaan implisit pada lingkaran, elips, dan besaran saling terikat dalam satu alur penyelesaian.

</details>

<details>
<summary><strong>Bab 21: Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik</strong></summary>

**Catatan:** Bab ini memeriksa hasil turunan implisit dan invers terhadap tampilan grafik untuk memastikan kebenaran tiap langkah. Spesifikasi kasus: satu kurva implisit tertentu beserta titik uji dan hasil periksa yang harus diserahkan.

</details>

