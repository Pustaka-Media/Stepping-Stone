# Grup Siklik dan Grup Permutasi: Orde, Dekomposisi Siklus, dan Tanda Permutasi

## Daftar Bab Buku 13

<details>
<summary><strong>Bab 1: Satu generator dan seluruh grup</strong></summary>

**Catatan:** Siklik menyatakan keberadaan satu generator, bukan bentuk penulisan unsur.

<details>
<summary><strong>A. Definisi siklik</strong></summary>

**Catatan:** Memuat satu unsur berorde besar belum otomatis membuktikan cakupan.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali cakupan generator pada pembahasan definisi siklik.
- **Poin bahasan:** • Definisi siklik; • G=⟨a⟩={a^k:k∈Z}. Rujukan: R03-S03.
- **Definisi & notasi:** G=⟨a⟩={a^k:k∈Z}.
- **Rumus & prosedur:** Periksa setiap unsur merupakan pangkat satu a.
- **Contoh & latihan:** Z6 aditif dibangkitkan 1.
- **Batas & asumsi:** Pakai fondasi pangkat Buku 12; tidak mengulang aksioma grup.
- **Keterkaitan:** Memakai Aksioma, pangkat, orde, subgrup dan Lagrange Buku 12; hasil definisi siklik menyiapkan Bab 1B (Notasi aditif generator).

</details>

<details>
<summary><strong>B. Notasi aditif generator</strong></summary>

**Catatan:** Pangkat multiplikatif tidak dipakai mentah dalam operasi tambah.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan pangkat ke kelipatan pada pembahasan notasi aditif generator.
- **Poin bahasan:** • Notasi aditif generator; • ⟨a⟩={ka:k∈Z}. Rujukan: R03-S03.
- **Definisi & notasi:** ⟨a⟩={ka:k∈Z}.
- **Rumus & prosedur:** Tetapkan operasi sebelum menghitung.
- **Contoh & latihan:** Dalam Z12, ⟨4⟩={0,4,8}.
- **Batas & asumsi:** Pakai fondasi pangkat Buku 12; tidak mengulang aksioma grup.
- **Keterkaitan:** Memakai Bab 1A (Definisi siklik); hasil notasi aditif generator menyiapkan Bab 1C (Siklik mengimplikasikan abelian).

</details>

<details>
<summary><strong>C. Siklik mengimplikasikan abelian</strong></summary>

**Catatan:** Implikasi balik memerlukan tandingan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan komutativitas siklik pada pembahasan siklik mengimplikasikan abelian.
- **Poin bahasan:** • Siklik mengimplikasikan abelian; • a^r a^s=a^(r+s). Rujukan: R03-S03.
- **Definisi & notasi:** a^r a^s=a^(r+s).
- **Rumus & prosedur:** Gunakan penjumlahan eksponen integer.
- **Contoh & latihan:** Jelaskan mengapa urutan kelipatan generator tidak berpengaruh.
- **Batas & asumsi:** Pakai fondasi pangkat Buku 12; tidak mengulang aksioma grup.
- **Keterkaitan:** Memakai Bab 1B (Notasi aditif generator); hasil siklik mengimplikasikan abelian menyiapkan Bab 1D (Abelian belum siklik).

</details>

<details>
<summary><strong>D. Abelian belum siklik</strong></summary>

**Catatan:** Satu invariant dapat menolak semua kandidat generator.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun tandingan converse pada pembahasan abelian belum siklik.
- **Poin bahasan:** • Abelian belum siklik; • C2×C2. Rujukan: R03-S03.
- **Definisi & notasi:** C2×C2.
- **Rumus & prosedur:** Hitung orde semua unsur dan bandingkan dengan ukuran grup.
- **Contoh & latihan:** Tiga unsur nonidentitas masing-masing berorde dua.
- **Batas & asumsi:** Pakai fondasi pangkat Buku 12; tidak mengulang aksioma grup.
- **Keterkaitan:** Memakai Bab 1C (Siklik mengimplikasikan abelian); hasil abelian belum siklik menyiapkan Bab 1E (Membuktikan grup dibangkitkan).

</details>

<details>
<summary><strong>E. Membuktikan grup dibangkitkan</strong></summary>

**Catatan:** Eksistensi generator harus ditunjukkan, bukan ditebak.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun sertifikat generator pada pembahasan membuktikan grup dibangkitkan.
- **Poin bahasan:** • Membuktikan grup dibangkitkan; • Ukuran ⟨a⟩ sama ukuran G hingga. Rujukan: R03-S03.
- **Definisi & notasi:** Ukuran ⟨a⟩ sama ukuran G hingga.
- **Rumus & prosedur:** Daftar pangkat berbeda hingga seluruh anggota tercakup.
- **Contoh & latihan:** Pada U(5), pangkat 2 mencakup empat unit.
- **Batas & asumsi:** Pakai fondasi pangkat Buku 12; tidak mengulang aksioma grup.
- **Keterkaitan:** Memakai Bab 1D (Abelian belum siklik); hasil membuktikan grup dibangkitkan menyiapkan Bab 2 (Siklik hingga dan tak hingga).

</details>

</details>

<details>
<summary><strong>Bab 2: Siklik hingga dan tak hingga</strong></summary>

**Catatan:** Kesamaan pangkat memiliki arti berbeda bila periode tidak tersedia.

<details>
<summary><strong>A. Pangkat pada generator tak hingga</strong></summary>

**Catatan:** Tidak ada reduksi eksponen modulo bilangan hingga.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan keunikan eksponen pada pembahasan pangkat pada generator tak hingga.
- **Poin bahasan:** • Pangkat pada generator tak hingga; • a^r=a^s iff r=s. Rujukan: R03-S03.
- **Definisi & notasi:** a^r=a^s iff r=s.
- **Rumus & prosedur:** Batalkan untuk mendapatkan a^(r−s)=e.
- **Contoh & latihan:** Pada Z, kelipatan generator 1 mempunyai indeks unik.
- **Batas & asumsi:** Isomorfisme formal di Buku 14; di sini korespondensi pangkat saja.
- **Keterkaitan:** Memakai Bab 1 (Satu generator dan seluruh grup); hasil pangkat pada generator tak hingga menyiapkan Bab 2B (Pangkat pada generator berorde n).

</details>

<details>
<summary><strong>B. Pangkat pada generator berorde n</strong></summary>

**Catatan:** Wakil eksponen bukan unsur yang berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kesamaan lewat residu pada pembahasan pangkat pada generator berorde n.
- **Poin bahasan:** • Pangkat pada generator berorde n; • a^r=a^s iff n membagi r−s. Rujukan: R03-S03.
- **Definisi & notasi:** a^r=a^s iff n membagi r−s.
- **Rumus & prosedur:** Gunakan pembagian eksponen dan minimalitas n.
- **Contoh & latihan:** Dalam C8, a¹¹=a³.
- **Batas & asumsi:** Isomorfisme formal di Buku 14; di sini korespondensi pangkat saja.
- **Keterkaitan:** Memakai Bab 2A (Pangkat pada generator tak hingga); hasil pangkat pada generator berorde n menyiapkan Bab 2C (Bentuk baku anggota hingga).

</details>

<details>
<summary><strong>C. Bentuk baku anggota hingga</strong></summary>

**Catatan:** Pencacahan memerlukan cakupan dan keunikan sekaligus.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun daftar lengkap pada pembahasan bentuk baku anggota hingga.
- **Poin bahasan:** • Bentuk baku anggota hingga; • e,a,…,a^(n−1). Rujukan: R03-S03.
- **Definisi & notasi:** e,a,…,a^(n−1).
- **Rumus & prosedur:** Buktikan mencakup semua pangkat dan tidak berulang.
- **Contoh & latihan:** Daftar C5 dalam notasi eksponen.
- **Batas & asumsi:** Isomorfisme formal di Buku 14; di sini korespondensi pangkat saja.
- **Keterkaitan:** Memakai Bab 2B (Pangkat pada generator berorde n); hasil bentuk baku anggota hingga menyiapkan Bab 2D (Generator Z).

</details>

<details>
<summary><strong>D. Generator Z</strong></summary>

**Catatan:** Generator negatif bukan pengecualian operasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan hanya dua generator pada pembahasan generator z.
- **Poin bahasan:** • Generator Z; • 1 dan −1. Rujukan: R03-S03.
- **Definisi & notasi:** 1 dan −1.
- **Rumus & prosedur:** Tunjukkan kelipatan k melewatkan 1 bila nilai mutlak k&gt;1.
- **Contoh & latihan:** Bandingkan ⟨2⟩ dan ⟨−1⟩ di Z.
- **Batas & asumsi:** Isomorfisme formal di Buku 14; di sini korespondensi pangkat saja.
- **Keterkaitan:** Memakai Bab 2C (Bentuk baku anggota hingga); hasil generator z menyiapkan Bab 2E (Urutan pangkat dan periode).

</details>

<details>
<summary><strong>E. Urutan pangkat dan periode</strong></summary>

**Catatan:** Sisa negatif harus dinormalisasi secara konsisten.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun reduksi efisien pada pembahasan urutan pangkat dan periode.
- **Poin bahasan:** • Urutan pangkat dan periode; • a^(k+n)=a^k. Rujukan: R03-S03.
- **Definisi & notasi:** a^(k+n)=a^k.
- **Rumus & prosedur:** Reduksi eksponen integer sebelum menghitung pangkat.
- **Contoh & latihan:** Jika ord(a)=7, sederhanakan a^(−10).
- **Batas & asumsi:** Isomorfisme formal di Buku 14; di sini korespondensi pangkat saja.
- **Keterkaitan:** Memakai Bab 2D (Generator Z); hasil urutan pangkat dan periode menyiapkan Bab 3 (Orde pangkat melalui pembagi bersama).

</details>

</details>

<details>
<summary><strong>Bab 3: Orde pangkat melalui pembagi bersama</strong></summary>

**Catatan:** Syarat n membagi km menghasilkan rumus, bukan tebakan pembagian eksponen.

<details>
<summary><strong>A. Persamaan identitas pangkat</strong></summary>

**Catatan:** Mencari sembarang m belum menemukan orde.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan masalah orde pada pembahasan persamaan identitas pangkat.
- **Poin bahasan:** • Persamaan identitas pangkat; • n membagi km. Rujukan: R03-S03.
- **Definisi & notasi:** n membagi km.
- **Rumus & prosedur:** Cari m positif terkecil dengan (a^k)^m=e.
- **Contoh & latihan:** Untuk n=18,k=6, m terkecil ialah 3.
- **Batas & asumsi:** ord(a)=n hingga dan n positif; kasus tak hingga ditangani terpisah.
- **Keterkaitan:** Memakai Bab 2 (Siklik hingga dan tak hingga); hasil persamaan identitas pangkat menyiapkan Bab 3B (Reduksi dengan gcd).

</details>

<details>
<summary><strong>B. Reduksi dengan gcd</strong></summary>

**Catatan:** Pembagian oleh k umumnya tidak menghasilkan integer tepat.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan rumus orde pada pembahasan reduksi dengan gcd.
- **Poin bahasan:** • Reduksi dengan gcd; • n=dn′, k=dk′, gcd(n′,k′)=1. Rujukan: R03-S03.
- **Definisi & notasi:** n=dn′, k=dk′, gcd(n′,k′)=1.
- **Rumus & prosedur:** Ubah n membagi km menjadi n′ membagi m.
- **Contoh & latihan:** Buktikan ord(a^k)=n/gcd(n,k).
- **Batas & asumsi:** ord(a)=n hingga dan n positif; kasus tak hingga ditangani terpisah.
- **Keterkaitan:** Memakai Bab 3A (Persamaan identitas pangkat); hasil reduksi dengan gcd menyiapkan Bab 3C (Eksponen negatif dan nol).

</details>

<details>
<summary><strong>C. Eksponen negatif dan nol</strong></summary>

**Catatan:** Rumus harus mencakup unsur identitas.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas rumus tanpa pengecualian palsu pada pembahasan eksponen negatif dan nol.
- **Poin bahasan:** • Eksponen negatif dan nol; • gcd(n,−k)=gcd(n,k). Rujukan: R03-S03.
- **Definisi & notasi:** gcd(n,−k)=gcd(n,k).
- **Rumus & prosedur:** Gunakan ord(e)=1 dan definisi gcd.
- **Contoh & latihan:** Dalam C12, hitung orde a⁻⁸ dan a⁰.
- **Batas & asumsi:** ord(a)=n hingga dan n positif; kasus tak hingga ditangani terpisah.
- **Keterkaitan:** Memakai Bab 3B (Reduksi dengan gcd); hasil eksponen negatif dan nol menyiapkan Bab 3D (Orde pangkat bertingkat).

</details>

<details>
<summary><strong>D. Orde pangkat bertingkat</strong></summary>

**Catatan:** Konsistensi dua metode menjadi pemeriksaan jawaban.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan dua lintasan hitung pada pembahasan orde pangkat bertingkat.
- **Poin bahasan:** • Orde pangkat bertingkat; • ord((a^r)^s). Rujukan: R03-S03.
- **Definisi & notasi:** ord((a^r)^s).
- **Rumus & prosedur:** Gunakan rumus sekali dengan rs lalu dua kali berturut.
- **Contoh & latihan:** Pada C24, tentukan orde (a⁴)³.
- **Batas & asumsi:** ord(a)=n hingga dan n positif; kasus tak hingga ditangani terpisah.
- **Keterkaitan:** Memakai Bab 3C (Eksponen negatif dan nol); hasil orde pangkat bertingkat menyiapkan Bab 3E (Orde pada siklik tak hingga).

</details>

<details>
<summary><strong>E. Orde pada siklik tak hingga</strong></summary>

**Catatan:** Rumus finite n/gcd tidak dipaksakan ke simbol infinity.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan versi tanpa modulus pada pembahasan orde pada siklik tak hingga.
- **Poin bahasan:** • Orde pada siklik tak hingga; • k≠0 ⇒ ord(a^k)=∞. Rujukan: R03-S03.
- **Definisi & notasi:** k≠0 ⇒ ord(a^k)=∞.
- **Rumus & prosedur:** Dari a^(km)=e peroleh km=0.
- **Contoh & latihan:** Pada Z, unsur 6 berorde tak hingga.
- **Batas & asumsi:** ord(a)=n hingga dan n positif; kasus tak hingga ditangani terpisah.
- **Keterkaitan:** Memakai Bab 3D (Orde pangkat bertingkat); hasil orde pada siklik tak hingga menyiapkan Bab 4 (Generator dan fungsi Euler).

</details>

</details>

<details>
<summary><strong>Bab 4: Generator dan fungsi Euler</strong></summary>

**Catatan:** Banyaknya generator dihitung dari residu yang relatif prima.

<details>
<summary><strong>A. Kriteria generator</strong></summary>

**Catatan:** Orde penuh memberikan sertifikat generator.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan orde dan cakupan pada pembahasan kriteria generator.
- **Poin bahasan:** • Kriteria generator; • ⟨a^k⟩=G iff gcd(n,k)=1. Rujukan: R03-S03.
- **Definisi & notasi:** ⟨a^k⟩=G iff gcd(n,k)=1.
- **Rumus & prosedur:** Generator harus mempunyai orde n.
- **Contoh & latihan:** Untuk C18, uji eksponen 5 dan 6.
- **Batas & asumsi:** Fungsi Euler sebagai pencacahan prasyarat Teori Bilangan; tidak membuktikan Euler theorem.
- **Keterkaitan:** Memakai Bab 3 (Orde pangkat melalui pembagi bersama); hasil kriteria generator menyiapkan Bab 4B (Daftar unit eksponen).

</details>

<details>
<summary><strong>B. Daftar unit eksponen</strong></summary>

**Catatan:** Eksponen kongruen tidak dihitung dua kali.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan semua generator tanpa pengulangan pada pembahasan daftar unit eksponen.
- **Poin bahasan:** • Daftar unit eksponen; • U(n). Rujukan: R03-S03.
- **Definisi & notasi:** U(n).
- **Rumus & prosedur:** Pilih k dalam rentang 0 sampai n−1 dengan gcd satu.
- **Contoh & latihan:** C18 mempunyai generator eksponen 1,5,7,11,13,17.
- **Batas & asumsi:** Fungsi Euler sebagai pencacahan prasyarat Teori Bilangan; tidak membuktikan Euler theorem.
- **Keterkaitan:** Memakai Bab 4A (Kriteria generator); hasil daftar unit eksponen menyiapkan Bab 4C (Jumlah generator).

</details>

<details>
<summary><strong>C. Jumlah generator</strong></summary>

**Catatan:** Jumlah generator berbeda dari jumlah subgrup.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung generator konkret pada pembahasan jumlah generator.
- **Poin bahasan:** • Jumlah generator; • φ(n). Rujukan: R03-S03.
- **Definisi & notasi:** φ(n).
- **Rumus & prosedur:** Hitung residu coprime, lalu cocokkan dengan daftar.
- **Contoh & latihan:** φ(12)=4 memberi eksponen 1,5,7,11.
- **Batas & asumsi:** Fungsi Euler sebagai pencacahan prasyarat Teori Bilangan; tidak membuktikan Euler theorem.
- **Keterkaitan:** Memakai Bab 4B (Daftar unit eksponen); hasil jumlah generator menyiapkan Bab 4D (Generator dari generator lain).

</details>

<details>
<summary><strong>D. Generator dari generator lain</strong></summary>

**Catatan:** Inverse eksponen bukan inverse unsur grup.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan eksponen relatif pada pembahasan generator dari generator lain.
- **Poin bahasan:** • Generator dari generator lain; • b=a^u, gcd(u,n)=1. Rujukan: R03-S03.
- **Definisi & notasi:** b=a^u, gcd(u,n)=1.
- **Rumus & prosedur:** Cari inverse u modulo n dan nyatakan a sebagai pangkat b.
- **Contoh & latihan:** Dalam C7, jika b=a³ maka a=b⁵.
- **Batas & asumsi:** Fungsi Euler sebagai pencacahan prasyarat Teori Bilangan; tidak membuktikan Euler theorem.
- **Keterkaitan:** Memakai Bab 4C (Jumlah generator); hasil generator dari generator lain menyiapkan Bab 4E (Kesalahan pembagian orde).

</details>

<details>
<summary><strong>E. Kesalahan pembagian orde</strong></summary>

**Catatan:** Formula salah bisa memberi pecahan untuk besaran integer.

**Brief:**
- **Tujuan:** Pembaca mampu mengaudit jalan pintas pada pembahasan kesalahan pembagian orde.
- **Poin bahasan:** • Kesalahan pembagian orde; • ord(a^k) bukan n/k umumnya. Rujukan: R03-S03.
- **Definisi & notasi:** ord(a^k) bukan n/k umumnya.
- **Rumus & prosedur:** Pilih k yang tidak membagi n dan hitung gcd.
- **Contoh & latihan:** Pada C12, ord(a⁸)=3, bukan 12/8.
- **Batas & asumsi:** Fungsi Euler sebagai pencacahan prasyarat Teori Bilangan; tidak membuktikan Euler theorem.
- **Keterkaitan:** Memakai Bab 4D (Generator dari generator lain); hasil kesalahan pembagian orde menyiapkan Bab 5 (Semua subgrup grup siklik).

</details>

</details>

<details>
<summary><strong>Bab 5: Semua subgrup grup siklik</strong></summary>

**Catatan:** Subgrup arbitrary direduksi ke pangkat positif terkecil yang dikandungnya.

<details>
<summary><strong>A. Subgrup trivial siklik</strong></summary>

**Catatan:** Pemilihan minimum memerlukan himpunan eksponen nonempty.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan kasus dasar pada pembahasan subgrup trivial siklik.
- **Poin bahasan:** • Subgrup trivial siklik; • {e}=⟨e⟩. Rujukan: R03-S03.
- **Definisi & notasi:** {e}=⟨e⟩.
- **Rumus & prosedur:** Pisahkan H trivial sebelum memilih eksponen positif.
- **Contoh & latihan:** Tuliskan generator trivial di C12.
- **Batas & asumsi:** H≤⟨a⟩; bukti memakai division algorithm integer.
- **Keterkaitan:** Memakai Bab 4 (Generator dan fungsi Euler); hasil subgrup trivial siklik menyiapkan Bab 5B (Eksponen positif minimum).

</details>

<details>
<summary><strong>B. Eksponen positif minimum</strong></summary>

**Catatan:** Sisa pembagian dipaksa nol oleh minimalitas.

**Brief:**
- **Tujuan:** Pembaca mampu membangun kandidat generator H pada pembahasan eksponen positif minimum.
- **Poin bahasan:** • Eksponen positif minimum; • H nontrivial dan d=min{k&gt;0:a^k∈H}. Rujukan: R03-S03.
- **Definisi & notasi:** H nontrivial dan d=min{k&gt;0:a^k∈H}.
- **Rumus & prosedur:** Bagi eksponen anggota H oleh d.
- **Contoh & latihan:** Turunkan bahwa semua anggota H adalah pangkat a^d.
- **Batas & asumsi:** H≤⟨a⟩; bukti memakai division algorithm integer.
- **Keterkaitan:** Memakai Bab 5A (Subgrup trivial siklik); hasil eksponen positif minimum menyiapkan Bab 5C (Subgrup siklik tak hingga).

</details>

<details>
<summary><strong>C. Subgrup siklik tak hingga</strong></summary>

**Catatan:** Tidak perlu struktur hasil bagi untuk klasifikasi ini.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi subgrup integer pada pembahasan subgrup siklik tak hingga.
- **Poin bahasan:** • Subgrup siklik tak hingga; • H=dZ dalam Z. Rujukan: R03-S03.
- **Definisi & notasi:** H=dZ dalam Z.
- **Rumus & prosedur:** Tangani d=0 dan d positif secara terpisah.
- **Contoh & latihan:** Subgrup yang memuat 6 dan 10 juga memuat 2.
- **Batas & asumsi:** H≤⟨a⟩; bukti memakai division algorithm integer.
- **Keterkaitan:** Memakai Bab 5B (Eksponen positif minimum); hasil subgrup siklik tak hingga menyiapkan Bab 5D (Subgrup orde pembagi).

</details>

<details>
<summary><strong>D. Subgrup orde pembagi</strong></summary>

**Catatan:** Pembagi n menentukan orde dan eksponen berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membangun subgrup orde d pada pembahasan subgrup orde pembagi.
- **Poin bahasan:** • Subgrup orde pembagi; • d membagi n ⇒ ⟨a^(n/d)⟩. Rujukan: R03-S03.
- **Definisi & notasi:** d membagi n ⇒ ⟨a^(n/d)⟩.
- **Rumus & prosedur:** Gunakan rumus orde pangkat.
- **Contoh & latihan:** Pada C12, subgrup orde 3 dibangkitkan a⁴.
- **Batas & asumsi:** H≤⟨a⟩; bukti memakai division algorithm integer.
- **Keterkaitan:** Memakai Bab 5C (Subgrup siklik tak hingga); hasil subgrup orde pembagi menyiapkan Bab 5E (Keunikan subgrup tiap orde).

</details>

<details>
<summary><strong>E. Keunikan subgrup tiap orde</strong></summary>

**Catatan:** Sifat khusus siklik tidak diperluas ke semua grup.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan keunikan pada pembahasan keunikan subgrup tiap orde.
- **Poin bahasan:** • Keunikan subgrup tiap orde; • Satu subgrup untuk setiap d membagi n. Rujukan: R03-S03.
- **Definisi & notasi:** Satu subgrup untuk setiap d membagi n.
- **Rumus & prosedur:** Gunakan bentuk generator minimal dan rumus orde.
- **Contoh & latihan:** C12 mempunyai satu subgrup orde 4.
- **Batas & asumsi:** H≤⟨a⟩; bukti memakai division algorithm integer.
- **Keterkaitan:** Memakai Bab 5D (Subgrup orde pembagi); hasil keunikan subgrup tiap orde menyiapkan Bab 6 (Inklusi, irisan dan pembangkitan siklik).

</details>

</details>

<details>
<summary><strong>Bab 6: Inklusi, irisan dan pembangkitan siklik</strong></summary>

**Catatan:** Pembagian integer membalik arah inklusi subgrup dZ.

<details>
<summary><strong>A. Kapan dua generator memberi subgrup sama</strong></summary>

**Catatan:** Generator berbeda dapat memberi himpunan identik.

**Brief:**
- **Tujuan:** Pembaca mampu menyamakan subgrup melalui invariant pada pembahasan kapan dua generator memberi subgrup sama.
- **Poin bahasan:** • Kapan dua generator memberi subgrup sama; • ⟨a^r⟩=⟨a^s⟩ iff gcd(n,r)=gcd(n,s). Rujukan: R03-S03.
- **Definisi & notasi:** ⟨a^r⟩=⟨a^s⟩ iff gcd(n,r)=gcd(n,s).
- **Rumus & prosedur:** Reduksi masing-masing eksponen ke gcd dengan n.
- **Contoh & latihan:** Di C12, ⟨a⁴⟩=⟨a⁸⟩.
- **Batas & asumsi:** Kisi di sini hanya peta inklusi; teori kisi umum milik Buku 33.
- **Keterkaitan:** Memakai Bab 5 (Semua subgrup grup siklik); hasil kapan dua generator memberi subgrup sama menyiapkan Bab 6B (Inklusi pada Z).

</details>

<details>
<summary><strong>B. Inklusi pada Z</strong></summary>

**Catatan:** Pembagi lebih besar menghasilkan subgrup lebih kecil.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan arah pembagian pada pembahasan inklusi pada z.
- **Poin bahasan:** • Inklusi pada Z; • rZ⊆sZ iff s membagi r. Rujukan: R03-S03.
- **Definisi & notasi:** rZ⊆sZ iff s membagi r.
- **Rumus & prosedur:** Uji generator r terhadap sZ.
- **Contoh & latihan:** 6Z⊆2Z tetapi bukan sebaliknya.
- **Batas & asumsi:** Kisi di sini hanya peta inklusi; teori kisi umum milik Buku 33.
- **Keterkaitan:** Memakai Bab 6A (Kapan dua generator memberi subgrup sama); hasil inklusi pada z menyiapkan Bab 6C (Irisan subgrup integer).

</details>

<details>
<summary><strong>C. Irisan subgrup integer</strong></summary>

**Catatan:** Irisan memakai kelipatan bersama, bukan gcd.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan perpotongan pada pembahasan irisan subgrup integer.
- **Poin bahasan:** • Irisan subgrup integer; • rZ∩sZ=lcm(r,s)Z. Rujukan: R03-S03.
- **Definisi & notasi:** rZ∩sZ=lcm(r,s)Z.
- **Rumus & prosedur:** Cari kelipatan bersama terkecil positif.
- **Contoh & latihan:** 4Z∩6Z=12Z.
- **Batas & asumsi:** Kisi di sini hanya peta inklusi; teori kisi umum milik Buku 33.
- **Keterkaitan:** Memakai Bab 6B (Inklusi pada Z); hasil irisan subgrup integer menyiapkan Bab 6D (Pembangkitan gabungan integer).

</details>

<details>
<summary><strong>D. Pembangkitan gabungan integer</strong></summary>

**Catatan:** Gabungan set berbeda dari subgroup yang dibangkitkan.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun sertifikat Bézout pada pembahasan pembangkitan gabungan integer.
- **Poin bahasan:** • Pembangkitan gabungan integer; • ⟨r,s⟩=gcd(r,s)Z. Rujukan: R03-S03.
- **Definisi & notasi:** ⟨r,s⟩=gcd(r,s)Z.
- **Rumus & prosedur:** Buktikan dua inklusi memakai kombinasi integer.
- **Contoh & latihan:** ⟨6,10⟩=2Z karena 2=2·6−10.
- **Batas & asumsi:** Kisi di sini hanya peta inklusi; teori kisi umum milik Buku 33.
- **Keterkaitan:** Memakai Bab 6C (Irisan subgrup integer); hasil pembangkitan gabungan integer menyiapkan Bab 6E (Irisan pada Cn).

</details>

<details>
<summary><strong>E. Irisan pada Cn</strong></summary>

**Catatan:** Rumus bergantung subgrup berada dalam grup siklik yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan kasus finite pada pembahasan irisan pada cn.
- **Poin bahasan:** • Irisan pada Cn; • Ukuran H∩K=gcd(ukuran H,ukuran K). Rujukan: R03-S03.
- **Definisi & notasi:** Ukuran H∩K=gcd(ukuran H,ukuran K).
- **Rumus & prosedur:** Gunakan keunikan subgrup dan pembagi.
- **Contoh & latihan:** Pada C24, subgrup orde 8 dan 12 beririsan orde 4.
- **Batas & asumsi:** Kisi di sini hanya peta inklusi; teori kisi umum milik Buku 33.
- **Keterkaitan:** Memakai Bab 6D (Pembangkitan gabungan integer); hasil irisan pada cn menyiapkan Bab 7 (Produk koordinat dan uji siklik).

</details>

</details>

<details>
<summary><strong>Bab 7: Produk koordinat dan uji siklik</strong></summary>

**Catatan:** Pasangan kembali ke identitas ketika kedua periodenya habis.

<details>
<summary><strong>A. Orde pasangan finite</strong></summary>

**Catatan:** Orde pasangan bukan selalu hasil kali orde koordinat.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan periode bersama pada pembahasan orde pasangan finite.
- **Poin bahasan:** • Orde pasangan finite; • ord(a,b)=lcm(ord(a),ord(b)). Rujukan: R03-S03.
- **Definisi & notasi:** ord(a,b)=lcm(ord(a),ord(b)).
- **Rumus & prosedur:** Tentukan kapan dua koordinat identitas serentak.
- **Contoh & latihan:** Dalam C4×C6, pasangan generator berorde 12.
- **Batas & asumsi:** Produk sebagai operasi koordinat saja; klasifikasi abelian penuh Buku 16.
- **Keterkaitan:** Memakai Bab 6 (Inklusi, irisan dan pembangkitan siklik); hasil orde pasangan finite menyiapkan Bab 7B (Produk coprime).

</details>

<details>
<summary><strong>B. Produk coprime</strong></summary>

**Catatan:** Kardinalitas penuh dipakai setelah periode dibuktikan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan adanya generator pasangan pada pembahasan produk coprime.
- **Poin bahasan:** • Produk coprime; • gcd(m,n)=1. Rujukan: R03-S03.
- **Definisi & notasi:** gcd(m,n)=1.
- **Rumus & prosedur:** Bandingkan orde pasangan mn dengan ukuran produk.
- **Contoh & latihan:** C3×C4 mempunyai unsur berorde 12.
- **Batas & asumsi:** Produk sebagai operasi koordinat saja; klasifikasi abelian penuh Buku 16.
- **Keterkaitan:** Memakai Bab 7A (Orde pasangan finite); hasil produk coprime menyiapkan Bab 7C (Produk tidak coprime).

</details>

<details>
<summary><strong>C. Produk tidak coprime</strong></summary>

**Catatan:** Abelian saja tidak menjamin generator tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu menolak siklik pada contoh produk pada pembahasan produk tidak coprime.
- **Poin bahasan:** • Produk tidak coprime; • lcm(m,n)&lt;mn. Rujukan: R03-S03.
- **Definisi & notasi:** lcm(m,n)&lt;mn.
- **Rumus & prosedur:** Batasi orde seluruh pasangan.
- **Contoh & latihan:** C4×C2 tidak mempunyai unsur berorde 8.
- **Batas & asumsi:** Produk sebagai operasi koordinat saja; klasifikasi abelian penuh Buku 16.
- **Keterkaitan:** Memakai Bab 7B (Produk coprime); hasil produk tidak coprime menyiapkan Bab 7D (Koordinat dengan identitas).

</details>

<details>
<summary><strong>D. Koordinat dengan identitas</strong></summary>

**Catatan:** Identitas tidak berorde nol.

**Brief:**
- **Tujuan:** Pembaca mampu menguji kasus batas rumus lcm pada pembahasan koordinat dengan identitas.
- **Poin bahasan:** • Koordinat dengan identitas; • ord(a,e)=ord(a). Rujukan: R03-S03.
- **Definisi & notasi:** ord(a,e)=ord(a).
- **Rumus & prosedur:** Gunakan orde identitas satu.
- **Contoh & latihan:** Di C6×C4, (generator,e) berorde 6.
- **Batas & asumsi:** Produk sebagai operasi koordinat saja; klasifikasi abelian penuh Buku 16.
- **Keterkaitan:** Memakai Bab 7C (Produk tidak coprime); hasil koordinat dengan identitas menyiapkan Bab 7E (Pencarian generator produk).

</details>

<details>
<summary><strong>E. Pencarian generator produk</strong></summary>

**Catatan:** Tidak perlu mengulang teori isomorfisme CRT.

**Brief:**
- **Tujuan:** Pembaca mampu menyaring kandidat sistematis pada pembahasan pencarian generator produk.
- **Poin bahasan:** • Pencarian generator produk; • Pasangan berorde sebesar ukuran produk. Rujukan: R03-S03.
- **Definisi & notasi:** Pasangan berorde sebesar ukuran produk.
- **Rumus & prosedur:** Hitung orde koordinat dan periode bersama.
- **Contoh & latihan:** Tentukan generator C2×C3 dengan enumerasi enam pasangan.
- **Batas & asumsi:** Produk sebagai operasi koordinat saja; klasifikasi abelian penuh Buku 16.
- **Keterkaitan:** Memakai Bab 7D (Koordinat dengan identitas); hasil pencarian generator produk menyiapkan Bab 8 (Permutasi sebagai bijeksi himpunan finite).

</details>

</details>

<details>
<summary><strong>Bab 8: Permutasi sebagai bijeksi himpunan finite</strong></summary>

**Catatan:** Permutasi mengganti posisi unsur tanpa mengubah himpunan dasarnya.

<details>
<summary><strong>A. Definisi permutasi</strong></summary>

**Catatan:** Fungsi yang mengulang satu citra bukan permutasi.

**Brief:**
- **Tujuan:** Pembaca mampu menguji daftar citra pada pembahasan definisi permutasi.
- **Poin bahasan:** • Definisi permutasi; • σ:{1,…,n}→{1,…,n} bijektif. Rujukan: R03-S04.
- **Definisi & notasi:** σ:{1,…,n}→{1,…,n} bijektif.
- **Rumus & prosedur:** Pastikan tiap nilai muncul tepat sekali.
- **Contoh & latihan:** Daftar citra (2,3,1) merupakan permutasi.
- **Batas & asumsi:** Belum aksi grup arbitrary atau representasi linear.
- **Keterkaitan:** Memakai Bab 7 (Produk koordinat dan uji siklik); hasil definisi permutasi menyiapkan Bab 8B (Notasi dua baris sebagai senarai).

</details>

<details>
<summary><strong>B. Notasi dua baris sebagai senarai</strong></summary>

**Catatan:** Format naskah tidak membutuhkan tabel dua baris.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan representasi pada pembahasan notasi dua baris sebagai senarai.
- **Poin bahasan:** • Notasi dua baris sebagai senarai; • i↦σ(i). Rujukan: R03-S04.
- **Definisi & notasi:** i↦σ(i).
- **Rumus & prosedur:** Tulis pasangan input-output berurutan.
- **Contoh & latihan:** Nyatakan 1↦3,2↦1,3↦2.
- **Batas & asumsi:** Belum aksi grup arbitrary atau representasi linear.
- **Keterkaitan:** Memakai Bab 8A (Definisi permutasi); hasil notasi dua baris sebagai senarai menyiapkan Bab 8C (Identitas permutasi).

</details>

<details>
<summary><strong>C. Identitas permutasi</strong></summary>

**Catatan:** Siklus kosong atau titik tetap membutuhkan konvensi jelas.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi operasi netral pada pembahasan identitas permutasi.
- **Poin bahasan:** • Identitas permutasi; • id(i)=i. Rujukan: R03-S04.
- **Definisi & notasi:** id(i)=i.
- **Rumus & prosedur:** Komposisikan dengan fungsi arbitrary.
- **Contoh & latihan:** Pada S4, identitas menetapkan keempat posisi.
- **Batas & asumsi:** Belum aksi grup arbitrary atau representasi linear.
- **Keterkaitan:** Memakai Bab 8B (Notasi dua baris sebagai senarai); hasil identitas permutasi menyiapkan Bab 8D (Banyak permutasi).

</details>

<details>
<summary><strong>D. Banyak permutasi</strong></summary>

**Catatan:** Jumlah pilihan berkurang pada setiap langkah.

**Brief:**
- **Tujuan:** Pembaca mampu mencacah pilihan citra pada pembahasan banyak permutasi.
- **Poin bahasan:** • Banyak permutasi; • card(Sn)=n!. Rujukan: R03-S04.
- **Definisi & notasi:** card(Sn)=n!.
- **Rumus & prosedur:** Pilih citra berturut tanpa pengulangan.
- **Contoh & latihan:** S3 mempunyai enam unsur.
- **Batas & asumsi:** Belum aksi grup arbitrary atau representasi linear.
- **Keterkaitan:** Memakai Bab 8C (Identitas permutasi); hasil banyak permutasi menyiapkan Bab 8E (Permutasi pada subset label).

</details>

<details>
<summary><strong>E. Permutasi pada subset label</strong></summary>

**Catatan:** Ambient group berbeda meskipun gerak pada dua label sama.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan ambient Sn pada pembahasan permutasi pada subset label.
- **Poin bahasan:** • Permutasi pada subset label; • σ menetapkan label yang tidak disebut. Rujukan: R03-S04.
- **Definisi & notasi:** σ menetapkan label yang tidak disebut.
- **Rumus & prosedur:** Tambahkan titik tetap saat memperluas label.
- **Contoh & latihan:** (12) dapat dibaca dalam S3 atau S5.
- **Batas & asumsi:** Belum aksi grup arbitrary atau representasi linear.
- **Keterkaitan:** Memakai Bab 8D (Banyak permutasi); hasil permutasi pada subset label menyiapkan Bab 9 (Komposisi dan invers permutasi).

</details>

</details>

<details>
<summary><strong>Bab 9: Komposisi dan invers permutasi</strong></summary>

**Catatan:** Konvensi kanan dahulu harus bertahan pada seluruh hitungan.

<details>
<summary><strong>A. Komposisi kanan dahulu</strong></summary>

**Catatan:** Urutan penulisan bukan urutan penerapan.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung citra setiap titik pada pembahasan komposisi kanan dahulu.
- **Poin bahasan:** • Komposisi kanan dahulu; • (στ)(i)=σ(τ(i)). Rujukan: R03-S04.
- **Definisi & notasi:** (στ)(i)=σ(τ(i)).
- **Rumus & prosedur:** Lacak input melalui dua fungsi.
- **Contoh & latihan:** Hitung (12)(23) pada {1,2,3}.
- **Batas & asumsi:** σ τ berarti terapkan τ lalu σ.
- **Keterkaitan:** Memakai Bab 8 (Permutasi sebagai bijeksi himpunan finite); hasil komposisi kanan dahulu menyiapkan Bab 9B (Komposisi tidak komutatif).

</details>

<details>
<summary><strong>B. Komposisi tidak komutatif</strong></summary>

**Catatan:** Satu label berbeda cukup menolak kesamaan fungsi.

**Brief:**
- **Tujuan:** Pembaca mampu menyediakan saksi dengan label minimum pada pembahasan komposisi tidak komutatif.
- **Poin bahasan:** • Komposisi tidak komutatif; • στ≠τσ umumnya. Rujukan: R03-S04.
- **Definisi & notasi:** στ≠τσ umumnya.
- **Rumus & prosedur:** Bandingkan citra 1 dalam dua urutan.
- **Contoh & latihan:** Gunakan σ=(12),τ=(23).
- **Batas & asumsi:** σ τ berarti terapkan τ lalu σ.
- **Keterkaitan:** Memakai Bab 9A (Komposisi kanan dahulu); hasil komposisi tidak komutatif menyiapkan Bab 9C (Invers dari daftar citra).

</details>

<details>
<summary><strong>C. Invers dari daftar citra</strong></summary>

**Catatan:** Invers tidak berarti membalik urutan daftar sembarang.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun inverse bijection pada pembahasan invers dari daftar citra.
- **Poin bahasan:** • Invers dari daftar citra; • σ⁻¹(σ(i))=i. Rujukan: R03-S04.
- **Definisi & notasi:** σ⁻¹(σ(i))=i.
- **Rumus & prosedur:** Balik semua pasangan input-output.
- **Contoh & latihan:** Invers daftar (2,3,1) adalah (3,1,2).
- **Batas & asumsi:** σ τ berarti terapkan τ lalu σ.
- **Keterkaitan:** Memakai Bab 9B (Komposisi tidak komutatif); hasil invers dari daftar citra menyiapkan Bab 9D (Invers sebuah siklus).

</details>

<details>
<summary><strong>D. Invers sebuah siklus</strong></summary>

**Catatan:** Rotasi penulisan siklus bukan pengambilan invers.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan pembalikan arah pada pembahasan invers sebuah siklus.
- **Poin bahasan:** • Invers sebuah siklus; • (a1 a2…ak)⁻¹=(a1 ak…a2). Rujukan: R03-S04.
- **Definisi & notasi:** (a1 a2…ak)⁻¹=(a1 ak…a2).
- **Rumus & prosedur:** Lacak predecessor setiap titik.
- **Contoh & latihan:** Invers (1234) ialah (1432).
- **Batas & asumsi:** σ τ berarti terapkan τ lalu σ.
- **Keterkaitan:** Memakai Bab 9C (Invers dari daftar citra); hasil invers sebuah siklus menyiapkan Bab 9E (Invers produk permutasi).

</details>

<details>
<summary><strong>E. Invers produk permutasi</strong></summary>

**Catatan:** Perhitungan eksplisit mengecek konvensi sisi.

**Brief:**
- **Tujuan:** Pembaca mampu memakai fondasi nonkomutatif pada pembahasan invers produk permutasi.
- **Poin bahasan:** • Invers produk permutasi; • (στ)⁻¹=τ⁻¹σ⁻¹. Rujukan: R03-S04.
- **Definisi & notasi:** (στ)⁻¹=τ⁻¹σ⁻¹.
- **Rumus & prosedur:** Terapkan hukum invers Buku 12 lalu cek satu kasus.
- **Contoh & latihan:** Uji produk (123)(24) di S4.
- **Batas & asumsi:** σ τ berarti terapkan τ lalu σ.
- **Keterkaitan:** Memakai Bab 9D (Invers sebuah siklus); hasil invers produk permutasi menyiapkan Bab 10 (Siklus dari iterasi satu permutasi).

</details>

</details>

<details>
<summary><strong>Bab 10: Siklus dari iterasi satu permutasi</strong></summary>

**Catatan:** Iterasi berhenti karena bijeksi pada himpunan finite.

<details>
<summary><strong>A. Lintasan mulai satu titik</strong></summary>

**Catatan:** Bijection mencegah ekor sebelum siklus.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan siklus pertama pada pembahasan lintasan mulai satu titik.
- **Poin bahasan:** • Lintasan mulai satu titik; • i,σ(i),σ²(i),…. Rujukan: R03-S04.
- **Definisi & notasi:** i,σ(i),σ²(i),….
- **Rumus & prosedur:** Ulangi citra hingga kembali ke i.
- **Contoh & latihan:** Daftar (2,4,3,1) memberi siklus yang memuat 1.
- **Batas & asumsi:** Orbit di bab ini hanya lintasan satu permutasi, aksi umum Buku 15.
- **Keterkaitan:** Memakai Bab 9 (Komposisi dan invers permutasi); hasil lintasan mulai satu titik menyiapkan Bab 10B (Titik tetap).

</details>

<details>
<summary><strong>B. Titik tetap</strong></summary>

**Catatan:** Titik tetap memengaruhi cycle type ambient.

**Brief:**
- **Tujuan:** Pembaca mampu memasukkan siklus panjang satu pada pembahasan titik tetap.
- **Poin bahasan:** • Titik tetap; • σ(i)=i. Rujukan: R03-S04.
- **Definisi & notasi:** σ(i)=i.
- **Rumus & prosedur:** Tandai label yang tidak bergerak.
- **Contoh & latihan:** Dalam (123) di S5, 4 dan 5 tetap.
- **Batas & asumsi:** Orbit di bab ini hanya lintasan satu permutasi, aksi umum Buku 15.
- **Keterkaitan:** Memakai Bab 10A (Lintasan mulai satu titik); hasil titik tetap menyiapkan Bab 10C (Rotasi notasi siklus).

</details>

<details>
<summary><strong>C. Rotasi notasi siklus</strong></summary>

**Catatan:** Rotasi notasi tidak sama dengan permutasi label.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ekuivalensi penulisan pada pembahasan rotasi notasi siklus.
- **Poin bahasan:** • Rotasi notasi siklus; • (123)=(231). Rujukan: R03-S04.
- **Definisi & notasi:** (123)=(231).
- **Rumus & prosedur:** Bandingkan citra semua label yang terlibat.
- **Contoh & latihan:** Tulis tiga notasi untuk siklus yang sama.
- **Batas & asumsi:** Orbit di bab ini hanya lintasan satu permutasi, aksi umum Buku 15.
- **Keterkaitan:** Memakai Bab 10B (Titik tetap); hasil rotasi notasi siklus menyiapkan Bab 10D (Panjang siklus).

</details>

<details>
<summary><strong>D. Panjang siklus</strong></summary>

**Catatan:** Panjang dihitung dari label berbeda, bukan besarnya angka.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan panjang dengan periode titik pada pembahasan panjang siklus.
- **Poin bahasan:** • Panjang siklus; • k label berbeda. Rujukan: R03-S04.
- **Definisi & notasi:** k label berbeda.
- **Rumus & prosedur:** Buktikan k iterasi mengembalikan setiap label.
- **Contoh & latihan:** Pada (13524), titik 1 kembali setelah lima langkah.
- **Batas & asumsi:** Orbit di bab ini hanya lintasan satu permutasi, aksi umum Buku 15.
- **Keterkaitan:** Memakai Bab 10C (Rotasi notasi siklus); hasil panjang siklus menyiapkan Bab 10E (Siklus berbeda berbagi titik).

</details>

<details>
<summary><strong>E. Siklus berbeda berbagi titik</strong></summary>

**Catatan:** Pertemuan satu label menentukan seluruh lintasan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan disjointness lintasan pada pembahasan siklus berbeda berbagi titik.
- **Poin bahasan:** • Siklus berbeda berbagi titik; • Dua lintasan yang bertemu identik. Rujukan: R03-S04.
- **Definisi & notasi:** Dua lintasan yang bertemu identik.
- **Rumus & prosedur:** Gunakan inverse iterates dari titik pertemuan.
- **Contoh & latihan:** Jelaskan mengapa satu titik tidak berada pada dua siklus disjoint decomposition.
- **Batas & asumsi:** Orbit di bab ini hanya lintasan satu permutasi, aksi umum Buku 15.
- **Keterkaitan:** Memakai Bab 10D (Panjang siklus); hasil siklus berbeda berbagi titik menyiapkan Bab 11 (Dekomposisi siklus disjoint).

</details>

</details>

<details>
<summary><strong>Bab 11: Dekomposisi siklus disjoint</strong></summary>

**Catatan:** Dekomposisi memecah fungsi menjadi komponen dengan dukungan terpisah.

<details>
<summary><strong>A. Algoritma titik belum terpakai</strong></summary>

**Catatan:** Menandai label mencegah siklus dihitung ulang.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun dekomposisi lengkap pada pembahasan algoritma titik belum terpakai.
- **Poin bahasan:** • Algoritma titik belum terpakai; • Visited labels. Rujukan: R03-S04.
- **Definisi & notasi:** Visited labels.
- **Rumus & prosedur:** Mulai label terkecil yang belum tercatat, ikuti citra dan ulangi.
- **Contoh & latihan:** Urai daftar (2,1,4,5,3) menjadi (12)(345).
- **Batas & asumsi:** Keunikan sampai urutan faktor dan rotasi penulisan siklus.
- **Keterkaitan:** Memakai Bab 10 (Siklus dari iterasi satu permutasi); hasil algoritma titik belum terpakai menyiapkan Bab 11B (Siklus disjoint commute).

</details>

<details>
<summary><strong>B. Siklus disjoint commute</strong></summary>

**Catatan:** Komutativitas ini tidak berlaku bagi siklus bertumpang tindih.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan komutativitas bersyarat pada pembahasan siklus disjoint commute.
- **Poin bahasan:** • Siklus disjoint commute; • αβ=βα bila dukungan terpisah. Rujukan: R03-S04.
- **Definisi & notasi:** αβ=βα bila dukungan terpisah.
- **Rumus & prosedur:** Pisah titik di dukungan masing-masing dan di luarnya.
- **Contoh & latihan:** (12) dan (345) commute.
- **Batas & asumsi:** Keunikan sampai urutan faktor dan rotasi penulisan siklus.
- **Keterkaitan:** Memakai Bab 11A (Algoritma titik belum terpakai); hasil siklus disjoint commute menyiapkan Bab 11C (Keunikan dekomposisi).

</details>

<details>
<summary><strong>C. Keunikan dekomposisi</strong></summary>

**Catatan:** Urutan penulisan berbeda tidak memberi dekomposisi baru.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan sumber keunikan pada pembahasan keunikan dekomposisi.
- **Poin bahasan:** • Keunikan dekomposisi; • Lintasan ditentukan σ. Rujukan: R03-S04.
- **Definisi & notasi:** Lintasan ditentukan σ.
- **Rumus & prosedur:** Setiap siklus wajib mengikuti citra berulang.
- **Contoh & latihan:** Bandingkan dua daftar siklus untuk fungsi yang sama.
- **Batas & asumsi:** Keunikan sampai urutan faktor dan rotasi penulisan siklus.
- **Keterkaitan:** Memakai Bab 11B (Siklus disjoint commute); hasil keunikan dekomposisi menyiapkan Bab 11D (Rekonstruksi dari siklus).

</details>

<details>
<summary><strong>D. Rekonstruksi dari siklus</strong></summary>

**Catatan:** Pemeriksaan dua arah menangkap label yang hilang.

**Brief:**
- **Tujuan:** Pembaca mampu mengubah kembali ke senarai fungsi pada pembahasan rekonstruksi dari siklus.
- **Poin bahasan:** • Rekonstruksi dari siklus; • Setiap label mendapat satu citra. Rujukan: R03-S04.
- **Definisi & notasi:** Setiap label mendapat satu citra.
- **Rumus & prosedur:** Baca successor di tiap siklus dan sisipkan fixed points.
- **Contoh & latihan:** Rekonstruksi (14)(235) di S6.
- **Batas & asumsi:** Keunikan sampai urutan faktor dan rotasi penulisan siklus.
- **Keterkaitan:** Memakai Bab 11C (Keunikan dekomposisi); hasil rekonstruksi dari siklus menyiapkan Bab 11E (Komposisi siklus bertumpang tindih).

</details>

<details>
<summary><strong>E. Komposisi siklus bertumpang tindih</strong></summary>

**Catatan:** Panjang faktor awal tidak langsung memberi cycle type hasil.

**Brief:**
- **Tujuan:** Pembaca mampu mengubah produk menjadi bentuk disjoint pada pembahasan komposisi siklus bertumpang tindih.
- **Poin bahasan:** • Komposisi siklus bertumpang tindih; • Bukan disjoint decomposition. Rujukan: R03-S04.
- **Definisi & notasi:** Bukan disjoint decomposition.
- **Rumus & prosedur:** Komposisikan dahulu sebelum membaca panjang siklus.
- **Contoh & latihan:** Urai (123)(234) memakai kanan dahulu.
- **Batas & asumsi:** Keunikan sampai urutan faktor dan rotasi penulisan siklus.
- **Keterkaitan:** Memakai Bab 11D (Rekonstruksi dari siklus); hasil komposisi siklus bertumpang tindih menyiapkan Bab 12 (Orde dan pangkat permutasi).

</details>

</details>

<details>
<summary><strong>Bab 12: Orde dan pangkat permutasi</strong></summary>

**Catatan:** Satu periode global adalah kelipatan bersama seluruh periode lokal.

<details>
<summary><strong>A. Rumus KPK panjang siklus</strong></summary>

**Catatan:** Hasil kali panjang hanya tepat bila saling coprime.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan periode global minimum pada pembahasan rumus kpk panjang siklus.
- **Poin bahasan:** • Rumus KPK panjang siklus; • ord(σ)=lcm(l1,…,lr). Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** ord(σ)=lcm(l1,…,lr).
- **Rumus & prosedur:** σ^m=id iff semua li membagi m.
- **Contoh & latihan:** Untuk (123)(4567), orde 12.
- **Batas & asumsi:** Gunakan dekomposisi disjoint; tidak mengklaim rumus untuk produk arbitrary.
- **Keterkaitan:** Memakai Bab 11 (Dekomposisi siklus disjoint); hasil rumus kpk panjang siklus menyiapkan Bab 12B (Pangkat satu siklus).

</details>

<details>
<summary><strong>B. Pangkat satu siklus</strong></summary>

**Catatan:** Pangkat dapat memecah satu siklus menjadi beberapa.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan lompatan label pada pembahasan pangkat satu siklus.
- **Poin bahasan:** • Pangkat satu siklus; • k-siklus dipangkatkan r. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** k-siklus dipangkatkan r.
- **Rumus & prosedur:** Gerakkan r langkah tiap kali dan cari lintasan baru.
- **Contoh & latihan:** (123456)²=(135)(246).
- **Batas & asumsi:** Gunakan dekomposisi disjoint; tidak mengklaim rumus untuk produk arbitrary.
- **Keterkaitan:** Memakai Bab 12A (Rumus KPK panjang siklus); hasil pangkat satu siklus menyiapkan Bab 12C (Banyak siklus setelah dipangkatkan).

</details>

<details>
<summary><strong>C. Banyak siklus setelah dipangkatkan</strong></summary>

**Catatan:** Gcd mengontrol jumlah dan panjang secara serentak.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan formula lintasan modular pada pembahasan banyak siklus setelah dipangkatkan.
- **Poin bahasan:** • Banyak siklus setelah dipangkatkan; • gcd(k,r) siklus panjang k/gcd(k,r). Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** gcd(k,r) siklus panjang k/gcd(k,r).
- **Rumus & prosedur:** Identifikasi label dengan residu modulo k.
- **Contoh & latihan:** Pangkat ketiga siklus panjang 6 menjadi tiga transposisi.
- **Batas & asumsi:** Gunakan dekomposisi disjoint; tidak mengklaim rumus untuk produk arbitrary.
- **Keterkaitan:** Memakai Bab 12B (Pangkat satu siklus); hasil banyak siklus setelah dipangkatkan menyiapkan Bab 12D (Pangkat produk disjoint).

</details>

<details>
<summary><strong>D. Pangkat produk disjoint</strong></summary>

**Catatan:** Syarat disjoint tidak boleh dihilangkan.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung tanpa memperluas kata pada pembahasan pangkat produk disjoint.
- **Poin bahasan:** • Pangkat produk disjoint; • σ^m=α1^m…αr^m. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** σ^m=α1^m…αr^m.
- **Rumus & prosedur:** Gunakan komutativitas dukungan disjoint.
- **Contoh & latihan:** σ=(123)(4567), hitung orde σ²=6.
- **Batas & asumsi:** Gunakan dekomposisi disjoint; tidak mengklaim rumus untuk produk arbitrary.
- **Keterkaitan:** Memakai Bab 12C (Banyak siklus setelah dipangkatkan); hasil pangkat produk disjoint menyiapkan Bab 12E (Orde mungkin dan mustahil).

</details>

<details>
<summary><strong>E. Orde mungkin dan mustahil</strong></summary>

**Catatan:** Lagrange memberi syarat perlu yang lebih lemah.

**Brief:**
- **Tujuan:** Pembaca mampu menyaring orde dalam Sn pada pembahasan orde mungkin dan mustahil.
- **Poin bahasan:** • Orde mungkin dan mustahil; • Partisi n menentukan batas panjang. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** Partisi n menentukan batas panjang.
- **Rumus & prosedur:** Cari partisi n dengan KPK target.
- **Contoh & latihan:** S4 mempunyai orde unsur 1,2,3,4 tetapi bukan 6.
- **Batas & asumsi:** Gunakan dekomposisi disjoint; tidak mengklaim rumus untuk produk arbitrary.
- **Keterkaitan:** Memakai Bab 12D (Pangkat produk disjoint); hasil orde mungkin dan mustahil menyiapkan Bab 13 (Transposisi sebagai pembangkit).

</details>

</details>

<details>
<summary><strong>Bab 13: Transposisi sebagai pembangkit</strong></summary>

**Catatan:** Menukar dua label memberi kata pembangkit yang tidak unik.

<details>
<summary><strong>A. Definisi transposisi</strong></summary>

**Catatan:** Transposisi berbeda dari produk dua transposisi.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi pertukaran tunggal pada pembahasan definisi transposisi.
- **Poin bahasan:** • Definisi transposisi; • (ab) dengan a≠b. Rujukan: R03-S04.
- **Definisi & notasi:** (ab) dengan a≠b.
- **Rumus & prosedur:** Periksa dukungan dua dan invers diri sendiri.
- **Contoh & latihan:** (24) pada S5 menetapkan tiga label lain.
- **Batas & asumsi:** Tidak memakai teori presentasi grup bebas.
- **Keterkaitan:** Memakai Bab 12 (Orde dan pangkat permutasi); hasil definisi transposisi menyiapkan Bab 13B (Siklus menjadi transposisi).

</details>

<details>
<summary><strong>B. Siklus menjadi transposisi</strong></summary>

**Catatan:** Urutan faktor dalam formula esensial.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi ekspansi standar pada pembahasan siklus menjadi transposisi.
- **Poin bahasan:** • Siklus menjadi transposisi; • (a1…ak)=(a1 ak)…(a1 a2). Rujukan: R03-S04.
- **Definisi & notasi:** (a1…ak)=(a1 ak)…(a1 a2).
- **Rumus & prosedur:** Lacak a1 dan label lain melalui produk kanan dahulu.
- **Contoh & latihan:** (1234)=(14)(13)(12).
- **Batas & asumsi:** Tidak memakai teori presentasi grup bebas.
- **Keterkaitan:** Memakai Bab 13A (Definisi transposisi); hasil siklus menjadi transposisi menyiapkan Bab 13C (Semua Sn dibangkitkan transposisi).

</details>

<details>
<summary><strong>C. Semua Sn dibangkitkan transposisi</strong></summary>

**Catatan:** Pembangkitan tidak membuat ekspansi unik.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun bukti pembangkitan pada pembahasan semua sn dibangkitkan transposisi.
- **Poin bahasan:** • Semua Sn dibangkitkan transposisi; • Dekomposisi siklus lalu ekspansi. Rujukan: R03-S04.
- **Definisi & notasi:** Dekomposisi siklus lalu ekspansi.
- **Rumus & prosedur:** Gabungkan faktor transposisi tiap siklus.
- **Contoh & latihan:** Ekspansikan (123)(45).
- **Batas & asumsi:** Tidak memakai teori presentasi grup bebas.
- **Keterkaitan:** Memakai Bab 13B (Siklus menjadi transposisi); hasil semua sn dibangkitkan transposisi menyiapkan Bab 13D (Pertukaran bersebelahan).

</details>

<details>
<summary><strong>D. Pertukaran bersebelahan</strong></summary>

**Catatan:** Generator bersebelahan cukup untuk seluruh permutasi.

**Brief:**
- **Tujuan:** Pembaca mampu membangun transposisi jarak jauh pada pembahasan pertukaran bersebelahan.
- **Poin bahasan:** • Pertukaran bersebelahan; • (i i+1). Rujukan: R03-S04.
- **Definisi & notasi:** (i i+1).
- **Rumus & prosedur:** Pindahkan label melalui tetangganya lalu kembalikan.
- **Contoh & latihan:** Nyatakan (13)=(12)(23)(12).
- **Batas & asumsi:** Tidak memakai teori presentasi grup bebas.
- **Keterkaitan:** Memakai Bab 13C (Semua Sn dibangkitkan transposisi); hasil pertukaran bersebelahan menyiapkan Bab 13E (Panjang ekspansi tidak unik).

</details>

<details>
<summary><strong>E. Panjang ekspansi tidak unik</strong></summary>

**Catatan:** Yang invariant nanti adalah paritas, bukan panjang persis.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan ketidakunikan jumlah faktor pada pembahasan panjang ekspansi tidak unik.
- **Poin bahasan:** • Panjang ekspansi tidak unik; • (ab)(ab)=id. Rujukan: R03-S04.
- **Definisi & notasi:** (ab)(ab)=id.
- **Rumus & prosedur:** Sisipkan sepasang transposisi identik.
- **Contoh & latihan:** Satu permutasi dapat mempunyai ekspansi dengan panjang berbeda dua.
- **Batas & asumsi:** Tidak memakai teori presentasi grup bebas.
- **Keterkaitan:** Memakai Bab 13D (Pertukaran bersebelahan); hasil panjang ekspansi tidak unik menyiapkan Bab 14 (Paritas yang bebas ekspresi).

</details>

</details>

<details>
<summary><strong>Bab 14: Paritas yang bebas ekspresi</strong></summary>

**Catatan:** Tanda harus didefinisikan tanpa bergantung pilihan kata transposisi.

<details>
<summary><strong>A. Inversi pada daftar citra</strong></summary>

**Catatan:** Nilai label berbeda dari urutan posisi.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung invariant kandidat pada pembahasan inversi pada daftar citra.
- **Poin bahasan:** • Inversi pada daftar citra; • inv(σ)=jumlah i&lt;j dengan σ(i)&gt;σ(j). Rujukan: R03-S04.
- **Definisi & notasi:** inv(σ)=jumlah i&lt;j dengan σ(i)&gt;σ(j).
- **Rumus & prosedur:** Daftar pasangan yang terbalik.
- **Contoh & latihan:** Untuk daftar (3,1,2), ada dua inversi.
- **Batas & asumsi:** Buktikan invariansi; jangan memakai hanya beberapa ekspansi contoh.
- **Keterkaitan:** Memakai Bab 13 (Transposisi sebagai pembangkit); hasil inversi pada daftar citra menyiapkan Bab 14B (Transposisi mengubah paritas inversi).

</details>

<details>
<summary><strong>B. Transposisi mengubah paritas inversi</strong></summary>

**Catatan:** Jumlah inversi tidak harus berubah tepat satu.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan lemma paritas pada pembahasan transposisi mengubah paritas inversi.
- **Poin bahasan:** • Transposisi mengubah paritas inversi; • inv modulo 2 berubah satu. Rujukan: R03-S04.
- **Definisi & notasi:** inv modulo 2 berubah satu.
- **Rumus & prosedur:** Pisah pasangan yang menyentuh dua posisi yang ditukar.
- **Contoh & latihan:** Mulai dengan swap adjacent lalu perluas ke swap arbitrary.
- **Batas & asumsi:** Buktikan invariansi; jangan memakai hanya beberapa ekspansi contoh.
- **Keterkaitan:** Memakai Bab 14A (Inversi pada daftar citra); hasil transposisi mengubah paritas inversi menyiapkan Bab 14C (Tanda dari inversi).

</details>

<details>
<summary><strong>C. Tanda dari inversi</strong></summary>

**Catatan:** Kontradiksi paritas menutup ambiguitas kata.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan independensi ekspansi pada pembahasan tanda dari inversi.
- **Poin bahasan:** • Tanda dari inversi; • sgn(σ)=(−1)^inv(σ). Rujukan: R03-S04.
- **Definisi & notasi:** sgn(σ)=(−1)^inv(σ).
- **Rumus & prosedur:** Setiap transposisi membalik tanda, identitas bertanda positif.
- **Contoh & latihan:** Mengapa identitas tidak mungkin produk ganjil transposisi?
- **Batas & asumsi:** Buktikan invariansi; jangan memakai hanya beberapa ekspansi contoh.
- **Keterkaitan:** Memakai Bab 14B (Transposisi mengubah paritas inversi); hasil tanda dari inversi menyiapkan Bab 14D (Tanda siklus).

</details>

<details>
<summary><strong>D. Tanda siklus</strong></summary>

**Catatan:** Orde dan tanda mengukur sifat berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dari ekspansi standar pada pembahasan tanda siklus.
- **Poin bahasan:** • Tanda siklus; • sgn(k-siklus)=(−1)^(k−1). Rujukan: R03-S04.
- **Definisi & notasi:** sgn(k-siklus)=(−1)^(k−1).
- **Rumus & prosedur:** Gabungkan k−1 transposisi tanpa mengulang bukti invariansi.
- **Contoh & latihan:** Tanda (123)(4567) adalah −1.
- **Batas & asumsi:** Buktikan invariansi; jangan memakai hanya beberapa ekspansi contoh.
- **Keterkaitan:** Memakai Bab 14C (Tanda dari inversi); hasil tanda siklus menyiapkan Bab 14E (Tanda produk).

</details>

<details>
<summary><strong>E. Tanda produk</strong></summary>

**Catatan:** Homomorfisme tanda formal dipakai Buku 14.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan aturan perkalian pada pembahasan tanda produk.
- **Poin bahasan:** • Tanda produk; • sgn(στ)=sgn(σ)sgn(τ). Rujukan: R03-S04.
- **Definisi & notasi:** sgn(στ)=sgn(σ)sgn(τ).
- **Rumus & prosedur:** Gabungkan dua ekspansi transposisi.
- **Contoh & latihan:** Produk dua permutasi ganjil selalu genap.
- **Batas & asumsi:** Buktikan invariansi; jangan memakai hanya beberapa ekspansi contoh.
- **Keterkaitan:** Memakai Bab 14D (Tanda siklus); hasil tanda produk menyiapkan Bab 14F (Kasus σ²).

</details>

<details>
<summary><strong>F. Kasus σ²</strong></summary>

**Catatan:** Genap bukan sinonim identitas.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan tanda dari identitas pada pembahasan kasus σ².
- **Poin bahasan:** • Kasus σ²; • sgn(σ²)=1. Rujukan: R03-S04.
- **Definisi & notasi:** sgn(σ²)=1.
- **Rumus & prosedur:** Gunakan sifat produk lalu berikan kuadrat nonidentitas.
- **Contoh & latihan:** Kuadrat (123) tetap nonidentitas meskipun genap.
- **Batas & asumsi:** Buktikan invariansi; jangan memakai hanya beberapa ekspansi contoh.
- **Keterkaitan:** Memakai Bab 14E (Tanda produk); hasil kasus σ² menyiapkan Bab 15 (Grup alternating dan batas sederhana).

</details>

</details>

<details>
<summary><strong>Bab 15: Grup alternating dan batas sederhana</strong></summary>

**Catatan:** An merupakan grup permutasi genap; simplicity bukan tujuan bab ini.

<details>
<summary><strong>A. Definisi An</strong></summary>

**Catatan:** Tanda ditentukan permutasi, bukan ambient selama fixed points ditambah.

**Brief:**
- **Tujuan:** Pembaca mampu menguji keanggotaan alternating pada pembahasan definisi an.
- **Poin bahasan:** • Definisi An; • An={σ∈Sn:sgnσ=1}. Rujukan: R03-S04.
- **Definisi & notasi:** An={σ∈Sn:sgnσ=1}.
- **Rumus & prosedur:** Gunakan inversi atau cycle lengths.
- **Contoh & latihan:** (123) berada dalam A3, (12) tidak.
- **Batas & asumsi:** n≥2 untuk rumus n!/2; kasus n=1 ditangani terpisah.
- **Keterkaitan:** Memakai Bab 14 (Paritas yang bebas ekspresi); hasil definisi an menyiapkan Bab 15B (Ketertutupan dan invers An).

</details>

<details>
<summary><strong>B. Ketertutupan dan invers An</strong></summary>

**Catatan:** Definisi subset saja belum membuktikan subgrup.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan An subgrup pada pembahasan ketertutupan dan invers an.
- **Poin bahasan:** • Ketertutupan dan invers An; • Tanda produk dan invers positif. Rujukan: R03-S04.
- **Definisi & notasi:** Tanda produk dan invers positif.
- **Rumus & prosedur:** Pakai uji subgroup Buku 12 dan multiplicativity tanda.
- **Contoh & latihan:** Periksa inverse 3-siklus masih genap.
- **Batas & asumsi:** n≥2 untuk rumus n!/2; kasus n=1 ditangani terpisah.
- **Keterkaitan:** Memakai Bab 15A (Definisi An); hasil ketertutupan dan invers an menyiapkan Bab 15C (Separuh permutasi genap).

</details>

<details>
<summary><strong>C. Separuh permutasi genap</strong></summary>

**Catatan:** Membagi dua membutuhkan bijeksi, bukan perkiraan simetri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan card(An)=n!/2 pada pembahasan separuh permutasi genap.
- **Poin bahasan:** • Separuh permutasi genap; • Bijection σ↦(12)σ. Rujukan: R03-S04.
- **Definisi & notasi:** Bijection σ↦(12)σ.
- **Rumus & prosedur:** Tunjukkan pertukaran antara genap dan ganjil.
- **Contoh & latihan:** A4 mempunyai 12 unsur.
- **Batas & asumsi:** n≥2 untuk rumus n!/2; kasus n=1 ditangani terpisah.
- **Keterkaitan:** Memakai Bab 15B (Ketertutupan dan invers An); hasil separuh permutasi genap menyiapkan Bab 15D (Unsur A4 menurut bentuk siklus).

</details>

<details>
<summary><strong>D. Unsur A4 menurut bentuk siklus</strong></summary>

**Catatan:** Jangan memasukkan 4-siklus yang ganjil.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun daftar tipe yang genap pada pembahasan unsur a4 menurut bentuk siklus.
- **Poin bahasan:** • Unsur A4 menurut bentuk siklus; • Identitas, 3-siklus, double transposition. Rujukan: R03-S04.
- **Definisi & notasi:** Identitas, 3-siklus, double transposition.
- **Rumus & prosedur:** Periksa partisi 4 dan tanda tiap tipe.
- **Contoh & latihan:** Jumlahnya 1+8+3=12.
- **Batas & asumsi:** n≥2 untuk rumus n!/2; kasus n=1 ditangani terpisah.
- **Keterkaitan:** Memakai Bab 15C (Separuh permutasi genap); hasil unsur a4 menurut bentuk siklus menyiapkan Bab 15E (Simplicity bukan akibat definisi An).

</details>

<details>
<summary><strong>E. Simplicity bukan akibat definisi An</strong></summary>

**Catatan:** Nama alternating tidak sendiri memberi kesederhanaan.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan batas klaim pada pembahasan simplicity bukan akibat definisi an.
- **Poin bahasan:** • Simplicity bukan akibat definisi An; • A3 cyclic; A4 mempunyai V4. Rujukan: R03-S04.
- **Definisi & notasi:** A3 cyclic; A4 mempunyai V4.
- **Rumus & prosedur:** Sebutkan kelompok hasil yang membutuhkan normalitas Buku 14 dan Buku 16.
- **Contoh & latihan:** A4 tidak sederhana, sedangkan theorem An untuk n≥5 ditunda.
- **Batas & asumsi:** n≥2 untuk rumus n!/2; kasus n=1 ditangani terpisah.
- **Keterkaitan:** Memakai Bab 15D (Unsur A4 menurut bentuk siklus); hasil simplicity bukan akibat definisi an menyiapkan Bab 16 (Tipe siklus dan pencacahan).

</details>

</details>

<details>
<summary><strong>Bab 16: Tipe siklus dan pencacahan</strong></summary>

**Catatan:** Label yang berbeda dapat menghasilkan struktur panjang siklus sama.

<details>
<summary><strong>A. Partisi sebagai cycle type</strong></summary>

**Catatan:** Menghapus fixed points mengubah tipe ambient.

**Brief:**
- **Tujuan:** Pembaca mampu mengodekan panjang siklus pada pembahasan partisi sebagai cycle type.
- **Poin bahasan:** • Partisi sebagai cycle type; • 1^m1 2^m2… dengan Σi mi=n. Rujukan: R03-S04.
- **Definisi & notasi:** 1^m1 2^m2… dengan Σi mi=n.
- **Rumus & prosedur:** Sertakan fixed points agar total label n.
- **Contoh & latihan:** (12)(345) dalam S6 bertipe 1·2·3.
- **Batas & asumsi:** Menghitung dalam Sn, bukan membuktikan class equation aksi umum.
- **Keterkaitan:** Memakai Bab 15 (Grup alternating dan batas sederhana); hasil partisi sebagai cycle type menyiapkan Bab 16B (Menghitung k-siklus).

</details>

<details>
<summary><strong>B. Menghitung k-siklus</strong></summary>

**Catatan:** Titik awal berbeda tidak membentuk siklus baru.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan penghilangan rotasi notasi pada pembahasan menghitung k-siklus.
- **Poin bahasan:** • Menghitung k-siklus; • Pilih k label lalu (k−1)! susunan. Rujukan: R03-S04.
- **Definisi & notasi:** Pilih k label lalu (k−1)! susunan.
- **Rumus & prosedur:** Bagi k! susunan oleh k titik awal.
- **Contoh & latihan:** Ada delapan 3-siklus dalam S4.
- **Batas & asumsi:** Menghitung dalam Sn, bukan membuktikan class equation aksi umum.
- **Keterkaitan:** Memakai Bab 16A (Partisi sebagai cycle type); hasil menghitung k-siklus menyiapkan Bab 16C (Menghitung siklus sama panjang).

</details>

<details>
<summary><strong>C. Menghitung siklus sama panjang</strong></summary>

**Catatan:** Urutan komponen bukan data baru.

**Brief:**
- **Tujuan:** Pembaca mampu menghindari penghitungan ganda pada pembahasan menghitung siklus sama panjang.
- **Poin bahasan:** • Menghitung siklus sama panjang; • Bagi mi! untuk pengulangan komponen. Rujukan: R03-S04.
- **Definisi & notasi:** Bagi mi! untuk pengulangan komponen.
- **Rumus & prosedur:** Permutasi urutan siklus disjoint tidak mengubah hasil.
- **Contoh & latihan:** Double transpositions di S4 berjumlah tiga.
- **Batas & asumsi:** Menghitung dalam Sn, bukan membuktikan class equation aksi umum.
- **Keterkaitan:** Memakai Bab 16B (Menghitung k-siklus); hasil menghitung siklus sama panjang menyiapkan Bab 16D (Rumus jumlah suatu tipe).

</details>

<details>
<summary><strong>D. Rumus jumlah suatu tipe</strong></summary>

**Catatan:** Dua sumber overcount perlu dibagi terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun argumen pencacahan lengkap pada pembahasan rumus jumlah suatu tipe.
- **Poin bahasan:** • Rumus jumlah suatu tipe; • n!/Π i^mi mi!. Rujukan: R03-S04.
- **Definisi & notasi:** n!/Π i^mi mi!.
- **Rumus & prosedur:** Bagi susunan label oleh rotasi dan urutan komponen.
- **Contoh & latihan:** Hitung tipe (3,2) dalam S5 sebanyak 20.
- **Batas & asumsi:** Menghitung dalam Sn, bukan membuktikan class equation aksi umum.
- **Keterkaitan:** Memakai Bab 16C (Menghitung siklus sama panjang); hasil rumus jumlah suatu tipe menyiapkan Bab 16E (Konsistensi seluruh tipe).

</details>

<details>
<summary><strong>E. Konsistensi seluruh tipe</strong></summary>

**Catatan:** Pemeriksaan total mendeteksi tipe yang hilang.

**Brief:**
- **Tujuan:** Pembaca mampu menguji daftar klasifikasi permutasi pada pembahasan konsistensi seluruh tipe.
- **Poin bahasan:** • Konsistensi seluruh tipe; • Jumlah seluruh tipe=n!. Rujukan: R03-S04.
- **Definisi & notasi:** Jumlah seluruh tipe=n!.
- **Rumus & prosedur:** Jumlahkan pencacahan partisi n.
- **Contoh & latihan:** Untuk S4, jumlah 1+6+3+8+6=24.
- **Batas & asumsi:** Menghitung dalam Sn, bukan membuktikan class equation aksi umum.
- **Keterkaitan:** Memakai Bab 16D (Rumus jumlah suatu tipe); hasil konsistensi seluruh tipe menyiapkan Bab 17 (Pelabelan ulang dan konjugasi konkret).

</details>

</details>

<details>
<summary><strong>Bab 17: Pelabelan ulang dan konjugasi konkret</strong></summary>

**Catatan:** Rumus konjugasi di sini merupakan komputasi label, bukan teori aksi umum.

<details>
<summary><strong>A. Mengganti label siklus</strong></summary>

**Catatan:** Invers τ diperlukan agar label baru dibaca benar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan formula titik demi titik pada pembahasan mengganti label siklus.
- **Poin bahasan:** • Mengganti label siklus; • τ(a1…ak)τ⁻¹=(τa1…τak). Rujukan: R03-S04.
- **Definisi & notasi:** τ(a1…ak)τ⁻¹=(τa1…τak).
- **Rumus & prosedur:** Lacak input τ(ai) melalui tiga peta.
- **Contoh & latihan:** Konjugasikan (123) oleh (14).
- **Batas & asumsi:** Konjugasi sebagai aksi, centralizer dan persamaan kelas dimiliki Buku 15.
- **Keterkaitan:** Memakai Bab 16 (Tipe siklus dan pencacahan); hasil mengganti label siklus menyiapkan Bab 17B (Cycle type terpelihara).

</details>

<details>
<summary><strong>B. Cycle type terpelihara</strong></summary>

**Catatan:** Tipe berbeda memberi hambatan langsung.

**Brief:**
- **Tujuan:** Pembaca mampu mendeteksi pasangan tak mungkin konjugat pada pembahasan cycle type terpelihara.
- **Poin bahasan:** • Cycle type terpelihara; • Konjugasi mempertahankan panjang komponen. Rujukan: R03-S04.
- **Definisi & notasi:** Konjugasi mempertahankan panjang komponen.
- **Rumus & prosedur:** Gunakan formula relabeling.
- **Contoh & latihan:** Transposisi tidak konjugat 3-siklus di S4.
- **Batas & asumsi:** Konjugasi sebagai aksi, centralizer dan persamaan kelas dimiliki Buku 15.
- **Keterkaitan:** Memakai Bab 17A (Mengganti label siklus); hasil cycle type terpelihara menyiapkan Bab 17C (Tipe sama memberi relabeling).

</details>

<details>
<summary><strong>C. Tipe sama memberi relabeling</strong></summary>

**Catatan:** Banyak konjugator mungkin, bukan peta tunggal kanonik.

**Brief:**
- **Tujuan:** Pembaca mampu membangun konjugator eksplisit pada pembahasan tipe sama memberi relabeling.
- **Poin bahasan:** • Tipe sama memberi relabeling; • Pasangkan posisi pada setiap siklus. Rujukan: R03-S04.
- **Definisi & notasi:** Pasangkan posisi pada setiap siklus.
- **Rumus & prosedur:** Tentukan τ pada basis label yang menutup seluruh himpunan.
- **Contoh & latihan:** Bawa (12)(34) ke (13)(24).
- **Batas & asumsi:** Konjugasi sebagai aksi, centralizer dan persamaan kelas dimiliki Buku 15.
- **Keterkaitan:** Memakai Bab 17B (Cycle type terpelihara); hasil tipe sama memberi relabeling menyiapkan Bab 17D (Invers memiliki tipe sama).

</details>

<details>
<summary><strong>D. Invers memiliki tipe sama</strong></summary>

**Catatan:** Tipe sama tidak berarti unsur sama.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan invariant setelah invers pada pembahasan invers memiliki tipe sama.
- **Poin bahasan:** • Invers memiliki tipe sama; • Siklus dibaca arah balik. Rujukan: R03-S04.
- **Definisi & notasi:** Siklus dibaca arah balik.
- **Rumus & prosedur:** Pertahankan panjang sambil membalik arah.
- **Contoh & latihan:** (12345) dan inversnya bertipe sama.
- **Batas & asumsi:** Konjugasi sebagai aksi, centralizer dan persamaan kelas dimiliki Buku 15.
- **Keterkaitan:** Memakai Bab 17C (Tipe sama memberi relabeling); hasil invers memiliki tipe sama menyiapkan Bab 17E (Tipe dalam subgroup alternating).

</details>

<details>
<summary><strong>E. Tipe dalam subgroup alternating</strong></summary>

**Catatan:** Ambient group memengaruhi konjugasi yang diizinkan.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi generalisasi hasil pada pembahasan tipe dalam subgroup alternating.
- **Poin bahasan:** • Tipe dalam subgroup alternating; • Konjugator di Sn belum tentu di An. Rujukan: R03-S04.
- **Definisi & notasi:** Konjugator di Sn belum tentu di An.
- **Rumus & prosedur:** Bedakan domain konjugator saat membandingkan.
- **Contoh & latihan:** Jangan menyimpulkan semua kelas Sn tetap satu kelas dalam An.
- **Batas & asumsi:** Konjugasi sebagai aksi, centralizer dan persamaan kelas dimiliki Buku 15.
- **Keterkaitan:** Memakai Bab 17D (Invers memiliki tipe sama); hasil tipe dalam subgroup alternating menyiapkan Bab 18 (Invariant orde dan tanda sebagai alat keputusan).

</details>

</details>

<details>
<summary><strong>Bab 18: Invariant orde dan tanda sebagai alat keputusan</strong></summary>

**Catatan:** Beberapa invariant harus dipakai bersamaan untuk mempersempit kemungkinan.

<details>
<summary><strong>A. Sama orde berbeda tipe</strong></summary>

**Catatan:** Orde sendiri tidak menentukan tanda.

**Brief:**
- **Tujuan:** Pembaca mampu membangun dua permutasi pembeda pada pembahasan sama orde berbeda tipe.
- **Poin bahasan:** • Sama orde berbeda tipe; • KPK bukan informasi lengkap. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** KPK bukan informasi lengkap.
- **Rumus & prosedur:** Cari partisi dengan KPK sama.
- **Contoh & latihan:** Di S6, (12) dan (12)(34) sama-sama orde dua, tanda berbeda.
- **Batas & asumsi:** Tidak menyatakan invariant lengkap bagi isomorfisme grup.
- **Keterkaitan:** Memakai Bab 17 (Pelabelan ulang dan konjugasi konkret); hasil sama orde berbeda tipe menyiapkan Bab 18B (Sama tanda berbeda orde).

</details>

<details>
<summary><strong>B. Sama tanda berbeda orde</strong></summary>

**Catatan:** Tanda hanya mempunyai dua nilai.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan dua keluaran pada pembahasan sama tanda berbeda orde.
- **Poin bahasan:** • Sama tanda berbeda orde; • Genap mencakup banyak periode. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** Genap mencakup banyak periode.
- **Rumus & prosedur:** Bandingkan contoh genap berperiode berbeda.
- **Contoh & latihan:** Identitas dan (123) sama tanda, orde berbeda.
- **Batas & asumsi:** Tidak menyatakan invariant lengkap bagi isomorfisme grup.
- **Keterkaitan:** Memakai Bab 18A (Sama orde berbeda tipe); hasil sama tanda berbeda orde menyiapkan Bab 18C (Mencari tipe dari orde target).

</details>

<details>
<summary><strong>C. Mencari tipe dari orde target</strong></summary>

**Catatan:** Lagrange saja tidak menemukan tipe siklus.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan pencarian terbatas pada pembahasan mencari tipe dari orde target.
- **Poin bahasan:** • Mencari tipe dari orde target; • KPK panjang dengan total n. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** KPK panjang dengan total n.
- **Rumus & prosedur:** Daftar partisi relevan lalu cek tanda.
- **Contoh & latihan:** Cari unsur orde 6 di S5: tipe (3,2), bertanda negatif.
- **Batas & asumsi:** Tidak menyatakan invariant lengkap bagi isomorfisme grup.
- **Keterkaitan:** Memakai Bab 18B (Sama tanda berbeda orde); hasil mencari tipe dari orde target menyiapkan Bab 18D (Menggabungkan syarat paritas dan dukungan).

</details>

<details>
<summary><strong>D. Menggabungkan syarat paritas dan dukungan</strong></summary>

**Catatan:** Batas dukungan dapat lebih tajam daripada orde.

**Brief:**
- **Tujuan:** Pembaca mampu menolak data yang tidak konsisten pada pembahasan menggabungkan syarat paritas dan dukungan.
- **Poin bahasan:** • Menggabungkan syarat paritas dan dukungan; • Unsur genap yang memindah sedikit label. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** Unsur genap yang memindah sedikit label.
- **Rumus & prosedur:** Bandingkan jumlah label bergerak dan tipe genap.
- **Contoh & latihan:** Tidak ada transposisi tunggal dalam An.
- **Batas & asumsi:** Tidak menyatakan invariant lengkap bagi isomorfisme grup.
- **Keterkaitan:** Memakai Bab 18C (Mencari tipe dari orde target); hasil menggabungkan syarat paritas dan dukungan menyiapkan Bab 18E (Sertifikat akhir permutasi).

</details>

<details>
<summary><strong>E. Sertifikat akhir permutasi</strong></summary>

**Catatan:** Beberapa rute hitung mengurangi kesalahan konvensi.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan solusi yang dapat diperiksa pada pembahasan sertifikat akhir permutasi.
- **Poin bahasan:** • Sertifikat akhir permutasi; • Daftar citra→siklus→orde→tanda. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** Daftar citra→siklus→orde→tanda.
- **Rumus & prosedur:** Tulis keempat representasi konsisten dan cek komposisi invers.
- **Contoh & latihan:** Untuk (123)(4567), periksa orde12,tanda−1 dan kuadrat orde6.
- **Batas & asumsi:** Tidak menyatakan invariant lengkap bagi isomorfisme grup.
- **Keterkaitan:** Memakai Bab 18D (Menggabungkan syarat paritas dan dukungan); hasil sertifikat akhir permutasi menyiapkan Bab 19 (Pemecahan masalah siklik dan permutasi terpadu).

</details>

</details>

<details>
<summary><strong>Bab 19: Pemecahan masalah siklik dan permutasi terpadu</strong></summary>

**Catatan:** Evaluasi membedakan grup yang dibangkitkan satu permutasi dari seluruh Sn.

<details>
<summary><strong>A. Subgrup dari satu permutasi</strong></summary>

**Catatan:** Subgrup ini bukan seluruh S5.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan ukuran pembangkitan konkret pada pembahasan subgrup dari satu permutasi.
- **Poin bahasan:** • Subgrup dari satu permutasi; • ⟨σ⟩ mempunyai ord(σ) unsur. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** ⟨σ⟩ mempunyai ord(σ) unsur.
- **Rumus & prosedur:** Gunakan KPK lalu daftar pangkat hingga periode.
- **Contoh & latihan:** σ=(12)(345) membangkitkan subgrup orde6 di S5.
- **Batas & asumsi:** Tidak menggunakan Cayley atau orbit-stabilizer sebelum Buku 15.
- **Keterkaitan:** Memakai Bab 18 (Invariant orde dan tanda sebagai alat keputusan); hasil subgrup dari satu permutasi menyiapkan Bab 19B (Generator pangkat suatu permutasi).

</details>

<details>
<summary><strong>B. Generator pangkat suatu permutasi</strong></summary>

**Catatan:** Banyak generator tidak mengubah ukuran subgrup.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan pangkat pembangkit sama pada pembahasan generator pangkat suatu permutasi.
- **Poin bahasan:** • Generator pangkat suatu permutasi; • gcd(k,ordσ)=1. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** gcd(k,ordσ)=1.
- **Rumus & prosedur:** Terapkan rumus generator siklik ke ⟨σ⟩.
- **Contoh & latihan:** Untuk ordσ=12, gunakan k=1,5,7,11.
- **Batas & asumsi:** Tidak menggunakan Cayley atau orbit-stabilizer sebelum Buku 15.
- **Keterkaitan:** Memakai Bab 19A (Subgrup dari satu permutasi); hasil generator pangkat suatu permutasi menyiapkan Bab 19C (Pangkat sama melalui residu).

</details>

<details>
<summary><strong>C. Pangkat sama melalui residu</strong></summary>

**Catatan:** Tidak perlu mengomposisikan puluhan kali.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan persamaan pangkat pada pembahasan pangkat sama melalui residu.
- **Poin bahasan:** • Pangkat sama melalui residu; • σ^r=σ^s iff ordσ membagi r−s. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** σ^r=σ^s iff ordσ membagi r−s.
- **Rumus & prosedur:** Reduksi ke congruence integer.
- **Contoh & latihan:** Jika ordσ=12, uji σ²⁹=σ⁵.
- **Batas & asumsi:** Tidak menggunakan Cayley atau orbit-stabilizer sebelum Buku 15.
- **Keterkaitan:** Memakai Bab 19B (Generator pangkat suatu permutasi); hasil pangkat sama melalui residu menyiapkan Bab 19D (Subgrup pangkat dan orde).

</details>

<details>
<summary><strong>D. Subgrup pangkat dan orde</strong></summary>

**Catatan:** Mengambil pangkat bisa menghilangkan sebagian unsur.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung perubahan pembangkitan pada pembahasan subgrup pangkat dan orde.
- **Poin bahasan:** • Subgrup pangkat dan orde; • ⟨σ^k⟩. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** ⟨σ^k⟩.
- **Rumus & prosedur:** Cari gcd orde dengan k lalu baca ukuran.
- **Contoh & latihan:** Jika ordσ=12, ⟨σ⁴⟩ berorde3.
- **Batas & asumsi:** Tidak menggunakan Cayley atau orbit-stabilizer sebelum Buku 15.
- **Keterkaitan:** Memakai Bab 19C (Pangkat sama melalui residu); hasil subgrup pangkat dan orde menyiapkan Bab 19E (Menguji jawaban dengan label).

</details>

<details>
<summary><strong>E. Menguji jawaban dengan label</strong></summary>

**Catatan:** Jumlah panjang siklus bukan KPK panjangnya.

**Brief:**
- **Tujuan:** Pembaca mampu mengaudit hasil invariant pada pembahasan menguji jawaban dengan label.
- **Poin bahasan:** • Menguji jawaban dengan label; • Verifikasi σ^ordσ=id. Rujukan: R03-S03, R03-S04.
- **Definisi & notasi:** Verifikasi σ^ordσ=id.
- **Rumus & prosedur:** Cocokkan periode tiap siklus dan tanda kuadrat.
- **Contoh & latihan:** Koreksi klaim (123)(4567) berorde7.
- **Batas & asumsi:** Tidak menggunakan Cayley atau orbit-stabilizer sebelum Buku 15.
- **Keterkaitan:** Memakai Bab 19D (Subgrup pangkat dan orde); hasil menguji jawaban dengan label menyiapkan Buku 14.

</details>

</details>
