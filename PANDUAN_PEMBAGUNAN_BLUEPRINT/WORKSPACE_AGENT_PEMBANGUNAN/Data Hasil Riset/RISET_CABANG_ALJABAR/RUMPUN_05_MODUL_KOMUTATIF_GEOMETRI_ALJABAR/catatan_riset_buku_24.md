# Bekal riset Buku 24 — Gelanggang Noetherian: Ideal Primer, Dekomposisi, dan Teorema Basis Hilbert

**Batas asli:** Batas: gelanggang Noetherian, ideal primer, dekomposisi primer, dan teorema Basis Hilbert. Dasar ideal serta hasil bagi di Buku 18; lokalisasi dan spektrum di Buku 25.

**Status:** riset selektif, bukan Blueprint/Brief; contoh lokal tidak mengesahkan teorema umum.

## R05-B24-T01 — Noetherian bukan semua ideal principal
- **Layak:** ACC menjelaskan berhentinya proses generator.
- **Inti:** Noetherian iff setiap ideal finitely generated iff setiap rantai naik ideal stabil.
- **Batas:** Ring komutatif ber-1. Banyak generator boleh lebih dari satu; jangan menyamakan dengan PID.
- **Ide lokal:** Ring k[x1,x2,…] tidak Noetherian: ideal (x1,…,xn) naik ketat karena x_(n+1) tidak masuk ideal sebelumnya.
- **Miskonsepsi:** Semua ring polinomial selalu Noetherian meski variabel tak hingga.
- **Pemilik/rujukan:** Dasar ideal Buku 18 dan UFD/PID Buku 19 adalah prasyarat, bukan kursus ulang.
- **Sumber:** R05-S02; lingkup pada `sumber_riset_r05.json`.

## R05-B24-T02 — Hilbert basis dan arah rantai
- **Layak:** Teorema kuat tetapi tidak mengatakan semua proses ideal berhenti.
- **Inti:** Jika R Noetherian maka R[x] Noetherian; induksi untuk finitely many variables. Bukti sumber memakai leading coefficients dan ACC.
- **Batas:** Jumlah variabel hingga; tidak menyimpulkan descending chain condition.
- **Ide lokal:** k[x] Noetherian, tetapi (x)⊋(x²)⊋(x³)⊋… turun ketat.
- **Miskonsepsi:** Noetherian berarti semua rantai naik maupun turun stabil.
- **Pemilik/rujukan:** Lokalisasi Noetherian cukup dirujuk ke Buku 25; Gröbner bukan di sini.
- **Sumber:** R05-S02; lingkup pada `sumber_riset_r05.json`.

## R05-B24-T03 — Komponen tertanam tidak tampak sebagai komponen himpunan
- **Layak:** Contoh pendek menyaring klaim dokumentasi yang terlalu luas.
- **Inti:** Di k[x,y], I=(x²,xy)=(x)∩(x²,y); radicals komponen adalah (x) dan (x,y). Yang kedua embedded.
- **Batas:** Primary=primer; prime=prima. Komponen kedua primer karena quotient≅k[x]/(x²), semua nol-pembagi nilpoten. Ini derivasi lokal; bukti existence/uniqueness general primary decomposition belum dibaca.
- **Ide lokal:** Uji membership monomial dan lihat underlying zero set tetap x=0, bukan garis ditambah komponen irreducible titik baru.
- **Miskonsepsi:** Semua associated primes adalah komponen irreducible variety; semua primary components unik.
- **Pemilik/rujukan:** Buku 24 pemilik dekomposisi primer; Buku 25 memakai prime spectrum, Buku 27 memakai himpunan aljabar.
- **Sumber:** R05-S06, R05-S02; lingkup pada `sumber_riset_r05.json`.
