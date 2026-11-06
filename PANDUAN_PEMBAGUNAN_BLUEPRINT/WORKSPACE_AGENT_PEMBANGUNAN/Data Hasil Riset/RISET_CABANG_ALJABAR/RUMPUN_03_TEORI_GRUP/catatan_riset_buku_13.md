# Bekal riset Buku 13 — Grup Siklik dan Grup Permutasi: Orde, Dekomposisi Siklus, dan Tanda Permutasi

**Batas asli:** Batas: grup siklik dan teori permutasi — orde, dekomposisi siklus, dan tanda. Aksi grup di Buku 15; rupa bangun dan kristal konkret tetap milik cabang Geometri.

**Status:** riset saja; bukan Bab/Sub Bab final. Klaim sumber sesuai lingkup ledger; ide contoh lokal bukan kutipan sumber.

## R03-B13-T01 — Orde pangkat dan generator melalui gcd
- **Layak:** Satu argumen pembagian merangkum hitungan orde serta generator.
- **Inti:** Jika ord(a)=n hingga, ord(a^k)=n/gcd(n,k). Turunkan dari n|km; generator iff gcd(n,k)=1.
- **Batas:** n>0; k integer. Grup siklik tak hingga memerlukan argumen terpisah.
- **Ide lokal:** Ide lokal: di Z18, ord(6)=3; generator 1,5,7,11,13,17.
- **Miskonsepsi:** Orde a^k selalu ord(a)/k.
- **Pemilik/rujukan:** Buku 12 memberi orde/Lagrange; tidak mengulang polar dan akar persatuan Buku 10.
- **Sumber:** R03-S03; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B13-T02 — Subgrup siklik sebagai kisi pembagi
- **Layak:** Membedakan banyak generator dan banyak subgrup.
- **Inti:** Setiap subgrup grup siklik juga siklik; untuk d|n subgrup orde d adalah <a^(n/d)>. Kelompokkan generator yang menghasilkan subgrup sama.
- **Batas:** G=<a> berorde n; klaim satu subgrup tiap pembagi khusus siklik, bukan grup umum.
- **Ide lokal:** Ide lokal Z12: <4>=<8>={0,4,8}; dua generator bukan dua subgrup.
- **Miskonsepsi:** Grup abelian pasti siklik; jumlah generator sama dengan jumlah subgrup.
- **Pemilik/rujukan:** Klasifikasi produk grup abelian milik Buku 16.
- **Sumber:** R03-S03; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B13-T03 — Siklus disjoint, orde dan paritas sebagai dua invariant
- **Layak:** Menghubungkan dua pemeriksaan yang sering tercampur.
- **Inti:** Dekomposisi disjoint; orde adalah KPK panjang siklus (deduksi lokal dari pengulangan pada tiap orbit). Tanda k-siklus = (−1)^(k−1), paritas independen dari ekspresi transposisi.
- **Batas:** Komposisi kanan dahulu ditetapkan; sertakan titik tetap bila membandingkan cycle type; n≥2 untuk |An|=n!/2.
- **Ide lokal:** Ide lokal σ=(123)(4567): orde 12, tanda −1; σ² bertanda +1 dan orde 6.
- **Miskonsepsi:** Orde produk selalu hasil kali orde faktor; jumlah transposisi persis unik.
- **Pemilik/rujukan:** Aksi dan orbit umum milik Buku 15; kesederhanaan An milik Buku 16, bukan di sini.
- **Sumber:** R03-S04; lihat `sumber_riset_r03.json` untuk bagian terbaca.
