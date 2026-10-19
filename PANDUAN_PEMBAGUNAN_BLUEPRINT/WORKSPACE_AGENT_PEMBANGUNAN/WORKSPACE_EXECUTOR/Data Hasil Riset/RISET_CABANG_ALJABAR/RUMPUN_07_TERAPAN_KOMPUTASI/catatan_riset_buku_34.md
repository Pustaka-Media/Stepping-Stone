# Bekal riset Buku 34 — Teori Kode Aljabar: Kode Linear, Kode Siklik, dan Koreksi Kesalahan

**Batas asli:** Batas: teori kode aljabar — kode linear, kode siklik, jarak Hamming, dan batas koreksinya. Dasar lapangan hingga di Buku 22; kanal komunikasi serta implementasi sistem menjadi milik cabang Matematika Terapan dan cabang Ilmu Komputer.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Contoh pendidikan bukan parameter kriptografi produksi.

## R07-B34-T01 — Syndrome mengidentifikasi error, bukan pesan
- **Layak:** Menghubungkan kernel matriks dengan koreksi kesalahan konkret.
- **Inti:** C=ker H di F2^7, kolom H adalah tujuh vektor nonzero F2³. Untuk r=c+e, Hr=He; jika at most one bit error, syndrome sama kolom posisi error.
- **Batas:** Pakai column vectors dan full-rank H 3×7; syndrome nol hanya menjamin r∈C, bukan pasti tidak ada error tanpa batas bobot error.
- **Ide lokal:** Enumerasi C menghasilkan 16 codewords. Coba semua 16×7 single-bit flips. Error pada posisi 1,2 punya syndrome sama dengan error posisi 3 (kolom dibaca sebagai integer 1..7).
- **Miskonsepsi:** Syndrome selalu menyebut jumlah error; syndrome nol berarti transmisi pasti bersih.
- **Pemilik/rujukan:** Aljabar linear Buku07–09 prasyarat. Model kanal/probabilitas dan implementasi decoding milik Matematika Terapan/CS.
- **Sumber:** R07-S01; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B34-T02 — Jarak minimum dan disjoint Hamming balls membatasi kemampuan kode
- **Layak:** Batas koreksi didapat dari geometri diskret, bukan ukuran matriks saja.
- **Inti:** d_min=3 memberi koreksi satu error via nearest-neighbor dan deteksi sampai dua error. Counting lokal: disjoint balls radius t mensyaratkan |C|Σ(i=0..t) binomial(n,i)(q−1)^i≤q^n.
- **Batas:** Finite q-ary block code; jaminan koreksi untuk semua pola bobot≤t, bukan probabilitas kanal atau koreksi/deteksi ganda serentak oleh decoder yang sama. Generalisasi floor((d−1)/2) dari triangle inequality adalah derivasi lokal.
- **Ide lokal:** Kode H sebelumnya [7,4,3] memenuhi 16(1+7)=128=2^7. Dua bit errors bisa membuat decoder satu-error miscorrect meskipun membership test mendeteksinya.
- **Miskonsepsi:** Semakin banyak codewords selalu semakin baik tanpa tradeoff redundancy; kode d=3 pasti mengoreksi dua error.
- **Pemilik/rujukan:** Batas Hamming dibahas sebagai batas kode; probabilitas kegagalan kanal dan Shannon theory tidak diambil alih.
- **Sumber:** R07-S01; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B34-T03 — Kode siklik sebagai ideal dalam Fq[x]/(x^n−1)
- **Layak:** Menautkan pergeseran posisi dengan struktur aljabar, bukan sekadar tabel bit.
- **Inti:** Codewords direpresentasikan polinomial degree<n; cyclic shift adalah kali x modulo x^n−1. Monic generator g membagi x^n−1 dan dimension=n−deg g.
- **Batas:** Contoh gcd(n,q)=1 mengikuti scope implementasi Sage yang dibaca; repeated-root codes bukan mustahil secara matematika tetapi tidak didalami. Bukti klasifikasi ideal quotient umum [PERLU VERIFIKASI].
- **Ide lokal:** Di F2, n=7, g=x³+x+1 (parameter juga dipakai dokumentasi Sage); enumerasi lokal 16 m*g dengan deg m<4, cek closure shift dan d_min=3. Koordinat kode ini tidak diasumsikan sama dengan H topik pertama.
- **Miskonsepsi:** Setiap g degree<n menghasilkan cyclic code n−deg g; software restriction gcd(n,q)=1 adalah definisi cyclic code.
- **Pemilik/rujukan:** Finite fields Buku22 dan quotient Buku18 prasyarat; BCH/RS lanjut perlu sumber tersendiri, bukan otomatis tercakup.
- **Sumber:** R07-S02; lihat lingkup pada `sumber_riset_r07.json`.
