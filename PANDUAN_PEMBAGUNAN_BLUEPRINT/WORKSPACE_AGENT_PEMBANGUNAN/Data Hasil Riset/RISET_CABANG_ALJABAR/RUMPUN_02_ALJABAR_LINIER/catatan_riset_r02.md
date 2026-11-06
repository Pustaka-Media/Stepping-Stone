# Riset spesifik Rumpun 02 — Aljabar Linier

## Cakupan dan metode

Target aktual: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 07.md` sampai `Blueprint Buku 11.md`. Kelima file awal hanya memuat judul dan batas, belum Bab/Sub Bab/Brief. Nomor dan judul buku dipertahankan. Catatan ini merekam putaran awal Buku 07 saat Buku 08–11 masih antre. Buku 08 kini dibangun pada putaran tersendiri; lihat `catatan_riset_buku_08.md` dan README status untuk keadaan terkini.

Riset dilakukan melalui pencarian internet spesifik dan pembacaan halaman yang dicatat di `sumber_riset.json`. Ringkasan pencarian, pembacaan bagian halaman, dan pemeriksaan contoh lokal dibedakan. Tidak ada klaim bahwa seluruh buku sumber sudah dibaca. Ringkasan merupakan parafrasa; contoh latihan disusun sendiri dan diperiksa terpisah, bukan disalin dari sumber.

## Sumber yang dipakai

- **R02-S1 — MIT 18.06, repository resmi:** https://github.com/mitmath/1806 . Dibaca bagian Lecture 1–11 melalui dua chunk halaman. Lecture 2–3 membedakan eliminasi/REF, substitusi balik, Gauss–Jordan/RREF; Lecture 6 memberi solusi partikular ditambah nullspace; Lecture 7 menghubungkan pivot, parameter bebas, dan rank–nullity; Lecture 8–9 memberi dimensi empat subruang.
- **R02-S2 — Margalit–Rabinoff, Interactive Linear Algebra, Solution Sets:** https://textbooks.math.gatech.edu/ila/solution-sets.html . Dibaca bagian awal sampai prosedur parametric vector form; solusi homogen selalu memuat nol; solusi nontrivial ekuivalen dengan adanya variabel bebas. Situs juga memisahkan solution set di ruang masukan dari column span di ruang keluaran.
- **R02-S3 — Purdue MA262, Gaussian Elimination §2.5:** https://www.math.purdue.edu/files/academic/courses/2010spring/MA26200/2_5.pdf . Dibaca chunk pertama: dua contoh dan Lemma 2.5.3; hasil pencarian juga memuat Lemma 2.5.5–2.5.9 tentang rank dan konsistensi. Ekstraksi PDF merusak sejumlah matriks/notasi; tidak menyalin angka matriks dari hasil OCR. Rumus dicek melalui sumber lain dan contoh rasional lokal.
- **R02-S4 — Nicholson melalui LibreTexts, Gaussian Elimination:** https://math.libretexts.org/Courses/Mount_Royal_University/Linear_Algebra_with_Applications_(Nicholson)/1:_Systems_of_Linear_Equations/1.2:_Gaussian_Elimination . Hasil pencarian memuat algoritme dan teorema: bila konsisten, n−r parameter, r=n unik. Halaman penuh belum dibaca.
- **R02-S5 — Axler, laman resmi Linear Algebra Done Right:** https://linear.axler.net/ . Laman pengantar dibaca penuh; sumber ini mendukung peta ruang vektor → linear maps → eigen → inner product → spectral → generalized eigenvectors. Belum dipakai untuk mengklaim detail teorema yang tidak terbaca di laman tersebut.
- **R02-S6 — MIT 18.04, Lecture Notes:** https://ocw.mit.edu/courses/18-04-complex-variables-with-applications-spring-2018/pages/lecture-notes/ . Indeks dibaca penuh: analytic functions, Cauchy, harmonic functions, Taylor/Laurent, residues, conformal transformations. Mendukung cakupan Buku 10 yang secara eksplisit sudah memasukkan analisis kompleks dan Möbius.
- **R02-S7 — MIT Dunkel 18.04, catatan kuliah:** https://math.mit.edu/~dunkel/Teach/18.04_2019S/notes/1804_Main.pdf . Cuplikan pencarian memuat cabang log, Cauchy–Riemann dan residu. Detail belum diaudit penuh, hanya data persiapan Buku 10.

## Peringatan sumber yang benar-benar ditemukan

Pada R02-S1 Lecture 5, kalimat dimensi ruang kolom dan nullspace tertukar: tertulis C(A) ⊂ R^n dan N(A) ⊂ R^m untuk A berukuran m×n. Lecture 4 dan Lecture 8 menulis arah yang benar. Konvensi yang dipakai dalam spec: **A: R^n → R^m; x ∈ R^n; b ∈ R^m; Col(A) ⊆ R^m; N(A) ⊆ R^n**. Ini juga dapat dicek langsung dari ukuran Ax. Sumber institusional tetap perlu diperiksa, bukan dianggap bebas salah.

## Fakta operasional untuk Buku 07

1. Operasi baris elementer berlaku pada seluruh persamaan, termasuk ruas kanan; kali baris harus memakai skalar tak nol. Penjumlahan kelipatan baris harus memakai baris berbeda agar transformasinya dapat dibalik. Dasar: R02-S1 Lecture 2–3 dan R02-S3 §2.5.
2. REF cukup untuk Gauss dan substitusi balik. RREF membantu membaca pivot/variabel bebas; tidak semua entri diagonal harus menjadi pivot dan matriks tidak wajib persegi. Dasar: R02-S1 Lecture 2–3, R02-S4.
3. Sistem konsisten iff tidak muncul baris 0=c, c≠0; ekuivalen rank(A)=rank([A|b]). Jika konsisten, unik iff rank(A)=n. Parameter bebas tidak menyelamatkan sistem kontradiktif. Dasar: R02-S1 Lecture 6–7, R02-S3/S4.
4. Ax=0 selalu konsisten; banyak parameter bebas n−r. Jika Ax=b konsisten, S=x_p+N(A), dan hanya untuk b=0 himpunan ini otomatis subruang. Dasar: R02-S1 Lecture 6–7 dan R02-S2.
5. Saat mengambil basis ruang kolom, gunakan kolom asli A pada indeks pivot, bukan kolom matriks tereduksi. Operasi baris mempertahankan nullspace, tetapi umumnya mengubah ruang kolom sebagai himpunan. Dasar: R02-S1 Lecture 7–8.
6. Parameter koefisien wajib dibagi kasus sebelum pembagian oleh ekspresi yang dapat nol. Klaim jumlah solusi diperiksa pada sistem asal untuk setiap cabang. Ini penerapan lokal operasi reversibel dan kriteria rank, bukan kutipan teorema tambahan.
7. Latihan dalam Blueprint adalah rancangan Executor. Registry juga memisahkan dua contoh Purdue dan satu contoh Gatech sebagai cek silang hasil ekstraksi sumber. Sistem acuan disimpan sebagai bilangan rasional di `contoh_angka_07.json`; pemeriksa mandiri menghitung rank, konsistensi, dan kandidat solusi. Contoh model mengecek persamaan dan batas fisik secara terpisah.

## Batas antarbuku dan prasyarat

- **Buku 07:** eliminasi, parametrisasi, konsistensi dan model linear eksak. Matriks hanya notasi koefisien; tanpa determinan, invers, LU formal, least squares atau eigen. Ruang solusi dipelajari secara konkret pada R^n; aksioma ruang vektor ditunda ke Buku 09.
- **Buku 08:** operasi matriks, invers, determinan, struktur blok dan penyelesaian sistem berbasis matriks; eliminasi cukup dirujuk ke Buku 07, bukan dijelaskan ulang. Perhitungan numerik produksi diarahkan ke Ilmu Komputer.
- **Buku 09:** ruang vektor abstrak, basis, koordinat, transformasi, kernel, image dan isomorfisme. Sediakan dasar hasil kali dalam/proyeksi bila diperlukan sebagai bekal teorema spektral; hindari mengambil materi eigen Buku 11.
- **Buku 10:** dasar kompleks Buku 05 cukup ditinjau singkat. Materi baru utama adalah polar, de Moivre, akar persatuan, cabang fungsi, holomorfi, integral kontur dan Möbius. Turunan, integral, deret real dari Calculus menjadi prasyarat eksplisit untuk bagian analisis; jangan menyatakan seluruhnya bebas kalkulus. Analisis kompleks tidak dihapus hanya karena nama rumpun Aljabar Linier.
- **Buku 11:** spektrum, diagonalisasi, bentuk Jordan dan batas medan real/kompleks; bentuk kanonik memerlukan polinomial karakteristik terurai. Teorema spektral membedakan simetris real dan normal kompleks. SVD numerik tidak dimasukkan sebagai bab baru tanpa mengubah batas buku yang sudah ada.

## Terminologi dan penyajian

Gunakan: sistem persamaan linear (SPL), matriks diperbesar [A|b], pivot, variabel pivot, variabel bebas, konsisten, solusi partikular, ruang nol N(A), ruang kolom Col(A), rank, nullitas, himpunan afin, multiplicitas (untuk Buku 11). Jangan menyebut ruang kolom sebagai himpunan semua solusi x.

Matriks adalah objek matematika, bukan tabel data produksi. Dalam naskah, tampilkan rumus matriks sebagai persamaan/gambar dengan teks alternatif bila mesin penerbitan tidak mendukungnya; rincian operasi tetap berupa senarai bernomor, bukan tabel Markdown.

## Pemanfaatan dan keterlacakan

`field_brief_buku_07.txt` menyimpan tujuh field mentah; `catatan_keterkaitan_07.txt` menyimpan Catatan dan Keterkaitan yang ditulis khusus per Sub Bab. `brief_buku_07.json` adalah sumber field terstruktur; `bangun_r02.py` menyusun spec secara idempoten tanpa mengarang data saat render. `spec_buku_07.json` memetakan setiap Bab/Sub Bab ke ID sumber. `python3 -m blueprint_tools run` memvalidasi spec sebelum menulis target. `uji_r02.py` menguji struktur, sinkronisasi, penolakan spec rusak, determinisme, serta contoh numerik rasional. Hasil uji dan status buku disimpan di folder ini. Paket pipeline dibuat lokal karena modul `blueprint_tools` tidak tersedia dalam checkout awal; tidak ada validator lama yang diubah atau dilonggarkan.


## Argumen keunikan RREF yang dipakai pada Bab 6E

Operasi baris elementer mempertahankan himpunan seluruh kombinasi linear baris karena setiap operasi memiliki invers. Pada suatu RREF, setiap kombinasi baris tak nol memiliki entri pertama tak nol pada kolom pivot dari baris paling awal yang koefisien kombinasinya tak nol. Maka himpunan posisi entri pertama yang mungkin muncul dalam kombinasi baris menentukan tepat himpunan indeks pivot. Dua RREF ekuivalen baris memiliki kombinasi baris yang sama, sehingga indeks pivotnya sama. Selisih dua baris yang berpadanan berada dalam himpunan kombinasi baris itu dan bernilai nol pada semua kolom pivot, sebab kedua RREF memiliki pola identitas pada kolom pivot. Bila selisih tersebut tak nol, entri pertamanya harus terletak pada kolom pivot, bertentangan dengan sifat nol tadi. Jadi setiap pasangan baris sama; banyak baris nol juga sama karena ukuran matriks tidak berubah. Bukti ini berlaku untuk matriks diperbesar yang sistemnya konsisten maupun tidak konsisten; kesamaan himpunan solusi saja tidak cukup membuktikan keunikan bentuk tereduksi.

## Keputusan hasil pemeriksaan contoh

Skenario campuran dengan x+y=10, kadar 0,2 dan 0,5, serta jawaban (−10,20) memerlukan target zat 8, bukan 6. Target 8 dipakai secara konsisten di field sumber, registry, dan target. Nilai negatif ditolak oleh batas model, bukan oleh persamaan. Tidak ada penanda tanggal atau versi koreksi yang ditambahkan ke Blueprint.
