# Buku 05 — Aplikasi Turunan dalam Optimasi

**Catatan:** Batas: optimasi nilai dan laju perubahan tersambung pada satu peubah; analisis kualitatif grafik menjadi milik Buku 06, optimasi multivariabel menjadi milik Buku 18, formulasi persamaan diferensial model menjadi milik Buku 35.

# DAFTAR BAB BUKU 05

<details>
<summary><strong>Bab 1: Konsep Dasar Optimasi dan Ekstremum</strong></summary>

**Catatan:** Bab ini memperkenalkan masalah optimasi sebagai pencarian nilai maksimum atau minimum suatu fungsi, membedakan ekstremum global dan lokal, serta menetapkan kerangka berpikir yang akan dipakai pada seluruh bab berikutnya.

</details>

<details>
<summary><strong>Bab 2: Titik Kritis dan Uji Turunan Pertama</strong></summary>

**Catatan:** Bab ini membahas pencarian titik kritis melalui penyelesaian f'(x)=0 atau titik dengan turunan yang tidak ada, lalu menentukan jenis ekstremum dengan uji turunan pertama berdasarkan perubahan tanda f'. Fokus bab ini pemodelan objektif dan pembuktian optimalitas; tabel tanda dan sketsa kurva menjadi milik Buku 06.

</details>

<details>
<summary><strong>Bab 3: Uji Turunan Kedua dan Kekonkavan</strong></summary>

**Catatan:** Bab ini menggunakan f''(x) untuk mengklasifikasikan titik kritis, memperkenalkan kekonkavan dan titik belok, serta menunjukkan kapan uji turunan kedua lebih efisien daripada uji turunan pertama. Uji di sini dipakai dalam penyelesaian optimasi, sementara klasifikasi bentuk kurva lengkap menjadi milik Buku 06 Bab 4.

</details>

<details>
<summary><strong>Bab 4: Optimasi pada Interval Tertutup</strong></summary>

**Catatan:** Bab ini menangani masalah optimasi pada interval tertutup dengan membandingkan nilai fungsi di titik kritis interior dan di titik ujung interval, termasuk pembahasan kasus batas dan keberadaan ekstremum. Batas: analisis perilaku ujung dan sketsa lanjut tidak digarap di sini karena menjadi milik Buku 06.

</details>

<details>
<summary><strong>Bab 5: Optimasi Fungsi Rasional</strong></summary>

**Catatan:** Bab ini menerapkan prosedur optimasi pada fungsi rasional, termasuk penanganan domain terbatas, asimtot vertikal dan horizontal, serta perilaku fungsi di dekat singularitas.

</details>

<details>
<summary><strong>Bab 6: Optimasi Fungsi Trigonometri</strong></summary>

**Catatan:** Bab ini menerapkan prosedur optimasi pada fungsi trigonometri, memanfaatkan periodisitas dan simetri untuk membatasi pencarian ekstremum pada satu periode.

</details>

<details>
<summary><strong>Bab 7: Aplikasi Optimasi dalam Geometri: Luas dan Volume</strong></summary>

**Catatan:** Bab ini menyelesaikan masalah optimasi geometri yang melibatkan luas dan volume, dengan penekanan pada penerjemahan kondisi geometris ke dalam fungsi satu variabel.

</details>

<details>
<summary><strong>Bab 8: Aplikasi Optimasi dalam Geometri: Jarak dan Lintasan</strong></summary>

**Catatan:** Bab ini menyelesaikan masalah optimasi jarak dan lintasan terpendek, termasuk refleksi dan prinsip Fermat, dengan verifikasi hasil secara geometris.

</details>

<details>
<summary><strong>Bab 9: Aplikasi Optimasi dalam Ekonomi: Keuntungan dan Biaya</strong></summary>

**Catatan:** Bab ini menerapkan turunan pada masalah keuntungan maksimum dan biaya minimum, dengan model fungsi biaya, pendapatan, dan keuntungan yang realistis.

</details>

<details>
<summary><strong>Bab 10: Aplikasi Optimasi dalam Ekonomi: Elastisitas dan Pendapatan</strong></summary>

**Catatan:** Bab ini membahas elastisitas permintaan, pendapatan marginal, dan hubungannya dengan optimasi harga dan jumlah produksi.

</details>

<details>
<summary><strong>Bab 11: Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan</strong></summary>

**Catatan:** Bab ini membahas optimasi waktu tempuh dan lintasan, termasuk prinsip Fermat dan masalah brakistokron sebagai pengantar.

</details>

<details>
<summary><strong>Bab 12: Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi</strong></summary>

**Catatan:** Bab ini membahas optimasi daya dan efisiensi pada rangkaian dan sistem fisik, dengan pemodelan dan verifikasi satuan.

</details>

<details>
<summary><strong>Bab 13: Aplikasi Optimasi dalam Teknik dan Desain</strong></summary>

**Catatan:** Bab ini membahas optimasi pada masalah teknik dan desain seperti dimensi komponen, kapasitas, dan faktor keamanan.

</details>

<details>
<summary><strong>Bab 14: Optimasi dengan Kendala Satu Variabel (Substitusi)</strong></summary>

**Catatan:** Bab ini menyelesaikan masalah optimasi terkendala dengan metode substitusi, mengubah masalah dua variabel menjadi satu variabel.

</details>

<details>
<summary><strong>Bab 15: Optimasi dengan Kendala (Pengali Lagrange)</strong></summary>

**Catatan:** Bab ini memperkenalkan metode pengali Lagrange untuk optimasi terkendala, mencakup kasus satu kendala dan interpretasi geometris. Batas: hanya pratinjau nonteknis kendala tanpa algoritme, dan bila dibaca teknis bab ini harus datang sesudah Buku 05 Bab 16; pemilik Lagrange dan Hessian lengkap adalah Buku 18 Bab 8, dengan gradien serta turunan parsial prasyarat dari Buku 16 sampai Buku 18 melalui jalur baca yang dirujuk jelas.

</details>

<details>
<summary><strong>Bab 16: Pengantar Optimasi Multivariabel</strong></summary>

**Catatan:** Bab ini memperkenalkan ekstremum fungsi dua variabel, turunan parsial, dan uji turunan kedua (Hessian) sebagai jembatan ke kalkulus multivariabel. Batas: pratinjau ekstremum dua peubah tanpa pembangunan turunan parsial dan Hessian — keduanya milik Buku 17 dan Buku 18 — sehingga menjadi jembatan, bukan sumber prasyarat.

</details>

<details>
<summary><strong>Bab 17: Optimasi Numerik: Metode Newton dan Sekan</strong></summary>

**Catatan:** Bab ini membahas metode Newton dan sekan untuk mencari titik kritis secara numerik, termasuk konvergensi dan kegagalan.

</details>

<details>
<summary><strong>Bab 18: Optimasi Numerik: Metode Gradien</strong></summary>

**Catatan:** Bab ini membahas metode gradien (gradient descent/ascent) untuk optimasi numerik, termasuk laju belajar dan kondisi penghentian. Batas: pratinjau metode gradien tanpa analisis konvergensi; laju belajar dan kondisi penghentian menjadi milik Buku 33 Bab 19 setelah perluasan terotorisasi, dengan Hessian dan Lagrange tetap di Buku 18.

</details>

<details>
<summary><strong>Bab 19: Kasus Batas dan Analisis Sensitivitas</strong></summary>

**Catatan:** Bab ini membahas kasus batas, solusi yang tidak ada, dan analisis sensitivitas terhadap perubahan parameter.

</details>

<details>
<summary><strong>Bab 20: Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu</strong></summary>

**Catatan:** Bab ini merangkum kesalahan umum dalam optimasi, strategi verifikasi hasil, dan satu studi kasus terpadu yang mengintegrasikan seluruh bab.

</details>
