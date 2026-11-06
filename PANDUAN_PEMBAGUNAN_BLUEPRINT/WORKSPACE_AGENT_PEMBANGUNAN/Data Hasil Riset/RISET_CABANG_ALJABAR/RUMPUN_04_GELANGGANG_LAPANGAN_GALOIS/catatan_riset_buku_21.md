# Bekal riset Buku 21 — Teori Galois: Kaitan Lapangan dan Grup serta Solvabilitas Persamaan

**Batas asli:** Batas: korespondensi Galois, lapangan tetap, dan penerapannya pada solvabilitas persamaan. Faktorisasi polinomial dasar di Buku 05; teori bilangan atas lapangan ekstensi menjadi milik cabang Teori Bilangan.

**Status:** riset selektif, bukan Blueprint/Brief final; pembuktian tidak otomatis terverifikasi oleh contoh.

## R04-B21-T01 — Korespondensi Galois membalik inklusi
- **Layak:** Peta subfield menjadi konkret melalui automorfisme tanda.
- **Inti:** Untuk finite Galois E/F, K↦Gal(E/K) membalik inklusi; [E:K]=|Gal(E/K)|. Gunakan kasus F=Q yang memenuhi batas teorema sumber.
- **Batas:** Sumber fundamental-galois menyatakan base finite atau characteristic zero dan extension finite normal; separability terjamin di konteks itu. Jangan buang syarat Galois.
- **Ide lokal:** Ide lokal E=Q(√2,√3), Gal≅V4: pembalikan tanda √2 mempertahankan Q(√3), pembalikan keduanya mempertahankan Q(√6).
- **Miskonsepsi:** Subfield lebih besar memberi subgroup lebih besar.
- **Pemilik/rujukan:** Buku 20 pemilik derajat/normal; Buku 16 prasyarat grup abelian.
- **Sumber:** R04-S05; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B21-T02 — Banyak automorfisme dapat lebih kecil dari derajat
- **Layak:** Tandingan terhadap korespondensi tanpa hipotesis.
- **Inti:** Automorfisme F memetakan akar ke akar konjugat yang berada dalam field; splitting field separable memiliki jumlah automorfisme sama dengan derajat.
- **Batas:** Finite normal+separable diperlukan untuk versi korespondensi penuh.
- **Ide lokal:** Ide lokal Q(∛2)/Q berderajat 3 tetapi hanya identitas karena field real tak memuat dua akar nonreal; bandingkan quadratic Q(√2) dengan dua automorfisme.
- **Miskonsepsi:** Setiap ekstensi derajat n memiliki n automorfisme.
- **Pemilik/rujukan:** Tandingan normalitas dirujuk ke Buku 20, di sini fokus akibat terhadap automorfisme.
- **Sumber:** R04-S05; bagian terbaca pada `sumber_riset_r04.json`.

## R04-B21-T03 — Solvabilitas radikal: arah implikasi harus jujur
- **Layak:** Menghindari klaim semua quintic mustahil atau klaim iff dari bukti satu arah.
- **Inti:** Di characteristic zero, solvable by radicals⇒Galois group solvable; konstruksi tower radikal/normal menghubungkan deret subgrup.
- **Batas:** Sumber node yang dibaca membuktikan arah perlu. Converse dan kriteria penuh belum dibaca: [PERLU VERIFIKASI] sebelum menulis iff.
- **Ide lokal:** Ide lokal x⁵−1: selain akar 1, bagi x⁴+x³+x²+x+1 oleh x² lalu tetapkan u=x+x^−1; u²+u−1=0, kemudian x²−ux+1=0. Semua akar diperoleh melalui dua persamaan kuadrat, sehingga tidak semua quintic nonsolvable. Ini derivasi lokal, bukan soal kutipan.
- **Miskonsepsi:** Quintic tidak pernah dapat diselesaikan dengan radikal; akar real eksplisit berarti semua kondisi Galois sudah terbukti.
- **Pemilik/rujukan:** Buku 16 pemilik grup solvable sebagai prasyarat; tidak mengulang formula faktorisasi dasar Buku 05 atau mengambil Teori Bilangan ekstensi.
- **Sumber:** R04-S05; bagian terbaca pada `sumber_riset_r04.json`.
