# Bekal riset Buku 23 — Modul atas Gelanggang: Generator, Relasi, dan Modul Bebas

**Batas asli:** Batas: modul atas gelanggang — generator, relasi, dan modul bebas. Ruang vektor di Buku 09; urutan eksak serta turunan funktorial di Buku 26.

**Status:** riset selektif, bukan Blueprint/Brief; contoh lokal tidak mengesahkan teorema umum.

## R05-B23-T01 — Generator tidak otomatis basis
- **Layak:** Menghentikan pemindahan kebiasaan ruang vektor ke module.
- **Inti:** Finite module berarti finitely generated, bukan himpunan hingga; module free mempunyai representasi unik pada basis.
- **Batas:** Untuk catatan ini ring komutatif ber-1 dan module unital. Contoh/tandingan lokal; teori free/basis umum belum dibaca penuh.
- **Ide lokal:** Z/6Z sebagai Z-module dibangkitkan [1], tetapi 6[1]=0 sehingga bukan free; Z sendiri finite generated namun himpunannya tak hingga.
- **Miskonsepsi:** Setiap generating set memuat basis seperti pada ruang vektor.
- **Pemilik/rujukan:** Buku 09 pemilik ruang vektor; Buku 23 pemilik kegagalan analoginya.
- **Sumber:** R05-S01; lingkup pada `sumber_riset_r05.json`.

## R05-B23-T02 — Presentasi sebagai generator plus relasi
- **Layak:** Menjadikan matrix data yang bermakna, bukan sekadar nama module.
- **Inti:** M=coker A=R^n/im A; finite presentation berarti generator dan relasi sama-sama berhingga.
- **Batas:** Di Buku 23 jelaskan cokernel sebagai quotient dan relasi; teori urutan eksak umum ditunda Buku 26.
- **Ide lokal:** A=diag(2,3) atas Z memberi Z²/<(2,0),(0,3)>; wakil (a mod2,b mod3), enam kelas.
- **Miskonsepsi:** Relasi adalah daftar basis; finitely generated selalu finitely presented tanpa asumsi ring.
- **Pemilik/rujukan:** Klasifikasi grup abelian Buku 16 cukup dirujuk, tidak mengulang kursus Smith normal form.
- **Sumber:** R05-S01; lingkup pada `sumber_riset_r05.json`.

## R05-B23-T03 — Free bergantung ring skalar
- **Layak:** Satu objek mempunyai dua perilaku yang sengaja dikontraskan.
- **Inti:** M=k[x]/(x²) memiliki basis k-vector 1,x, tetapi sebagai k[x]-module dibangkitkan 1 dengan relasi x²·1=0 sehingga tidak free.
- **Batas:** k field; aksi skalar k[x] melalui quotient harus dinyatakan. Ini derivasi lokal dari definisi, bukan contoh kutipan.
- **Ide lokal:** Tulis aksi x pada vektor koefisien (a,b): x·(a+bx)=ax; dua kali aksi menghasilkan nol.
- **Miskonsepsi:** Dimensi 2 atas k berarti rank 2 atas k[x].
- **Pemilik/rujukan:** Module bebas/generator di Buku 23; nilpoten geometri dan exact functors tidak dibuka di sini.
- **Sumber:** R05-S01; lingkup pada `sumber_riset_r05.json`.
