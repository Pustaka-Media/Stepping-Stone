# Bekal riset Buku 28 — Semigrup dan Monoid: Struktur Satu Operasi Tanpa Invers

**Batas asli:** Batas: semigrup dan monoid — operasi satu tanpa invers, kongruen, dan struktur dasarnya. Grup berada di Buku 12–16; automata, bahasa formal, dan implementasinya menjadi milik Matematika Diskrit dan Ilmu Komputer.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Derivasi lokal dibedakan dari bukti sumber.

## R06-B28-T01 — Asosiatif tidak menyiratkan identitas atau invers
- **Layak:** Contoh tandingan mengunci batas semigroup/monoid/group.
- **Inti:** Operasi left zero xy=x asosiatif. Jika himpunan punya lebih dari satu elemen, tidak ada identitas dua sisi.
- **Batas:** Set nonempty; jangan menambahkan komutativitas. Contoh lokal berlandas definisi sumber.
- **Ide lokal:** S={a,b}: aa=a,ab=a,ba=b,bb=b; semua elemen idempoten tetapi bukan monoid.
- **Miskonsepsi:** Semua semigroup memiliki identitas karena operasinya asosiatif.
- **Pemilik/rujukan:** Grup Buku 12–16 hanya pembanding; tidak membangun automata.
- **Sumber:** R06-S01; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B28-T02 — Monoid tanpa invers tetapi cancellative
- **Layak:** Memisahkan sifat pembatalan dari keberadaan inverse.
- **Inti:** (N0,+,0) monoid cancellative; 1 tidak memiliki additive inverse di N0. Pembatalan tidak memberi solusi semua persamaan.
- **Batas:** Konteks infinite penting; finite cancellative monoid punya perilaku berbeda.
- **Ide lokal:** Di N0, a+2=b+2⇒a=b tetapi x+1=0 tidak punya solusi.
- **Miskonsepsi:** Cancellative selalu group, tanpa syarat hingga.
- **Pemilik/rujukan:** Pemilik monoid Buku 28; jangan mengulang persamaan group Buku 12.
- **Sumber:** R06-S01; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B28-T03 — Quotient memerlukan kongruensi, bukan hanya partisi
- **Layak:** Uji bebas wakil yang berbeda dari quotient group.
- **Inti:** Relasi ekuivalensi harus kompatibel perkalian kiri dan kanan. Modulo 3 pada N0,+ kompatibel sehingga quotient monoid ada.
- **Batas:** Kompatibilitas dua sisi; contoh lokal, bukan eksekusi GAP.
- **Ide lokal:** Pada M={0,1,2,3} dengan a*b=min(3,a+b), partisi {0},{1,2},{3} bukan kongruensi: 1~2 tetapi 1*1=2 tidak setara 2*1=3.
- **Miskonsepsi:** Setiap equivalence relation menghasilkan quotient semigroup.
- **Pemilik/rujukan:** Tidak membuka language/automata; hanya struktur quotient.
- **Sumber:** R06-S02, R06-S01; lihat lingkup pada `sumber_riset_r06.json`.
