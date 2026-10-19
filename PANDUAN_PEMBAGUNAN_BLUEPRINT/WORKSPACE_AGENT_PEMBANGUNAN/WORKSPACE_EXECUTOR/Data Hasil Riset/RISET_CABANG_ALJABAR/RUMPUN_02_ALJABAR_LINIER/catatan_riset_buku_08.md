# Riset spesifik Buku 08 — Matriks dan Determinan

## Identitas dan keputusan cakupan

Judul dan batas awal Buku 08 dipertahankan di spec. Buku 07 menjadi prasyarat eliminasi/rank; pembahasan ini menambah aljabar matriks, bukan menyalin kursus SPL. Ruang vektor abstrak dan transformasi milik Buku 09; spektrum dan bentuk kanonik milik Buku 11. LU dan Schur di sini hanya aljabar eksak kecil dengan pemeriksaan langsung, bukan implementasi numerik, analisis kestabilan, SVD atau pseudoinvers. Luas hanya interpretasi singkat determinan, bukan pengambilalihan Geometri.

## Cara riset dan jejak pemakaian

Pencarian dilakukan khusus untuk matrix multiplication, matrix inverse, determinants, cofactors, elementary matrices, PA=LU dan Schur complement. Pembacaan langsung ILA, catatan MIT 18.06, dan catatan Gubner menjadi dasar. URL `https://textbooks.math.gatech.edu/ila/determinants.html` menghasilkan 404; diganti URL aktual §4.1–4.3 dari navigasi sumber. Halaman gagal tidak dihitung sebagai dukungan riset.

Ledger `sumber_riset.json` menambah R02-S8–S15 tanpa mengubah status sumber lama. Bagian yang benar-benar dibaca dicatat, tidak menyatakan semua bab/PDF sudah diverifikasi. R02-S15 hanya pembanding bermasalah, bukan sumber teorema di Blueprint. Rujukan pada Bab/Sub Bab di spec adalah dukungan konsep/metode; contoh angka dan bukti elementer dikembangkan lokal. Trace, polinomial matriks dan contoh idempoten menggunakan derivasi lokal dari aturan perkalian, bukan klaim topik itu dibahas eksplisit pada semua sumber.

## Fakta operasional yang digunakan

1. S8 §3.4: AB terdefinisi untuk m×n dan n×p, hasil m×p. Asosiatif mengubah kurung, bukan urutan. Hasil kali nol dan gagal pembatalan dapat terjadi meskipun faktor tak nol. Ini dipakai Bab 1–4 dan domain persamaan Bab 11.
2. S9 §3.5: inverse didefinisikan dua sisi untuk persegi; [A|I] menghasilkan [I|A⁻¹] bila pivot koefisien penuh. Invers hasil kali membalik urutan; satu sisi tidak cukup untuk mempersegi-panjangkan teorema. Dipakai Bab 9–11.
3. S10 §4.1: det adalah fungsi skalar pada matriks persegi; pergantian baris mengubah tanda, penskalaan baris memberi faktor, penggantian baris dengan tambah kelipatan baris lain menjaga nilai. Formula kembali ke asal harus membagi produk faktor skala, bukan mengalikannya. Dipakai Bab 12–15 dan 17.
4. S10 membedakan penentuan unik fungsi melalui sifat/reduksi dari bukti bahwa fungsi itu memang ada. Blueprint memberi konstruksi rekursif dan argumen sifat pada Bab 14F; tidak menyatakan keberhasilan satu jalur eliminasi membuktikan eksistensi secara otomatis.
5. S11 §4.2: sumber memakai minor untuk matriks terhapus; Blueprint menetapkan Âᵢⱼ sebagai matriks terhapus dan Mᵢⱼ sebagai determinannya, sehingga kedua konvensi tidak tertukar. Adjugat adalah Cᵀ, bukan C. Identitas A adj(A)=det(A)I tetap benar saat singular; rumus inverse/Cramer memerlukan det≠0. Semua numerator nol tidak cukup mengklasifikasi kasus rank rendah. Dipakai Bab 14 dan 16.
6. S12 §4.3: ukuran geometris memakai mutlak det, sementara nilai aljabar boleh negatif. Tidak meluas ke Jacobian/integral.
7. S13: catatan MIT memakai PA=LU, L unit bawah, tanda P dan diagonal U untuk det. Klaim efisiensi Cramer/kofaktor tidak diambil sebagai rekomendasi numerik produksi. Tidak memakai determinan kecil sebagai indikator kondisi universal; contoh penskalaan seragam versus anisotropik di Bab 19F memisahkan konsep.
8. S14 §1: M=[A B;C D]=[I 0;CA⁻¹ I]diag(A,S)[I A⁻¹B;0 I] dengan S=D−CA⁻¹B, A invertibel. Perkalian faktor diverifikasi lokal. Rumus det tidak memerlukan S invertibel; penyelesaian unik melalui inverse S memerlukannya. Rumus umum det(AD−BC) tanpa komutativitas ditolak melalui contoh tandingan Bab 7E.

## Temuan yang tidak diteruskan mentah

Ekstraksi ILA mengubah simbol ≠ menjadi rangkaian huruf; contoh tidak disalin dari rendering tersebut. Catatan MIT menyebut singularitas dan pivot tetapi tidak setiap kalimatnya merupakan formulasi teorema yang lengkap untuk semua matriks. Bukti multiplicativity di Blueprint memisahkan B singular sebelum memakai det(CB)/det(B).

Laman personal S15 menampilkan eliminasi berbasis D dengan ruas kanan tidak berukuran benar jika B dihilangkan. Formula yang benar dari Ax+By=f dan Cx+Dy=g ialah (A−BD⁻¹C)x=f−BD⁻¹g, bukan f−D⁻¹g. Blueprint memilih eliminasi berbasis A dan memeriksa langsung S y=g−CA⁻¹f. Status laman personal tidak disamakan dengan materi kuliah resmi; tidak ada klaim kesalahan PDF yang tidak terlihat pasti dari ekstraksi.

## Data authoring dan pemeriksaan

`field_brief_buku_08.txt` berisi field, Catatan dan Keterkaitan khusus tiap Sub Bab. `bangun_buku_08.py` menyusun `brief_buku_08.json` dan `spec_buku_08.json` secara idempoten. Target hanya ditulis `blueprint_tools run`. Contoh rasional ditautkan lewat `numeric_ref` ke registry `contoh_angka_08.json`; skrip pemeriksa membedakan ilustrasi numerik dari pembuktian simbolik umum. Pembuktian umum tetap tertulis sebagai tugas prosedural, bukan diklaim sudah dibuktikan oleh pengujian beberapa nilai.
