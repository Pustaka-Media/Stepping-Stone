# Aksi Grup: Orbit, Stabilizer, dan Kombinatorika Simetri

## Daftar Bab Buku 15

<details>
<summary><strong>Bab 1: Aksi kiri dan konsistensi operasi</strong></summary>

**Catatan:** Aksi menghubungkan operasi grup dengan perubahan suatu himpunan.

<details>
<summary><strong>A. Dua aksioma aksi kiri</strong></summary>

**Catatan:** Operasi pada X tidak diperlukan untuk mendefinisikan aksi.

**Brief:**
- **Tujuan:** Pembaca mampu menguji konsistensi aksi pada pembahasan dua aksioma aksi kiri.
- **Poin bahasan:** • Dua aksioma aksi kiri; • e·x=x dan (gh)·x=g·(h·x). Rujukan: R03-S07.
- **Definisi & notasi:** e·x=x dan (gh)·x=g·(h·x).
- **Rumus & prosedur:** Periksa identitas dan komposisi dengan semua tipe objek jelas.
- **Contoh & latihan:** Zn bertindak pada dirinya melalui translasi.
- **Batas & asumsi:** Permutasi murni Buku 13 prasyarat; tanpa konfigurasi geometri konkret.
- **Keterkaitan:** Memakai Buku 12–14: koset, permutasi, homomorfisme dan normalitas; hasil dua aksioma aksi kiri menyiapkan Bab 1B (Setiap unsur memberi bijeksi).

</details>

<details>
<summary><strong>B. Setiap unsur memberi bijeksi</strong></summary>

**Catatan:** Bijektivitas mengikuti aksi, bukan syarat tambahan terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan invertibilitas transformasi pada pembahasan setiap unsur memberi bijeksi.
- **Poin bahasan:** • Setiap unsur memberi bijeksi; • x↦g·x berinvers x↦g⁻¹·x. Rujukan: R03-S07.
- **Definisi & notasi:** x↦g·x berinvers x↦g⁻¹·x.
- **Rumus & prosedur:** Komposisikan dua map memakai aksioma.
- **Contoh & latihan:** Translasi pada Z6 dapat dibalik oleh translasi negatif.
- **Batas & asumsi:** Permutasi murni Buku 13 prasyarat; tanpa konfigurasi geometri konkret.
- **Keterkaitan:** Memakai Bab 1A (Dua aksioma aksi kiri); hasil setiap unsur memberi bijeksi menyiapkan Bab 1C (Aksi trivial).

</details>

<details>
<summary><strong>C. Aksi trivial</strong></summary>

**Catatan:** Aksi tidak harus memindahkan titik.

**Brief:**
- **Tujuan:** Pembaca mampu menguji kasus ekstrem pada pembahasan aksi trivial.
- **Poin bahasan:** • Aksi trivial; • g·x=x untuk semua g,x. Rujukan: R03-S07.
- **Definisi & notasi:** g·x=x untuk semua g,x.
- **Rumus & prosedur:** Verifikasi kedua aksioma dan tandai semua titik tetap.
- **Contoh & latihan:** C3 bertindak trivial pada set dua label.
- **Batas & asumsi:** Permutasi murni Buku 13 prasyarat; tanpa konfigurasi geometri konkret.
- **Keterkaitan:** Memakai Bab 1B (Setiap unsur memberi bijeksi); hasil aksi trivial menyiapkan Bab 1D (Aksi natural permutasi).

</details>

<details>
<summary><strong>D. Aksi natural permutasi</strong></summary>

**Catatan:** Konvensi urutan dari Buku 13 tidak boleh berubah.

**Brief:**
- **Tujuan:** Pembaca mampu memakai konvensi komposisi pada pembahasan aksi natural permutasi.
- **Poin bahasan:** • Aksi natural permutasi; • σ·i=σ(i). Rujukan: R03-S07.
- **Definisi & notasi:** σ·i=σ(i).
- **Rumus & prosedur:** Hubungkan perkalian kanan dahulu dengan aksi kiri.
- **Contoh & latihan:** S3 bertindak pada {1,2,3}.
- **Batas & asumsi:** Permutasi murni Buku 13 prasyarat; tanpa konfigurasi geometri konkret.
- **Keterkaitan:** Memakai Bab 1C (Aksi trivial); hasil aksi natural permutasi menyiapkan Bab 1E (Formula yang gagal sebagai aksi).

</details>

<details>
<summary><strong>E. Formula yang gagal sebagai aksi</strong></summary>

**Catatan:** Tampak seperti perkalian belum menjamin aksi kiri.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan saksi kegagalan pada pembahasan formula yang gagal sebagai aksi.
- **Poin bahasan:** • Formula yang gagal sebagai aksi; • Kondisi komposisi tidak terpenuhi. Rujukan: R03-S07.
- **Definisi & notasi:** Kondisi komposisi tidak terpenuhi.
- **Rumus & prosedur:** Bandingkan (gh)·x dengan g·(h·x).
- **Contoh & latihan:** Pada grup nonabelian, coba g·x=xg tanpa inverse.
- **Batas & asumsi:** Permutasi murni Buku 13 prasyarat; tanpa konfigurasi geometri konkret.
- **Keterkaitan:** Memakai Bab 1D (Aksi natural permutasi); hasil formula yang gagal sebagai aksi menyiapkan Bab 2 (Aksi sebagai homomorfisme ke permutasi).

</details>

</details>

<details>
<summary><strong>Bab 2: Aksi sebagai homomorfisme ke permutasi</strong></summary>

**Catatan:** Bahasa fungsi menjelaskan mengapa hukum komposisi harus tepat.

<details>
<summary><strong>A. Peta aksi ke Sym(X)</strong></summary>

**Catatan:** Objek codomain adalah bijeksi, bukan vektor.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ρ homomorfisme pada pembahasan peta aksi ke sym(x).
- **Poin bahasan:** • Peta aksi ke Sym(X); • ρ(g)(x)=g·x. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** ρ(g)(x)=g·x.
- **Rumus & prosedur:** Gunakan aksioma komposisi titik demi titik.
- **Contoh & latihan:** Untuk S3 natural, ρ adalah peta identitas.
- **Batas & asumsi:** Bukan representasi linear; teori tersebut milik Buku 31.
- **Keterkaitan:** Memakai Bab 1 (Aksi kiri dan konsistensi operasi); hasil peta aksi ke sym(x) menyiapkan Bab 2B (Dari homomorfisme ke aksi).

</details>

<details>
<summary><strong>B. Dari homomorfisme ke aksi</strong></summary>

**Catatan:** Dua deskripsi memberikan struktur yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu membangun aksi balik pada pembahasan dari homomorfisme ke aksi.
- **Poin bahasan:** • Dari homomorfisme ke aksi; • g·x=ρ(g)(x). Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** g·x=ρ(g)(x).
- **Rumus & prosedur:** Gunakan ρ(e)=id dan pelestarian produk.
- **Contoh & latihan:** Peta tanda memberi aksi pada dua label melalui C2.
- **Batas & asumsi:** Bukan representasi linear; teori tersebut milik Buku 31.
- **Keterkaitan:** Memakai Bab 2A (Peta aksi ke Sym(X)); hasil dari homomorfisme ke aksi menyiapkan Bab 2C (Kernel aksi).

</details>

<details>
<summary><strong>C. Kernel aksi</strong></summary>

**Catatan:** Menetapkan satu titik belum masuk kernel global.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi unsur tak terlihat pada pembahasan kernel aksi.
- **Poin bahasan:** • Kernel aksi; • kerρ={g:gx=x semua x}. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** kerρ={g:gx=x semua x}.
- **Rumus & prosedur:** Iris semua kondisi fixed-point di X.
- **Contoh & latihan:** Aksi trivial mempunyai kernel seluruh G.
- **Batas & asumsi:** Bukan representasi linear; teori tersebut milik Buku 31.
- **Keterkaitan:** Memakai Bab 2B (Dari homomorfisme ke aksi); hasil kernel aksi menyiapkan Bab 2D (Aksi faithful).

</details>

<details>
<summary><strong>D. Aksi faithful</strong></summary>

**Catatan:** Faithful bukan berarti tidak ada titik tetap.

**Brief:**
- **Tujuan:** Pembaca mampu menguji injektivitas aksi pada pembahasan aksi faithful.
- **Poin bahasan:** • Aksi faithful; • kerρ={e}. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** kerρ={e}.
- **Rumus & prosedur:** Gunakan theorem kernel Buku 14.
- **Contoh & latihan:** Aksi natural S3 faithful.
- **Batas & asumsi:** Bukan representasi linear; teori tersebut milik Buku 31.
- **Keterkaitan:** Memakai Bab 2C (Kernel aksi); hasil aksi faithful menyiapkan Bab 2E (Melewati quotient kernel).

</details>

<details>
<summary><strong>E. Melewati quotient kernel</strong></summary>

**Catatan:** Menghapus kernel tidak mengubah orbit titik.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun aksi efektif pada pembahasan melewati quotient kernel.
- **Poin bahasan:** • Melewati quotient kernel; • G/kerρ bertindak faithful. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** G/kerρ bertindak faithful.
- **Rumus & prosedur:** Gunakan isomorfisme pertama dan cek wakil.
- **Contoh & latihan:** Aksi melalui sign S3 mereduksi ke C2.
- **Batas & asumsi:** Bukan representasi linear; teori tersebut milik Buku 31.
- **Keterkaitan:** Memakai Bab 2D (Aksi faithful); hasil melewati quotient kernel menyiapkan Bab 3 (Stabilizer titik dan subgroup).

</details>

</details>

<details>
<summary><strong>Bab 3: Stabilizer titik dan subgroup</strong></summary>

**Catatan:** Stabilizer menyimpan simetri lokal pada satu titik yang dipilih.

<details>
<summary><strong>A. Definisi stabilizer</strong></summary>

**Catatan:** Stabilizer bergantung titik acuan.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung unsur penetap pada pembahasan definisi stabilizer.
- **Poin bahasan:** • Definisi stabilizer; • G_x={g:gx=x}. Rujukan: R03-S07.
- **Definisi & notasi:** G_x={g:gx=x}.
- **Rumus & prosedur:** Uji tiap unsur G pada x.
- **Contoh & latihan:** Dalam S3 natural, stabilizer 1 ialah {e,(23)}.
- **Batas & asumsi:** Tidak mengasumsikan stabilizer normal.
- **Keterkaitan:** Memakai Bab 2 (Aksi sebagai homomorfisme ke permutasi); hasil definisi stabilizer menyiapkan Bab 3B (Stabilizer adalah subgroup).

</details>

<details>
<summary><strong>B. Stabilizer adalah subgroup</strong></summary>

**Catatan:** Closure tidak memerlukan X mempunyai operasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan uji subgroup pada pembahasan stabilizer adalah subgroup.
- **Poin bahasan:** • Stabilizer adalah subgroup; • ab⁻¹ menetapkan x jika a,b menetapkan x. Rujukan: R03-S07.
- **Definisi & notasi:** ab⁻¹ menetapkan x jika a,b menetapkan x.
- **Rumus & prosedur:** Gunakan b⁻¹x=x dan axioma aksi.
- **Contoh & latihan:** Tulis alasan invers unsur stabilizer tetap menetapkan x.
- **Batas & asumsi:** Tidak mengasumsikan stabilizer normal.
- **Keterkaitan:** Memakai Bab 3A (Definisi stabilizer); hasil stabilizer adalah subgroup menyiapkan Bab 3C (Stabilizer titik lain).

</details>

<details>
<summary><strong>C. Stabilizer titik lain</strong></summary>

**Catatan:** Konjugat tidak harus sama sebagai subset.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan transport stabilizer pada pembahasan stabilizer titik lain.
- **Poin bahasan:** • Stabilizer titik lain; • G_(gx)=gG_xg⁻¹. Rujukan: R03-S07.
- **Definisi & notasi:** G_(gx)=gG_xg⁻¹.
- **Rumus & prosedur:** Uji h pada gx lalu kalikan g⁻¹ dalam aksi.
- **Contoh & latihan:** Stabilizer 1 dan2 dalam S3 berukuran sama.
- **Batas & asumsi:** Tidak mengasumsikan stabilizer normal.
- **Keterkaitan:** Memakai Bab 3B (Stabilizer adalah subgroup); hasil stabilizer titik lain menyiapkan Bab 3D (Stabilizer beberapa titik).

</details>

<details>
<summary><strong>D. Stabilizer beberapa titik</strong></summary>

**Catatan:** Mengunci lebih banyak data dapat mengecilkan subgroup.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan penetap serentak pada pembahasan stabilizer beberapa titik.
- **Poin bahasan:** • Stabilizer beberapa titik; • G_(x,y)=G_x∩G_y. Rujukan: R03-S07.
- **Definisi & notasi:** G_(x,y)=G_x∩G_y.
- **Rumus & prosedur:** Gunakan aksi diagonal pada pasangan.
- **Contoh & latihan:** Dalam S3, penetap 1 dan2 sekaligus hanya identitas.
- **Batas & asumsi:** Tidak mengasumsikan stabilizer normal.
- **Keterkaitan:** Memakai Bab 3C (Stabilizer titik lain); hasil stabilizer beberapa titik menyiapkan Bab 3E (Kernel versus stabilizer).

</details>

<details>
<summary><strong>E. Kernel versus stabilizer</strong></summary>

**Catatan:** Satu stabilizer nontrivial tidak meniadakan faithful.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan lokal dan global pada pembahasan kernel versus stabilizer.
- **Poin bahasan:** • Kernel versus stabilizer; • kerρ=∩_x G_x. Rujukan: R03-S07.
- **Definisi & notasi:** kerρ=∩_x G_x.
- **Rumus & prosedur:** Bandingkan intersection seluruh titik dengan satu titik.
- **Contoh & latihan:** S3 faithful meski stabilizer titik berorde2.
- **Batas & asumsi:** Tidak mengasumsikan stabilizer normal.
- **Keterkaitan:** Memakai Bab 3D (Stabilizer beberapa titik); hasil kernel versus stabilizer menyiapkan Bab 4 (Orbit dan partisi himpunan).

</details>

</details>

<details>
<summary><strong>Bab 4: Orbit dan partisi himpunan</strong></summary>

**Catatan:** Orbit menentukan unsur mana yang dapat dicapai satu sama lain.

<details>
<summary><strong>A. Definisi orbit</strong></summary>

**Catatan:** Reachable tidak selalu seluruh X.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung reachable set pada pembahasan definisi orbit.
- **Poin bahasan:** • Definisi orbit; • Gx={gx:g∈G}. Rujukan: R03-S07.
- **Definisi & notasi:** Gx={gx:g∈G}.
- **Rumus & prosedur:** Mulai x dan terapkan semua transformasi.
- **Contoh & latihan:** Translasi oleh subgroup ⟨2⟩ pada Z6 memberi orbit paritas.
- **Batas & asumsi:** X dapat tak hingga; bentuk penghitungan finite muncul kemudian.
- **Keterkaitan:** Memakai Bab 3 (Stabilizer titik dan subgroup); hasil definisi orbit menyiapkan Bab 4B (Relasi satu orbit).

</details>

<details>
<summary><strong>B. Relasi satu orbit</strong></summary>

**Catatan:** Persamaan arah aksi menentukan urutan perkalian.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan equivalence pada pembahasan relasi satu orbit.
- **Poin bahasan:** • Relasi satu orbit; • y=gx untuk suatu g. Rujukan: R03-S07.
- **Definisi & notasi:** y=gx untuk suatu g.
- **Rumus & prosedur:** Gunakan e, invers dan produk untuk tiga sifat.
- **Contoh & latihan:** Tuliskan alasan transitive memakai urutan hg.
- **Batas & asumsi:** X dapat tak hingga; bentuk penghitungan finite muncul kemudian.
- **Keterkaitan:** Memakai Bab 4A (Definisi orbit); hasil relasi satu orbit menyiapkan Bab 4C (Orbit disjoint atau sama).

</details>

<details>
<summary><strong>C. Orbit disjoint atau sama</strong></summary>

**Catatan:** Menghitung satu titik per orbit tidak memerlukan quotient group.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan partisi orbit pada pembahasan orbit disjoint atau sama.
- **Poin bahasan:** • Orbit disjoint atau sama; • Gx∩Gy≠∅ ⇒ Gx=Gy. Rujukan: R03-S07.
- **Definisi & notasi:** Gx∩Gy≠∅ ⇒ Gx=Gy.
- **Rumus & prosedur:** Gunakan relasi equivalence atau representasi titik pertemuan.
- **Contoh & latihan:** Untuk subgroup ⟨2⟩ di Z6, dua orbit masing-masing tiga label.
- **Batas & asumsi:** X dapat tak hingga; bentuk penghitungan finite muncul kemudian.
- **Keterkaitan:** Memakai Bab 4B (Relasi satu orbit); hasil orbit disjoint atau sama menyiapkan Bab 4D (Aksi transitif).

</details>

<details>
<summary><strong>D. Aksi transitif</strong></summary>

**Catatan:** Transitif tidak berarti faithful atau bebas.

**Brief:**
- **Tujuan:** Pembaca mampu menguji ketercapaian seluruh titik pada pembahasan aksi transitif.
- **Poin bahasan:** • Aksi transitif; • Hanya satu orbit. Rujukan: R03-S07.
- **Definisi & notasi:** Hanya satu orbit.
- **Rumus & prosedur:** Untuk dua titik, cari unsur penghubung.
- **Contoh & latihan:** Aksi natural S3 transitif, aksi trivial pada dua label tidak.
- **Batas & asumsi:** X dapat tak hingga; bentuk penghitungan finite muncul kemudian.
- **Keterkaitan:** Memakai Bab 4C (Orbit disjoint atau sama); hasil aksi transitif menyiapkan Bab 4E (Penguraian menjadi aksi transitif).

</details>

<details>
<summary><strong>E. Penguraian menjadi aksi transitif</strong></summary>

**Catatan:** Setiap orbit adalah blok yang stabil di bawah seluruh aksi.

**Brief:**
- **Tujuan:** Pembaca mampu mendeskripsikan komponen aksi pada pembahasan penguraian menjadi aksi transitif.
- **Poin bahasan:** • Penguraian menjadi aksi transitif; • X adalah union orbit invariant. Rujukan: R03-S07.
- **Definisi & notasi:** X adalah union orbit invariant.
- **Rumus & prosedur:** Batasi aksi ke tiap orbit dan buktikan tetap terdefinisi.
- **Contoh & latihan:** Permutasi (12)(345) menghasilkan komponen ukuran2 dan3.
- **Batas & asumsi:** X dapat tak hingga; bentuk penghitungan finite muncul kemudian.
- **Keterkaitan:** Memakai Bab 4D (Aksi transitif); hasil penguraian menjadi aksi transitif menyiapkan Bab 5 (Orbit–stabilizer sebagai bijeksi koset).

</details>

</details>

<details>
<summary><strong>Bab 5: Orbit–stabilizer sebagai bijeksi koset</strong></summary>

**Catatan:** Stabilizer tidak perlu normal untuk memberikan himpunan koset.

<details>
<summary><strong>A. Map koset menuju orbit</strong></summary>

**Catatan:** G/Gx di sini belum struktur quotient group.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan domain dan codomain pada pembahasan map koset menuju orbit.
- **Poin bahasan:** • Map koset menuju orbit; • gG_x↦gx. Rujukan: R03-S07.
- **Definisi & notasi:** gG_x↦gx.
- **Rumus & prosedur:** Tuliskan set koset kiri dan orbit target.
- **Contoh & latihan:** S3/G1 memiliki tiga koset sebagai set.
- **Batas & asumsi:** Bentuk rasio ukuran memakai grup finite; koset sebagai set dari Buku 12.
- **Keterkaitan:** Memakai Bab 4 (Orbit dan partisi himpunan); hasil map koset menuju orbit menyiapkan Bab 5B (Map bebas wakil).

</details>

<details>
<summary><strong>B. Map bebas wakil</strong></summary>

**Catatan:** Kesamaan kelas tepat sama dengan kesamaan titik citra.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan equivalence dasar pada pembahasan map bebas wakil.
- **Poin bahasan:** • Map bebas wakil; • gGx=hGx iff gx=hx. Rujukan: R03-S07.
- **Definisi & notasi:** gGx=hGx iff gx=hx.
- **Rumus & prosedur:** Pakai h⁻¹g dalam stabilizer.
- **Contoh & latihan:** Bandingkan wakil satu koset stabilizer1.
- **Batas & asumsi:** Bentuk rasio ukuran memakai grup finite; koset sebagai set dari Buku 12.
- **Keterkaitan:** Memakai Bab 5A (Map koset menuju orbit); hasil map bebas wakil menyiapkan Bab 5C (Onto dan injektif orbit map).

</details>

<details>
<summary><strong>C. Onto dan injektif orbit map</strong></summary>

**Catatan:** Bijection lebih kuat daripada kebetulan ukuran sama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan bijeksi pada pembahasan onto dan injektif orbit map.
- **Poin bahasan:** • Onto dan injektif orbit map; • Setiap y∈Gx mempunyai bentuk gx. Rujukan: R03-S07.
- **Definisi & notasi:** Setiap y∈Gx mempunyai bentuk gx.
- **Rumus & prosedur:** Gabungkan definisi orbit dan criterion fiber.
- **Contoh & latihan:** Buat daftar korespondensi tiga koset dengan tiga label.
- **Batas & asumsi:** Bentuk rasio ukuran memakai grup finite; koset sebagai set dari Buku 12.
- **Keterkaitan:** Memakai Bab 5B (Map bebas wakil); hasil onto dan injektif orbit map menyiapkan Bab 5D (Rumus ukuran orbit).

</details>

<details>
<summary><strong>D. Rumus ukuran orbit</strong></summary>

**Catatan:** Rasio bukan definisi orbit pada grup tak hingga.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan orbit–stabilizer pada pembahasan rumus ukuran orbit.
- **Poin bahasan:** • Rumus ukuran orbit; • card(Gx)=[G:G_x]. Rujukan: R03-S07.
- **Definisi & notasi:** card(Gx)=[G:G_x].
- **Rumus & prosedur:** Gunakan bijeksi dan Lagrange jika G finite.
- **Contoh & latihan:** 6=3·2 untuk S3 natural.
- **Batas & asumsi:** Bentuk rasio ukuran memakai grup finite; koset sebagai set dari Buku 12.
- **Keterkaitan:** Memakai Bab 5C (Onto dan injektif orbit map); hasil rumus ukuran orbit menyiapkan Bab 5E (Orbit harus membagi ukuran grup).

</details>

<details>
<summary><strong>E. Orbit harus membagi ukuran grup</strong></summary>

**Catatan:** Syarat pembagian belum menjamin suatu aksi ada.

**Brief:**
- **Tujuan:** Pembaca mampu menyaring data aksi finite pada pembahasan orbit harus membagi ukuran grup.
- **Poin bahasan:** • Orbit harus membagi ukuran grup; • card(Gx) membagi card(G). Rujukan: R03-S07.
- **Definisi & notasi:** card(Gx) membagi card(G).
- **Rumus & prosedur:** Gunakan stabilizer sebagai subgroup.
- **Contoh & latihan:** Grup orde12 tidak memiliki orbit berukuran5.
- **Batas & asumsi:** Bentuk rasio ukuran memakai grup finite; koset sebagai set dari Buku 12.
- **Keterkaitan:** Memakai Bab 5D (Rumus ukuran orbit); hasil orbit harus membagi ukuran grup menyiapkan Bab 6 (Bebas, reguler dan titik tetap).

</details>

</details>

<details>
<summary><strong>Bab 6: Bebas, reguler dan titik tetap</strong></summary>

**Catatan:** Ukuran orbit menguji freeness, bukan faithful sendirian.

<details>
<summary><strong>A. Aksi bebas</strong></summary>

**Catatan:** Faithful hanya menguji intersection stabilizer.

**Brief:**
- **Tujuan:** Pembaca mampu menguji penetap lokal pada pembahasan aksi bebas.
- **Poin bahasan:** • Aksi bebas; • G_x={e} untuk setiap x. Rujukan: R03-S07.
- **Definisi & notasi:** G_x={e} untuk setiap x.
- **Rumus & prosedur:** Cari semua stabilizer, bukan hanya kernel.
- **Contoh & latihan:** Translasi G pada G bebas.
- **Batas & asumsi:** G finite untuk pernyataan ukuran orbit penuh.
- **Keterkaitan:** Memakai Bab 5 (Orbit–stabilizer sebagai bijeksi koset); hasil aksi bebas menyiapkan Bab 6B (Aksi reguler).

</details>

<details>
<summary><strong>B. Aksi reguler</strong></summary>

**Catatan:** Reguler menggabungkan dua syarat berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun koordinat G untuk X pada pembahasan aksi reguler.
- **Poin bahasan:** • Aksi reguler; • Bebas dan transitif. Rujukan: R03-S07.
- **Definisi & notasi:** Bebas dan transitif.
- **Rumus & prosedur:** Pilih titik x0 dan gunakan g↦gx0 bijektif.
- **Contoh & latihan:** Aksi translasi Z4 pada empat kelas reguler.
- **Batas & asumsi:** G finite untuk pernyataan ukuran orbit penuh.
- **Keterkaitan:** Memakai Bab 6A (Aksi bebas); hasil aksi reguler menyiapkan Bab 6C (Titik tetap global).

</details>

<details>
<summary><strong>C. Titik tetap global</strong></summary>

**Catatan:** Fixed oleh satu unsur berbeda dari fixed oleh seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi orbit singleton pada pembahasan titik tetap global.
- **Poin bahasan:** • Titik tetap global; • X^G={x:gx=x semua g}. Rujukan: R03-S07.
- **Definisi & notasi:** X^G={x:gx=x semua g}.
- **Rumus & prosedur:** Buktikan ekuivalensi fixed global dan orbit ukuran1.
- **Contoh & latihan:** Dalam aksi trivial semua titik fixed global.
- **Batas & asumsi:** G finite untuk pernyataan ukuran orbit penuh.
- **Keterkaitan:** Memakai Bab 6B (Aksi reguler); hasil titik tetap global menyiapkan Bab 6D (Titik tetap suatu unsur).

</details>

<details>
<summary><strong>D. Titik tetap suatu unsur</strong></summary>

**Catatan:** Fix(e)=X selalu menjadi kontribusi utama Burnside.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung fixed-set lokal pada pembahasan titik tetap suatu unsur.
- **Poin bahasan:** • Titik tetap suatu unsur; • Fix(g)={x:gx=x}. Rujukan: R03-S07.
- **Definisi & notasi:** Fix(g)={x:gx=x}.
- **Rumus & prosedur:** Evaluasi satu transformasi pada semua titik.
- **Contoh & latihan:** (12) pada {1,2,3} mempunyai satu titik tetap.
- **Batas & asumsi:** G finite untuk pernyataan ukuran orbit penuh.
- **Keterkaitan:** Memakai Bab 6C (Titik tetap global); hasil titik tetap suatu unsur menyiapkan Bab 6E (Aksi faithful tetapi tidak bebas).

</details>

<details>
<summary><strong>E. Aksi faithful tetapi tidak bebas</strong></summary>

**Catatan:** Contoh tunggal menguji tiga istilah sekaligus.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan faithful dan bebas pada aksi natural S4 dengan menghitung kernel trivial, stabilizer enam unsur dan orbit empat titik.
- **Poin bahasan:** • Menggunakan penetapan semua label untuk kernel; • Mencacah stabilizer satu label; • Membandingkan rasio24/6 dengan ukuran orbit. Rujukan: R03-S07.
- **Definisi & notasi:** Untuk semua σ∈S4 dan i∈X={1,2,3,4}, σ·i=σ(i). G1={σ:σ(1)=1}≅S3, sedangkan kerρ={σ:σ(i)=i untuk semua i∈X}.
- **Rumus & prosedur:** Jika σ menetapkan semua empat label, σ=id. Jika hanya label1 dikunci, tiga label lain dapat dipermutasi dalam3!=6 cara; lalu hitung24/6=4.
- **Contoh & latihan:** Tunjukkan card G=24, card G1=6, orbit1=X dan kerρ={e}; aksi faithful dan transitif, tetapi tidak bebas atau reguler.
- **Batas & asumsi:** G=S4 finite, X empat label abstrak; stabilizer titik tidak harus normal. Faithful bukan syarat stabilizer tiap titik trivial; tidak memakai geometri sudut.
- **Keterkaitan:** Alat: B15-02D kernel aksi dan B15-05D Rumus &amp; prosedur orbit–stabilizer. Bandingkan hasil lokal dengan B15-03E tanpa menghitung ulang S3; menyiapkan B15-06F.

</details>

<details>
<summary><strong>F. Orbit singleton dan stabilizer penuh</strong></summary>

**Catatan:** Orbit kecil berarti banyak penetap, bukan sedikit.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi kasus batas orbit theorem pada pembahasan orbit singleton dan stabilizer penuh.
- **Poin bahasan:** • Orbit singleton dan stabilizer penuh; • Gx={x} iff G_x=G. Rujukan: R03-S07.
- **Definisi & notasi:** Gx={x} iff G_x=G.
- **Rumus & prosedur:** Gunakan aksioma dan criterion stabilizer.
- **Contoh & latihan:** Pada aksi trivial C2 terhadap tiga label, ada tiga singleton.
- **Batas & asumsi:** G finite untuk pernyataan ukuran orbit penuh.
- **Keterkaitan:** Memakai Bab 6E (Aksi faithful tetapi tidak bebas); hasil orbit singleton dan stabilizer penuh menyiapkan Bab 7 (Cayley dan aksi translasi grup).

</details>

</details>

<details>
<summary><strong>Bab 7: Cayley dan aksi translasi grup</strong></summary>

**Catatan:** Grup abstrak dapat direalisasikan sebagai permutasi tanpa teori representasi linear.

<details>
<summary><strong>A. Translasi kiri</strong></summary>

**Catatan:** Himpunan yang diaksi adalah G sendiri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan aksi reguler pada pembahasan translasi kiri.
- **Poin bahasan:** • Translasi kiri; • L_g(x)=gx pada G. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** L_g(x)=gx pada G.
- **Rumus & prosedur:** Verifikasi komposisi LgLh=Lgh.
- **Contoh & latihan:** Untuk C3, translasi generator menjadi 3-siklus.
- **Batas & asumsi:** Bukti embedding memakai homomorfisme Buku 14.
- **Keterkaitan:** Memakai Bab 6 (Bebas, reguler dan titik tetap); hasil translasi kiri menyiapkan Bab 7B (Faithfulness translasi).

</details>

<details>
<summary><strong>B. Faithfulness translasi</strong></summary>

**Catatan:** Satu titik acuan cukup pada aksi reguler ini.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kernel trivial pada pembahasan faithfulness translasi.
- **Poin bahasan:** • Faithfulness translasi; • L_g(e)=g. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** L_g(e)=g.
- **Rumus & prosedur:** Unsur yang menetapkan semua titik khususnya menetapkan e.
- **Contoh & latihan:** Gunakan identitas untuk membedakan dua translasi.
- **Batas & asumsi:** Bukti embedding memakai homomorfisme Buku 14.
- **Keterkaitan:** Memakai Bab 7A (Translasi kiri); hasil faithfulness translasi menyiapkan Bab 7C (Teorema Cayley).

</details>

<details>
<summary><strong>C. Teorema Cayley</strong></summary>

**Catatan:** Embedding bukan klaim G=Sn.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun embedding eksplisit pada pembahasan teorema cayley.
- **Poin bahasan:** • Teorema Cayley; • G isomorfik subgroup Sym(G). Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** G isomorfik subgroup Sym(G).
- **Rumus & prosedur:** Gabungkan L homomorfisme dan injektif.
- **Contoh & latihan:** Untuk G finite orde n, image berada dalam Sn setelah pelabelan.
- **Batas & asumsi:** Bukti embedding memakai homomorfisme Buku 14.
- **Keterkaitan:** Memakai Bab 7B (Faithfulness translasi); hasil teorema cayley menyiapkan Bab 7D (Cayley untuk C2×C2).

</details>

<details>
<summary><strong>D. Cayley untuk C2×C2</strong></summary>

**Catatan:** Koordinat grup menghasilkan permutasi tanpa objek geometri.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung image konkret pada pembahasan cayley untuk c2×c2.
- **Poin bahasan:** • Cayley untuk C2×C2; • Translasi pada empat pasangan biner. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** Translasi pada empat pasangan biner.
- **Rumus & prosedur:** Labeli pasangan dan tuliskan tiga permutasi nonidentitas.
- **Contoh & latihan:** Setiap translasi nontrivial bertipe dua transposisi.
- **Batas & asumsi:** Bukti embedding memakai homomorfisme Buku 14.
- **Keterkaitan:** Memakai Bab 7C (Teorema Cayley); hasil cayley untuk c2×c2 menyiapkan Bab 7E (Batas derajat embedding).

</details>

<details>
<summary><strong>E. Batas derajat embedding</strong></summary>

**Catatan:** Existence theorem tidak menjanjikan embedding terkecil.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan konstruksi dan optimasi pada pembahasan batas derajat embedding.
- **Poin bahasan:** • Batas derajat embedding; • Cayley memberi n label, bukan minimum. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** Cayley memberi n label, bukan minimum.
- **Rumus & prosedur:** Bandingkan aksi reguler dan aksi faithful lain.
- **Contoh & latihan:** S3 natural memakai tiga label, reguler memakai enam.
- **Batas & asumsi:** Bukti embedding memakai homomorfisme Buku 14.
- **Keterkaitan:** Memakai Bab 7D (Cayley untuk C2×C2); hasil batas derajat embedding menyiapkan Bab 8 (Aksi pada koset dan core subgroup).

</details>

</details>

<details>
<summary><strong>Bab 8: Aksi pada koset dan core subgroup</strong></summary>

**Catatan:** Koset memberi aksi transitif bahkan ketika subgroup tidak normal.

<details>
<summary><strong>A. Aksi koset kiri</strong></summary>

**Catatan:** H tidak harus normal untuk aksi ini.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan bebas wakil aksi pada pembahasan aksi koset kiri.
- **Poin bahasan:** • Aksi koset kiri; • g·(aH)=(ga)H. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** g·(aH)=(ga)H.
- **Rumus & prosedur:** Jika aH=bH, kalikan g dari kiri.
- **Contoh & latihan:** S3 bertindak pada tiga koset ⟨(12)⟩.
- **Batas & asumsi:** H≤G; hanya quotient oleh core yang dipakai sebagai grup.
- **Keterkaitan:** Memakai Bab 7 (Cayley dan aksi translasi grup); hasil aksi koset kiri menyiapkan Bab 8B (Transitivitas aksi koset).

</details>

<details>
<summary><strong>B. Transitivitas aksi koset</strong></summary>

**Catatan:** Aksi koset memodelkan semua aksi transitif nanti.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan setiap koset reachable pada pembahasan transitivitas aksi koset.
- **Poin bahasan:** • Transitivitas aksi koset; • aH dicapai dari H oleh a. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** aH dicapai dari H oleh a.
- **Rumus & prosedur:** Bangun penghubung antara dua koset.
- **Contoh & latihan:** Stabilizer koset H adalah H.
- **Batas & asumsi:** H≤G; hanya quotient oleh core yang dipakai sebagai grup.
- **Keterkaitan:** Memakai Bab 8A (Aksi koset kiri); hasil transitivitas aksi koset menyiapkan Bab 8C (Core subgroup).

</details>

<details>
<summary><strong>C. Core subgroup</strong></summary>

**Catatan:** Core adalah subgroup normal terbesar dalam H.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kernel aksi koset pada pembahasan core subgroup.
- **Poin bahasan:** • Core subgroup; • core_G(H)=∩g gHg⁻¹. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** core_G(H)=∩g gHg⁻¹.
- **Rumus & prosedur:** Unsur kernel harus menetapkan setiap aH.
- **Contoh & latihan:** Untuk transposition subgroup S3, core trivial.
- **Batas & asumsi:** H≤G; hanya quotient oleh core yang dipakai sebagai grup.
- **Keterkaitan:** Memakai Bab 8B (Transitivitas aksi koset); hasil core subgroup menyiapkan Bab 8D (Kasus subgroup normal).

</details>

<details>
<summary><strong>D. Kasus subgroup normal</strong></summary>

**Catatan:** Normalitas mengubah makna kernel, bukan keberadaan aksi.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan aksi dan quotient pada pembahasan kasus subgroup normal.
- **Poin bahasan:** • Kasus subgroup normal; • Core H=H bila H◁G. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** Core H=H bila H◁G.
- **Rumus & prosedur:** Buktikan aksi koset mempunyai kernel H.
- **Contoh & latihan:** Untuk A3 di S3, aksi dua koset efektif C2.
- **Batas & asumsi:** H≤G; hanya quotient oleh core yang dipakai sebagai grup.
- **Keterkaitan:** Memakai Bab 8C (Core subgroup); hasil kasus subgroup normal menyiapkan Bab 8E (Model aksi transitif).

</details>

<details>
<summary><strong>E. Model aksi transitif</strong></summary>

**Catatan:** Equivariant bukan homomorfisme grup pada X.

**Brief:**
- **Tujuan:** Pembaca mampu membangun bijeksi equivariant pada pembahasan model aksi transitif.
- **Poin bahasan:** • Model aksi transitif; • X≅set koset G/G_x. Rujukan: R03-S06, R03-S07.
- **Definisi & notasi:** X≅set koset G/G_x.
- **Rumus & prosedur:** Gunakan map orbit–stabilizer dan cek kompatibilitas aksi.
- **Contoh & latihan:** Natural S3 setara aksi koset stabilizer1.
- **Batas & asumsi:** H≤G; hanya quotient oleh core yang dipakai sebagai grup.
- **Keterkaitan:** Memakai Bab 8D (Kasus subgroup normal); hasil model aksi transitif menyiapkan Bab 9 (Konjugasi dan centralizer unsur).

</details>

</details>

<details>
<summary><strong>Bab 9: Konjugasi dan centralizer unsur</strong></summary>

**Catatan:** Aksi konjugasi membaca struktur internal tanpa menukar induk dan objek.

<details>
<summary><strong>A. Aksi konjugasi</strong></summary>

**Catatan:** Inverse urutan produk menjamin aksi kiri.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa identitas dan komposisi pada pembahasan aksi konjugasi.
- **Poin bahasan:** • Aksi konjugasi; • g·x=gxg⁻¹. Rujukan: R03-S07.
- **Definisi & notasi:** g·x=gxg⁻¹.
- **Rumus & prosedur:** Perluas (gh)x(gh)⁻¹.
- **Contoh & latihan:** Gunakan S3 sebagai model finite.
- **Batas & asumsi:** G bertindak pada himpunan unsur G; bukan normalizer subgroup dahulu.
- **Keterkaitan:** Memakai Bab 8 (Aksi pada koset dan core subgroup); hasil aksi konjugasi menyiapkan Bab 9B (Kelas konjugasi).

</details>

<details>
<summary><strong>B. Kelas konjugasi</strong></summary>

**Catatan:** Kelas konjugasi umumnya bukan subgroup.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung satu orbit internal pada pembahasan kelas konjugasi.
- **Poin bahasan:** • Kelas konjugasi; • Cl(x)={gxg⁻¹}. Rujukan: R03-S07.
- **Definisi & notasi:** Cl(x)={gxg⁻¹}.
- **Rumus & prosedur:** Gunakan relabeling siklus dari Buku 13.
- **Contoh & latihan:** Transposisi S3 membentuk kelas tiga unsur.
- **Batas & asumsi:** G bertindak pada himpunan unsur G; bukan normalizer subgroup dahulu.
- **Keterkaitan:** Memakai Bab 9A (Aksi konjugasi); hasil kelas konjugasi menyiapkan Bab 9C (Centralizer unsur).

</details>

<details>
<summary><strong>C. Centralizer unsur</strong></summary>

**Catatan:** Centralizer unsur berbeda dari pusat seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi stabilizer konjugasi pada pembahasan centralizer unsur.
- **Poin bahasan:** • Centralizer unsur; • C_G(x)={g:gx=xg}. Rujukan: R03-S07.
- **Definisi & notasi:** C_G(x)={g:gx=xg}.
- **Rumus & prosedur:** Ubah gxg⁻¹=x menjadi commute.
- **Contoh & latihan:** Centralizer (12) dalam S3 mempunyai orde2.
- **Batas & asumsi:** G bertindak pada himpunan unsur G; bukan normalizer subgroup dahulu.
- **Keterkaitan:** Memakai Bab 9B (Kelas konjugasi); hasil centralizer unsur menyiapkan Bab 9D (Ukuran kelas).

</details>

<details>
<summary><strong>D. Ukuran kelas</strong></summary>

**Catatan:** Class-size membagi card(G) pada grup finite.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan rumus class-size pada pembahasan ukuran kelas.
- **Poin bahasan:** • Ukuran kelas; • card Cl(x)=[G:C_G(x)]. Rujukan: R03-S07.
- **Definisi & notasi:** card Cl(x)=[G:C_G(x)].
- **Rumus & prosedur:** Terapkan orbit–stabilizer, bukan hitung ulang.
- **Contoh & latihan:** Ukuran kelas 3-siklus S3 adalah2.
- **Batas & asumsi:** G bertindak pada himpunan unsur G; bukan normalizer subgroup dahulu.
- **Keterkaitan:** Memakai Bab 9C (Centralizer unsur); hasil ukuran kelas menyiapkan Bab 9E (Konjugasi menjaga orde).

</details>

<details>
<summary><strong>E. Konjugasi menjaga orde</strong></summary>

**Catatan:** Invariant perlu belum tentu cukup pada grup arbitrary.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan invariant orbit pada pembahasan konjugasi menjaga orde.
- **Poin bahasan:** • Konjugasi menjaga orde; • ord(gxg⁻¹)=ord x. Rujukan: R03-S07.
- **Definisi & notasi:** ord(gxg⁻¹)=ord x.
- **Rumus & prosedur:** Tunjukkan pangkat konjugat sama konjugat pangkat.
- **Contoh & latihan:** Transposisi tidak konjugat 3-siklus.
- **Batas & asumsi:** G bertindak pada himpunan unsur G; bukan normalizer subgroup dahulu.
- **Keterkaitan:** Memakai Bab 9D (Ukuran kelas); hasil konjugasi menjaga orde menyiapkan Bab 10 (Normalizer dan aksi pada subgrup).

</details>

</details>

<details>
<summary><strong>Bab 10: Normalizer dan aksi pada subgrup</strong></summary>

**Catatan:** Stabilizer sebuah subgroup bukan centralizer salah satu unsurnya.

<details>
<summary><strong>A. Konjugat subgroup</strong></summary>

**Catatan:** Setwise invariance berbeda dari penetapan tiap anggota.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan aksi tetap dalam X pada pembahasan konjugat subgroup.
- **Poin bahasan:** • Konjugat subgroup; • gHg⁻¹≤G. Rujukan: R03-S07.
- **Definisi & notasi:** gHg⁻¹≤G.
- **Rumus & prosedur:** Gunakan image bijeksi conjugation pada H.
- **Contoh & latihan:** Konjugat subgroup orde2 dalam S3 ada tiga.
- **Batas & asumsi:** X himpunan subgroup, aksi berupa conjugation setwise.
- **Keterkaitan:** Memakai Bab 9 (Konjugasi dan centralizer unsur); hasil konjugat subgroup menyiapkan Bab 10B (Normalizer subgroup).

</details>

<details>
<summary><strong>B. Normalizer subgroup</strong></summary>

**Catatan:** Normalizer mengizinkan anggota H saling dipermutasi.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi stabilizer H pada pembahasan normalizer subgroup.
- **Poin bahasan:** • Normalizer subgroup; • N_G(H)={g:gHg⁻¹=H}. Rujukan: R03-S07.
- **Definisi & notasi:** N_G(H)={g:gHg⁻¹=H}.
- **Rumus & prosedur:** Buktikan subgroup memakai stabilizer theorem.
- **Contoh & latihan:** Normalizer transposition subgroup S3 sama subgroup itu.
- **Batas & asumsi:** X himpunan subgroup, aksi berupa conjugation setwise.
- **Keterkaitan:** Memakai Bab 10A (Konjugat subgroup); hasil normalizer subgroup menyiapkan Bab 10C (Ukuran orbit subgroup).

</details>

<details>
<summary><strong>C. Ukuran orbit subgroup</strong></summary>

**Catatan:** Menghitung unsur dan menghitung subgrup bukan operasi sama.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung subgrup sejenis pada pembahasan ukuran orbit subgroup.
- **Poin bahasan:** • Ukuran orbit subgroup; • Jumlah conjugates H=[G:N_G(H)]. Rujukan: R03-S07.
- **Definisi & notasi:** Jumlah conjugates H=[G:N_G(H)].
- **Rumus & prosedur:** Gunakan orbit–stabilizer pada objek subgroup.
- **Contoh & latihan:** Tiga subgroup orde2 pada S3.
- **Batas & asumsi:** X himpunan subgroup, aksi berupa conjugation setwise.
- **Keterkaitan:** Memakai Bab 10B (Normalizer subgroup); hasil ukuran orbit subgroup menyiapkan Bab 10D (Normal iff normalizer penuh).

</details>

<details>
<summary><strong>D. Normal iff normalizer penuh</strong></summary>

**Catatan:** Normalitas tidak menuntut H sentral.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan normalitas ke orbit singleton pada pembahasan normal iff normalizer penuh.
- **Poin bahasan:** • Normal iff normalizer penuh; • H◁G iff N_G(H)=G. Rujukan: R03-S07.
- **Definisi & notasi:** H◁G iff N_G(H)=G.
- **Rumus & prosedur:** Gunakan definisi invariansi setwise.
- **Contoh & latihan:** A3 memiliki normalizer S3.
- **Batas & asumsi:** X himpunan subgroup, aksi berupa conjugation setwise.
- **Keterkaitan:** Memakai Bab 10C (Ukuran orbit subgroup); hasil normal iff normalizer penuh menyiapkan Bab 10E (Centralizer subgroup dan normalizer).

</details>

<details>
<summary><strong>E. Centralizer subgroup dan normalizer</strong></summary>

**Catatan:** Mengomutasi semua unsur lebih kuat daripada mempertahankan set.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan pointwise dan setwise pada pembahasan centralizer subgroup dan normalizer.
- **Poin bahasan:** • Centralizer subgroup dan normalizer; • C_G(H)⊆N_G(H). Rujukan: R03-S07.
- **Definisi & notasi:** C_G(H)⊆N_G(H).
- **Rumus & prosedur:** Pilih subgroup siklik yang generatornya dapat ditukar invers.
- **Contoh & latihan:** Pada S3, N_G(A3)=S3 tetapi C_G(A3)=A3.
- **Batas & asumsi:** X himpunan subgroup, aksi berupa conjugation setwise.
- **Keterkaitan:** Memakai Bab 10D (Normal iff normalizer penuh); hasil centralizer subgroup dan normalizer menyiapkan Bab 11 (Pusat dan persamaan kelas).

</details>

</details>

<details>
<summary><strong>Bab 11: Pusat dan persamaan kelas</strong></summary>

**Catatan:** Orbit singleton konjugasi adalah unsur pusat.

<details>
<summary><strong>A. Pusat grup</strong></summary>

**Catatan:** Centralizer satu unsur bisa besar meski pusat trivial.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali fixed global konjugasi pada pembahasan pusat grup.
- **Poin bahasan:** • Pusat grup; • Z(G)={x:xg=gx semua g}. Rujukan: R03-S07.
- **Definisi & notasi:** Z(G)={x:xg=gx semua g}.
- **Rumus & prosedur:** Gunakan definisi commutation.
- **Contoh & latihan:** Z(S3)={e}.
- **Batas & asumsi:** G finite; persamaan kelas tidak sama dengan daftar semua subgroup normal.
- **Keterkaitan:** Memakai Bab 10 (Normalizer dan aksi pada subgrup); hasil pusat grup menyiapkan Bab 11B (Pusat adalah subgroup normal).

</details>

<details>
<summary><strong>B. Pusat adalah subgroup normal</strong></summary>

**Catatan:** Normal tidak otomatis sama dengan sentral.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan struktur pusat pada pembahasan pusat adalah subgroup normal.
- **Poin bahasan:** • Pusat adalah subgroup normal; • Intersection centralizers dan conjugation fixed. Rujukan: R03-S07.
- **Definisi & notasi:** Intersection centralizers dan conjugation fixed.
- **Rumus & prosedur:** Gunakan closure dan invariansi langsung.
- **Contoh & latihan:** Pada grup abelian, pusat seluruh G.
- **Batas & asumsi:** G finite; persamaan kelas tidak sama dengan daftar semua subgroup normal.
- **Keterkaitan:** Memakai Bab 11A (Pusat grup); hasil pusat adalah subgroup normal menyiapkan Bab 11C (Persamaan kelas).

</details>

<details>
<summary><strong>C. Persamaan kelas</strong></summary>

**Catatan:** Jumlah wakil kelas tidak sama dengan jumlah unsur.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan dari partisi orbit pada pembahasan persamaan kelas.
- **Poin bahasan:** • Persamaan kelas; • card G=card Z(G)+Σ[G:C_G(x_i)]. Rujukan: R03-S07.
- **Definisi & notasi:** card G=card Z(G)+Σ[G:C_G(x_i)].
- **Rumus & prosedur:** Ambil satu wakil tiap kelas nonsentral.
- **Contoh & latihan:** S3 memberi 6=1+3+2.
- **Batas & asumsi:** G finite; persamaan kelas tidak sama dengan daftar semua subgroup normal.
- **Keterkaitan:** Memakai Bab 11B (Pusat adalah subgroup normal); hasil persamaan kelas menyiapkan Bab 11D (Menyusun kelas S3).

</details>

<details>
<summary><strong>D. Menyusun kelas S3</strong></summary>

**Catatan:** Tiap unsur harus masuk tepat satu kelas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kelengkapan partisi pada pembahasan menyusun kelas s3.
- **Poin bahasan:** • Menyusun kelas S3; • e, transpositions, 3-cycles. Rujukan: R03-S07.
- **Definisi & notasi:** e, transpositions, 3-cycles.
- **Rumus & prosedur:** Gunakan tipe siklus dan centralizers.
- **Contoh & latihan:** Tunjukkan total6 tanpa memasukkan fixed-point berulang.
- **Batas & asumsi:** G finite; persamaan kelas tidak sama dengan daftar semua subgroup normal.
- **Keterkaitan:** Memakai Bab 11C (Persamaan kelas); hasil menyusun kelas s3 menyiapkan Bab 11E (Pusat trivial bukan sederhana).

</details>

<details>
<summary><strong>E. Pusat trivial bukan sederhana</strong></summary>

**Catatan:** Class equation bukan uji kesederhanaan tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu menolak converse tidak sah pada pembahasan pusat trivial bukan sederhana.
- **Poin bahasan:** • Pusat trivial bukan sederhana; • Z(G)={e}. Rujukan: R03-S07.
- **Definisi & notasi:** Z(G)={e}.
- **Rumus & prosedur:** Bedakan pusat dan subgroup normal arbitrary.
- **Contoh & latihan:** S3 pusat trivial tetapi A3 normal proper.
- **Batas & asumsi:** G finite; persamaan kelas tidak sama dengan daftar semua subgroup normal.
- **Keterkaitan:** Memakai Bab 11D (Menyusun kelas S3); hasil pusat trivial bukan sederhana menyiapkan Bab 12 (Akibat aksi bagi grup pangkat prima).

</details>

</details>

<details>
<summary><strong>Bab 12: Akibat aksi bagi grup pangkat prima</strong></summary>

**Catatan:** Pembagian orbit mengubah ukuran menjadi congruence modulo p.

<details>
<summary><strong>A. Orbit p-group</strong></summary>

**Catatan:** Ukuran orbit arbitrary tidak diizinkan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan bentuk ukuran pada pembahasan orbit p-group.
- **Poin bahasan:** • Orbit p-group; • card orbit adalah p^b. Rujukan: R03-S07.
- **Definisi & notasi:** card orbit adalah p^b.
- **Rumus & prosedur:** Gunakan divisibility orbit–stabilizer.
- **Contoh & latihan:** Grup orde8 mempunyai orbit ukuran1,2,4,8.
- **Batas & asumsi:** p prime dan G finite berorde p^a; bukti Sylow penuh Buku 16.
- **Keterkaitan:** Memakai Bab 11 (Pusat dan persamaan kelas); hasil orbit p-group menyiapkan Bab 12B (Congruence titik tetap).

</details>

<details>
<summary><strong>B. Congruence titik tetap</strong></summary>

**Catatan:** X dan G finite diperlukan pada hitungan ini.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dari partisi orbit pada pembahasan congruence titik tetap.
- **Poin bahasan:** • Congruence titik tetap; • card X≡card X^G mod p. Rujukan: R03-S07.
- **Definisi & notasi:** card X≡card X^G mod p.
- **Rumus & prosedur:** Buang orbit nonsingleton yang ukurannya kelipatan p.
- **Contoh & latihan:** C2 pada set berukuran ganjil mempunyai fixed point.
- **Batas & asumsi:** p prime dan G finite berorde p^a; bukti Sylow penuh Buku 16.
- **Keterkaitan:** Memakai Bab 12A (Orbit p-group); hasil congruence titik tetap menyiapkan Bab 12C (Pusat p-group nontrivial).

</details>

<details>
<summary><strong>C. Pusat p-group nontrivial</strong></summary>

**Catatan:** Nontrivial tidak berarti seluruh grup abelian.

**Brief:**
- **Tujuan:** Pembaca mampu mengaplikasikan pada konjugasi pada pembahasan pusat p-group nontrivial.
- **Poin bahasan:** • Pusat p-group nontrivial; • card Z(G)≡0 mod p. Rujukan: R03-S07.
- **Definisi & notasi:** card Z(G)≡0 mod p.
- **Rumus & prosedur:** Gabungkan class equation dan identitas ada di pusat.
- **Contoh & latihan:** Grup orde27 mempunyai pusat minimal3 unsur.
- **Batas & asumsi:** p prime dan G finite berorde p^a; bukti Sylow penuh Buku 16.
- **Keterkaitan:** Memakai Bab 12B (Congruence titik tetap); hasil pusat p-group nontrivial menyiapkan Bab 12D (Grup orde p² abelian).

</details>

<details>
<summary><strong>D. Grup orde p² abelian</strong></summary>

**Catatan:** Langkah quotient cyclic perlu bukti commute eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan melalui dua kasus pusat pada pembahasan grup orde p² abelian.
- **Poin bahasan:** • Grup orde p² abelian; • Jika quotient by center cyclic maka G abelian. Rujukan: R03-S07.
- **Definisi & notasi:** Jika quotient by center cyclic maka G abelian.
- **Rumus & prosedur:** Jika pusat orde p, gunakan generator kelas dan tulis x=g^a z.
- **Contoh & latihan:** Simpulkan setiap grup orde9 abelian.
- **Batas & asumsi:** p prime dan G finite berorde p^a; bukti Sylow penuh Buku 16.
- **Keterkaitan:** Memakai Bab 12C (Pusat p-group nontrivial); hasil grup orde p² abelian menyiapkan Bab 12E (Aksi tidak memberi semua klasifikasi).

</details>

<details>
<summary><strong>E. Aksi tidak memberi semua klasifikasi</strong></summary>

**Catatan:** Klasifikasi abelian/nonabelian tidak selesai oleh satu congruence.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi kesimpulan p-group pada pembahasan aksi tidak memberi semua klasifikasi.
- **Poin bahasan:** • Aksi tidak memberi semua klasifikasi; • Center theorem sebagai hambatan. Rujukan: R03-S07.
- **Definisi & notasi:** Center theorem sebagai hambatan.
- **Rumus & prosedur:** Pisahkan pusat nontrivial dari daftar tipe isomorfisme.
- **Contoh & latihan:** Orde8 memungkinkan grup nonabelian meski pusat nontrivial.
- **Batas & asumsi:** p prime dan G finite berorde p^a; bukti Sylow penuh Buku 16.
- **Keterkaitan:** Memakai Bab 12D (Grup orde p² abelian); hasil aksi tidak memberi semua klasifikasi menyiapkan Bab 13 (Burnside melalui hitung ganda).

</details>

</details>

<details>
<summary><strong>Bab 13: Burnside melalui hitung ganda</strong></summary>

**Catatan:** Jumlah orbit diperoleh dengan menghitung pasangan tetap dua cara.

<details>
<summary><strong>A. Pasangan yang dihitung</strong></summary>

**Catatan:** Tanpa set pasangan, rata-rata tampak tanpa alasan.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan objek hitung ganda pada pembahasan pasangan yang dihitung.
- **Poin bahasan:** • Pasangan yang dihitung; • F={(g,x):gx=x}. Rujukan: R03-S07.
- **Definisi & notasi:** F={(g,x):gx=x}.
- **Rumus & prosedur:** Pisahkan pilihan g dan pilihan x.
- **Contoh & latihan:** Gunakan aksi C3 pada tiga label.
- **Batas & asumsi:** G dan X finite; bukan quotient group X/G.
- **Keterkaitan:** Memakai Bab 12 (Akibat aksi bagi grup pangkat prima); hasil pasangan yang dihitung menyiapkan Bab 13B (Hitung menurut unsur grup).

</details>

<details>
<summary><strong>B. Hitung menurut unsur grup</strong></summary>

**Catatan:** Fixed sets boleh saling overlap dalam cara hitung ini.

**Brief:**
- **Tujuan:** Pembaca mampu membangun jumlah fixed sets pada pembahasan hitung menurut unsur grup.
- **Poin bahasan:** • Hitung menurut unsur grup; • card F=Σ_g card Fix(g). Rujukan: R03-S07.
- **Definisi & notasi:** card F=Σ_g card Fix(g).
- **Rumus & prosedur:** Tetapkan g lalu hitung x yang dipertahankan.
- **Contoh & latihan:** Identitas selalu berkontribusi card X.
- **Batas & asumsi:** G dan X finite; bukan quotient group X/G.
- **Keterkaitan:** Memakai Bab 13A (Pasangan yang dihitung); hasil hitung menurut unsur grup menyiapkan Bab 13C (Hitung menurut titik).

</details>

<details>
<summary><strong>C. Hitung menurut titik</strong></summary>

**Catatan:** Ukuran sama tidak memerlukan subgroup stabilizer identik.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung stabilizers berulang pada pembahasan hitung menurut titik.
- **Poin bahasan:** • Hitung menurut titik; • card F=Σ_x card G_x. Rujukan: R03-S07.
- **Definisi & notasi:** card F=Σ_x card G_x.
- **Rumus & prosedur:** Tetapkan x lalu pilih penetap g.
- **Contoh & latihan:** Pada aksi transitif, setiap stabilizer sama ukuran.
- **Batas & asumsi:** G dan X finite; bukan quotient group X/G.
- **Keterkaitan:** Memakai Bab 13B (Hitung menurut unsur grup); hasil hitung menurut titik menyiapkan Bab 13D (Kontribusi satu orbit).

</details>

<details>
<summary><strong>D. Kontribusi satu orbit</strong></summary>

**Catatan:** Orbit kecil mempunyai stabilizer besar sebagai kompensasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan simplifikasi orbit pada pembahasan kontribusi satu orbit.
- **Poin bahasan:** • Kontribusi satu orbit; • Σ_(x dalam orbit) card G_x=card G. Rujukan: R03-S07.
- **Definisi & notasi:** Σ_(x dalam orbit) card G_x=card G.
- **Rumus & prosedur:** Gabungkan ukuran orbit dan stabilizer konjugat.
- **Contoh & latihan:** Orbit singleton juga menyumbang card G.
- **Batas & asumsi:** G dan X finite; bukan quotient group X/G.
- **Keterkaitan:** Memakai Bab 13C (Hitung menurut titik); hasil kontribusi satu orbit menyiapkan Bab 13E (Rumus Burnside).

</details>

<details>
<summary><strong>E. Rumus Burnside</strong></summary>

**Catatan:** Rata-rata fixed points selalu integer karena bukti pasangan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan theorem penghitungan pada pembahasan rumus burnside.
- **Poin bahasan:** • Rumus Burnside; • Jumlah orbit=(Σ_g card Fix(g))/card G. Rujukan: R03-S07.
- **Definisi & notasi:** Jumlah orbit=(Σ_g card Fix(g))/card G.
- **Rumus & prosedur:** Samakan dua jumlah pasangan dan kelompokkan orbit.
- **Contoh & latihan:** C3 pada tiga label memberi (3+0+0)/3=1.
- **Batas & asumsi:** G dan X finite; bukan quotient group X/G.
- **Keterkaitan:** Memakai Bab 13D (Kontribusi satu orbit); hasil rumus burnside menyiapkan Bab 14 (Aksi pada fungsi dan subset).

</details>

</details>

<details>
<summary><strong>Bab 14: Aksi pada fungsi dan subset</strong></summary>

**Catatan:** Pullback memakai inverse agar memberi aksi kiri yang benar.

<details>
<summary><strong>A. Aksi fungsi sebagai pullback</strong></summary>

**Catatan:** Tanpa inverse, urutan aksi biasanya terbalik.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan aturan komposisi pada pembahasan aksi fungsi sebagai pullback.
- **Poin bahasan:** • Aksi fungsi sebagai pullback; • (g·f)(i)=f(g⁻¹i). Rujukan: R03-S07.
- **Definisi & notasi:** (g·f)(i)=f(g⁻¹i).
- **Rumus & prosedur:** Hitung g·(h·f) dan cocokkan inverse gh.
- **Contoh & latihan:** Ambil G subgroup Sn dan f:{1,…,n}→{0,1}.
- **Batas & asumsi:** Label indeks abstrak; pengubinan dan poligon konkret milik Geometri Buku 19.
- **Keterkaitan:** Memakai Bab 13 (Burnside melalui hitung ganda); hasil aksi fungsi sebagai pullback menyiapkan Bab 14B (Fungsi fixed oleh permutasi).

</details>

<details>
<summary><strong>B. Fungsi fixed oleh permutasi</strong></summary>

**Catatan:** Fixed tidak berarti semua posisi sama warna.

**Brief:**
- **Tujuan:** Pembaca mampu mengkarakterisasi fixed colorings pada pembahasan fungsi fixed oleh permutasi.
- **Poin bahasan:** • Fungsi fixed oleh permutasi; • f konstan pada tiap siklus g. Rujukan: R03-S07.
- **Definisi & notasi:** f konstan pada tiap siklus g.
- **Rumus & prosedur:** Ikuti nilai fungsi sepanjang cycle.
- **Contoh & latihan:** Untuk (12)(3), pilihan biner fixed berjumlah4.
- **Batas & asumsi:** Label indeks abstrak; pengubinan dan poligon konkret milik Geometri Buku 19.
- **Keterkaitan:** Memakai Bab 14A (Aksi fungsi sebagai pullback); hasil fungsi fixed oleh permutasi menyiapkan Bab 14C (Rumus warna bebas).

</details>

<details>
<summary><strong>C. Rumus warna bebas</strong></summary>

**Catatan:** q adalah banyak warna, bukan ukuran grup.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung pilihan per cycle pada pembahasan rumus warna bebas.
- **Poin bahasan:** • Rumus warna bebas; • q^c(g). Rujukan: R03-S07.
- **Definisi & notasi:** q^c(g).
- **Rumus & prosedur:** Tiap cycle mendapat satu dari q label warna.
- **Contoh & latihan:** Pada 4-siklus, binary fixed words ada2.
- **Batas & asumsi:** Label indeks abstrak; pengubinan dan poligon konkret milik Geometri Buku 19.
- **Keterkaitan:** Memakai Bab 14B (Fungsi fixed oleh permutasi); hasil rumus warna bebas menyiapkan Bab 14D (Aksi pada k-subset).

</details>

<details>
<summary><strong>D. Aksi pada k-subset</strong></summary>

**Catatan:** Subset tidak berurutan berbeda dari tuple.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan cardinality terpelihara pada pembahasan aksi pada k-subset.
- **Poin bahasan:** • Aksi pada k-subset; • g·S={gi:i∈S}. Rujukan: R03-S07.
- **Definisi & notasi:** g·S={gi:i∈S}.
- **Rumus & prosedur:** Gunakan bijeksi g dan komposisi.
- **Contoh & latihan:** S3 transitif pada subset dua label.
- **Batas & asumsi:** Label indeks abstrak; pengubinan dan poligon konkret milik Geometri Buku 19.
- **Keterkaitan:** Memakai Bab 14C (Rumus warna bebas); hasil aksi pada k-subset menyiapkan Bab 14E (Aksi diagonal tuple).

</details>

<details>
<summary><strong>E. Aksi diagonal tuple</strong></summary>

**Catatan:** Mengubah ordered menjadi unordered mengubah hitungan.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan stabilizer intersection pada pembahasan aksi diagonal tuple.
- **Poin bahasan:** • Aksi diagonal tuple; • (g·(x,y))=(gx,gy). Rujukan: R03-S07.
- **Definisi & notasi:** (g·(x,y))=(gx,gy).
- **Rumus & prosedur:** Uji fixed simultaneous dan orbit types.
- **Contoh & latihan:** S3 pada ordered pairs memiliki orbit diagonal dan off-diagonal.
- **Batas & asumsi:** Label indeks abstrak; pengubinan dan poligon konkret milik Geometri Buku 19.
- **Keterkaitan:** Memakai Bab 14D (Aksi pada k-subset); hasil aksi diagonal tuple menyiapkan Bab 15 (Kata siklik dan stabilizer periode).

</details>

</details>

<details>
<summary><strong>Bab 15: Kata siklik dan stabilizer periode</strong></summary>

**Catatan:** Kata disamakan hanya oleh pergeseran indeks yang dinyatakan.

<details>
<summary><strong>A. Aksi shift kata</strong></summary>

**Catatan:** Ambient group harus ditentukan sebelum menghitung.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan relasi equivalence kata pada pembahasan aksi shift kata.
- **Poin bahasan:** • Aksi shift kata; • Posisi dalam Z/nZ. Rujukan: R03-S07.
- **Definisi & notasi:** Posisi dalam Z/nZ.
- **Rumus & prosedur:** Shift indeks modulo n dengan konvensi inverse.
- **Contoh & latihan:** Binary words panjang6 diaksi oleh C6.
- **Batas & asumsi:** Rotasi indeks abstrak C_n; tidak menambahkan reflection diam-diam.
- **Keterkaitan:** Memakai Bab 14 (Aksi pada fungsi dan subset); hasil aksi shift kata menyiapkan Bab 15B (Fixed oleh shift r).

</details>

<details>
<summary><strong>B. Fixed oleh shift r</strong></summary>

**Catatan:** Gcd menangkap shift identitas r=0 dengan benar.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan banyak fixed words pada pembahasan fixed oleh shift r.
- **Poin bahasan:** • Fixed oleh shift r; • gcd(n,r) siklus indeks. Rujukan: R03-S07.
- **Definisi & notasi:** gcd(n,r) siklus indeks.
- **Rumus & prosedur:** Gabungkan cycle count dengan q^c.
- **Contoh & latihan:** Untuk n=6,q=2, counts64,2,4,8,4,2.
- **Batas & asumsi:** Rotasi indeks abstrak C_n; tidak menambahkan reflection diam-diam.
- **Keterkaitan:** Memakai Bab 15A (Aksi shift kata); hasil fixed oleh shift r menyiapkan Bab 15C (Burnside kata panjang enam).

</details>

<details>
<summary><strong>C. Burnside kata panjang enam</strong></summary>

**Catatan:** Membagi64 dengan6 keliru karena stabilizer berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung orbit secara lengkap pada pembahasan burnside kata panjang enam.
- **Poin bahasan:** • Burnside kata panjang enam; • Jumlah fixed=84. Rujukan: R03-S07.
- **Definisi & notasi:** Jumlah fixed=84.
- **Rumus & prosedur:** Jumlahkan enam kontribusi lalu bagi6.
- **Contoh & latihan:** Hasil14 kelas binary words.
- **Batas & asumsi:** Rotasi indeks abstrak C_n; tidak menambahkan reflection diam-diam.
- **Keterkaitan:** Memakai Bab 15B (Fixed oleh shift r); hasil burnside kata panjang enam menyiapkan Bab 15D (Periode minimal suatu kata).

</details>

<details>
<summary><strong>D. Periode minimal suatu kata</strong></summary>

**Catatan:** Ukuran orbit bukan selalu panjang kata.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung orbit dari pola ulang pada pembahasan periode minimal suatu kata.
- **Poin bahasan:** • Periode minimal suatu kata; • Stabilizer shift periodik. Rujukan: R03-S07.
- **Definisi & notasi:** Stabilizer shift periodik.
- **Rumus & prosedur:** Cari shift positif terkecil yang mengembalikan kata.
- **Contoh & latihan:** 010101 memiliki orbit2 dan stabilizer3 pada C6.
- **Batas & asumsi:** Rotasi indeks abstrak C_n; tidak menambahkan reflection diam-diam.
- **Keterkaitan:** Memakai Bab 15C (Burnside kata panjang enam); hasil periode minimal suatu kata menyiapkan Bab 15E (Kata dengan bobot tetap).

</details>

<details>
<summary><strong>E. Kata dengan bobot tetap</strong></summary>

**Catatan:** Pembatasan inventory mengubah fixed-set count.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi X sebelum Burnside pada pembahasan kata dengan bobot tetap.
- **Poin bahasan:** • Kata dengan bobot tetap; • Jumlah simbol1 invariant shift. Rujukan: R03-S07.
- **Definisi & notasi:** Jumlah simbol1 invariant shift.
- **Rumus & prosedur:** Hitung fixed words yang memenuhi bobot, bukan semua q^c.
- **Contoh & latihan:** Binary words panjang4 bobot2 memiliki dua orbit shift.
- **Batas & asumsi:** Rotasi indeks abstrak C_n; tidak menambahkan reflection diam-diam.
- **Keterkaitan:** Memakai Bab 15D (Periode minimal suatu kata); hasil kata dengan bobot tetap menyiapkan Bab 16 (Orbit tuple dan pola kesamaan label).

</details>

</details>

<details>
<summary><strong>Bab 16: Orbit tuple dan pola kesamaan label</strong></summary>

**Catatan:** Tuple menyimpan urutan sehingga orbitnya tidak boleh disamakan dengan orbit subset.

<details>
<summary><strong>A. Diagonal dan off-diagonal</strong></summary>

**Catatan:** Tuple terurut mempunyai dua posisi yang berbeda fungsi.

**Brief:**
- **Tujuan:** Pembaca mampu membagi pasangan menurut kesamaan pada pembahasan diagonal dan off-diagonal.
- **Poin bahasan:** • Diagonal dan off-diagonal; • X² dengan aksi simultan. Rujukan: R03-S07.
- **Definisi & notasi:** X² dengan aksi simultan.
- **Rumus & prosedur:** Kesamaan dua koordinat terpelihara oleh bijeksi.
- **Contoh & latihan:** Natural S3 memberi orbit ukuran3 dan6 pada sembilan pasangan.
- **Batas & asumsi:** Aksi diagonal pada indeks abstrak; tidak mengklasifikasi konfigurasi geometri.
- **Keterkaitan:** Memakai Bab 15 (Kata siklik dan stabilizer periode); hasil diagonal dan off-diagonal menyiapkan Bab 16B (Dua-transitif).

</details>

<details>
<summary><strong>B. Dua-transitif</strong></summary>

**Catatan:** Transitif titik tunggal belum mengendalikan pasangan.

**Brief:**
- **Tujuan:** Pembaca mampu menguji syarat lebih kuat dari transitif pada pembahasan dua-transitif.
- **Poin bahasan:** • Dua-transitif; • Transitively acting on ordered distinct pairs. Rujukan: R03-S07.
- **Definisi & notasi:** Transitively acting on ordered distinct pairs.
- **Rumus & prosedur:** Cari penghubung dua pasangan label berbeda sekaligus.
- **Contoh & latihan:** Natural Sn dua-transitif untuk n≥2.
- **Batas & asumsi:** Aksi diagonal pada indeks abstrak; tidak mengklasifikasi konfigurasi geometri.
- **Keterkaitan:** Memakai Bab 16A (Diagonal dan off-diagonal); hasil dua-transitif menyiapkan Bab 16C (Aksi reguler pada pasangan).

</details>

<details>
<summary><strong>C. Aksi reguler pada pasangan</strong></summary>

**Catatan:** Invariant lengkap perlu dibuktikan cukup, bukan hanya perlu.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi orbit lewat selisih pada pembahasan aksi reguler pada pasangan.
- **Poin bahasan:** • Aksi reguler pada pasangan; • C4 menerjemahkan kedua koordinat. Rujukan: R03-S07.
- **Definisi & notasi:** C4 menerjemahkan kedua koordinat.
- **Rumus & prosedur:** Selisih y−x modulo4 invariant dan lengkap.
- **Contoh & latihan:** Empat orbit pasangan C4 masing-masing ukuran4.
- **Batas & asumsi:** Aksi diagonal pada indeks abstrak; tidak mengklasifikasi konfigurasi geometri.
- **Keterkaitan:** Memakai Bab 16B (Dua-transitif); hasil aksi reguler pada pasangan menyiapkan Bab 16D (Stabilizer pasangan dan dua-transitivitas).

</details>

<details>
<summary><strong>D. Stabilizer pasangan dan dua-transitivitas</strong></summary>

**Catatan:** Dua titik terkunci berbeda dari satu titik terkunci.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan kondisi lokal dengan orbit pasangan pada pembahasan stabilizer pasangan dan dua-transitivitas.
- **Poin bahasan:** • Stabilizer pasangan dan dua-transitivitas; • G_(x,y)=G_x∩G_y. Rujukan: R03-S07.
- **Definisi & notasi:** G_(x,y)=G_x∩G_y.
- **Rumus & prosedur:** Gunakan orbit–stabilizer pada X² tanpa mengulang proof.
- **Contoh & latihan:** Stabilizer pasangan berbeda natural S4 berorde2, orbit12.
- **Batas & asumsi:** Aksi diagonal pada indeks abstrak; tidak mengklasifikasi konfigurasi geometri.
- **Keterkaitan:** Memakai Bab 16C (Aksi reguler pada pasangan); hasil stabilizer pasangan dan dua-transitivitas menyiapkan Bab 16E (Tuple dengan tiga koordinat).

</details>

<details>
<summary><strong>E. Tuple dengan tiga koordinat</strong></summary>

**Catatan:** Label dapat diganti tetapi posisi tuple tidak dipermutasi.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun tipe berdasarkan partisi posisi pada pembahasan tuple dengan tiga koordinat.
- **Poin bahasan:** • Tuple dengan tiga koordinat; • Pola equality sebagai invariant Sn. Rujukan: R03-S07.
- **Definisi & notasi:** Pola equality sebagai invariant Sn.
- **Rumus & prosedur:** Pisahkan semua sama, dua sama dan semua berbeda.
- **Contoh & latihan:** Untuk natural S3 pada triples ada lima orbit equality patterns.
- **Batas & asumsi:** Aksi diagonal pada indeks abstrak; tidak mengklasifikasi konfigurasi geometri.
- **Keterkaitan:** Memakai Bab 16D (Stabilizer pasangan dan dua-transitivitas); hasil tuple dengan tiga koordinat menyiapkan Bab 17 (Pembalikan indeks dan batas equivalence kata).

</details>

</details>

<details>
<summary><strong>Bab 17: Pembalikan indeks dan batas equivalence kata</strong></summary>

**Catatan:** Menambah pembalikan mengubah grup dan dapat menyatukan kelas shift lama.

<details>
<summary><strong>A. Grup transformasi indeks dua belas</strong></summary>

**Catatan:** Bentuk formula memisahkan transformasi, bukan gambar geometri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan himpunan transformasi tertutup pada pembahasan grup transformasi indeks dua belas.
- **Poin bahasan:** • Grup transformasi indeks dua belas; • i↦i+k dan i↦k−i. Rujukan: R03-S07.
- **Definisi & notasi:** i↦i+k dan i↦k−i.
- **Rumus & prosedur:** Komposisikan dua bentuk dan cek invers.
- **Contoh & latihan:** Untuk Z6 terdapat enam shifts dan enam reversals.
- **Batas & asumsi:** Indeks di Z6; gunakan permutasi formal saja, bukan poligon atau pengubinan.
- **Keterkaitan:** Memakai Bab 16 (Orbit tuple dan pola kesamaan label); hasil grup transformasi indeks dua belas menyiapkan Bab 17B (Fixed words pada pembalikan genap).

</details>

<details>
<summary><strong>B. Fixed words pada pembalikan genap</strong></summary>

**Catatan:** Titik tetap indeks memberi pilihan warna independen.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung siklus indeks pada pembahasan fixed words pada pembalikan genap.
- **Poin bahasan:** • Fixed words pada pembalikan genap; • s_k(i)=k−i dengan k genap. Rujukan: R03-S07.
- **Definisi & notasi:** s_k(i)=k−i dengan k genap.
- **Rumus & prosedur:** Ada dua fixed positions dan dua transposisi.
- **Contoh & latihan:** Binary words fixed berjumlah16 untuk setiap k genap.
- **Batas & asumsi:** Indeks di Z6; gunakan permutasi formal saja, bukan poligon atau pengubinan.
- **Keterkaitan:** Memakai Bab 17A (Grup transformasi indeks dua belas); hasil fixed words pada pembalikan genap menyiapkan Bab 17C (Fixed words pada pembalikan ganjil).

</details>

<details>
<summary><strong>C. Fixed words pada pembalikan ganjil</strong></summary>

**Catatan:** Jenis pembalikan memberi kontribusi yang berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung tiga pasangan posisi pada pembahasan fixed words pada pembalikan ganjil.
- **Poin bahasan:** • Fixed words pada pembalikan ganjil; • s_k tanpa fixed position. Rujukan: R03-S07.
- **Definisi & notasi:** s_k tanpa fixed position.
- **Rumus & prosedur:** Setiap pasangan wajib berwarna sama.
- **Contoh & latihan:** Binary words fixed berjumlah8 untuk setiap k ganjil.
- **Batas & asumsi:** Indeks di Z6; gunakan permutasi formal saja, bukan poligon atau pengubinan.
- **Keterkaitan:** Memakai Bab 17B (Fixed words pada pembalikan genap); hasil fixed words pada pembalikan ganjil menyiapkan Bab 17D (Burnside dengan reversal tambahan).

</details>

<details>
<summary><strong>D. Burnside dengan reversal tambahan</strong></summary>

**Catatan:** Tidak boleh menambah reflection tanpa mengubah rata-rata.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung equivalence lebih kasar pada pembahasan burnside dengan reversal tambahan.
- **Poin bahasan:** • Burnside dengan reversal tambahan; • Jumlah fixed shifts84, reversals72. Rujukan: R03-S07.
- **Definisi & notasi:** Jumlah fixed shifts84, reversals72.
- **Rumus & prosedur:** Bagi156 oleh12 dan bandingkan shifts saja.
- **Contoh & latihan:** Hasil13 orbit, bukan14.
- **Batas & asumsi:** Indeks di Z6; gunakan permutasi formal saja, bukan poligon atau pengubinan.
- **Keterkaitan:** Memakai Bab 17C (Fixed words pada pembalikan ganjil); hasil burnside dengan reversal tambahan menyiapkan Bab 17E (Bobot tiga dan reversal).

</details>

<details>
<summary><strong>E. Bobot tiga dan reversal</strong></summary>

**Catatan:** Pembatasan bobot harus tetap invariant oleh seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung inventory terbatas pada pembahasan bobot tiga dan reversal.
- **Poin bahasan:** • Bobot tiga dan reversal; • X={binary words panjang6 bobot3}. Rujukan: R03-S07.
- **Definisi & notasi:** X={binary words panjang6 bobot3}.
- **Rumus & prosedur:** Enumerasi orbit shifts lalu lihat pasangan orbit yang disatukan reversal.
- **Contoh & latihan:** Empat shift-orbits menjadi tiga orbits setelah reversal.
- **Batas & asumsi:** Indeks di Z6; gunakan permutasi formal saja, bukan poligon atau pengubinan.
- **Keterkaitan:** Memakai Bab 17D (Burnside dengan reversal tambahan); hasil bobot tiga dan reversal menyiapkan Bab 18 (Pemeriksaan hitungan orbit dan batas simetri).

</details>

</details>

<details>
<summary><strong>Bab 18: Pemeriksaan hitungan orbit dan batas simetri</strong></summary>

**Catatan:** Evaluasi mencocokkan enumerasi kelas dengan hitung fixed sets.

<details>
<summary><strong>A. Enumerasi orbit binary kecil</strong></summary>

**Catatan:** Wakil kanonik dipilih sesudah relation ditentukan.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun wakil kanonik pada pembahasan enumerasi orbit binary kecil.
- **Poin bahasan:** • Enumerasi orbit binary kecil; • C4 pada {0,1}^4. Rujukan: R03-S07.
- **Definisi & notasi:** C4 pada {0,1}^4.
- **Rumus & prosedur:** Kelompokkan seluruh16 kata menurut shift.
- **Contoh & latihan:** Burnside memberi (16+2+4+2)/4=6.
- **Batas & asumsi:** Tidak menggunakan software sebagai bukti umum; diagram bangun konkret di luar scope.
- **Keterkaitan:** Memakai Bab 17 (Pembalikan indeks dan batas equivalence kata); hasil enumerasi orbit binary kecil menyiapkan Bab 18B (Grup berbeda memberi kelas berbeda).

</details>

<details>
<summary><strong>B. Grup berbeda memberi kelas berbeda</strong></summary>

**Catatan:** Menambah transformasi dapat menyatukan orbit lama.

**Brief:**
- **Tujuan:** Pembaca mampu menguji ketergantungan pada G pada pembahasan grup berbeda memberi kelas berbeda.
- **Poin bahasan:** • Grup berbeda memberi kelas berbeda; • C4 versus grup semua permutasi indeks. Rujukan: R03-S07.
- **Definisi & notasi:** C4 versus grup semua permutasi indeks.
- **Rumus & prosedur:** Bandingkan equivalence shift dengan equivalence berdasarkan bobot.
- **Contoh & latihan:** Untuk S4 pada binary words, orbit berjumlah5.
- **Batas & asumsi:** Tidak menggunakan software sebagai bukti umum; diagram bangun konkret di luar scope.
- **Keterkaitan:** Memakai Bab 18A (Enumerasi orbit binary kecil); hasil grup berbeda memberi kelas berbeda menyiapkan Bab 18C (Peta equivariant).

</details>

<details>
<summary><strong>C. Peta equivariant</strong></summary>

**Catatan:** Invariant adalah contoh equivariant map khusus.

**Brief:**
- **Tujuan:** Pembaca mampu menguji kompatibilitas model aksi pada pembahasan peta equivariant.
- **Poin bahasan:** • Peta equivariant; • f(gx)=g f(x). Rujukan: R03-S07.
- **Definisi & notasi:** f(gx)=g f(x).
- **Rumus & prosedur:** Bandingkan dua lintasan dari x ke f(gx).
- **Contoh & latihan:** Map kata ke bobot invariant menuju set dengan aksi trivial.
- **Batas & asumsi:** Tidak menggunakan software sebagai bukti umum; diagram bangun konkret di luar scope.
- **Keterkaitan:** Memakai Bab 18B (Grup berbeda memberi kelas berbeda); hasil peta equivariant menyiapkan Bab 18D (Mendeteksi naive division).

</details>

<details>
<summary><strong>D. Mendeteksi naive division</strong></summary>

**Catatan:** Formula sederhana perlu freeness, bukan transitivity.

**Brief:**
- **Tujuan:** Pembaca mampu mendiagnosis syarat formula sederhana pada pembahasan mendeteksi naive division.
- **Poin bahasan:** • Mendeteksi naive division; • card X/card G hanya untuk aksi bebas. Rujukan: R03-S07.
- **Definisi & notasi:** card X/card G hanya untuk aksi bebas.
- **Rumus & prosedur:** Cari satu stabilizer nontrivial dan periksa orbitnya.
- **Contoh & latihan:** Kata0000 fixed oleh seluruh C4.
- **Batas & asumsi:** Tidak menggunakan software sebagai bukti umum; diagram bangun konkret di luar scope.
- **Keterkaitan:** Memakai Bab 18C (Peta equivariant); hasil mendeteksi naive division menyiapkan Bab 18E (Sertifikat orbit akhir).

</details>

<details>
<summary><strong>E. Sertifikat orbit akhir</strong></summary>

**Catatan:** Kesepakatan angka tidak membuktikan aksi awal sudah benar.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun penghitungan dapat ditelusuri pada pembahasan sertifikat orbit akhir.
- **Poin bahasan:** • Sertifikat orbit akhir; • Aksi→fixed sets→jumlah→enumerasi. Rujukan: R03-S07.
- **Definisi & notasi:** Aksi→fixed sets→jumlah→enumerasi.
- **Rumus & prosedur:** Tulis grup, domain, fixed counts dan wakil kelas.
- **Contoh & latihan:** Untuk kata panjang6, cocokkan14 kelas dengan84 pasangan rata-rata.
- **Batas & asumsi:** Tidak menggunakan software sebagai bukti umum; diagram bangun konkret di luar scope.
- **Keterkaitan:** Memakai Bab 18D (Mendeteksi naive division); hasil sertifikat orbit akhir menyiapkan Buku 16.

</details>

</details>
