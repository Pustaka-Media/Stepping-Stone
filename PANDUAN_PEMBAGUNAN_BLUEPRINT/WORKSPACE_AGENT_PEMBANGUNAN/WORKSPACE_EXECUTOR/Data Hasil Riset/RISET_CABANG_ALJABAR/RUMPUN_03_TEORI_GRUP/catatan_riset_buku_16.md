# Bekal riset Buku 16 — Grup Abelian dan Pengantar Klasifikasi Grup Sederhana: Teorema Dasar dan Teorema Kunci

**Batas asli:** Batas: teorema dasar grup abelian serta pengantar klasifikasi grup sederhana; bukti penuh teorema klasifikasi cukup dirujuk, tidak dibuka. Representasi grup di Buku 31.

**Status:** riset saja; bukan Bab/Sub Bab final. Klaim sumber sesuai lingkup ledger; ide contoh lokal bukan kutipan sumber.

## R03-B16-T01 — Dekomposisi abelian diuji dengan orde elemen
- **Layak:** Klasifikasi menjadi keputusan yang dapat dibedakan lewat invariant.
- **Inti:** Setiap grup abelian hingga adalah produk grup siklik berorde pangkat prima. Untuk orde 8: C8, C4×C2, C2×C2×C2 dibedakan lewat elemen berorde 2.
- **Batas:** Teorema eksistensi dibaca; bukti penuh dan pernyataan keunikan formal belum diverifikasi pada bagian yang dibaca. Tidak menyimpulkan semua grup orde 8 abelian.
- **Ide lokal:** Ide lokal hitung elemen orde 2: masing-masing 1,3,7; jumlah total tiap grup 8.
- **Miskonsepsi:** C4×C2≅C8 karena ordenya sama.
- **Pemilik/rujukan:** Buku 13 memiliki grup siklik; klasifikasi/invariant milik Buku 16. Pengembangan modul milik rumpun berikutnya.
- **Sumber:** R03-S08; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B16-T02 — Sylow sebagai penyaring kesederhanaan
- **Layak:** Gunakan kongruensi untuk keputusan singkat tetapi sah.
- **Inti:** Untuk |G|=p^a m, p∤m: Sylow p berorde p^a; n_p≡1 mod p dan n_p|m (diperoleh dari index normalizer); n_p=1 iff Sylow tersebut normal.
- **Batas:** G hingga; normal nontrivial proper menggugurkan sederhana. n_p>1 saja tidak membuktikan sederhana.
- **Ide lokal:** Ide lokal |G|=20: n5|4 dan n5≡1 mod5 sehingga n5=1; grup bukan sederhana.
- **Miskonsepsi:** Setiap subgrup normal tunggal otomatis seluruh grup; syarat kongruensi cukup untuk membangun grup.
- **Pemilik/rujukan:** Buku 15 pemilik aksi/konjugasi; Buku 14 pemilik normalitas. Bukti Sylow lengkap bukan sudah terbaca seluruhnya.
- **Sumber:** R03-S09; lihat `sumber_riset_r03.json` untuk bagian terbaca.

## R03-B16-T03 — An sederhana sebagai pintu masuk, bukan bukti CFSG
- **Layak:** Menjaga ambisi judul Buku 16 tetap jujur pada level S1.
- **Inti:** Sumber menyatakan An sederhana untuk n≥5; rute lemma: dibangkitkan 3-siklus, normal mengandung 3-siklus berarti seluruh An, dan normal nontrivial untuk n≥5 mengandung 3-siklus.
- **Batas:** Pernyataan/kerangka saja dibaca, bukan bukti penuh. Klasifikasi semua grup sederhana hingga, keluarga Lie dan sporadik: [PERLU VERIFIKASI], belum ada sumber terbaca dalam putaran ini; bukti CFSG tidak dibuka.
- **Ide lokal:** Ide lokal A4 punya V4 normal sehingga batas n≥5 esensial; periksa V4={e,(12)(34),(13)(24),(14)(23)} dengan konjugasi.
- **Miskonsepsi:** Semua An sederhana, termasuk A4; semua grup sederhana nonabelian adalah An.
- **Pemilik/rujukan:** Paritas/An milik Buku 13; normalitas Buku 14; representasi grup tetap Buku 31.
- **Sumber:** R03-S05; lihat `sumber_riset_r03.json` untuk bagian terbaca.
