# Bekal riset Buku 27 — Geometri Aljabar: Himpunan Aljabar, Kurva, dan Cincin Koordinat

**Batas asli:** Batas: himpunan aljabar afin, kurva, dan cincin koordinat. Fondasi komutatifnya dirujuk ke Buku 24–25; geometri bilangan menjadi milik cabang Teori Bilangan; kriptografi kurva di Buku 36.

**Status:** riset selektif, bukan Blueprint/Brief; contoh lokal tidak mengesahkan teorema umum.

## R05-B27-T01 — Nullstellensatz butuh medan yang tepat
- **Layak:** Syarat medan terlihat melalui tandingan sederhana.
- **Inti:** Untuk k algebraically closed, I(V(I))=radical I di k[x1,…,xn]; nilpotent thickening dan underlying set dibedakan.
- **Batas:** Source theorem memberi finite residue fields dan radical intersection maximal ideals; versi klasik adalah penerapan atas k algebraically closed. Bukti penuh belum dibaca.
- **Ide lokal:** Di C: V(x²)=V(x)={0}, tetapi (x²)≠(x). Di R, V(x²+1)=∅ sehingga I(V)=R, bukan radical(x²+1).
- **Miskonsepsi:** Nullstellensatz klasik berlaku atas sembarang medan; ideal dapat dipulihkan persis dari zero set.
- **Pemilik/rujukan:** Buku 24 pemilik radical/primer; di sini fungsi vanishing dan syarat medan.
- **Sumber:** R05-S05, R05-S03; lingkup pada `sumber_riset_r05.json`.

## R05-B27-T02 — Parabola melalui ring koordinat
- **Layak:** Parametrisasi memperoleh pembuktian aljabar tanpa teori skema.
- **Inti:** k[x,y]/(y−x²)≅k[t] melalui x↦t,y↦t²; division terhadap y memberi kernel tepat (y−x²).
- **Batas:** Untuk menyebut coordinate ring klasik pakai k algebraically closed; isomorfisme quotient sebagai aljabar sah atas field umum.
- **Ide lokal:** Reduksi x²y+y² menjadi t⁴+t⁴=2t⁴ pada characteristic zero; inverse kelas t↦kelas x.
- **Miskonsepsi:** Parametrisasi set saja selalu membuktikan isomorfisme ring.
- **Pemilik/rujukan:** Isomorfisme dasar Buku 18 dirujuk; geometri bilangan dan kriptografi kurva Buku 36 tidak dibuka.
- **Sumber:** R05-S05, R05-S03; lingkup pada `sumber_riset_r05.json`.

## R05-B27-T03 — Kurva reducible dan nol-pembagi
- **Layak:** Membaca dua komponen dari satu persamaan.
- **Inti:** Pada k algebraically closed, V(xy)=V(x)∪V(y), (xy)=(x)∩(y); k[x,y]/(xy) reduced tetapi bukan domain.
- **Batas:** Bedakan reduced dengan integral/domain. Pernyataan umum irreducible↔coordinate ring domain memerlukan ideal vanishing/radical, bukan ideal sembarang.
- **Ide lokal:** Kelas x dan y keduanya tak nol tetapi produknya nol; bandingkan ring parabola yang domain.
- **Miskonsepsi:** Setiap reduced ring domain; crossing axes satu komponen irreducible karena hanya satu persamaan.
- **Pemilik/rujukan:** Primary decomposition embedded Buku 24 berbeda dari dua komponen minimal di sini; Gröbner tetap Buku 38.
- **Sumber:** R05-S03, R05-S05; lingkup pada `sumber_riset_r05.json`.
