# Bekal riset Buku 20 — Ekstensi Lapangan: Konstruksi, Kedalaman, dan Normalitas

**Batas asli:** Batas: konstruksi ekstensi lapangan, kedalaman, klosur aljabar, dan sifat normal. Korespondensi Galois serta solvabilitas di Buku 21; lapangan hingga khusus di Buku 22.

**Status:** riset selektif, bukan Blueprint/Brief final; pembuktian tidak otomatis terverifikasi oleh contoh.

## R04-B20-T01 — Adjoin akar sebagai quotient, bukan simbol bebas
- **Layak:** Menghubungkan ekstensi ke struktur field yang benar-benar dibangun.
- **Inti:** Jika p monik irreducible di F[x], F[x]/(p) field, kelas α memenuhi p(α)=0 dan basis 1,α,…,α^(n−1).
- **Batas:** Harus irreducible; untuk α algebraic, gunakan minimal polynomial. F[α]=F(α) perlu alasan quotient field.
- **Ide lokal:** Ide lokal Q(√2): (1+α)^−1=α−1 sebab α²=2; x²−2 irreducible atas Q.
- **Miskonsepsi:** Quotient oleh polinomial sembarang selalu field.
- **Pemilik/rujukan:** Buku 18 pemilik quotient/isomorfisme; Buku 22 konstruksi finite fields khusus.
- **Sumber:** R04-S01, R04-S04; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B20-T02 — Tower law dan basis produk
- **Layak:** Dimensi di Buku 09 mendapat aplikasi aljabar yang nyata.
- **Inti:** Jika F⊂E⊂K berderajat hingga, [K:F]=[K:E][E:F]; basis produk membuktikan spanning serta independensi.
- **Batas:** Tak cukup mengalikan derajat masing-masing generator atas F; elemen kedua bisa sudah ada di E.
- **Ide lokal:** Ide lokal Q(√2,√3) berderajat 4 dengan basis 1,√2,√3,√6; bandingkan Q(√2,√8)=Q(√2) berderajat 2.
- **Miskonsepsi:** Dua generator berderajat 2 selalu menghasilkan derajat 4.
- **Pemilik/rujukan:** Buku 20 pemilik derajat; korespondensi subfield/subgrup milik Buku 21.
- **Sumber:** R04-S04; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B20-T03 — Normal, splitting field dan algebraic closure dibedakan
- **Layak:** Mencegah penggunaan istilah tertutup untuk ekstensi yang hanya algebraic.
- **Inti:** Normal berarti setiap irreducible F[x] yang punya akar di E split di E. Splitting field serta algebraic closure unik hingga F-isomorfisme, tidak literal/canonical.
- **Batas:** Definisi relative algebraic closure dalam E berbeda dari algebraic closure absolut. Keberadaan/keunikan klosur baru terbaca pernyataannya.
- **Ide lokal:** Ide lokal Q(∛2)⊂R tidak normal atas Q sebab dua akar lain x³−2 nonreal; Q(√2) normal.
- **Miskonsepsi:** Algebraic⇒normal; algebraic closure of Q adalah C; isomorfisme unik karena field isomorfik.
- **Pemilik/rujukan:** Normalitas dipakai Buku 21; tidak membangun geometri penggaris-jangka.
- **Sumber:** R04-S04, R04-S05; bagian terbaca pada `sumber_riset_r04.json`.
