# Bekal riset Buku 38 — Algoritma Simbolik: Manipulasi Polinomial, Faktorisasi Simbolik, dan Basis Gröbner

**Batas asli:** Batas: algoritma atas struktur aljabar — GCD dan faktorisasi simbolik polinomial, serta basis Gröbner; teori faktorisasi polinomialnya sendiri menjadi milik Buku 05. Teori komutatif pendukungnya di Buku 24–25; implementasi perangkat lunak dan analisis numerik menjadi milik cabang Ilmu Komputer.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Contoh pendidikan bukan parameter kriptografi produksi.

## R07-B38-T01 — Euclidean division dan gcd harus menyebut coefficient domain
- **Layak:** Algoritma sama dapat sah di field tetapi gagal ketika leading coefficient nonunit.
- **Inti:** Di k[x] dengan k field, f=qg+r dan deg r<deg g; Euclid mengulang remainder dan menormalkan gcd monic. Sumber Sage menegaskan dispatch/backend bergantung base ring.
- **Batas:** g≠0; Q[x] dipakai untuk contoh. Pembagian Z[x] berbeda: jangan memaksakan 1/2 sebagai integer. Bukti algoritma umum/termination lengkap belum dibaca dari buku teori [PERLU VERIFIKASI].
- **Ide lokal:** f=x³−2x+1,g=x²−1: remainder−x+1, gcd monic x−1. Bandingkan pembagian x oleh 2x: sah Q[x] dengan quotient1/2, tidak di Z[x].
- **Miskonsepsi:** Gcd selalu polynomial asli tanpa unit normalization; koefisien ring tidak berpengaruh pada prosedur.
- **Pemilik/rujukan:** Teori faktor Buku05 dan Euclidean domains Buku19 prasyarat; fokus algoritma, bukan implementasi/performance benchmark.
- **Sumber:** R07-S12; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B38-T02 — Faktorisasi exact dan modular tidak sama dengan akar numerik
- **Layak:** Memilih domain adalah keputusan matematis sebelum menekan factor.
- **Inti:** Factor source mengembalikan unit dan irreducible factors over base ring. Hasil berubah antara Q, finite field dan approximate real/complex; perkalian ulang memeriksa identity tetapi belum membuktikan irreducibility.
- **Batas:** Pakai exact coefficients. Transfer faktor mod p ke characteristic0 perlu syarat/algoritma lifting, bukan copy; Hensel/Berlekamp/Zassenhaus penuh belum dibaca [PERLU VERIFIKASI].
- **Ide lokal:** x⁴−1=(x−1)(x+1)(x²+1) di Q[x]; di F2[x] menjadi (x+1)^4. x²+1 irreducible di Q (tanpa rational root), tidak di C.
- **Miskonsepsi:** Faktor mod2 langsung memberi faktor Q; menghitung approximate roots sudah membuktikan exact irreducibility.
- **Pemilik/rujukan:** Buku05 memiliki teori akar/faktor; Buku38 menangani domain-aware algorithm dan certificates, bukan analisis numerik.
- **Sumber:** R07-S12; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B38-T03 — Gröbner basis mengubah membership dari dugaan menjadi certificate
- **Layak:** Remainder nonzero terhadap generator sembarang bukan bukti nonmembership.
- **Inti:** Di Q[x,y], fixed global monomial order, GB memiliki leading ideal yang sama dengan ideal asli; reduced GB unik untuk order itu. Normal form terhadap GB nol iff membership.
- **Batas:** Urutan monomial harus disebut; degree-bounded output belum otomatis complete GB. Bukti Buchberger criterion/termination dan elimination theorem umum [PERLU VERIFIKASI].
- **Ide lokal:** Lex x>y, I=<xy−1,y²−1>. S-polynomial y(xy−1)−x(y²−1)=x−y, GB={x−y,y²−1}. x−y tidak tereduksi oleh generator awal tetapi anggota I. Elimination memberi y²−1 dan titik (1,1),(−1,−1) atas Q.
- **Miskonsepsi:** Setiap generating set adalah GB; nonzero remainder terhadap set sembarang membuktikan bukan anggota; satu GB untuk semua orders.
- **Pemilik/rujukan:** Teori ideal/Noetherian Buku24–25 dan affine geometry Buku27 prasyarat; di Buku38 fokus algoritma dan certificate.
- **Sumber:** R07-S13; lihat lingkup pada `sumber_riset_r07.json`.
