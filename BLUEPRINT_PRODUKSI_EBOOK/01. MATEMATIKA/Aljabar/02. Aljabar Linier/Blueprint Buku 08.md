# Matriks dan Determinan: Operasi, Invers, dan Penyelesaian Sistem

## Daftar Bab Buku 08

<details>
<summary><strong>Bab 1: Entri, ukuran, dan identitas matriks</strong></summary>

**Catatan:** Menetapkan matriks sebagai objek berindeks agar setiap operasi berikut memiliki domain yang jelas.

<details>
<summary><strong>A. Indeks baris dan kolom</strong></summary>

**Catatan:** Indeks diberi makna sebelum pembaca diminta memakai rumus penjumlahan.

**Brief:**
- **Tujuan:** Pembaca mampu membaca lokasi entri tanpa menukar dua indeks.
- **Poin bahasan:** posisi; baris; kolom; penulisan berurutan.
- **Definisi & notasi:** A=(aᵢⱼ) berukuran m×n dengan 1≤i≤m,1≤j≤n.
- **Rumus & prosedur:** hitung baris dan kolom → cocokkan indeks → ambil entri.
- **Contoh & latihan:** A=[1,2,3;4,5,6] mempunyai a₂₃=6 dan a₁₂=2. Latihan: untuk B=[7,−1;0,5;2,9] tentukan ukuran, b₃₂, dan b₂₁ (kunci: 3×2, 9, dan 0).
- **Batas & asumsi:** Semua entri real; matriks tidak diperlakukan sebagai tabel data Markdown.
- **Keterkaitan:** Indeks ini digunakan dalam aturan baris-kolom pada Bab 3B.

</details>

<details>
<summary><strong>B. Kesamaan matriks dan ukuran</strong></summary>

**Catatan:** Pemeriksaan ukuran mendahului perbandingan nilai agar bentuk objek tidak diabaikan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kapan dua matriks sama.
- **Poin bahasan:** ukuran sama; semua entri berpadanan; persamaan skalar.
- **Definisi & notasi:** A=B iff ukurannya sama dan aᵢⱼ=bᵢⱼ untuk semua i,j.
- **Rumus & prosedur:** cek ukuran dahulu → samakan entri → selesaikan syarat.
- **Contoh & latihan:** [x,2;3,y]=[1,2;3,4] memberi x=1,y=4.
- **Batas & asumsi:** Daftar angka sama dalam susunan berbeda belum berarti matriks sama.
- **Keterkaitan:** Kesamaan per entri menjadi dasar pembuktian hukum penjumlahan Bab 2E.

</details>

<details>
<summary><strong>C. Matriks baris dan matriks kolom</strong></summary>

**Catatan:** Orientasi mengubah jenis keluaran meskipun daftar komponennya sama.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan orientasi vektor yang direpresentasikan.
- **Poin bahasan:** ukuran 1×n; ukuran n×1; produk berbeda.
- **Definisi & notasi:** r=[1,2,3], c=[1;2;3].
- **Rumus & prosedur:** nyatakan ukuran → tentukan apakah rc dan cr sah → bedakan keluaran.
- **Contoh & latihan:** rc=[14], sedangkan cr=[1,2,3;2,4,6;3,6,9].
- **Batas & asumsi:** Skalar 14 dapat diidentifikasi dengan entri matriks 1×1, tetapi ukuran tetap dicatat.
- **Keterkaitan:** Perbedaan dua produk menjadi contoh pemeriksaan ukuran Bab 3A.

</details>

<details>
<summary><strong>D. Matriks nol dan identitas yang sesuai</strong></summary>

**Catatan:** Identitas kiri dan kanan dapat berbeda ukuran pada objek yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu memilih unsur nol dan identitas dengan ukuran tepat.
- **Poin bahasan:** Oₘₙ; Iₙ; diagonal satu.
- **Definisi & notasi:** (Iₙ)ᵢⱼ=1 bila i=j dan 0 selainnya.
- **Rumus & prosedur:** tulis ukuran A → pilih O dan I yang bisa dioperasikan → cek hasil.
- **Contoh & latihan:** untuk A=[1,2,3;4,5,6], I₂A=A=AI₃.
- **Batas & asumsi:** Matriks identitas selalu persegi; nol dapat persegi panjang.
- **Keterkaitan:** Ukuran ini mencegah salah pembatalan dalam persamaan matriks Bab 11.

</details>

<details>
<summary><strong>E. Persegi, diagonal, dan submatriks</strong></summary>

**Catatan:** Istilah struktur dipisahkan dari aturan operasi agar tidak muncul determinan pada objek tidak persegi.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali bentuk awal tanpa menganggap semua matriks persegi.
- **Poin bahasan:** diagonal utama; submatriks; indeks terpilih.
- **Definisi & notasi:** diagonal utama aᵢᵢ; matriks persegi memiliki m=n.
- **Rumus & prosedur:** klasifikasikan bentuk → ambil baris/kolom terpilih dengan urutan tetap.
- **Contoh & latihan:** [2,0;0,3] diagonal; submatriks baris 1–2 kolom 2–3 dari [1,2,3;4,5,6] ialah [2,3;5,6].
- **Batas & asumsi:** Submatriks umum dibedakan dari minor dan kofaktor bertanda yang dikenalkan Bab 14.
- **Keterkaitan:** Bentuk diagonal dipakai Bab 6A; penghapusan baris/kolom menjadi minor Bab 14A.

</details>

</details>

<details>
<summary><strong>Bab 2: Penjumlahan, skalar, dan persamaan entri</strong></summary>

**Catatan:** Mengembangkan operasi per entri serta memisahkannya dari produk matriks yang akan datang.

<details>
<summary><strong>A. Penjumlahan pada ukuran yang sama</strong></summary>

**Catatan:** Operasi ini mempertahankan posisi, sehingga tidak ada pasangan baris-kolom yang dikalikan.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung jumlah dua matriks seukuran.
- **Poin bahasan:** penjumlahan lokal; ukuran tetap; komutatif.
- **Definisi & notasi:** (A+B)ᵢⱼ=aᵢⱼ+bᵢⱼ.
- **Rumus & prosedur:** periksa ukuran → jumlahkan entri berpadanan → cek satu entri.
- **Contoh & latihan:** [2,1;1,1]+[1,2;0,1]=[3,3;1,2].
- **Batas & asumsi:** Tidak menjumlah matriks berbeda ukuran.
- **Keterkaitan:** Dibandingkan dengan produk yang memiliki syarat ukuran berbeda pada Bab 3A.

</details>

<details>
<summary><strong>B. Kelipatan skalar seluruh matriks</strong></summary>

**Catatan:** Pembedaan jumlah baris yang berubah menjadi penting ketika determinan diperkenalkan.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan skalar dari matriks pengali.
- **Poin bahasan:** faktor real; semua entri; faktor negatif.
- **Definisi & notasi:** (cA)ᵢⱼ=caᵢⱼ.
- **Rumus & prosedur:** kalikan setiap entri termasuk nol → periksa tanda.
- **Contoh & latihan:** −2[2,1;1,1]=[−4,−2;−2,−2].
- **Batas & asumsi:** Mengalikan semua entri bukan sama dengan mengalikan hanya satu baris.
- **Keterkaitan:** Akibat det(cA)=cⁿdet(A) diturunkan pada Bab 15B.

</details>

<details>
<summary><strong>C. Pengurangan dan lawan aditif</strong></summary>

**Catatan:** Pemeriksaan balik sederhana mendeteksi salah tanda yang dapat terbawa ke persamaan panjang.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan A−B tanpa aturan baru tersembunyi.
- **Poin bahasan:** −B; nol; pengurangan tidak komutatif.
- **Definisi & notasi:** A−B=A+(−1)B.
- **Rumus & prosedur:** bentuk lawan → jumlahkan → cek dengan menambah B kembali.
- **Contoh & latihan:** [2,1;1,1]−[1,2;0,1]=[1,−1;1,0].
- **Batas & asumsi:** B−A umumnya berbeda; nol yang dipakai harus seukuran.
- **Keterkaitan:** Pemindahan suku aditif dipakai dalam persamaan AX+B=C pada Bab 11A.

</details>

<details>
<summary><strong>D. Persamaan linear dalam entri matriks</strong></summary>

**Catatan:** Soal ini menyediakan pembanding aman sebelum bentuk AX=B memerlukan invers.

**Brief:**
- **Tujuan:** Pembaca mampu mencari matriks tak diketahui melalui operasi per entri.
- **Poin bahasan:** koefisien skalar; entri bebas; solusi unik.
- **Definisi & notasi:** 2X+A=B berarti setiap entri memenuhi 2xᵢⱼ+aᵢⱼ=bᵢⱼ.
- **Rumus & prosedur:** isolasi 2X → bagi skalar tak nol → verifikasi.
- **Contoh & latihan:** untuk A=[2,1;1,1], B=[1,2;0,1], X=[−1/2,1/2;−1/2,0].
- **Batas & asumsi:** Pembagian skalar diperbolehkan; belum ada pembagian oleh matriks.
- **Keterkaitan:** Bentuk dengan pengali matriks ditangani pada Bab 11A–B.

</details>

<details>
<summary><strong>E. Pembuktian distributivitas skalar melalui entri</strong></summary>

**Catatan:** Pembuktian per entri menjadi metode yang dapat digunakan ulang, bukan sekadar daftar identitas hafalan.

**Brief:**
- **Tujuan:** Pembaca mampu memberi bukti umum c(A+B)=cA+cB.
- **Poin bahasan:** hukum real; indeks sembarang; ukuran tetap.
- **Definisi & notasi:** [c(A+B)]ᵢⱼ=c(aᵢⱼ+bᵢⱼ).
- **Rumus & prosedur:** pilih i,j sembarang → gunakan distributivitas real → simpulkan kesamaan semua entri.
- **Contoh & latihan:** untuk c=2, A=[1], B=[3], kedua sisi [8]; lalu buktikan untuk m×n.
- **Batas & asumsi:** Contoh angka hanya ilustrasi, bukan bukti untuk semua ukuran.
- **Keterkaitan:** Metode ini dipakai untuk transpose pada Bab 5B dan asosiativitas pada Bab 4A.

</details>

</details>

<details>
<summary><strong>Bab 3: Perkalian matriks yang terdefinisi</strong></summary>

**Catatan:** Menurunkan produk dari aksi pada kolom dan aturan baris-kolom sambil memeriksa bentuk hasil.

<details>
<summary><strong>A. Syarat ukuran produk dan bentuk hasil</strong></summary>

**Catatan:** Pertanyaan bentuk diselesaikan sebelum angka agar tidak membuang kerja pada operasi ilegal.

**Brief:**
- **Tujuan:** Pembaca mampu memutuskan keterdefinisian AB sebelum menghitung.
- **Poin bahasan:** dimensi dalam cocok; dimensi luar hasil; BA terpisah.
- **Definisi & notasi:** A:m×n, B:n×p memberi AB:m×p.
- **Rumus & prosedur:** tulis rantai ukuran → cocokkan n → tulis ukuran keluaran.
- **Contoh & latihan:** A=[1,2,3;4,5,6], B=[1,0;0,1;1,1] memberi AB berukuran 2×2 dan BA 3×3.
- **Batas & asumsi:** Keterdefinisian AB tidak otomatis menentukan kesamaan atau ukuran BA.
- **Keterkaitan:** Produk numeriknya dihitung pada Bab 3B dan orientasi dibahas Bab 1C.

</details>

<details>
<summary><strong>B. Aturan baris-kolom dan penjumlahan indeks</strong></summary>

**Catatan:** Satu entri dikerjakan lengkap sebelum mengisi seluruh matriks untuk memperjelas indeks yang dijumlah.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung setiap entri hasil secara sistematis.
- **Poin bahasan:** baris A; kolom B; indeks penghubung.
- **Definisi & notasi:** (AB)ᵢⱼ=Σₖ₌₁ⁿaᵢₖbₖⱼ.
- **Rumus & prosedur:** pilih pasangan i,j → hitung n produk → jumlahkan → ulangi seluruh keluaran.
- **Contoh & latihan:** untuk A,B Bab 3A, AB=[4,5;10,11].
- **Batas & asumsi:** Jangan mengalikan entri yang hanya menempati posisi sama.
- **Keterkaitan:** Rumus ini menjadi dasar hukum asosiatif Bab 4A.

</details>

<details>
<summary><strong>C. Produk sebagai kumpulan aksi pada kolom</strong></summary>

**Catatan:** Sudut pandang kolom menjelaskan mengapa menyelesaikan banyak ruas kanan dapat dilakukan serentak.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan kolom AB tanpa menghitung semuanya.
- **Poin bahasan:** kolom bⱼ; keluaran Abⱼ; ruas kanan paralel.
- **Definisi & notasi:** AB=[Ab₁,…,Abₚ].
- **Rumus & prosedur:** ambil satu kolom B → kalikan A → cocokkan dengan kolom produk.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1]: kolom kedua AB ialah A[2;1]=[5;3].
- **Batas & asumsi:** Aksi linear tetap konkret; teori transformasi abstrak diserahkan ke Buku 09.
- **Keterkaitan:** Kolom identitas dipakai untuk membangun invers pada Bab 10B.

</details>

<details>
<summary><strong>D. Perbedaan produk biasa dan produk per entri</strong></summary>

**Catatan:** Dua operasi sama-sama mungkin tetapi menjawab pertanyaan berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menyangkal penggunaan aturan Hadamard untuk AB.
- **Poin bahasan:** produk baris-kolom; produk per entri sebagai pembanding.
- **Definisi & notasi:** A∘B berarti aᵢⱼbᵢⱼ, bukan produk AB.
- **Rumus & prosedur:** hitung keduanya untuk ukuran sama → bandingkan satu entri yang berbeda.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1]: AB=[2,5;1,3], A∘B=[2,2;0,1].
- **Batas & asumsi:** Produk per entri hanya pembanding definisi, bukan topik komputasi lanjutan.
- **Keterkaitan:** Menguatkan aturan Bab 3B sebelum penggunaan hukum produk Bab 4.

</details>

<details>
<summary><strong>E. Perkalian berurutan pada masukan</strong></summary>

**Catatan:** Urutan tahap memberi makna operasional pada posisi faktor, bukan aturan simbol semata.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan A(Bx) tanpa menukar urutan tahap.
- **Poin bahasan:** tahap kanan dahulu; masukan dan keluaran; tiga ukuran.
- **Definisi & notasi:** (AB)x=A(Bx) untuk ukuran cocok.
- **Rumus & prosedur:** hitung Bx → gunakan hasil sebagai masukan A → bandingkan dengan (AB)x.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1], x=[1;1]: Bx=[3;1], A(Bx)=[7;4].
- **Batas & asumsi:** Tidak membangun teori komposisi pemetaan abstrak.
- **Keterkaitan:** Kebalikan urutan tahap menuntut pembalikan urutan invers pada Bab 9D.

</details>

<details>
<summary><strong>F. Pemeriksa satu entri dan satu kolom</strong></summary>

**Catatan:** Diagnosis dibedakan dari pembuktian keseluruhan hasil agar pemeriksa tidak terlalu percaya satu kecocokan.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan kesalahan produk melalui pemeriksaan lokal.
- **Poin bahasan:** ukuran; entri sasaran; kolom hasil.
- **Definisi & notasi:** uji c₂₁=r₂(A)b₁(B).
- **Rumus & prosedur:** audit ukuran → hitung ulang satu entri → cek satu kolom penuh.
- **Contoh & latihan:** klaim [4,5;9,11] bagi produk Bab 3B salah karena c₂₁=4+6=10.
- **Batas & asumsi:** Pemeriksaan lokal dapat menemukan kesalahan, tetapi kelulusan lokal belum membuktikan semua entri benar.
- **Keterkaitan:** Audit menyeluruh dipakai pada tugas hasil berantai Bab 20A.

</details>

</details>

<details>
<summary><strong>Bab 4: Hukum produk dan kegagalan aturan skalar</strong></summary>

**Catatan:** Membuktikan aturan yang sah dan membangun contoh tandingan untuk komutativitas, pembatalan dan hasil kali nol.

<details>
<summary><strong>A. Asosiativitas tanpa pertukaran faktor</strong></summary>

**Catatan:** Bukti umum memakai jumlah berhingga dan tidak bergantung pada kebetulan matriks contoh.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan (AB)C=A(BC).
- **Poin bahasan:** pengelompokan; jumlah berhingga; indeks k,l.
- **Definisi & notasi:** [(AB)C]ᵢⱼ=ΣₗΣₖaᵢₖbₖₗcₗⱼ.
- **Rumus & prosedur:** tulis dua sisi → tukar urutan jumlah berhingga → samakan setiap entri.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1], C=I₂ memberi (AB)C=A(BC)=AB.
- **Batas & asumsi:** Ukuran harus kompatibel; asosiatif tidak berarti komutatif.
- **Keterkaitan:** Menjamin manipulasi tanpa tanda kurung pada rumus invers Bab 9D.

</details>

<details>
<summary><strong>B. Distributivitas kiri dan kanan</strong></summary>

**Catatan:** Dua bentuk ditulis terpisah agar pembaca memperhatikan posisi faktor bersama.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan produk atas penjumlahan dengan urutan tetap.
- **Poin bahasan:** A(B+C); (A+B)C; suku terurut.
- **Definisi & notasi:** A(B+C)=AB+AC dan (A+B)C=AC+BC.
- **Rumus & prosedur:** periksa ukuran → gunakan aturan entri → pertahankan posisi faktor.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1], C=I₂: A(B+I₂)=[4,6;2,4].
- **Batas & asumsi:** Distributivitas tidak mengizinkan memindahkan faktor dari kanan ke kiri.
- **Keterkaitan:** Dasar perluasan (A+B)² pada Bab 4D dan persamaan Bab 11.

</details>

<details>
<summary><strong>C. Nonkomutativitas pada ukuran sama</strong></summary>

**Catatan:** Contoh tidak hanya mengandalkan perbedaan ukuran sehingga kegagalan aturan skalar terlihat tegas.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan AB≠BA dengan matriks persegi kecil.
- **Poin bahasan:** produk terdefinisi; posisi faktor; contoh tandingan.
- **Definisi & notasi:** komutator AB−BA mengukur selisih dua urutan.
- **Rumus & prosedur:** hitung dua produk → bandingkan entri → jelaskan tahap berbeda.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1]: AB=[2,5;1,3], BA=[4,3;1,1].
- **Batas & asumsi:** Tidak semua pasangan gagal komutatif; I dan matriks diagonal tertentu dapat komutatif.
- **Keterkaitan:** Menjelaskan pembalikan urutan transpose Bab 5C dan invers Bab 9D.

</details>

<details>
<summary><strong>D. Kuadrat jumlah dengan dua suku silang</strong></summary>

**Catatan:** Dua suku silang harus terlihat sebelum hasil diringkas.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan (A+B)² tanpa menyatukan AB dan BA.
- **Poin bahasan:** urutan silang; komutatif sebagai syarat khusus.
- **Definisi & notasi:** (A+B)²=A²+AB+BA+B².
- **Rumus & prosedur:** distribusikan dua kali → identifikasi dua suku silang → gabungkan hanya jika AB=BA.
- **Contoh & latihan:** untuk A,B Bab 4C, (A+B)²=[12,15;5,7], bukan A²+2AB+B².
- **Batas & asumsi:** Rumus binomial skalar tidak otomatis berlaku untuk matriks.
- **Keterkaitan:** Menggunakan distributivitas Bab 4B dan mendukung polinomial matriks Bab 6F.

</details>

<details>
<summary><strong>E. Hasil kali nol dengan faktor tidak nol</strong></summary>

**Catatan:** Satu contoh cukup menggugurkan klaim universal tetapi tidak menggugurkan syarat pembatalan yang tepat.

**Brief:**
- **Tujuan:** Pembaca mampu menyangkal inferensi AB=0 berarti salah satu faktor nol.
- **Poin bahasan:** pembagi nol; contoh persegi; faktor singular.
- **Definisi & notasi:** AB=O dapat terjadi meskipun A≠O dan B≠O.
- **Rumus & prosedur:** pilih dua matriks proyeksi koordinat → kalikan → cek keduanya tak nol.
- **Contoh & latihan:** [1,0;0,0][0,0;0,1]=O₂₂.
- **Batas & asumsi:** Tidak menggeneralisasi aturan ini untuk faktor yang sudah terbukti invertibel.
- **Keterkaitan:** Pembatalan yang sah dibuktikan melalui invers pada Bab 11D.

</details>

<details>
<summary><strong>F. Pembatalan yang gagal tanpa hipotesis</strong></summary>

**Catatan:** Kesalahan tampak seperti pemindahan aljabar biasa tetapi sebenarnya memerlukan sifat tambahan faktor.

**Brief:**
- **Tujuan:** Pembaca mampu memberi contoh AB=AC dengan B≠C.
- **Poin bahasan:** faktor singular; selisih masuk ruang nol; bukti penyangkal.
- **Definisi & notasi:** A(B−C)=O tidak memaksa B−C=O.
- **Rumus & prosedur:** pilih A yang mematikan satu baris keluaran → buat B,C berbeda → cek produk.
- **Contoh & latihan:** A=[1,0;0,0], B=I₂, C=[1,0;0,2] memberi AB=AC tetapi B≠C.
- **Batas & asumsi:** Kasus pembatalan untuk A invertibel ditunda sampai invers tersedia.
- **Keterkaitan:** Dipasangkan dengan pemulihan pembatalan Bab 11D.

</details>

</details>

<details>
<summary><strong>Bab 5: Transpose, simetri, dan jejak</strong></summary>

**Catatan:** Mengembangkan pertukaran indeks serta dua struktur real yang berguna tanpa masuk teorema spektral.

<details>
<summary><strong>A. Transpose dan ukuran hasil</strong></summary>

**Catatan:** Pertukaran indeks dilihat sebagai operasi tersendiri sebelum dikaitkan dengan perkalian.

**Brief:**
- **Tujuan:** Pembaca mampu menukar baris dengan kolom secara terkontrol.
- **Poin bahasan:** indeks terbalik; bentuk n×m; transpose ganda.
- **Definisi & notasi:** (Aᵀ)ᵢⱼ=aⱼᵢ.
- **Rumus & prosedur:** pindahkan baris menjadi kolom → tulis ukuran baru → transpose sekali lagi.
- **Contoh & latihan:** [1,2,3;4,5,6]ᵀ=[1,4;2,5;3,6].
- **Batas & asumsi:** Transpose bukan invers dan tidak memerlukan matriks persegi.
- **Keterkaitan:** Ukuran transpose dipakai dalam pembuktian produk pada Bab 5C.

</details>

<details>
<summary><strong>B. Transpose jumlah dan kelipatan skalar</strong></summary>

**Catatan:** Bukti per entri memperlihatkan mengapa skalar tidak berubah oleh transpose real.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan linearitas operasi transpose.
- **Poin bahasan:** indeks per entri; skalar real; penjumlahan seukuran.
- **Definisi & notasi:** (A+B)ᵀ=Aᵀ+Bᵀ; (cA)ᵀ=cAᵀ.
- **Rumus & prosedur:** ambil entri i,j → gunakan indeks j,i pada sisi asal → samakan.
- **Contoh & latihan:** untuk A=[2,1;1,1], B=[1,2;0,1], (A+B)ᵀ=[3,1;3,2].
- **Batas & asumsi:** Hukum penjumlahan ini berbeda dari hukum urutan produk.
- **Keterkaitan:** Metode berasal dari Bab 2E; produk memerlukan aturan berbeda pada Bab 5C.

</details>

<details>
<summary><strong>C. Transpose hasil kali membalik urutan</strong></summary>

**Catatan:** Pemeriksaan bentuk dan nilai dipakai bersamaan karena matriks persegi dapat menyembunyikan salah urutan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan (AB)ᵀ=BᵀAᵀ dengan ukuran cocok.
- **Poin bahasan:** faktor terbalik; bentuk p×m; indeks jumlah.
- **Definisi & notasi:** [(AB)ᵀ]ᵢⱼ=Σₖaⱼₖbₖᵢ.
- **Rumus & prosedur:** tulis entri kedua sisi → cocokkan ukuran → bandingkan contoh salah urutan.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1]: (AB)ᵀ=[2,1;5,3].
- **Batas & asumsi:** Urutan AᵀBᵀ umumnya salah meskipun ukurannya memungkinkan.
- **Keterkaitan:** Pola pembalikan juga muncul pada invers produk Bab 9D.

</details>

<details>
<summary><strong>D. Simetris dan antisimetris real</strong></summary>

**Catatan:** Dekomposisi ini menggunakan pembagian skalar biasa dan tidak memerlukan pemilihan basis.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan A menjadi dua bagian dengan simetri berbeda.
- **Poin bahasan:** Sᵀ=S; Kᵀ=−K; diagonal K nol.
- **Definisi & notasi:** S=(A+Aᵀ)/2, K=(A−Aᵀ)/2.
- **Rumus & prosedur:** hitung S,K → periksa transpose → jumlahkan kembali.
- **Contoh & latihan:** A=[1,3;1,2] memberi S=[1,2;2,2], K=[0,1;−1,0].
- **Batas & asumsi:** Bekerja atas ℝ; tidak memperkenalkan Hermitian kompleks atau diagonal spektral.
- **Keterkaitan:** Simetri kelak menjadi hipotesis penting di Buku 11, bukan teorema yang dibuktikan di sini.

</details>

<details>
<summary><strong>E. Jejak dan siklus dua faktor</strong></summary>

**Catatan:** Satu bilangan merangkum sebagian informasi tanpa menentukan seluruh matriks.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung tr(A) serta membuktikan tr(AB)=tr(BA).
- **Poin bahasan:** jumlah diagonal; linearitas jejak; produk berbeda ukuran.
- **Definisi & notasi:** tr(A)=Σᵢaᵢᵢ; A:m×n,B:n×m memungkinkan dua jejak.
- **Rumus & prosedur:** tulis jumlah ganda → tukar indeks → cek contoh persegi panjang.
- **Contoh & latihan:** r=[1,2,3], c=[1;2;3] memberi tr(rc)=14=tr(cr).
- **Batas & asumsi:** Kesamaan jejak tidak berarti AB=BA; jejak hanya untuk matriks persegi.
- **Keterkaitan:** Dibandingkan dengan determinan pada Bab 12 dan dipisahkan dari rumus spektrum Buku 11.

</details>

</details>

<details>
<summary><strong>Bab 6: Matriks terstruktur dan pangkat eksak</strong></summary>

**Catatan:** Memanfaatkan bentuk diagonal, segitiga dan nilpoten untuk menghitung pangkat kecil tanpa teori eigen.

<details>
<summary><strong>A. Perkalian diagonal kiri dan kanan</strong></summary>

**Catatan:** Matriks diagonal membuat posisi faktor dapat dibaca langsung dari perubahan baris atau kolom.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan penskalaan baris dan penskalaan kolom.
- **Poin bahasan:** diagonal pengali; entri dᵢaᵢⱼ; entri aᵢⱼdⱼ.
- **Definisi & notasi:** D=diag(d₁,…,dₙ).
- **Rumus & prosedur:** hitung DA dan AD dari indeks → identifikasi arah penskalaan.
- **Contoh & latihan:** D=diag(2,3), A=[2,1;1,1]: DA=[4,2;3,3], AD=[4,3;2,3].
- **Batas & asumsi:** Ukuran D kiri dan kanan disesuaikan bila A persegi panjang.
- **Keterkaitan:** Digunakan untuk memahami matriks elementer penskalaan pada Bab 8B.

</details>

<details>
<summary><strong>B. Penutupan produk segitiga</strong></summary>

**Catatan:** Argumen posisi nol mengurangi perhitungan tanpa memerlukan perluasan semua entri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan produk dua matriks segitiga atas tetap segitiga atas.
- **Poin bahasan:** posisi i&gt;j; nol struktural; diagonal hasil.
- **Definisi & notasi:** (UV)ᵢᵢ=uᵢᵢvᵢᵢ untuk U,V segitiga atas.
- **Rumus & prosedur:** analisis suku uᵢₖvₖⱼ saat i&gt;j → tunjukkan semua nol.
- **Contoh & latihan:** [2,1;0,3][1,4;0,2]=[2,10;0,6].
- **Batas & asumsi:** Kedua faktor harus segitiga dengan orientasi sama dan persegi seukuran.
- **Keterkaitan:** Diagonal hasil menjelaskan produk determinan segitiga pada Bab 13D.

</details>

<details>
<summary><strong>C. Pangkat nol dan pangkat positif</strong></summary>

**Catatan:** Aturan pangkat berasal dari faktor yang sama sehingga tidak memerlukan komutativitas semua matriks.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan pangkat matriks persegi secara konsisten.
- **Poin bahasan:** A⁰=Iₙ; Aᵏ produk k faktor; eksponen bulat nonnegatif.
- **Definisi & notasi:** AᵖAᵠ=Aᵖ⁺ᵠ untuk p,q≥0.
- **Rumus & prosedur:** gunakan asosiativitas → hitung pangkat bertahap → cek bentuk.
- **Contoh & latihan:** untuk A=[2,1;1,1], A²=[5,3;3,2].
- **Batas & asumsi:** Pangkat nol didefinisikan sebagai identitas juga untuk matriks nol; pangkat negatif memerlukan invers.
- **Keterkaitan:** Pangkat negatif diperkenalkan pada Bab 9E dan determinannya pada Bab 15D.

</details>

<details>
<summary><strong>D. Nilpoten dan berakhirnya pangkat</strong></summary>

**Catatan:** Contoh ini menyiapkan invers berbentuk jumlah pendek tanpa menggunakan pembagian entri.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali matriks tidak nol yang pangkatnya nol.
- **Poin bahasan:** N²=O; N≠O; jumlah berhingga.
- **Definisi & notasi:** N=[0,1;0,0] memenuhi N²=O.
- **Rumus & prosedur:** hitung N² → pisahkan sifat N dan N² → uji rumus I+N.
- **Contoh & latihan:** (I₂+N)²=I₂+2N=[1,2;0,1].
- **Batas & asumsi:** Tidak membahas bentuk Jordan; contoh nilpoten adalah objek konkret saja.
- **Keterkaitan:** Invers I+N diperiksa dengan identitas pada Bab 10E; Jordan milik Buku 11.

</details>

<details>
<summary><strong>E. Idempoten dan pangkat yang menetap</strong></summary>

**Catatan:** Pangkat yang menetap tidak menjamin dapat membalik aksi matriks.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Pᵏ=P untuk k≥1 bila P²=P.
- **Poin bahasan:** idempoten; induksi; tidak selalu identitas.
- **Definisi & notasi:** P=[1,0;0,0] mempunyai P²=P.
- **Rumus & prosedur:** verifikasi kuadrat → gunakan induksi pada k → bedakan dari I.
- **Contoh & latihan:** P³=P tetapi P tidak invertibel karena mematikan [0;1].
- **Batas & asumsi:** Tidak mengembangkan teori proyeksi ortogonal atau ruang hasil kali dalam.
- **Keterkaitan:** Menyambung contoh hasil kali nol Bab 4E dan saksi singular Bab 9C.

</details>

<details>
<summary><strong>F. Evaluasi polinomial pada satu matriks</strong></summary>

**Catatan:** Konstanta tidak ditambahkan ke setiap entri, melainkan dikalikan identitas.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung p(A) dengan konstanta sebagai kelipatan identitas.
- **Poin bahasan:** konstanta c₀I; pangkat seukuran; substitusi matriks.
- **Definisi & notasi:** p(t)=c₀+c₁t+…+cₖtᵏ; p(A).
- **Rumus & prosedur:** hitung pangkat yang perlu → kalikan koefisien → jumlahkan matriks seukuran.
- **Contoh & latihan:** A=[2,1;1,1], p(t)=t²−3t+1 memberi p(A)=O₂₂.
- **Batas & asumsi:** Tidak menurunkan teorema Cayley–Hamilton atau menggeneralisasi dari satu contoh.
- **Keterkaitan:** Memakai Bab 2 dan Bab 6C; relasi polinomial umum untuk eigen diserahkan ke Buku 11.

</details>

</details>

<details>
<summary><strong>Bab 7: Partisi dan aritmetika blok</strong></summary>

**Catatan:** Memadatkan operasi dengan blok kompatibel tanpa memperlakukan blok sebagai skalar komutatif.

<details>
<summary><strong>A. Memilih partisi yang kompatibel</strong></summary>

**Catatan:** Pembagian yang baik menonjolkan struktur, tetapi pembagian yang tidak cocok dapat membuat rumus produk ilegal.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan batas blok sesuai dimensi dalam.
- **Poin bahasan:** potongan baris; potongan kolom; kesesuaian irisan.
- **Definisi & notasi:** M=[A B;C D] dengan ukuran blok dinyatakan.
- **Rumus & prosedur:** pilih jumlah baris tiap grup → pilih kolom tiap grup → cek ukuran seluruh matriks.
- **Contoh & latihan:** [1,2,0;3,4,0;0,0,5] dapat dipartisi 2+1 pada kedua arah.
- **Batas & asumsi:** Garis partisi bukan entri baru; blok boleh tidak persegi.
- **Keterkaitan:** Syarat ukuran memakai Bab 3A dan mendasari Bab 7B.

</details>

<details>
<summary><strong>B. Aturan produk dua kali dua blok</strong></summary>

**Catatan:** Ukuran semua suku adalah bagian pembuktian sehingga rumus tidak menjadi mnemonik tanpa domain.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung produk blok dengan urutan dipertahankan.
- **Poin bahasan:** empat blok keluaran; jumlah produk; nol berukuran.
- **Definisi & notasi:** [A B;C D][E F;G H]=[AE+BG AF+BH;CE+DG CF+DH].
- **Rumus & prosedur:** cek delapan produk → jumlahkan hanya yang seukuran → gabungkan.
- **Contoh & latihan:** untuk blok skalar [2,1;1,3]²=[5,5;5,10].
- **Batas & asumsi:** Rumus berlaku karena kompatibilitas partisi, bukan karena blok dianggap bilangan.
- **Keterkaitan:** Dipakai memverifikasi faktorisasi Schur pada Bab 18B.

</details>

<details>
<summary><strong>C. Blok diagonal sebagai masalah terpisah</strong></summary>

**Catatan:** Tidak ada interaksi lintas blok ketika kedua blok silang nol.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung produk dan pangkat blok diagonal.
- **Poin bahasan:** nol silang; setiap blok persegi; kemandirian bagian.
- **Definisi & notasi:** diag(A,D)diag(E,H)=diag(AE,DH).
- **Rumus & prosedur:** kalikan blok → pertahankan nol silang → periksa tiap blok sendiri.
- **Contoh & latihan:** diag([2],I₂)²=diag([4],I₂).
- **Batas & asumsi:** Tiap blok dapat berukuran berbeda, tetapi partisi pasangan harus cocok.
- **Keterkaitan:** Invers dan determinan blok diagonal dipakai pada Bab 18A.

</details>

<details>
<summary><strong>D. Blok segitiga dengan pengaruh searah</strong></summary>

**Catatan:** Blok silang membawa pengaruh yang sering hilang bila pembaca hanya memperhatikan diagonal.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan nol satu blok dari nol dua blok.
- **Poin bahasan:** segitiga blok; interaksi B; diagonal blok.
- **Definisi & notasi:** M=[A B;0 D].
- **Rumus & prosedur:** kalikan dua matriks berbentuk ini → baca blok kanan atas.
- **Contoh & latihan:** [2,1;0,3]²=[4,5;0,9], blok silang tidak tetap nol.
- **Batas & asumsi:** Bentuk segitiga blok belum berarti diagonal blok atau bebas interaksi.
- **Keterkaitan:** Rumus invers segitiga blok dibangun pada Bab 18C.

</details>

<details>
<summary><strong>E. Mengapa rumus ad−bc tidak berlaku untuk blok sembarang</strong></summary>

**Catatan:** Contoh tandingan mengunci batas analogi skalar sebelum metode yang benar diperkenalkan.

**Brief:**
- **Tujuan:** Pembaca mampu menolak penentuan determinan blok tanpa hipotesis.
- **Poin bahasan:** blok tidak komutatif; objek AD−BC; batas rumus skalar.
- **Definisi & notasi:** det([A B;C D]) tidak otomatis det(AD−BC).
- **Rumus & prosedur:** gunakan matriks blok kecil yang diverifikasi → bandingkan dua determinan.
- **Contoh & latihan:** A=I₂,B=[0,1;0,0],C=[0,0;1,0],D=diag(2,3): det(M)=4, det(AD−BC)=3.
- **Batas & asumsi:** Kasus khusus komutatif perlu syarat dan bukti sendiri; tidak dinyatakan sebagai rumus umum.
- **Keterkaitan:** Formula bersyarat yang sah menggunakan Schur pada Bab 18D.

</details>

</details>

<details>
<summary><strong>Bab 8: Matriks elementer dan jejak operasi</strong></summary>

**Catatan:** Menyatakan operasi baris Buku 07 sebagai perkalian matriks dan membuktikan hubungan aljabarnya.

<details>
<summary><strong>A. Pertukaran baris melalui matriks permutasi</strong></summary>

**Catatan:** Sisi tempat matriks elementer bekerja memiliki akibat yang dapat diuji langsung.

**Brief:**
- **Tujuan:** Pembaca mampu membangun matriks yang menukar dua baris.
- **Poin bahasan:** operasi pada I; perkalian kiri; pertukaran balik.
- **Definisi & notasi:** P=[0,1;1,0], P²=I₂.
- **Rumus & prosedur:** tukar baris I → kalikan PA → cocokkan dengan operasi pada A.
- **Contoh & latihan:** A=[2,1;1,1] memberi PA=[1,1;2,1].
- **Batas & asumsi:** Perkalian kanan AP menukar kolom, bukan baris.
- **Keterkaitan:** Jejak pertukaran dipakai pada PA=LU di Bab 17D.

</details>

<details>
<summary><strong>B. Penskalaan baris sebagai perkalian kiri</strong></summary>

**Catatan:** Syarat c≠0 memisahkan perubahan reversibel dari hilangnya informasi.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan pengali satu baris dan inversnya.
- **Poin bahasan:** diagonal pengali; skalar tak nol; operasi balik.
- **Definisi & notasi:** E=diag(c,1), E⁻¹=diag(1/c,1) untuk c≠0.
- **Rumus & prosedur:** operasikan I → kalikan EA → verifikasi E⁻¹E.
- **Contoh & latihan:** c=2, A=[2,1;1,1] memberi EA=[4,2;1,1].
- **Batas & asumsi:** Pengali nol bukan matriks elementer invertibel.
- **Keterkaitan:** Perubahan determinan satu baris dihitung pada Bab 13B.

</details>

<details>
<summary><strong>C. Penambahan kelipatan baris sebagai matriks</strong></summary>

**Catatan:** Pencatatan matriks memperlihatkan satu langkah eliminasi sebagai objek yang bisa dikomposisikan.

**Brief:**
- **Tujuan:** Pembaca mampu membuat E untuk R₂←R₂+kR₁.
- **Poin bahasan:** sumber dan sasaran; invers dengan −k; diagonal satu.
- **Definisi & notasi:** E=[1,0;k,1].
- **Rumus & prosedur:** kalikan EA → cocokkan dua baris → balik dengan mengganti tanda k.
- **Contoh & latihan:** k=−2, A=[2,1;1,1] memberi EA=[2,1;−3,−1].
- **Batas & asumsi:** Baris sumber dan sasaran berbeda sebagaimana Buku 07.
- **Keterkaitan:** Matriks pengali ini menyediakan faktor L pada Bab 17A.

</details>

<details>
<summary><strong>D. Urutan produk operasi elementer</strong></summary>

**Catatan:** Produk jejak menjadi ringkasan langkah yang lebih pendek tetapi tetap dapat diperiksa.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan jejak yang dijalankan berturut-turut.
- **Poin bahasan:** operasi pertama di kanan; Eₖ…E₁A; identitas awal.
- **Definisi & notasi:** bila E₁ lalu E₂ diterapkan, hasil E₂E₁A.
- **Rumus & prosedur:** tulis urutan waktu → letakkan pengali baru di kiri → cek pada A.
- **Contoh & latihan:** A=[2,1;1,1], E₁=P, E₂=diag(2,1) memberi [2,2;2,1].
- **Batas & asumsi:** Jangan menulis E₁E₂A bila urutan aksi yang diminta berlawanan.
- **Keterkaitan:** Ketika hasilnya I, jejak memberikan invers pada Bab 10C.

</details>

<details>
<summary><strong>E. Membedakan ekuivalensi baris dan kesamaan matriks</strong></summary>

**Catatan:** Matriks berbeda dapat mengodekan syarat solusi yang sama ketika ruas kanan ditransformasikan juga.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan informasi yang dijaga operasi elementer.
- **Poin bahasan:** EA tidak harus A; ruang nol tetap; matriks diperbesar ikut.
- **Definisi & notasi:** Ax=b setara EAx=Eb untuk E invertibel.
- **Rumus & prosedur:** kalikan kedua ruas → gunakan E⁻¹ untuk arah balik → bandingkan matriks.
- **Contoh & latihan:** A=[1,2;2,4], E=[1,0;−2,1] memberi EA=[1,2;0,0] ≠ A.
- **Batas & asumsi:** Ekuivalensi sistem bukan klaim ruang kolom tetap sebagai himpunan.
- **Keterkaitan:** Menggunakan ekuivalensi Buku 07 Bab 3 dan mempersiapkan invers Bab 9.

</details>

</details>

<details>
<summary><strong>Bab 9: Invers sebagai pembalik dua arah</strong></summary>

**Catatan:** Mendefinisikan invertibilitas tanpa determinan terlebih dahulu dan menegaskan hipotesis persegi.

<details>
<summary><strong>A. Definisi invers dan verifikasi dua produk</strong></summary>

**Catatan:** Verifikasi langsung dapat mendahului metode menghitung invers sehingga objek yang dicari jelas.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa calon invers dengan identitas.
- **Poin bahasan:** matriks persegi; kiri dan kanan; calon B.
- **Definisi & notasi:** A⁻¹=B berarti AB=BA=Iₙ.
- **Rumus & prosedur:** hitung AB dan BA → bandingkan dengan identitas → simpulkan.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,−1;−1,2] memenuhi kedua produk I₂.
- **Batas & asumsi:** Definisi invers dua sisi untuk matriks persegi; bukan membalik tiap entri.
- **Keterkaitan:** Cara memperoleh B dikembangkan pada Bab 10A–C.

</details>

<details>
<summary><strong>B. Keunikan invers dengan asosiativitas</strong></summary>

**Catatan:** Bukti singkat memperlihatkan fungsi asosiativitas yang sesungguhnya.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua calon invers harus sama.
- **Poin bahasan:** invers kiri dan kanan; pengelompokan; identitas.
- **Definisi & notasi:** bila BA=I dan AC=I maka B=B(AC)=(BA)C=C.
- **Rumus & prosedur:** tulis asumsi → kelompokkan tanpa menukar faktor → simpulkan keunikan.
- **Contoh & latihan:** gunakan dua calon bagi A=[2,1;1,1] dan tunjukkan keduanya wajib [1,−1;−1,2].
- **Batas & asumsi:** Ukuran semua produk harus cocok; kesimpulan tidak berasal dari membandingkan satu entri saja.
- **Keterkaitan:** Menjamin metode reduksi Bab 10B dan adjugat Bab 16B menghasilkan invers sama.

</details>

<details>
<summary><strong>C. Saksi singular dari vektor tak nol</strong></summary>

**Catatan:** Saksi kecil lebih kuat daripada pernyataan bahwa algoritme tertentu kebetulan gagal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan tidak ada invers dengan Av=0,v≠0.
- **Poin bahasan:** konflik v=A⁻¹Av=0; informasi hilang.
- **Definisi & notasi:** singular berarti matriks persegi tidak invertibel.
- **Rumus & prosedur:** cari v tak nol yang dimatikan → andaikan ada invers → turunkan kontradiksi.
- **Contoh & latihan:** A=[1,2;2,4] mematikan v=[−2;1], sehingga tidak invertibel.
- **Batas & asumsi:** Tidak semua matriks singular adalah nol; teori kernel abstrak tetap Buku 09.
- **Keterkaitan:** Kriteria determinan nol memberi tes setara pada Bab 15A.

</details>

<details>
<summary><strong>D. Invers produk dan pembalikan urutan</strong></summary>

**Catatan:** Urutan pembalikan dijelaskan sebagai membatalkan tahap terakhir terlebih dahulu.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan (AB)⁻¹=B⁻¹A⁻¹.
- **Poin bahasan:** kedua faktor invertibel; dua produk identitas; tahap dibatalkan terbalik.
- **Definisi & notasi:** (ABC)⁻¹=C⁻¹B⁻¹A⁻¹.
- **Rumus & prosedur:** kalikan calon dari dua sisi → kelompokkan pasangan invers → jangan menukar faktor.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1], (AB)⁻¹=[3,−5;−1,2].
- **Batas & asumsi:** Faktor harus persegi seukuran dan invertibel.
- **Keterkaitan:** Menyambung aksi berurutan Bab 3E dan solusi AXB=C pada Bab 11C.

</details>

<details>
<summary><strong>E. Transpose, skalar, dan pangkat invers</strong></summary>

**Catatan:** Setiap identitas diturunkan dari calon pembalik, bukan diterima hanya karena mirip aturan skalar.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan tiga identitas invers bersyarat.
- **Poin bahasan:** transpose; skalar tak nol; eksponen negatif.
- **Definisi & notasi:** (Aᵀ)⁻¹=(A⁻¹)ᵀ; (cA)⁻¹=c⁻¹A⁻¹; A⁻ᵏ.
- **Rumus & prosedur:** gunakan produk identitas → transpose atau skalakan → cek syarat.
- **Contoh & latihan:** c=2, A=[2,1;1,1]: (2A)⁻¹=[1/2,−1/2;−1/2,1]; A⁻²=[2,−3;−3,5].
- **Batas & asumsi:** c≠0; A invertibel; pangkat negatif tidak didefinisikan bagi A singular.
- **Keterkaitan:** Menggabungkan transpose Bab 5C, pangkat Bab 6C dan verifikasi Bab 9A.

</details>

</details>

<details>
<summary><strong>Bab 10: Menghitung invers dan batasnya</strong></summary>

**Catatan:** Menerapkan eliminasi warisan sebagai alat memperoleh invers, bukan mengulang pengajaran Gauss dari awal.

<details>
<summary><strong>A. Rumus invers dua kali dua</strong></summary>

**Catatan:** Penyebut diperkenalkan bersama syaratnya agar rumus tidak dipakai pada matriks singular.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan ad−bc sebagai syarat dan penyebut.
- **Poin bahasan:** pertukaran diagonal; lawan tanda luar diagonal; skalar penyebut.
- **Definisi & notasi:** [a,b;c,d]⁻¹=(ad−bc)⁻¹[d,−b;−c,a].
- **Rumus & prosedur:** hitung ad−bc → tolak nol → bentuk calon → verifikasi produk.
- **Contoh & latihan:** [3,1;2,1]⁻¹=[1,−1;−2,3] karena ad−bc=1.
- **Batas & asumsi:** Rumus khusus 2×2; dasar determinan umum menyusul Bab 12–14.
- **Keterkaitan:** Derivasi umum melalui adjugat dibahas Bab 16B.

</details>

<details>
<summary><strong>B. Reduksi matriks diperbesar dengan identitas</strong></summary>

**Catatan:** Identitas adalah kumpulan target kolom yang harus dicapai untuk membangun pembalik.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung A⁻¹ melalui [A|I].
- **Poin bahasan:** n ruas kanan; operasi serentak; blok kiri I.
- **Definisi & notasi:** [A|Iₙ] → [Iₙ|A⁻¹] bila A invertibel.
- **Rumus & prosedur:** gunakan Gauss–Jordan Buku 07 → bawa seluruh kolom identitas → verifikasi hasil.
- **Contoh & latihan:** T=[1,2,0;0,1,3;0,0,1] memberi T⁻¹=[1,−2,6;0,1,−3;0,0,1].
- **Batas & asumsi:** Hanya matriks persegi; algoritme dasar dirujuk, bukan diajarkan ulang.
- **Keterkaitan:** Memakai sudut pandang kolom Bab 3C dan banyak ruas kanan Buku 07 Bab 13.

</details>

<details>
<summary><strong>C. Jejak elementer yang menghasilkan invers</strong></summary>

**Catatan:** Hubungan jejak dan pembalik menjelaskan mengapa membawa identitas bekerja.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pengali total adalah A⁻¹ ketika EA=I.
- **Poin bahasan:** perkalian seluruh jejak; blok kanan; invers dua sisi.
- **Definisi & notasi:** E=Eₖ…E₁ dan EA=Iₙ.
- **Rumus & prosedur:** catat E → cocokkan dengan blok kanan → gunakan invertibilitas persegi → periksa AE.
- **Contoh & latihan:** untuk T Bab 10B, E=[1,−2,6;0,1,−3;0,0,1] memenuhi ET=TE=I₃.
- **Batas & asumsi:** Pada matriks persegi satu invers kiri cukup; buktikan lewat n pivot dan reduksi, bukan menganggap komutatif.
- **Keterkaitan:** Menggunakan produk operasi Bab 8D dan kriteria pivot dari Buku 07.

</details>

<details>
<summary><strong>D. Kegagalan blok kiri menjadi identitas</strong></summary>

**Catatan:** Hasil negatif harus memiliki alasan struktural yang dapat diperiksa di luar jejak perhitungan.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi singularitas saat reduksi invers.
- **Poin bahasan:** pivot kurang dari n; baris nol koefisien; target tidak tercapai.
- **Definisi & notasi:** rank(A)&lt;n melarang A⁻¹.
- **Rumus & prosedur:** reduksi A → hitung pivot → tunjukkan satu target kolom tidak tercapai.
- **Contoh & latihan:** [1,2;2,4] tidak dapat direduksi ke I₂; target e₂ tidak berada pada garis keluaran y=2x.
- **Batas & asumsi:** Tidak membaca blok kanan sebagai invers hanya karena reduksi sudah berhenti.
- **Keterkaitan:** Menghubungkan saksi Bab 9C dengan konsistensi Buku 07 Bab 11.

</details>

<details>
<summary><strong>E. Invers dari identitas polinomial pendek</strong></summary>

**Catatan:** Syarat nilpoten membuat identitas berhingga dan bebas persoalan konvergensi.

**Brief:**
- **Tujuan:** Pembaca mampu membangun invers tanpa reduksi bila tersedia relasi yang tepat.
- **Poin bahasan:** nilpoten; produk teleskopik; calon I−N.
- **Definisi & notasi:** bila N²=O, (I+N)(I−N)=I.
- **Rumus & prosedur:** perluas dua produk → hapus N² → verifikasi pada contoh.
- **Contoh & latihan:** N=[0,1;0,0] memberi (I+N)⁻¹=[1,−1;0,1].
- **Batas & asumsi:** Tidak memakai deret tak hingga atau mengklaim rumus berlaku bila N²≠O.
- **Keterkaitan:** Menggunakan contoh Bab 6D dan membedakannya dari invers I−C pada Bab 20D.

</details>

<details>
<summary><strong>F. Invers satu sisi pada matriks persegi panjang</strong></summary>

**Catatan:** Contoh ukuran berbeda mencegah pembaca memperluas teorema persegi tanpa hipotesis.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan invers kiri, invers kanan dan invers dua sisi.
- **Poin bahasan:** ukuran berbeda; hasil satu identitas; rank.
- **Definisi & notasi:** A=[1,0,0;0,1,0], B=[1,0;0,1;0,0].
- **Rumus & prosedur:** hitung AB dan BA → tulis kedua ukuran → nyatakan batas istilah invers.
- **Contoh & latihan:** AB=I₂ tetapi BA=diag(1,1,0)≠I₃.
- **Batas & asumsi:** Tidak mengajarkan pseudoinvers atau SVD; jangan menerapkan teorema satu sisi persegi di sini.
- **Keterkaitan:** Penegasan domain untuk pembatalan Bab 11D; pseudoinvers milik pembahasan lanjutan di luar buku.

</details>

</details>

<details>
<summary><strong>Bab 11: Persamaan matriks dan penyelesaian sistem</strong></summary>

**Catatan:** Menempatkan invers pada sisi yang benar serta membedakan keberadaan, keunikan dan kompatibilitas.

<details>
<summary><strong>A. Persamaan AX=B dengan pengali kiri</strong></summary>

**Catatan:** Posisi A menentukan sisi tempat pembalik harus bekerja.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan beberapa ruas kanan sebagai satu persamaan.
- **Poin bahasan:** A persegi invertibel; X berbentuk n×p; perkalian kiri.
- **Definisi & notasi:** X=A⁻¹B.
- **Rumus & prosedur:** kurangi suku tambahan jika ada → kalikan kiri → substitusi AX.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1] memberi X=[1,1;−1,0].
- **Batas & asumsi:** Jika A singular, formula tidak tersedia; konsistensi per kolom kembali ke Buku 07.
- **Keterkaitan:** Memakai invers Bab 10 dan menjadi kasus banyak target pada Bab 20B.

</details>

<details>
<summary><strong>B. Persamaan XA=B dengan pengali kanan</strong></summary>

**Catatan:** Dua persamaan serupa menghasilkan jawaban berbeda karena perkalian tidak komutatif.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan persamaan yang variabel matriksnya berada di kiri.
- **Poin bahasan:** ukuran X; kalikan kanan; urutan tetap.
- **Definisi & notasi:** X=BA⁻¹.
- **Rumus & prosedur:** tulis sisi pengali → kalikan kanan → verifikasi XA.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1] memberi X=[−1,3;−1,2].
- **Batas & asumsi:** A harus persegi invertibel; A⁻¹B menjawab persamaan lain.
- **Keterkaitan:** Dibandingkan langsung dengan Bab 11A untuk mencegah pemindahan faktor seperti skalar.

</details>

<details>
<summary><strong>C. Persamaan dua sisi AXB=C</strong></summary>

**Catatan:** Isolasi dilakukan langkah demi langkah agar tidak lahir rumus invers produk dengan urutan keliru.

**Brief:**
- **Tujuan:** Pembaca mampu mengisolasi X dengan dua invers terurut.
- **Poin bahasan:** invers kiri A; invers kanan B; bentuk X.
- **Definisi & notasi:** X=A⁻¹CB⁻¹ bila A,B invertibel.
- **Rumus & prosedur:** kalikan kiri A⁻¹ → kalikan kanan B⁻¹ → substitusi dua sisi.
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1], C=I₂ memberi X=[1,−3;−1,4].
- **Batas & asumsi:** Tidak membalik C tanpa kebutuhan; A,B dapat berbeda ukuran persegi yang cocok dengan X.
- **Keterkaitan:** Menggunakan Bab 9D dan kedua sisi pembatalan Bab 11A–B.

</details>

<details>
<summary><strong>D. Pemulihan hukum pembatalan dengan invers</strong></summary>

**Catatan:** Klaim skalar dipulihkan secara terbatas setelah hipotesisnya dibuat eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pembatalan sah di bawah hipotesis invertibel.
- **Poin bahasan:** AB=AC; BA=CA; sisi pembalik.
- **Definisi & notasi:** A invertibel memberi AB=AC ⇒ B=C.
- **Rumus & prosedur:** kalikan dari sisi yang bersebelahan A → gunakan identitas → simpulkan.
- **Contoh & latihan:** A=[2,1;1,1] dapat dibatalkan; A=[1,0;0,0] pada Bab 4F tidak dapat.
- **Batas & asumsi:** Syarat invertibel cukup; jangan menganggap semua matriks tak nol memenuhi syarat.
- **Keterkaitan:** Menjawab contoh kegagalan Bab 4F dan menyiapkan pembuktian keunikan solusi Bab 11E.

</details>

<details>
<summary><strong>E. Keunikan Ax=b untuk semua ruas kanan</strong></summary>

**Catatan:** Kuantor setiap b harus tertulis agar tidak bercampur dengan hasil satu soal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan x=A⁻¹b sekaligus eksistensi dan keunikan.
- **Poin bahasan:** setiap b; calon solusi; pembatalan; satu b versus semua b.
- **Definisi & notasi:** A invertibel iff Ax=b punya tepat satu solusi untuk setiap b∈ℝⁿ.
- **Rumus & prosedur:** verifikasi A(A⁻¹b)=b → batalkan A pada dua solusi → gunakan n pivot untuk arah balik.
- **Contoh & latihan:** A=[2,1;1,1], b=[5;3] memberi x=[2;1].
- **Batas & asumsi:** Ekuivalensi ini bagi A persegi; suatu sistem tinggi juga dapat unik untuk b tertentu.
- **Keterkaitan:** Kriteria determinan invertibel ditambahkan pada Bab 15A; sistem tinggi sudah ada di Buku 07.

</details>

<details>
<summary><strong>F. Persamaan singular dengan beberapa kolom target</strong></summary>

**Catatan:** Membawa beberapa target tidak menghilangkan kewajiban memeriksa masing-masing.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan kolom kompatibel dan tidak kompatibel.
- **Poin bahasan:** AX=B per kolom; arah homogen; solusi matriks tidak selalu ada.
- **Definisi & notasi:** A=[1,2;2,4] memerlukan b₂ⱼ=2b₁ⱼ bagi setiap j.
- **Rumus & prosedur:** reduksi seluruh B → cek tiap kolom → parameterkan hanya jika semuanya lolos.
- **Contoh & latihan:** B=[3,1;6,2] kompatibel; B=[3,1;6,3] tidak memberi X sama sekali.
- **Batas & asumsi:** Satu kolom target gagal membuat seluruh persamaan matriks tidak punya solusi.
- **Keterkaitan:** Memakai kompatibilitas Buku 07 Bab 13 dan membatasi penggunaan rumus Bab 11A.

</details>

</details>

<details>
<summary><strong>Bab 12: Determinan ukuran kecil dan maknanya</strong></summary>

**Catatan:** Memperkenalkan skalar determinan pada matriks persegi sebelum mengembangkan algoritme dan identitas umumnya.

<details>
<summary><strong>A. Determinan sebagai skalar, bukan matriks</strong></summary>

**Catatan:** Pembedaan jenis keluaran mencegah penyebut dan pembalik matriks saling tertukar.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan hasil det(A) dari A dan inversnya.
- **Poin bahasan:** domain persegi; nilai bertanda; notasi det.
- **Definisi & notasi:** det([a])=a dan det([a,b;c,d])=ad−bc.
- **Rumus & prosedur:** cek persegi → tentukan ukuran kecil → hitung skalar.
- **Contoh & latihan:** A=[2,1;1,1] memberi det(A)=1, bukan matriks [1] sebagai invers A.
- **Batas & asumsi:** Tidak mendefinisikan determinan biasa untuk matriks persegi panjang.
- **Keterkaitan:** Menjadi dasar perhitungan invers Bab 10A dan koefisien pada Bab 16.

</details>

<details>
<summary><strong>B. Determinan dua kali dua dan tanda</strong></summary>

**Catatan:** Pasangan baris terbalik memberi persiapan konkret bagi aturan pertukaran.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung ad−bc dengan urutan yang benar.
- **Poin bahasan:** dua hasil kali; pengurangan; tanda orientasi.
- **Definisi & notasi:** Δ=ad−bc.
- **Rumus & prosedur:** tulis produk diagonal → kurangkan → cek saat baris ditukar.
- **Contoh & latihan:** det([1,2;3,4])=−2, sedangkan det([3,4;1,2])=2.
- **Batas & asumsi:** Tanda negatif sah; jangan mengambil nilai mutlak kecuali menanyakan ukuran geometri.
- **Keterkaitan:** Tanda umum dibuktikan melalui sifat determinan Bab 13A; luas memakai mutlak pada Bab 12E.

</details>

<details>
<summary><strong>C. Rumus enam suku dan Sarrus tiga kali tiga</strong></summary>

**Catatan:** Mnemonik diperbolehkan sesudah domainnya dibatasi secara tegas.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung determinan 3×3 tanpa memperluas aturan ke ukuran lain.
- **Poin bahasan:** tiga suku positif; tiga negatif; batas Sarrus.
- **Definisi & notasi:** det(A)=a₁₁a₂₂a₃₃+a₁₂a₂₃a₃₁+a₁₃a₂₁a₃₂−a₁₃a₂₂a₃₁−a₁₁a₂₃a₃₂−a₁₂a₂₁a₃₃.
- **Rumus & prosedur:** tulis enam suku → beri tanda → jumlahkan → cek metode lain.
- **Contoh & latihan:** G=[1,2,3;0,4,5;1,0,6] mempunyai det(G)=22.
- **Batas & asumsi:** Sarrus hanya 3×3; untuk 4×4 gunakan reduksi atau kofaktor.
- **Keterkaitan:** G dihitung ulang dengan kofaktor pada Bab 14C–D.

</details>

<details>
<summary><strong>D. Determinan nol dan hilangnya informasi</strong></summary>

**Catatan:** Dua pemeriksaan memberi makna pada nol tanpa memerlukan geometri sebagai bukti tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu mengaitkan contoh determinan nol dengan singularitas konkret.
- **Poin bahasan:** kolom proporsional; vektor dimatikan; noninvertibel.
- **Definisi & notasi:** det([1,2;2,4])=0.
- **Rumus & prosedur:** hitung det → temukan v≠0 dengan Av=0 → jelaskan gagal pembalikan.
- **Contoh & latihan:** v=[−2;1] menjadi saksi bagi matriks tersebut.
- **Batas & asumsi:** Contoh tidak menggantikan teorema umum det(A)=0 iff singular yang dibahas Bab 15A.
- **Keterkaitan:** Memakai saksi Bab 9C dan mendahului kriteria umum Bab 15A.

</details>

<details>
<summary><strong>E. Luas sebagai nilai mutlak determinan</strong></summary>

**Catatan:** Tanda dan ukuran dipisahkan agar pembaca tidak menjawab luas negatif.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan faktor ukuran tanpa menghilangkan tanda aljabar.
- **Poin bahasan:** kolom sisi; paralelogram; segitiga separuh.
- **Definisi & notasi:** luas paralelogram=|det([u v])|.
- **Rumus & prosedur:** susun kolom vektor sisi → hitung det → ambil mutlak → bagi dua untuk segitiga.
- **Contoh & latihan:** u=[1;3],v=[2;4] memberi luas 2 dan luas segitiga 1.
- **Batas & asumsi:** Hanya interpretasi ringkas di ℝ²; teori geometri dan perubahan variabel integral tidak diambil alih.
- **Keterkaitan:** Memberi makna bagi faktor skala Bab 15B; aplikasi geometris lebih jauh berada di cabang Geometri.

</details>

</details>

<details>
<summary><strong>Bab 13: Determinan melalui operasi baris</strong></summary>

**Catatan:** Menurunkan hasil segitiga dengan buku besar faktor sehingga ekuivalensi baris tidak disalahartikan sebagai nilai determinan tetap.

<details>
<summary><strong>A. Tiga sifat operasi dan normalisasi</strong></summary>

**Catatan:** Dasar aksiomatik diumumkan agar sifat awal tidak dibuktikan secara melingkar dari rumus yang belum ada.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan karakterisasi determinan secara eksplisit.
- **Poin bahasan:** det(I)=1; tukar tanda; skala satu baris; penambahan kelipatan tetap.
- **Definisi & notasi:** det adalah fungsi unik pada matriks persegi yang memenuhi empat sifat tersebut.
- **Rumus & prosedur:** nyatakan sifat sebagai dasar → terapkan satu per satu → bedakan dari invariansi solusi.
- **Contoh & latihan:** untuk A=[2,1;1,1], pertukaran dua baris mengubah 1 menjadi −1.
- **Batas & asumsi:** Eksistensi/keunikan dapat dibuktikan induktif melalui kofaktor Bab 14; bukan diasumsikan bagi fungsi sembarang.
- **Keterkaitan:** Mengikuti fungsi operasi elementer Bab 8 dan diperkaya konstruksi kofaktor Bab 14.

</details>

<details>
<summary><strong>B. Penskalaan satu baris dan pencatatan faktor</strong></summary>

**Catatan:** Buku besar faktor diarahkan kembali ke matriks awal, bukan berhenti pada angka terakhir.

**Brief:**
- **Tujuan:** Pembaca mampu melacak det sesudah satu baris dikalikan c.
- **Poin bahasan:** det baru c kali lama; pemulihan faktor; c≠0 pada eliminasi.
- **Definisi & notasi:** jika U diperoleh dari A dengan Rᵢ←cRᵢ maka det(U)=c det(A).
- **Rumus & prosedur:** catat c → hitung det matriks baru → bagi c saat kembali ke A.
- **Contoh & latihan:** A=[2,1;1,1], skala baris pertama 2 memberi [4,2;1,1] dengan det 2.
- **Batas & asumsi:** Skala satu baris berbeda dari cA yang menskalakan semua baris.
- **Keterkaitan:** Faktor semua baris menghasilkan rumus Bab 15B.

</details>

<details>
<summary><strong>C. Penambahan kelipatan baris tanpa perubahan</strong></summary>

**Catatan:** Operasi eliminasi yang paling sering dipakai memiliki biaya faktor satu.

**Brief:**
- **Tujuan:** Pembaca mampu menyederhanakan matriks sambil menjaga determinan.
- **Poin bahasan:** baris berbeda; kelipatan; nol target.
- **Definisi & notasi:** det(Rᵢ+kRⱼ)=det(A) untuk i≠j.
- **Rumus & prosedur:** pilih target → ubah seluruh baris → pertahankan nilai det.
- **Contoh & latihan:** [2,1;4,4] dengan R₂←R₂−2R₁ menjadi [2,1;0,2], kedua det 4.
- **Batas & asumsi:** Mengganti baris dengan jumlah yang melibatkan hilangnya koefisien diri tidak otomatis operasi elementer.
- **Keterkaitan:** Menghubungkan jejak elementer Bab 8C dan faktorisasi LU Bab 17A.

</details>

<details>
<summary><strong>D. Determinan segitiga dan diagonal nol</strong></summary>

**Catatan:** Syarat bentuk ditulis sebelum cara cepat agar diagonal tidak dianggap cukup untuk semua matriks.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung hasil kali diagonal dengan syarat bentuk.
- **Poin bahasan:** segitiga atas/bawah; nol diagonal; matriks singular.
- **Definisi & notasi:** det(U)=∏ᵢuᵢᵢ untuk U segitiga.
- **Rumus & prosedur:** cek semua entri di bawah/atas diagonal nol → kalikan diagonal.
- **Contoh & latihan:** det([2,5,1;0,−3,4;0,0,2])=−12.
- **Batas & asumsi:** Tidak memakai hasil kali diagonal pada matriks umum yang belum ditriangulasi.
- **Keterkaitan:** Hasil ini dipakai mengembalikan determinan A pada Bab 13E dan faktor U Bab 17E.

</details>

<details>
<summary><strong>E. Eliminasi dengan pertukaran dan faktor gabungan</strong></summary>

**Catatan:** Contoh memakai kedua jenis biaya sekaligus untuk menguji ketelitian pencatatan.

**Brief:**
- **Tujuan:** Pembaca mampu memulihkan determinan asal dari hasil segitiga.
- **Poin bahasan:** banyak pertukaran s; produk skala q; det(U).
- **Definisi & notasi:** det(A)=(−1)ˢdet(U)/q bila q adalah produk skala baris yang dilakukan.
- **Rumus & prosedur:** catat tiap perubahan → triangulasi → hitung diagonal → koreksi tanda dan faktor.
- **Contoh & latihan:** A=[0,2;3,4], tukar baris lalu skala baris kedua 1/2 memberi U=[3,4;0,1], sehingga det(A)=−6.
- **Batas & asumsi:** Jika tidak ada penskalaan, q=1; jangan mengalikan ulang faktor yang telah dibatalkan.
- **Keterkaitan:** Menjadi pembanding independen bagi ekspansi kofaktor Bab 14 dan PA=LU Bab 17D.

</details>

<details>
<summary><strong>F. Mendeteksi nol dari baris dependen</strong></summary>

**Catatan:** Menemukan hubungan data dapat lebih efektif daripada mengembangkan rumus panjang.

**Brief:**
- **Tujuan:** Pembaca mampu memberikan alasan det nol tanpa perhitungan lengkap.
- **Poin bahasan:** baris sama; kelipatan; kombinasi; baris nol.
- **Definisi & notasi:** kombinasi baris yang menghasilkan baris nol memberi det(A)=0.
- **Rumus & prosedur:** cari relasi → lakukan operasi tak mengubah nol/tidak nol → tunjukkan bentuk singular.
- **Contoh & latihan:** [1,2,3;2,4,6;0,1,1] mempunyai det 0 karena baris kedua dua kali pertama.
- **Batas & asumsi:** Banyak entri tidak nol tidak menjamin det tidak nol.
- **Keterkaitan:** Memakai redundansi Buku 07 dan disatukan dengan kriteria invertibel Bab 15A.

</details>

</details>

<details>
<summary><strong>Bab 14: Minor, kofaktor, dan ekspansi Laplace</strong></summary>

**Catatan:** Membangun rumus rekursif serta strategi memilih baris/kolom dengan tanda yang dapat diaudit.

<details>
<summary><strong>A. Submatriks terhapus dan determinan minor</strong></summary>

**Catatan:** Pembedaan nama matriks dan bilangannya menghindari kesalahan tipe pada ekspansi.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk minor tanpa menukar baris yang tersisa.
- **Poin bahasan:** hapus satu baris dan kolom; urutan tersisa; notasi.
- **Definisi & notasi:** Âᵢⱼ adalah matriks terhapus, Mᵢⱼ=det(Âᵢⱼ).
- **Rumus & prosedur:** tandai i,j → hapus keduanya → pertahankan urutan → hitung det kecil.
- **Contoh & latihan:** untuk G=[1,2,3;0,4,5;1,0,6], M₁₂=det([0,5;1,6])=−5.
- **Batas & asumsi:** Minor di sini bilangan determinan; beberapa sumber menyebut matriks terhapus sebagai minor, sehingga konvensi dicatat.
- **Keterkaitan:** Tanda tambahan diberikan melalui kofaktor Bab 14B.

</details>

<details>
<summary><strong>B. Pola tanda kofaktor dan matriks kofaktor</strong></summary>

**Catatan:** Kasus minor negatif pada posisi negatif menunjukkan dua tanda dapat saling membatalkan.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung Cᵢⱼ dengan tanda posisi.
- **Poin bahasan:** papan tanda; indeks mulai satu; matriks C.
- **Definisi & notasi:** Cᵢⱼ=(−1)ⁱ⁺ʲMᵢⱼ.
- **Rumus & prosedur:** hitung minor → tentukan paritas i+j → beri tanda → susun C.
- **Contoh & latihan:** bagi G Bab 14A, C=[24,5,−4;−12,3,2;−2,−5,4].
- **Batas & asumsi:** Matriks kofaktor belum adjugat sebelum ditranspose.
- **Keterkaitan:** Transpose C membentuk adjugat pada Bab 16A.

</details>

<details>
<summary><strong>C. Ekspansi sepanjang satu baris</strong></summary>

**Catatan:** Ekspansi satu baris menurunkan persoalan ukuran besar menjadi determinan lebih kecil.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung det dengan ΣaᵢⱼCᵢⱼ.
- **Poin bahasan:** baris tetap; pasangan entri-kofaktor; rekursi ukuran.
- **Definisi & notasi:** det(A)=ΣⱼaᵢⱼCᵢⱼ.
- **Rumus & prosedur:** pilih satu baris → hitung suku tak nol → jumlahkan dengan tanda.
- **Contoh & latihan:** baris pertama G memberi 1·24+2·5+3·(−4)=22.
- **Batas & asumsi:** Jangan mengalikan kofaktor dari baris berbeda dengan entri baris yang dipilih.
- **Keterkaitan:** Rumus enam suku Bab 12C merupakan kasus khusus ekspansi ini.

</details>

<details>
<summary><strong>D. Ekspansi sepanjang satu kolom</strong></summary>

**Catatan:** Pengujian dua lintasan mengurangi risiko satu pola salah tanda yang terus terulang.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa hasil sama melalui kolom berbeda.
- **Poin bahasan:** kolom tetap; indeks i berjalan; independensi pilihan.
- **Definisi & notasi:** det(A)=ΣᵢaᵢⱼCᵢⱼ.
- **Rumus & prosedur:** pilih kolom berisi nol → hitung suku tersisa → bandingkan baris.
- **Contoh & latihan:** kolom pertama G memberi 1·24+0·(−12)+1·(−2)=22.
- **Batas & asumsi:** Kesamaan pilihan ekspansi adalah teorema, bukan dugaan dari satu contoh.
- **Keterkaitan:** Hubungan baris/kolom dijelaskan melalui transpose determinan pada Bab 15E.

</details>

<details>
<summary><strong>E. Ekspansi jarang untuk ukuran empat</strong></summary>

**Catatan:** Ukuran empat memaksa pemilihan metode yang tidak bergantung mnemonik tiga diagonal.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan banyak nol untuk mengurangi kerja rekursif.
- **Poin bahasan:** baris jarang; minor 3×3; pemilihan strategi.
- **Definisi & notasi:** det(diag(G,2))=2 det(G).
- **Rumus & prosedur:** pilih baris terakhir → sisakan minor G → hitung → cek reduksi.
- **Contoh & latihan:** diag([1,2,3;0,4,5;1,0,6],2) mempunyai det 44.
- **Batas & asumsi:** Tidak memperluas Sarrus ke 4×4; identitas blok umum dibahas sesudahnya.
- **Keterkaitan:** Hasil cocok dengan determinan blok diagonal pada Bab 18A.

</details>

<details>
<summary><strong>F. Konstruksi dan keunikan fungsi determinan</strong></summary>

**Catatan:** Bab ini menutup alasan bahwa empat sifat dasar benar-benar menentukan satu fungsi.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun argumen induksi bagi sifat determinan.
- **Poin bahasan:** basis ukuran satu; multilinear per baris; alternasi; normalisasi.
- **Definisi & notasi:** mulai det([a])=a dan gunakan ekspansi kolom pertama secara rekursif.
- **Rumus & prosedur:** buktikan multilinear dengan induksi → buktikan nol bila dua baris sama dan tanda pertukaran → cek det(I)=1 → gunakan reduksi untuk keunikan.
- **Contoh & latihan:** fungsi yang hanya mengalikan diagonal gagal pada [0,1;1,0] karena memberi 0 alih-alih −1.
- **Batas & asumsi:** Bukti harus mencakup baris pertama dan baris lain dalam rekursi; contoh angka bukan bukti eksistensi.
- **Keterkaitan:** Mengisi dasar teoretis Bab 13A; multilinear digunakan untuk Cramer pada Bab 16D.

</details>

</details>

<details>
<summary><strong>Bab 15: Identitas determinan dan syarat invertibel</strong></summary>

**Catatan:** Menyatukan reduksi dan sifat fungsi untuk memperoleh identitas yang sah serta menolak analogi penjumlahan.

<details>
<summary><strong>A. Determinan tak nol ekuivalen invertibel</strong></summary>

**Catatan:** Tiga bahasa yang telah dipelajari kini disatukan tanpa menganggap det sebagai algoritme tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan det(A)≠0 iff rank(A)=n iff A invertibel.
- **Poin bahasan:** n pivot; diagonal segitiga; invers dari identitas.
- **Definisi & notasi:** A∈ℝ^{n×n} dan rank(A) jumlah pivot.
- **Rumus & prosedur:** reduksi dengan operasi invertibel → bedakan pivot penuh dan baris nol → gunakan Bab 10B.
- **Contoh & latihan:** [2,1;1,1] invertibel karena det 1; [1,2;2,4] tidak karena det 0.
- **Batas & asumsi:** Teorema untuk A persegi; tidak dipakai untuk menentukan konsistensi semua sistem singular hanya dari det.
- **Keterkaitan:** Menggabungkan Bab 9C, Bab 10B–D, dan rank dari Buku 07.

</details>

<details>
<summary><strong>B. Skala seluruh matriks dan homogenitas derajat n</strong></summary>

**Catatan:** Kasus matriks kecil mematahkan dugaan bahwa determinan linear terhadap seluruh matriks.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan det(cA)=cⁿdet(A).
- **Poin bahasan:** n baris terskala; c=0; perbedaan satu baris.
- **Definisi & notasi:** A:n×n memberi det(cA)=cⁿdet(A).
- **Rumus & prosedur:** terapkan sifat skala pada setiap baris → kalikan faktor → tangani c=0.
- **Contoh & latihan:** A=[2,1;1,1] memberi det(2A)=4, bukan 2.
- **Batas & asumsi:** n≥1; pangkat n berasal dari jumlah baris, bukan banyak entri.
- **Keterkaitan:** Dibandingkan dengan skala satu baris Bab 13B dan contoh penjumlahan Bab 15F.

</details>

<details>
<summary><strong>C. Determinan produk melalui matriks elementer</strong></summary>

**Catatan:** Pemisahan kasus menjaga bukti dari pembagian oleh bilangan yang mungkin nol.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan det(AB)=det(A)det(B).
- **Poin bahasan:** faktor singular; faktor invertibel; jejak elementer.
- **Definisi & notasi:** untuk A,B:n×n, det(AB)=det(A)det(B).
- **Rumus & prosedur:** bila B singular gunakan v≠0 yang dimatikan B → AB singular; bila B invertibel gunakan karakterisasi fungsi det(CB)/det(B).
- **Contoh & latihan:** A=[2,1;1,1], B=[1,2;0,1] memberi det(AB)=1·1=1.
- **Batas & asumsi:** Pembuktian kasus singular tidak membagi det(B); kesamaan determinan tidak berarti AB=BA.
- **Keterkaitan:** Menjadi dasar det invers/pangkat pada Bab 15D dan determinan blok Bab 18D.

</details>

<details>
<summary><strong>D. Determinan invers dan pangkat</strong></summary>

**Catatan:** Kasus nol dan negatif dipisahkan agar notasi pangkat tidak menyembunyikan domain.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung det(A⁻¹) serta det(Aᵏ) dengan hipotesis tepat.
- **Poin bahasan:** produk identitas; eksponen negatif; A⁰.
- **Definisi & notasi:** det(A⁻¹)=1/det(A); det(Aᵏ)=det(A)ᵏ.
- **Rumus & prosedur:** gunakan AA⁻¹=I → kalikan berulang → catat syarat untuk k&lt;0.
- **Contoh & latihan:** D=diag(2,3) memberi det(D⁻¹)=1/6 dan det(D²)=36.
- **Batas & asumsi:** A⁰=I untuk semua A; rumus det(A)⁰ tidak dipakai sebagai angka 0⁰ jika A singular.
- **Keterkaitan:** Memakai invers Bab 9E dan produk determinan Bab 15C.

</details>

<details>
<summary><strong>E. Determinan transpose dan operasi kolom</strong></summary>

**Catatan:** Alat hitung determinan lebih luas daripada operasi yang boleh diterapkan pada sistem tanpa pelabelan ulang.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan aturan kolom dari det(Aᵀ)=det(A).
- **Poin bahasan:** transpose; tanda pertukaran kolom; skala kolom.
- **Definisi & notasi:** det(Aᵀ)=det(A).
- **Rumus & prosedur:** buktikan melalui karakterisasi atau ekspansi → terjemahkan operasi kolom menjadi baris transpose.
- **Contoh & latihan:** G=[1,2,3;0,4,5;1,0,6] dan Gᵀ keduanya det 22.
- **Batas & asumsi:** Operasi kolom untuk menghitung det tidak otomatis mempertahankan himpunan solusi Ax=b dengan label tetap.
- **Keterkaitan:** Memakai transpose Bab 5C dan batas operasi kolom Buku 07 Bab 3F.

</details>

<details>
<summary><strong>F. Determinan jumlah bukan jumlah determinan</strong></summary>

**Catatan:** Pembaca menghubungkan contoh gagal dengan lokasi tepat dari syarat yang dilanggar.

**Brief:**
- **Tujuan:** Pembaca mampu membuat contoh tandingan dan menjelaskan multilinear per baris.
- **Poin bahasan:** perubahan banyak baris; suku silang; bukan aditif global.
- **Definisi & notasi:** det(A+B) umumnya tidak sama det(A)+det(B).
- **Rumus & prosedur:** ambil A=B=I₂ → hitung kedua sisi → bedakan dari perubahan satu baris.
- **Contoh & latihan:** det(I₂+I₂)=4 sedangkan det(I₂)+det(I₂)=2.
- **Batas & asumsi:** Tidak menolak linearitas pada satu baris ketika baris lain tetap.
- **Keterkaitan:** Menggunakan multilinear Bab 14F dan homogenitas Bab 15B.

</details>

</details>

<details>
<summary><strong>Bab 16: Adjugat dan aturan Cramer</strong></summary>

**Catatan:** Menggunakan kofaktor untuk identitas teoretis serta sistem kecil tanpa mengklaimnya sebagai algoritme numerik unggul.

<details>
<summary><strong>A. Adjugat sebagai transpose kofaktor</strong></summary>

**Catatan:** Matriks yang tampak hampir sama dapat gagal menjadi calon pembalik bila transpose terlewat.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk adj(A) dengan indeks yang benar.
- **Poin bahasan:** matriks kofaktor C; transpose; indeks terbalik.
- **Definisi & notasi:** adj(A)=Cᵀ.
- **Rumus & prosedur:** hitung C → transpose → cek posisi luar diagonal.
- **Contoh & latihan:** A=[3,1;2,1] memiliki C=[1,−2;−1,3] dan adj(A)=[1,−1;−2,3].
- **Batas & asumsi:** Adjugat bukan adjoint konjugat; istilah dibedakan dari materi kompleks.
- **Keterkaitan:** Memakai Bab 14B dan menyediakan numerator invers pada Bab 16B.

</details>

<details>
<summary><strong>B. Identitas adjugat termasuk kasus singular</strong></summary>

**Catatan:** Pemisahan identitas dan operasi pembagian membuat kasus batas tetap bermakna.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan A adj(A)=adj(A)A=det(A)I.
- **Poin bahasan:** diagonal dari ekspansi; luar diagonal dari baris/kolom berulang.
- **Definisi & notasi:** bila det(A)≠0, A⁻¹=adj(A)/det(A).
- **Rumus & prosedur:** baca entri produk → gunakan ekspansi untuk diagonal → gunakan dua baris sama untuk luar diagonal.
- **Contoh & latihan:** untuk A=[1,2;2,4], adj(A)=[4,−2;−2,1] dan kedua produk nol.
- **Batas & asumsi:** Identitas tetap berlaku saat singular, tetapi pembagian det tidak diperbolehkan.
- **Keterkaitan:** Menggabungkan Bab 13F, Bab 14C dan syarat invertibel Bab 15A.

</details>

<details>
<summary><strong>C. Cramer pada sistem dua dan tiga variabel</strong></summary>

**Catatan:** Penggantian satu kolom membedakan koefisien yang diminta tanpa menyusun seluruh invers.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung koordinat solusi dengan penggantian kolom.
- **Poin bahasan:** Aⱼ dari kolom j diganti b; penyebut bersama.
- **Definisi & notasi:** xⱼ=det(Aⱼ)/det(A) untuk det(A)≠0.
- **Rumus & prosedur:** cek det(A) → ganti satu kolom dengan b tanpa mengubah yang lain → hitung rasio → substitusi.
- **Contoh & latihan:** A=[2,1;1,1], b=[5;3]: det(A₁)=2, det(A₂)=1, sehingga x=[2;1].
- **Batas & asumsi:** Tidak mengganti baris; metode dipakai untuk sistem kecil eksak.
- **Keterkaitan:** Konsistensi dan verifikasi merujuk Bab 11E serta Buku 07.

</details>

<details>
<summary><strong>D. Pembuktian Cramer melalui multilinear kolom</strong></summary>

**Catatan:** Bukti menonjolkan mekanisme pemilihan satu suku alih-alih hafalan rasio.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa numerator memilih tepat satu bobot.
- **Poin bahasan:** b=Σxₖaₖ; kolom berulang; suku tersisa j.
- **Definisi & notasi:** det(Aⱼ)=xⱼdet(A).
- **Rumus & prosedur:** ganti kolom j dengan b → uraikan multilinear → semua k≠j memuat kolom sama → bagi det(A).
- **Contoh & latihan:** terapkan argumen simbolik untuk j=2 pada A=[2,1;1,1] dan b=[5;3].
- **Batas & asumsi:** Keunikan telah dijamin det(A)≠0; sampel bukan pengganti argumen umum.
- **Keterkaitan:** Memakai Bab 14F, operasi kolom Bab 15E, dan batas pembagian Bab 15A.

</details>

<details>
<summary><strong>E. Mengapa Cramer tidak mengklasifikasi semua kasus singular</strong></summary>

**Catatan:** Kasus sangat degenerat memperlihatkan kelemahan kriteria yang sering dipakai tanpa syarat.

**Brief:**
- **Tujuan:** Pembaca mampu menolak inferensi tak hingga dari semua numerator nol.
- **Poin bahasan:** penyebut nol; contoh rank rendah; kembali ke eliminasi.
- **Definisi & notasi:** rasio 0/0 tidak mendefinisikan solusi.
- **Rumus & prosedur:** cek det nol → jangan membagi → uji kompatibilitas dengan rank atau persamaan asal.
- **Contoh & latihan:** A=O₂₂,b=[1;0] membuat det(A),det(A₁),det(A₂) semuanya nol tetapi Ax=b tidak konsisten.
- **Batas & asumsi:** Singular dapat kosong atau tak hingga; gunakan Buku 07, bukan pola numerator saja.
- **Keterkaitan:** Melengkapi kompatibilitas Bab 11F dan kriteria rank Buku 07 Bab 10.

</details>

</details>

<details>
<summary><strong>Bab 17: Faktorisasi segitiga secara aljabar eksak</strong></summary>

**Catatan:** Mengemas jejak eliminasi menjadi LU atau PA=LU pada contoh kecil, tanpa algoritme numerik produksi.

<details>
<summary><strong>A. Membangun L dari satu pengali eliminasi</strong></summary>

**Catatan:** Faktor L menyimpan pembalikan operasi, bukan menyalin tanda dari E secara membuta.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh A=LU dari E A=U.
- **Poin bahasan:** invers E; diagonal L satu; pengali positif kembali.
- **Definisi & notasi:** A=[2,1;4,4], E=[1,0;−2,1].
- **Rumus & prosedur:** hitung U=EA → bentuk L=E⁻¹ → kalikan LU untuk memeriksa.
- **Contoh & latihan:** L=[1,0;2,1], U=[2,1;0,2], LU=A.
- **Batas & asumsi:** Contoh tanpa pertukaran; tidak mengklaim semua A memiliki LU tanpa pivot.
- **Keterkaitan:** Memakai matriks elementer Bab 8C dan menyediakan sistem bertingkat Bab 17C.

</details>

<details>
<summary><strong>B. Urutan invers jejak dan faktor bawah</strong></summary>

**Catatan:** Contoh bawah menyorot perubahan baris antara yang memengaruhi pengali berikutnya.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan L sebagai invers produk eliminasi.
- **Poin bahasan:** E₂E₁A=U; L=E₁⁻¹E₂⁻¹; pengali bawah.
- **Definisi & notasi:** jejak k operasi memberi L=E₁⁻¹…Eₖ⁻¹ bila tidak membutuhkan permutasi.
- **Rumus & prosedur:** balik urutan produk → gabungkan pengali bawah → cek hasil.
- **Contoh & latihan:** A=[1,0,0;2,1,0;3,4,1] memerlukan tiga penghilangan entri bawah dan memberi L=A,U=I₃; pengali terakhir perlu mempertimbangkan baris yang telah berubah.
- **Batas & asumsi:** Tidak menyatakan angka setiap posisi L selalu salinan langsung satu jejak yang memakai pertukaran.
- **Keterkaitan:** Menggunakan pembalikan invers Bab 9D dan membatasi generalisasi sebelum Bab 17D.

</details>

<details>
<summary><strong>C. Menyelesaikan Ly=b lalu Ux=y</strong></summary>

**Catatan:** Perantara y bukan solusi x dan perlu diberi nama agar dua tahap tidak tertukar.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan faktor yang sama pada target berbeda.
- **Poin bahasan:** substitusi maju; substitusi balik; y perantara.
- **Definisi & notasi:** A=LU memberi LUx=b, Ly=b dan Ux=y.
- **Rumus & prosedur:** selesaikan sistem bawah → selesaikan sistem atas → uji Ax.
- **Contoh & latihan:** A=[2,1;4,4], b=[5;12] memberi y=[5;2], x=[2;1].
- **Batas & asumsi:** Substitusi dasar sudah dipelajari Buku 07; di sini fokus kegunaan faktor yang disimpan.
- **Keterkaitan:** Banyak target dapat menggunakan L,U yang sama seperti gagasan Buku 07 Bab 13.

</details>

<details>
<summary><strong>D. Pertukaran dan bentuk PA=LU</strong></summary>

**Catatan:** Kegagalan membawa permutasi ke b adalah kesalahan model sistem, bukan kesalahan faktorisasi semata.

**Brief:**
- **Tujuan:** Pembaca mampu menjaga permutasi ruas kanan ketika LU perlu pertukaran.
- **Poin bahasan:** P A; P b; perubahan urutan; P⁻¹=Pᵀ.
- **Definisi & notasi:** PA=LU memberi Ly=Pb lalu Ux=y.
- **Rumus & prosedur:** pilih P dari pertukaran → faktorkan PA → ubah b dengan P yang sama → verifikasi.
- **Contoh & latihan:** A=[0,1;2,3], P=[0,1;1,0], L=I₂,U=[2,3;0,1], b=[1;5] memberi x=[1;1].
- **Batas & asumsi:** Contoh hanya pertukaran sederhana; tidak mengimplementasikan pivoting numerik atau algoritme PLU umum.
- **Keterkaitan:** Menggabungkan Bab 8A, Bab 8E dan penempatan ruas kanan Buku 07.

</details>

<details>
<summary><strong>E. Determinan dari faktor segitiga dan permutasi</strong></summary>

**Catatan:** Rumus singkat berasal dari identitas produk sehingga faktor yang hilang dapat ditelusuri.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung det(A) dari PA=LU.
- **Poin bahasan:** det(P)=±1; det(L)=1; diagonal U.
- **Definisi & notasi:** det(A)=det(P)∏uᵢᵢ bila L unit bawah dan P permutasi.
- **Rumus & prosedur:** hitung tanda P → kalikan diagonal U → cocokkan metode langsung.
- **Contoh & latihan:** A=[0,1;2,3] pada Bab 17D mempunyai det −2.
- **Batas & asumsi:** Unit diagonal L harus dinyatakan; bila L tidak unit, det(L) harus ikut.
- **Keterkaitan:** Memakai Bab 13D dan Bab 15C; dibandingkan buku besar operasi Bab 13E.

</details>

</details>

<details>
<summary><strong>Bab 18: Invers blok dan komplemen Schur</strong></summary>

**Catatan:** Mengembangkan pengayaan blok dengan syarat invertibilitas tertulis pada setiap langkah pembagian.

<details>
<summary><strong>A. Invers dan determinan blok diagonal</strong></summary>

**Catatan:** Dua pernyataan serupa dipisahkan menurut hipotesis yang sungguh diperlukan.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan dua blok independen.
- **Poin bahasan:** A,D persegi; invers masing-masing; produk det.
- **Definisi & notasi:** diag(A,D)⁻¹=diag(A⁻¹,D⁻¹), det=det(A)det(D).
- **Rumus & prosedur:** cek kedua blok invertibel untuk invers → kalikan blok → hitung det.
- **Contoh & latihan:** diag([2],I₂) mempunyai invers diag([1/2],I₂) dan det 2.
- **Batas & asumsi:** Rumus determinan tetap sah bila satu blok singular; rumus invers tidak.
- **Keterkaitan:** Memperluas struktur blok Bab 7C dengan identitas produk Bab 15C.

</details>

<details>
<summary><strong>B. Eliminasi blok dan definisi Schur</strong></summary>

**Catatan:** Rumus diturunkan dari persamaan agar lokasi setiap faktor dapat diaudit lewat ukuran.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan S=D−CA⁻¹B dari persamaan blok.
- **Poin bahasan:** A invertibel; ukuran S; eliminasi variabel x.
- **Definisi & notasi:** Ax+By=f,Cx+Dy=g ⇒ Sy=g−CA⁻¹f.
- **Rumus & prosedur:** isolasi x=A⁻¹(f−By) → substitusi → jaga urutan faktor.
- **Contoh & latihan:** A=2I₂,B=C=I₂,D=3I₂ memberi S=(5/2)I₂.
- **Batas & asumsi:** A harus invertibel untuk definisi berbasis A ini; D tidak harus invertibel.
- **Keterkaitan:** Menggunakan Bab 7B dan persamaan pengali kiri Bab 11A.

</details>

<details>
<summary><strong>C. Invers blok segitiga</strong></summary>

**Catatan:** Tanda dan urutan blok silang berasal dari persamaan, bukan analogi kebalikan entri.

**Brief:**
- **Tujuan:** Pembaca mampu membangun pembalik matriks dengan satu blok silang.
- **Poin bahasan:** A,D invertibel; blok −A⁻¹BD⁻¹.
- **Definisi & notasi:** [A B;0 D]⁻¹=[A⁻¹ −A⁻¹BD⁻¹;0 D⁻¹].
- **Rumus & prosedur:** tetapkan blok diagonal pembalik → tentukan blok silang dari produk nol → cek dua sisi.
- **Contoh & latihan:** [2,1;0,3]⁻¹=[1/2,−1/6;0,1/3].
- **Batas & asumsi:** Urutan faktor tidak diubah; A dan D boleh berbeda ukuran persegi.
- **Keterkaitan:** Menerapkan Bab 7D dan menjadi kasus C=0 dalam faktorisasi Bab 18D.

</details>

<details>
<summary><strong>D. Determinan blok melalui faktorisasi Schur</strong></summary>

**Catatan:** Faktorisasi memberi bukti sekaligus cara memeriksa syarat, bukan rumus tunggal yang harus dipercaya.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan det(M)=det(A)det(S) di bawah syarat A invertibel.
- **Poin bahasan:** M=[A B;C D]; S=D−CA⁻¹B; faktor unit segitiga.
- **Definisi & notasi:** M=[I 0;CA⁻¹ I]diag(A,S)[I A⁻¹B;0 I].
- **Rumus & prosedur:** kalikan tiga faktor → gunakan determinan faktor unit satu → peroleh rumus.
- **Contoh & latihan:** M=[2I₂ I₂;I₂ 3I₂] mempunyai det 25.
- **Batas & asumsi:** S boleh singular untuk rumus det; jangan menulis det(AD−BC) tanpa syarat komutatif.
- **Keterkaitan:** Menjawab contoh tandingan Bab 7E dan memakai multiplicativity Bab 15C.

</details>

<details>
<summary><strong>E. Menyelesaikan sistem blok dengan syarat tambahan</strong></summary>

**Catatan:** Pembalikan sistem blok memerlukan syarat tambahan yang tidak diperlukan sekadar menghitung determinan.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh x,y ketika A dan S invertibel.
- **Poin bahasan:** Sy=g−CA⁻¹f; x=A⁻¹(f−By); verifikasi dua persamaan.
- **Definisi & notasi:** bila A,S invertibel maka M invertibel.
- **Rumus & prosedur:** hitung ruas kanan tereduksi → selesaikan y → pulihkan x → uji kedua blok.
- **Contoh & latihan:** M Bab 18D dengan f=[3;3],g=[4;4] memberi x=[1;1],y=[1;1].
- **Batas & asumsi:** Jika A invertibel dan S singular, M singular; sistem dapat kosong atau tak hingga menurut kompatibilitas, bukan diselesaikan dengan S⁻¹.
- **Keterkaitan:** Menggabungkan Bab 18B–D dan kriteria solusi unik Bab 11E.

</details>

</details>

<details>
<summary><strong>Bab 19: Matriks berparameter dan kasus singular</strong></summary>

**Catatan:** Menggunakan determinan untuk menemukan parameter kritis lalu kembali ke sistem asal untuk mengklasifikasi solusi pada titik kritis.

<details>
<summary><strong>A. Domain invers dari polinomial determinan</strong></summary>

**Catatan:** Pencarian domain harus dilakukan sebelum rumus pecahan dianggap berlaku untuk semua t.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan nilai parameter yang mengizinkan invers.
- **Poin bahasan:** t tetap; det polinomial; nilai kritis.
- **Definisi & notasi:** A(t)=[t,1;1,t], det=t²−1.
- **Rumus & prosedur:** hitung det simbolik → faktorkan → tulis t≠1,−1 → cek nilai acuan.
- **Contoh & latihan:** t=2 memberi A⁻¹=(1/3)[2,−1;−1,2].
- **Batas & asumsi:** Parameter adalah koefisien tetap per matriks; teori polinomial karakteristik bukan di sini.
- **Keterkaitan:** Memakai Bab 10A dan pembagian kasus Buku 07 Bab 12.

</details>

<details>
<summary><strong>B. Rumus invers dengan pengecualian eksplisit</strong></summary>

**Catatan:** Verifikasi simbolik membuktikan satu keluarga sekaligus, sedangkan nilai contoh hanya pemeriksa tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun A(t)⁻¹ dan memverifikasi identitas simbolik.
- **Poin bahasan:** adjugat polinomial; penyebut t²−1; dua produk.
- **Definisi & notasi:** A(t)⁻¹=(t²−1)⁻¹[t,−1;−1,t].
- **Rumus & prosedur:** kalikan numerator dengan A → dapatkan (t²−1)I → bagi hanya di domain sah.
- **Contoh & latihan:** t=0 memberi [0,1;1,0] sebagai inversnya sendiri.
- **Batas & asumsi:** Tidak menyederhanakan faktor dengan menghapus nilai parameter yang tetap perlu dianalisis.
- **Keterkaitan:** Menggunakan identitas adjugat Bab 16B dan domain Bab 19A.

</details>

<details>
<summary><strong>C. Sistem pada dua parameter kritis</strong></summary>

**Catatan:** Ruas kanan harus tetap diperiksa setelah parameter singular ditemukan.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi Ax=b ketika rumus invers tidak tersedia.
- **Poin bahasan:** t=1; t=−1; kompatibilitas b.
- **Definisi & notasi:** b=[1;1] memberi kasus berbeda pada dua nilai kritis A(t).
- **Rumus & prosedur:** t=1: x+y=1; t=−1: −x+y=1 dan x−y=1 konflik → tulis keluarga atau kosong.
- **Contoh & latihan:** pada t=1, (x,y)=(1−s,s); pada t=−1 tidak ada solusi.
- **Batas & asumsi:** det nol hanya memberi noninvertibel, bukan langsung memberi status konsistensi bagi b tertentu.
- **Keterkaitan:** Memakai klasifikasi rank Buku 07 dan batas Cramer Bab 16E.

</details>

<details>
<summary><strong>D. Pengaruh ruas kanan pada parameter yang sama</strong></summary>

**Catatan:** Data yang berubah harus diidentifikasi agar kesimpulan dari satu sistem tidak dipinjam ke sistem lain.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan dua b untuk matriks singular tetap.
- **Poin bahasan:** keluaran yang dicapai; konflik; pangkal berubah.
- **Definisi & notasi:** A(−1)=[−1,1;1,−1].
- **Rumus & prosedur:** bandingkan b=[1;1] dan b=[1;−1] → reduksi masing-masing.
- **Contoh & latihan:** b=[1;−1] memberi (x,y)=(s,1+s), berbeda dari konflik untuk b=[1;1].
- **Batas & asumsi:** Tidak menganggap det sebagai fungsi dari b; det hanya milik A.
- **Keterkaitan:** Menggunakan Bab 11F dan gagasan banyak ruas kanan Buku 07 Bab 13.

</details>

<details>
<summary><strong>E. Parameter dalam struktur segitiga</strong></summary>

**Catatan:** Struktur menyederhanakan perhitungan tetapi tidak menghapus kewajiban menyatakan domain.

**Brief:**
- **Tujuan:** Pembaca mampu memanfaatkan bentuk untuk mendeteksi nilai kritis tanpa membagi pivot prematur.
- **Poin bahasan:** diagonal t dan t−2; faktor det; entri silang.
- **Definisi & notasi:** U(t)=[t,1;0,t−2], det=t(t−2).
- **Rumus & prosedur:** baca det → pisahkan t=0,2 → tulis invers hanya untuk t lain.
- **Contoh & latihan:** t=3 memberi U⁻¹=[1/3,−1/3;0,1].
- **Batas & asumsi:** Adanya entri silang 1 tidak menyelamatkan invertibilitas saat salah satu diagonal nol.
- **Keterkaitan:** Menggabungkan determinan segitiga Bab 13D dan invers segitiga Bab 18C.

</details>

<details>
<summary><strong>F. Determinan kecil tidak cukup mengukur kepekaan</strong></summary>

**Catatan:** Ukuran determinan bergantung skala sehingga tidak menjadi skor universal kestabilan.

**Brief:**
- **Tujuan:** Pembaca mampu menyangkal pengukuran kondisi hanya dari besar det.
- **Poin bahasan:** skala; dua matriks; galat data relatif.
- **Definisi & notasi:** det(εI₂)=ε² meski penskalaan seragam; diag(ε,1/ε) berdet 1.
- **Rumus & prosedur:** bandingkan arah penskalaan → hitung invers → pisahkan det dari kondisi.
- **Contoh & latihan:** ε=1/1000: det(εI₂)=1/1000000 sedangkan det(diag(ε,1/ε))=1.
- **Batas & asumsi:** Tidak mendefinisikan ambang kondisi numerik; teori norm/kondisi dan algoritmenya di Ilmu Komputer.
- **Keterkaitan:** Melanjutkan peringatan residu versus galat Buku 07 Bab 17 dan membatasi interpretasi rumus invers Bab 16.

</details>

</details>

<details>
<summary><strong>Bab 20: Tugas integratif dan pemilihan metode</strong></summary>

**Catatan:** Memadukan operasi, invers, faktor dan determinan dalam masalah baru dengan bukti domain serta pemeriksaan akhir yang terpisah.

<details>
<summary><strong>A. Rangkaian dua tahap dengan data persegi panjang</strong></summary>

**Catatan:** Tugas menuntut kesesuaian ukuran serta kesesuaian nilai secara bersamaan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan hasil produk dan menjelaskan arti urutan tahap.
- **Poin bahasan:** ukuran tahap; aksi pada masukan; verifikasi satu produk lengkap.
- **Definisi & notasi:** R=[1,0,2;0,1,1], Q=[1,2;0,1;1,0].
- **Rumus & prosedur:** tentukan RQ → gunakan pada x → bandingkan R(Qx).
- **Contoh & latihan:** RQ=[3,2;1,1], x=[2;1] menghasilkan [8;3].
- **Batas & asumsi:** Interpretasi sekadar agregasi linear; tidak mengklaim data empiris atau model statistik.
- **Keterkaitan:** Mengintegrasikan Bab 3A–E dan audit lokal Bab 3F.

</details>

<details>
<summary><strong>B. Beberapa target dengan satu invers yang disimpan</strong></summary>

**Catatan:** Pemeriksaan setiap kolom mencegah satu target benar menutupi kesalahan target lain.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan AX=B dan memeriksa seluruh kolom.
- **Poin bahasan:** tiga target; invers bersama; residu matriks.
- **Definisi & notasi:** A=[3,1;2,1], B=[4,1,0;3,0,1].
- **Rumus & prosedur:** hitung A⁻¹ sekali → kalikan seluruh B → uji AX=B.
- **Contoh & latihan:** X=[1,1,−1;1,−2,3].
- **Batas & asumsi:** Invers bukan rekomendasi metode numerik produksi; ini latihan eksak ukuran kecil.
- **Keterkaitan:** Memakai Bab 10A, Bab 11A dan sudut pandang kolom Bab 3C.

</details>

<details>
<summary><strong>C. Audit hasil invers dan determinan yang saling terkait</strong></summary>

**Catatan:** Tugas menguji batas daya informasi determinan secara langsung.

**Brief:**
- **Tujuan:** Pembaca mampu mendeteksi calon pembalik salah meskipun determinannya cocok.
- **Poin bahasan:** syarat produk identitas; det calon; perlu tidak cukup.
- **Definisi & notasi:** det(B)=1/det(A) syarat perlu, bukan cukup bagi B=A⁻¹.
- **Rumus & prosedur:** cek determinan calon → hitung AB → tolak bila bukan I.
- **Contoh & latihan:** A=[2,1;1,1], calon B=I₂ berdet 1 sama dengan det(A⁻¹), tetapi AB=A≠I₂.
- **Batas & asumsi:** Kesamaan satu invariant tidak membuktikan kesamaan matriks.
- **Keterkaitan:** Menggabungkan Bab 9A, Bab 15D, dan sikap audit Bab 3F.

</details>

<details>
<summary><strong>D. Model masukan internal tanpa deret tak hingga</strong></summary>

**Catatan:** Keluaran diuji terhadap persamaan asal dan batas makna besaran, bukan hanya hasil perkalian invers.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan x=Cx+d melalui I−C secara eksak.
- **Poin bahasan:** total masukan; kebutuhan internal; persamaan baru.
- **Definisi & notasi:** (I−C)x=d.
- **Rumus & prosedur:** bentuk I−C → cek invertibel → cari x → substitusi ke model awal.
- **Contoh & latihan:** C=diag(1/2,1/3), d=[2;2] memberi x=[4;3].
- **Batas & asumsi:** Angka adalah model mainan; tidak menyatakan semua C nonnegatif menghasilkan invers nonnegatif atau proses konvergen.
- **Keterkaitan:** Memakai Bab 11E dan membedakan invers eksak dari deret terbatas Bab 10E.

</details>

<details>
<summary><strong>E. Sistem terpartisi dengan pemeriksaan Schur</strong></summary>

**Catatan:** Partisi yang sesuai membuat setiap objek tereduksi tetap memiliki ukuran jelas.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan sistem tiga variabel lewat blok kecil.
- **Poin bahasan:** blok A 2×2; blok D 1×1; pemulihan variabel.
- **Definisi & notasi:** M=[2,0,1;0,2,1;1,1,2], b=[3;3;4].
- **Rumus & prosedur:** partisi A=2I₂ → hitung S=1 → selesaikan y → pulihkan x → cek Mz.
- **Contoh & latihan:** z=[1;1;1] dan det(M)=4.
- **Batas & asumsi:** Syarat A invertibel dicek; tidak mengasumsikan semua partisi matriks invertibel memiliki A invertibel.
- **Keterkaitan:** Mengintegrasikan Bab 7A, Bab 18B–E dan kriteria det Bab 15A.

</details>

<details>
<summary><strong>F. Klasifikasi lengkap dan pembandingan metode</strong></summary>

**Catatan:** Tugas akhir meminta alasan metode dan domain selain angka jawaban.

**Brief:**
- **Tujuan:** Pembaca mampu memilih antara invers, Cramer, faktor dan eliminasi berdasarkan domain.
- **Poin bahasan:** matriks singular; det; biaya hitungan tangan; verifikasi.
- **Definisi & notasi:** A(t)=[1,t;0,1−t], b=[2;1].
- **Rumus & prosedur:** det=1−t → t≠1 gunakan invers/Cramer → t=1 uji baris terakhir → cek formula.
- **Contoh & latihan:** t≠1: y=1/(1−t),x=2−t/(1−t); t=1 konflik 0=1.
- **Batas & asumsi:** Tidak mengklaim Cramer tercepat untuk sistem besar; saat singular kembali ke prinsip Buku 07.
- **Keterkaitan:** Menggabungkan Bab 11E, Bab 16C–E, Bab 17 dan pembagian kasus Bab 19.

</details>

</details>
