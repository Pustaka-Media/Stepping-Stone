# Bekal riset Buku 25 — Lokalisasi dan Spektrum Prima: Struktur Lokal Gelanggang Komutatif

**Batas asli:** Batas: lokalisasi, ideal primer dan maksimal, serta spektrum prima sebagai pandangan lokal-global — teori ideal primer beserta dekomposisinya menjadi milik Buku 24. Himpunan aljabar dan kurva di Buku 27; basis Gröbner di Buku 38.

**Status:** riset selektif, bukan Blueprint/Brief; contoh lokal tidak mengesahkan teorema umum.

## R05-B25-T01 — Lokalisasi dapat membunuh elemen tak nol
- **Layak:** Relasi pecahan benar-benar membutuhkan witness u.
- **Inti:** (a,s)~(b,t) iff ada u∈S dengan u(at−bs)=0. Kernel R→S^-1R adalah elemen yang dibunuh suatu s∈S.
- **Batas:** S multiplicative memuat 1. Jangan pakai cross multiplication tanpa witness bila ring punya nol-pembagi. Jika 0∈S hasil zero ring.
- **Ide lokal:** R=Z6, S={1,2,4}; 3/1=0 sebab 2·3=0. Lokalisasi isomorfik F3, map asal tidak injektif.
- **Miskonsepsi:** Lokalisasi selalu memperluas ring secara injektif.
- **Pemilik/rujukan:** Field of fractions domain Buku 19 adalah kasus khusus, bukan seluruh lokalisasi.
- **Sumber:** R05-S03; lingkup pada `sumber_riset_r05.json`.

## R05-B25-T02 — Spec memakai prima, bukan hanya maksimal
- **Layak:** Contoh topologi kecil menghindari penyamaan semua titik dengan titik klasik.
- **Inti:** Spec R adalah himpunan prime ideals; V(I) prima yang memuat I dan D(f) prima yang tidak memuat f.
- **Batas:** Prime=prima, bukan primary/primer. Scheme/sheaf tidak dibangun dalam putaran ini.
- **Ide lokal:** Spec Z6={(2),(3)}; D(2)={(3)}, D(3)={(2)}. Pada Spec Z juga ada (0), bukan hanya (p).
- **Miskonsepsi:** Spec hanya himpunan maximal ideals; (0) selalu prime.
- **Pemilik/rujukan:** Buku 25 pemilik topologi spektrum; varieties klasik Buku 27.
- **Sumber:** R05-S03; lingkup pada `sumber_riset_r05.json`.

## R05-B25-T03 — Ring lokal berbeda dari residue field
- **Layak:** Membedakan dua operasi yang sering tertukar.
- **Inti:** Pada prime p, R_p memakai penyebut di luar p; quotient R_p/pR_p adalah residue field. Spec(S^-1R) sesuai primes yang disjoint dari S.
- **Batas:** R commutative unital. Jangan menyebut semua pecahan R_p sudah kelas modulo p.
- **Ide lokal:** Z_(5): 2 unit, 5 bukan unit; residue map a/b↦a·b^-1 mod5, sehingga 15/2↦0 tetapi 15/2≠0 dalam Z_(5).
- **Miskonsepsi:** Lokalisasi di (5) sama dengan Z/5Z.
- **Pemilik/rujukan:** Teori primary decomposition milik Buku 24; tidak menggandakan teori bidang finite Buku 22.
- **Sumber:** R05-S03; lingkup pada `sumber_riset_r05.json`.
