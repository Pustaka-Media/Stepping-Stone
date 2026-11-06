# Bekal riset Buku 15 — Aksi Grup: Orbit, Stabilizer, dan Kombinatorika Simetri

**Batas asli:** Batas: aksi grup — orbit, stabilizer, dan pembuktian penghitungan berdasarkan pembagian orbit. Permutasi murni di Buku 13; pengubinan, konfigurasi poligon, dan simetri terapan menjadi milik cabang Geometri (Buku 19).

**Status:** riset saja; bukan Bab/Sub Bab final. Klaim sumber sesuai lingkup ledger; ide contoh lokal bukan kutipan sumber.

## R03-B15-T01 — Orbit–stabilizer lewat bijeksi koset
- **Layak:** Menautkan alat Buku 12 dengan aksi tanpa mengulang Lagrange.
- **Inti:** Untuk aksi kiri, G/Gx sebagai himpunan koset berbijeksi ke orbit x melalui gGx↦gx; sehingga |Orb(x)|=[G:Gx].
- **Batas:** G hingga untuk bentuk |G|/|Gx|; stabilizer tidak harus normal. G/Gx di sini bukan klaim grup hasil bagi.
- **Ide lokal:** Ide lokal S3 bertindak pada {1,2,3}: orbit 1 berukuran 3, stabilizer 1 berukuran 2.
- **Miskonsepsi:** Stabilizer sama dengan kernel aksi; aksi transitif selalu bebas.
- **Pemilik/rujukan:** Permutasi milik Buku 13; homomorfisme aksi memakai Buku 14, bukan pengajaran ulang.
- **Sumber:** R03-S07; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B15-T02 — Konjugasi mengubah persamaan kelas menjadi alat struktur
- **Layak:** Jembatan ke pusat dan grup sederhana tanpa geometri.
- **Inti:** Aksi g·x=gxg^−1; stabilizer C_G(x), titik tetap global Z(G). |G|=|Z(G)|+Σ[G:C_G(xi)] untuk kelas non-sentral.
- **Batas:** G hingga; pisahkan centralizer elemen dari normalizer subgrup.
- **Ide lokal:** Ide lokal S3: kelas berukuran 1,3,2; pusat trivial; centralizer transposisi berorde 2.
- **Miskonsepsi:** Kelas konjugasi selalu subgrup; pusat trivial berarti sederhana.
- **Pemilik/rujukan:** Kriteria non-simplicity dan Sylow dipakai Buku 16.
- **Sumber:** R03-S07; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B15-T03 — Burnside dengan dua hitungan pasangan tetap
- **Layak:** Contoh hitung yang benar-benar membutuhkan stabilizer, bukan membagi semua konfigurasi secara naif.
- **Inti:** Hitung pasangan (g,x) dengan gx=x melalui Σg|Fix(g)|=Σx|Gx|; jumlah orbit=(1/|G|)Σg|Fix(g)|.
- **Batas:** G dan X hingga. Untuk fungsi gunakan aksi kiri (g·f)(x)=f(g^−1x). Tentukan rotasi saja versus pembalikan; jangan menambah grup simetri diam-diam.
- **Ide lokal:** Ide lokal kata biner panjang 6 modulo pergeseran siklik: fixed counts (64,2,4,8,4,2), jumlah orbit 14; konfirmasi enumerasi 64 kata.
- **Miskonsepsi:** Jumlah orbit selalu |X|/|G| walaupun ada stabilizer nontrivial.
- **Pemilik/rujukan:** Kasus kata/indeks abstrak; pengubinan, konfigurasi poligon dan simetri terapan tetap milik Geometri Buku 19.
- **Sumber:** R03-S07; lihat `sumber_riset_r03.json` untuk bagian terbaca.
