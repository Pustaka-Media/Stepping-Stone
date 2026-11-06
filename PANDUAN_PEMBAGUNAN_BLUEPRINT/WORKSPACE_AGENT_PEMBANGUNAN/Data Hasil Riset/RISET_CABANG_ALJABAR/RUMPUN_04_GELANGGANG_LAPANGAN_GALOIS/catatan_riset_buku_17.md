# Bekal riset Buku 17 — Gelanggang dan Subgelanggang: Struktur Dua Operasi dan Contoh Klasik

**Batas asli:** Batas: definisi gelanggang, contoh klasik, dan subgelanggang. Ideal, kernel, serta hasil bagi di Buku 18; sifat lanjut seperti Noetherian dan dekomposisi primer di Buku 24.

**Status:** riset selektif, bukan Blueprint/Brief final; pembuktian tidak otomatis terverifikasi oleh contoh.

## R04-B17-T01 — Konvensi 1 mengubah contoh subgelanggang
- **Layak:** Mencegah dua definisi sah bercampur tanpa disadari.
- **Inti:** Bedakan ring tanpa syarat 1, ring beridentitas, dan subring unital yang berbagi 1; uji subring tak kosong dengan r−s serta rs.
- **Batas:** AATA tidak mewajibkan subring mengandung 1; konvensi naskah perlu diputuskan sebelum membangun.
- **Ide lokal:** Ide lokal 2Z di Z: subring nonunital, tetapi bukan subring unital dengan 1 yang sama.
- **Miskonsepsi:** Subring otomatis mewarisi identitas ambient.
- **Pemilik/rujukan:** Buku 17 pemilik definisi/konvensi; ideal dan kernel ditunda Buku 18.
- **Sumber:** R04-S01; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B17-T02 — Nol-pembagi, unit dan idempoten bukan satu sifat
- **Layak:** Contoh kecil menolak inferensi pembatalan yang salah.
- **Inti:** Di ring komutatif, unit tidak nol-pembagi; ab=ac hanya memberi b=c bila a dapat dibatalkan. Idempoten e²=e tidak harus 0 atau 1 bila bukan domain.
- **Batas:** Unit memerlukan ring dengan 1; domain komutatif, 1≠0 dan tanpa nol-pembagi.
- **Ide lokal:** Ide lokal Z12: 3·4=0; unit {1,5,7,11}; idempoten {0,1,4,9}; 6²=0 meskipun 6≠0.
- **Miskonsepsi:** Setiap elemen tak nol memiliki invers; semua idempoten hanya 0 dan 1 pada setiap ring.
- **Pemilik/rujukan:** Buku 19 memperdalam domain; hasil bagi Z12 tidak dikonstruksi ulang di sini.
- **Sumber:** R04-S01; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B17-T03 — Matriks sebagai ring, bukan otomatis division ring
- **Layak:** Memakai bekal aljabar linier untuk menjelaskan struktur dua operasi.
- **Inti:** M2(Q) ring beridentitas nonkomutatif; E12²=0 dan E12E21=E11≠E22=E21E12.
- **Batas:** Sifat perkalian berasal operasi matriks Buku 08; jangan menyamakan division ring dan field.
- **Ide lokal:** Ide lokal hitung empat produk matrix units 2×2; subring matriks segitiga atas tertutup selisih/produk.
- **Miskonsepsi:** Bukan komutatif berarti bukan ring; setiap matriks tak nol invertibel.
- **Pemilik/rujukan:** Hanya pemakaian Buku 08, bukan pengajaran ulang invers/determinan; struktur lanjut Noetherian Buku 24.
- **Sumber:** R04-S01; bagian terbaca pada `sumber_riset_r04.json`.
