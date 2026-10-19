# Bekal riset Buku 12 — Pengantar Teori Grup: Aksioma, Subgrup, dan Teorema Lagrange

**Batas asli:** Batas: definisi, sifat dasar, subgrup, dan teorema Lagrange. Homomorfisme serta hasil bagi di Buku 14; simetri konkret bangun datar seperti poligon dan pengubinan tetap milik cabang Geometri.

**Status:** riset saja; bukan Bab/Sub Bab final. Klaim sumber sesuai lingkup ledger; ide contoh lokal bukan kutipan sumber.

## R03-B12-T01 — Urutan invers dan persamaan dua sisi
- **Layak:** Mengoreksi kebiasaan komutatif sejak fondasi.
- **Inti:** (ab)^−1=b^−1a^−1; ax=b memberi x=a^−1b, sedangkan xa=b memberi x=ba^−1. Turunkan dengan mengalikan pada sisi yang benar.
- **Batas:** Grup umum; jangan menukar faktor tanpa komutativitas.
- **Ide lokal:** Ide lokal: matriks invertibel A=[[1,1],[0,1]], B=[[1,0],[1,1]] mempunyai AB≠BA; cek invers urutan balik.
- **Miskonsepsi:** (ab)^−1=a^−1b^−1 tanpa syarat.
- **Pemilik/rujukan:** Pakai operasi Buku 08 sebagai contoh saja; homomorfisme ditunda Buku 14.
- **Sumber:** R03-S01; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B12-T02 — Uji subgrup yang tidak melupakan tak kosong
- **Layak:** Uji singkat tetapi bisa salah bila asumsi hilang.
- **Inti:** H≤G iff H tidak kosong dan xy^−1∈H untuk setiap x,y∈H. Pada grup aditif uji x−y.
- **Batas:** G sudah grup; untuk subhimpunan kosong kondisi universal saja vakum.
- **Ide lokal:** Ide lokal: H={0,4,8} di Z12 lolos; K={0,1,2} gagal sebab 0−1=11∉K.
- **Miskonsepsi:** Tertutup terhadap produk saja cukup untuk sembarang himpunan tak hingga.
- **Pemilik/rujukan:** Konstruksi subgrup siklik terperinci milik Buku 13.
- **Sumber:** R03-S01; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B12-T03 — Koset sebagai partisi, bukan otomatis grup baru
- **Layak:** Alasan Lagrange tampil dari bijeksi dan partisi, bukan rumus hafalan.
- **Inti:** gH=hH iff g^−1h∈H; koset mempartisi G dan x↦gx memberi bijeksi H→gH. Untuk G hingga: |G|=[G:H]|H|.
- **Batas:** H subgrup; tidak perlu normal untuk partisi/Lagrange. Tidak berlaku kebalikan umum bahwa tiap pembagi menghasilkan subgrup.
- **Ide lokal:** Ide lokal: Z12/H untuk H={0,4,8} sebagai himpunan empat koset, masing-masing tiga anggota. Tunda operasi hasil bagi sampai Buku 14.
- **Miskonsepsi:** Koset gH selalu subgrup; |G|/|H| memerlukan G hingga.
- **Pemilik/rujukan:** Buku 12 pemilik koset/Lagrange; A4 tanpa subgrup orde 6 adalah contoh lanjutan setelah permutasi, bukan prasyarat fondasi.
- **Sumber:** R03-S02; lihat `sumber_riset_r03.json` untuk bagian terbaca.
