# Bekal riset Buku 36 — Kriptografi Kurva Elips: Grup Titik Kurva dan Protokol Modern

**Batas asli:** Batas: grup titik kurva elips dan protokol kriptografi yang diturunkannya. Geometri kurva sebagai kajian murni di Buku 27; dasar lapangan hingga di Buku 22; implementasi sistem menjadi milik cabang Ilmu Komputer.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Contoh pendidikan bukan parameter kriptografi produksi.

## R07-B36-T01 — Group law perlu field, titik infinity dan kasus khusus
- **Layak:** Aritmetika affine tidak boleh menghilangkan identitas atau pembagian nol.
- **Inti:** Untuk y²=x³+ax+b atas Fp, p>3 dan 4a³+27b²≠0, pakai O, P+(−P)=O, slope doubling dan slope dua titik; scalar multiplication adalah penjumlahan berulang.
- **Batas:** Short Weierstrass char>3; formula tidak dipindah mentah ke char2/3 atau modulus composite. Bukti associativity/group law umum belum dibaca penuh [PERLU VERIFIKASI].
- **Ide lokal:** E/F17: y²=x³+2x+2; hitung 18 affine points +O, G=(5,1), 2G=(6,3), 3G=(10,6), ord G=19. Ini toy enumeration lokal, bukan curve aman.
- **Miskonsepsi:** Titik infinity adalah affine (0,0); semua EC groups otomatis cyclic; denominator selalu invertible.
- **Pemilik/rujukan:** Geometri kurva murni Buku27, finite fields Buku22. Di sini group arithmetic untuk kriptografi.
- **Sumber:** R07-S05; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B36-T02 — ECDH menghasilkan shared secret, bukan autentikasi otomatis
- **Layak:** Menjelaskan apa yang dijamin persamaan abG dan apa yang tidak.
- **Inti:** A=aG, B=bG memberi aB=bA=abG. Dokumentasi pyca menganjurkan KDF atas output exchange, kunci signing terpisah dan fresh ephemeral keys untuk ECDHE.
- **Batas:** Point validation wajib; subgroup/protocol validation berbeda dari sekadar on-curve. ECDH sendiri tidak mengautentikasi lawan bicara. Klaim forward secrecy bersyarat pada protokol/session handling yang benar.
- **Ide lokal:** Kurva toy di atas: a=5,b=7; hitung A,B dan kedua shared points. Uji (0,0) ditolak karena tidak on-curve. KDF dibahas peran saja, tidak dieksekusi.
- **Miskonsepsi:** Shared coordinate langsung menjadi application key yang aman; ephemeral tanpa autentikasi otomatis mencegah MITM.
- **Pemilik/rujukan:** Cukup alur matematika dan syarat; handshake jaringan/implementasi milik CS.
- **Sumber:** R07-S05, R07-S06; lihat lingkup pada `sumber_riset_r07.json`.

## R07-B36-T03 — ECDSA bukan ECDH; reuse nonce memperlihatkan sensitivitas skalar
- **Layak:** Contoh aljabar kecil menunjukkan mengapa aturan randomness bukan detail opsional.
- **Inti:** Model lokal ECDSA: r=x(kG) mod n, s=k^−1(z+rd) mod n. Jika k sama pada dua z berbeda, k=(z1−z2)/(s1−s2), d=(s1*k−z1)/r mod n ketika invers tersedia.
- **Batas:** n prime, r,s nonzero; z adalah representative hash. Rumus/derivasi lokal; sumber pyca hanya mendukung role signing, deterministic option dan pemisahan key. RFC6979/FIPS186-5/bukti standar belum dibaca [PERLU VERIFIKASI].
- **Ide lokal:** Pada subgroup order19, d=7,k=3,z1=4,z2=9: r=10,s1=12,s2=1; rekonstruksi k=3,d=7 lalu cek signature equation lewat titik. Jangan jadikan toy nonce kebiasaan produksi.
- **Miskonsepsi:** Memakai satu nonce tetap sama dengan deterministic ECDSA RFC6979; key signing boleh dipakai ulang untuk ECDH tanpa pemisahan tujuan.
- **Pemilik/rujukan:** ECDSA dipakai sebagai studi algebra/protokol role; desain nonce/constant-time dan deployment milik CS.
- **Sumber:** R07-S05, R07-S06; lihat lingkup pada `sumber_riset_r07.json`.
