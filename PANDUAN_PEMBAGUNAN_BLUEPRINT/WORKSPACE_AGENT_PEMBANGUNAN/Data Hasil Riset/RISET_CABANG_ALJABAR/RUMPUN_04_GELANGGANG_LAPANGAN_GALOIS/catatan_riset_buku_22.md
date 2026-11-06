# Bekal riset Buku 22 — Lapangan Hingga: Struktur Orde Terhingga dan Polinomial Primitif

**Batas asli:** Batas: struktur dan konstruksi lapangan hingga, polinomial primitif, serta sifat orde terhingga. Aplikasi kripto dan kode di Buku 34–37; kongruensi elementer tetap milik cabang Teori Bilangan.

**Status:** riset selektif, bukan Blueprint/Brief final; pembuktian tidak otomatis terverifikasi oleh contoh.

## R04-B22-T01 — Lapangan orde p^n bukan Z/(p^n)
- **Layak:** Konstruksi kecil membedakan cardinality dan characteristic.
- **Inti:** Finite field punya orde p^n dan characteristic p; field berorde p^n unik hingga isomorfisme. F4=F2[x]/(x²+x+1).
- **Batas:** p prima, n≥1, modulus irreducible. Z4 bukan F4; bukan keunikan representasi literal.
- **Ide lokal:** Ide lokal α²=α+1 di F4, α³=1; semua tiga elemen nonnol punya invers, sedangkan 2²=0 di Z4.
- **Miskonsepsi:** Field orde 4 bercharacteristic 4; uniqueness berarti kedua implementasi punya elemen literal sama.
- **Pemilik/rujukan:** Buku 20 pemilik konstruksi umum quotient; di sini semua operasi finite.
- **Sumber:** R04-S06; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B22-T02 — Irreducible tidak sama dengan primitive
- **Layak:** Tandingan yang penting untuk naskah dan penggunaan perangkat lunak.
- **Inti:** Primitive polynomial monik irreducible degree n berarti root menghasilkan F_(q^n)^×, ord=q^n−1; field generator belum tentu multiplicative generator.
- **Batas:** q prime power; nonzero root. Dokumentasi Sage dibaca, tidak dieksekusi dan tidak dijadikan bukti umum.
- **Ide lokal:** Ide lokal di F2, f=x⁴+x³+x²+x+1 irreducible tetapi root berorde 5, bukan 15; g=x⁴+x+1 menghasilkan root berorde 15. Uji irreducibility lewat pembagi monik degree 1/2.
- **Miskonsepsi:** Semua irreducible adalah primitive; keluaran gen() otomatis primitive.
- **Pemilik/rujukan:** Kripto/kode milik Buku 34–37; tidak membangun aplikasi AES/BCH di sini.
- **Sumber:** R04-S06, R04-S07; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B22-T03 — Frobenius dan subfield melalui titik tetap
- **Layak:** Menghubungkan finite arithmetic dengan korespondensi secara terukur.
- **Inti:** x↦x^p automorfisme finite field; subfield F_(p^m) dalam F_(p^n) ada tepat saat m|n dan unik; akar x^(p^m)−x menentukan titik tetap.
- **Batas:** Kondisi divisibility untuk subfield, bukan sekadar cardinality lebih kecil. Argumen Frobenius dari freshmans-dream/injektif finite; rujuk Galois Buku 21.
- **Ide lokal:** Ide lokal F16 dengan modulus x⁴+x+1: hitung empat titik tetap x⁴=x (F4) dan dua titik tetap x²=x (F2).
- **Miskonsepsi:** F_(p^m) selalu subfield F_(p^n) saat m<n.
- **Pemilik/rujukan:** Buku 22 pemilik finite-field specialization; orbit/permutation umum milik Buku 15.
- **Sumber:** R04-S06, R04-S05; bagian terbaca pada `sumber_riset_r04.json`.
