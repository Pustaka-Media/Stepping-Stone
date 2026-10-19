# Homomorfisme Grup: Subgrup Normal, Hasil Bagi, dan Teorema Isomorfisme

## Daftar Bab Buku 14

<details>
<summary><strong>Bab 1: Peta yang menghormati operasi</strong></summary>

**Catatan:** Homomorfisme mempertahankan operasi, bukan sekadar jumlah unsur.

<details>
<summary><strong>A. Persamaan homomorfisme</strong></summary>

**Catatan:** Operasi domain dan kodomain bisa ditulis berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menguji pelestarian operasi pada pembahasan persamaan homomorfisme.
- **Poin bahasan:** • Persamaan homomorfisme; • φ(ab)=φ(a)φ(b). Rujukan: R03-S06.
- **Definisi & notasi:** φ(ab)=φ(a)φ(b).
- **Rumus & prosedur:** Tetapkan operasi pada kedua sisi sebelum substitusi.
- **Contoh & latihan:** φ:Z→Z,φ(x)=2x adalah homomorfisme aditif.
- **Batas & asumsi:** Grup domain dan kodomain sudah terdefinisi dari Buku 12.
- **Keterkaitan:** Memakai Subgrup/koset Buku 12 dan siklik/permutasi/tanda Buku 13; hasil persamaan homomorfisme menyiapkan Bab 1B (Identitas dipertahankan).

</details>

<details>
<summary><strong>B. Identitas dipertahankan</strong></summary>

**Catatan:** Peta grup tidak bebas memilih citra identitas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan akibat identitas pada pembahasan identitas dipertahankan.
- **Poin bahasan:** • Identitas dipertahankan; • φ(e_G)=e_K. Rujukan: R03-S06.
- **Definisi & notasi:** φ(e_G)=e_K.
- **Rumus & prosedur:** Gunakan φ(e)=φ(e)² lalu pembatalan.
- **Contoh & latihan:** Mengapa peta konstan ke unsur bukan identitas gagal?
- **Batas & asumsi:** Grup domain dan kodomain sudah terdefinisi dari Buku 12.
- **Keterkaitan:** Memakai Bab 1A (Persamaan homomorfisme); hasil identitas dipertahankan menyiapkan Bab 1C (Invers dipertahankan).

</details>

<details>
<summary><strong>C. Invers dipertahankan</strong></summary>

**Catatan:** Pelestarian invers adalah akibat, bukan aksioma terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan pelestarian invers pada pembahasan invers dipertahankan.
- **Poin bahasan:** • Invers dipertahankan; • φ(a⁻¹)=φ(a)⁻¹. Rujukan: R03-S06.
- **Definisi & notasi:** φ(a⁻¹)=φ(a)⁻¹.
- **Rumus & prosedur:** Petakan aa⁻¹=e dan gunakan keunikan invers.
- **Contoh & latihan:** Untuk peta aditif, φ(−x)=−φ(x).
- **Batas & asumsi:** Grup domain dan kodomain sudah terdefinisi dari Buku 12.
- **Keterkaitan:** Memakai Bab 1B (Identitas dipertahankan); hasil invers dipertahankan menyiapkan Bab 1D (Pangkat dipertahankan).

</details>

<details>
<summary><strong>D. Pangkat dipertahankan</strong></summary>

**Catatan:** Generator mengurangi informasi yang perlu diberikan.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas sifat ke integer pada pembahasan pangkat dipertahankan.
- **Poin bahasan:** • Pangkat dipertahankan; • φ(a^m)=φ(a)^m. Rujukan: R03-S06.
- **Definisi & notasi:** φ(a^m)=φ(a)^m.
- **Rumus & prosedur:** Gunakan induksi dan aturan invers.
- **Contoh & latihan:** Pada peta Z→Z6, citra 5 ditentukan citra 1.
- **Batas & asumsi:** Grup domain dan kodomain sudah terdefinisi dari Buku 12.
- **Keterkaitan:** Memakai Bab 1C (Invers dipertahankan); hasil pangkat dipertahankan menyiapkan Bab 1E (Bijection yang bukan homomorfisme).

</details>

<details>
<summary><strong>E. Bijection yang bukan homomorfisme</strong></summary>

**Catatan:** Kesamaan kardinalitas tidak cukup bagi isomorfisme.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan fungsi dan struktur pada pembahasan bijection yang bukan homomorfisme.
- **Poin bahasan:** • Bijection yang bukan homomorfisme; • φ(x)=x+1 pada Z. Rujukan: R03-S06.
- **Definisi & notasi:** φ(x)=x+1 pada Z.
- **Rumus & prosedur:** Uji identitas atau pasangan sederhana.
- **Contoh & latihan:** φ(0)=1 sehingga tidak homomorfisme aditif.
- **Batas & asumsi:** Grup domain dan kodomain sudah terdefinisi dari Buku 12.
- **Keterkaitan:** Memakai Bab 1D (Pangkat dipertahankan); hasil bijection yang bukan homomorfisme menyiapkan Bab 1F (Komposisi homomorfisme).

</details>

<details>
<summary><strong>F. Komposisi homomorfisme</strong></summary>

**Catatan:** Domain peta kedua harus menerima image peta pertama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kompatibilitas peta berantai pada pembahasan komposisi homomorfisme.
- **Poin bahasan:** • Komposisi homomorfisme; • ψφ:G→L bila φ:G→K,ψ:K→L. Rujukan: R03-S06.
- **Definisi & notasi:** ψφ:G→L bila φ:G→K,ψ:K→L.
- **Rumus & prosedur:** Petakan ab melalui dua tahap lalu kelompokkan citranya.
- **Contoh & latihan:** Z→Z→Z dengan penggandaan lalu perkalian3 sama perkalian6.
- **Batas & asumsi:** Grup domain dan kodomain sudah terdefinisi dari Buku 12.
- **Keterkaitan:** Memakai Bab 1E (Bijection yang bukan homomorfisme); hasil komposisi homomorfisme menyiapkan Bab 2 (Image dan pembatasan kodomain).

</details>

</details>

<details>
<summary><strong>Bab 2: Image dan pembatasan kodomain</strong></summary>

**Catatan:** Image adalah bagian kodomain yang benar-benar dicapai.

<details>
<summary><strong>A. Definisi image</strong></summary>

**Catatan:** Kodomain dapat lebih besar daripada image.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan himpunan nilai aktual pada pembahasan definisi image.
- **Poin bahasan:** • Definisi image; • imφ={φ(g):g∈G}. Rujukan: R03-S06.
- **Definisi & notasi:** imφ={φ(g):g∈G}.
- **Rumus & prosedur:** Hitung citra seluruh domain kecil atau bentuk umum.
- **Contoh & latihan:** φ:Z→Z, x↦2x mempunyai image 2Z.
- **Batas & asumsi:** Tidak menyimpulkan surjektivitas dari notasi anak panah saja.
- **Keterkaitan:** Memakai Bab 1 (Peta yang menghormati operasi); hasil definisi image menyiapkan Bab 2B (Image merupakan subgrup).

</details>

<details>
<summary><strong>B. Image merupakan subgrup</strong></summary>

**Catatan:** Perlu saksi preimage untuk setiap unsur image.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan uji subgroup image pada pembahasan image merupakan subgrup.
- **Poin bahasan:** • Image merupakan subgrup; • φ(a)φ(b)⁻¹=φ(ab⁻¹). Rujukan: R03-S06.
- **Definisi & notasi:** φ(a)φ(b)⁻¹=φ(ab⁻¹).
- **Rumus & prosedur:** Pakai pelestarian invers dan operasi.
- **Contoh & latihan:** Tunjukkan 2Z≤Z melalui peta penggandaan.
- **Batas & asumsi:** Tidak menyimpulkan surjektivitas dari notasi anak panah saja.
- **Keterkaitan:** Memakai Bab 2A (Definisi image); hasil image merupakan subgrup menyiapkan Bab 2C (Surjektif ke image).

</details>

<details>
<summary><strong>C. Surjektif ke image</strong></summary>

**Catatan:** Penyempitan codomain tidak mengganti rumus fungsi.

**Brief:**
- **Tujuan:** Pembaca mampu mengoreksi kodomain peta pada pembahasan surjektif ke image.
- **Poin bahasan:** • Surjektif ke image; • G→imφ. Rujukan: R03-S06.
- **Definisi & notasi:** G→imφ.
- **Rumus & prosedur:** Bedakan peta asli dan peta dengan codomain dipersempit.
- **Contoh & latihan:** Z→2Z,x↦2x onto meski Z→Z tidak onto.
- **Batas & asumsi:** Tidak menyimpulkan surjektivitas dari notasi anak panah saja.
- **Keterkaitan:** Memakai Bab 2B (Image merupakan subgrup); hasil surjektif ke image menyiapkan Bab 2D (Image subgrup domain).

</details>

<details>
<summary><strong>D. Image subgrup domain</strong></summary>

**Catatan:** Normalitas image memerlukan syarat tambahan nanti.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pelestarian subgroup maju pada pembahasan image subgrup domain.
- **Poin bahasan:** • Image subgrup domain; • φ(H)≤K jika H≤G. Rujukan: R03-S06.
- **Definisi & notasi:** φ(H)≤K jika H≤G.
- **Rumus & prosedur:** Ambil dua citra dari H.
- **Contoh & latihan:** Citra 3Z melalui x↦2x adalah 6Z.
- **Batas & asumsi:** Tidak menyimpulkan surjektivitas dari notasi anak panah saja.
- **Keterkaitan:** Memakai Bab 2C (Surjektif ke image); hasil image subgrup domain menyiapkan Bab 2E (Citra himpunan bukan preimage).

</details>

<details>
<summary><strong>E. Citra himpunan bukan preimage</strong></summary>

**Catatan:** Notasi inverse-image tidak memerlukan φ invertibel.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan arah penelusuran pada pembahasan citra himpunan bukan preimage.
- **Poin bahasan:** • Citra himpunan bukan preimage; • φ(H) versus φ⁻¹(L). Rujukan: R03-S06.
- **Definisi & notasi:** φ(H) versus φ⁻¹(L).
- **Rumus & prosedur:** Tulis tipe setiap set sebelum menghitung.
- **Contoh & latihan:** Untuk x↦2x, citra 3Z dan preimage 3Z berbeda.
- **Batas & asumsi:** Tidak menyimpulkan surjektivitas dari notasi anak panah saja.
- **Keterkaitan:** Memakai Bab 2D (Image subgrup domain); hasil citra himpunan bukan preimage menyiapkan Bab 3 (Kernel dan injektivitas).

</details>

</details>

<details>
<summary><strong>Bab 3: Kernel dan injektivitas</strong></summary>

**Catatan:** Kernel mengukur unsur yang menjadi tidak terlihat oleh peta.

<details>
<summary><strong>A. Definisi kernel</strong></summary>

**Catatan:** Kernel adalah subset domain, bukan kodomain.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung unsur yang runtuh pada pembahasan definisi kernel.
- **Poin bahasan:** • Definisi kernel; • kerφ={g:φ(g)=e_K}. Rujukan: R03-S06.
- **Definisi & notasi:** kerφ={g:φ(g)=e_K}.
- **Rumus & prosedur:** Cari semua solusi persamaan citra identitas.
- **Contoh & latihan:** Z12→Z4,[x]↦[x] mempunyai kernel {0,4,8}.
- **Batas & asumsi:** Belum mendefinisikan grup hasil bagi sebelum normalitas.
- **Keterkaitan:** Memakai Bab 2 (Image dan pembatasan kodomain); hasil definisi kernel menyiapkan Bab 3B (Kernel subgrup).

</details>

<details>
<summary><strong>B. Kernel subgrup</strong></summary>

**Catatan:** Kernel tidak harus trivial.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan closure kernel pada pembahasan kernel subgrup.
- **Poin bahasan:** • Kernel subgrup; • φ(ab⁻¹)=e untuk a,b∈kerφ. Rujukan: R03-S06.
- **Definisi & notasi:** φ(ab⁻¹)=e untuk a,b∈kerφ.
- **Rumus & prosedur:** Gunakan uji dua unsur dan identitas.
- **Contoh & latihan:** Kernel peta nol adalah seluruh domain.
- **Batas & asumsi:** Belum mendefinisikan grup hasil bagi sebelum normalitas.
- **Keterkaitan:** Memakai Bab 3A (Definisi kernel); hasil kernel subgrup menyiapkan Bab 3C (Kernel trivial iff injektif).

</details>

<details>
<summary><strong>C. Kernel trivial iff injektif</strong></summary>

**Catatan:** Tidak onto tidak berarti tidak injektif.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ekuivalensi kernel trivial dan injektivitas pada pembahasan kernel trivial iff injektif.
- **Poin bahasan:** • Kernel trivial iff injektif; • φ(a)=φ(b) iff a⁻¹b∈kerφ. Rujukan: R03-S06.
- **Definisi & notasi:** φ(a)=φ(b) iff a⁻¹b∈kerφ.
- **Rumus & prosedur:** Ubah kesamaan citra menjadi identitas.
- **Contoh & latihan:** Peta Z→Z,x↦2x injektif dengan kernel {0}.
- **Batas & asumsi:** Belum mendefinisikan grup hasil bagi sebelum normalitas.
- **Keterkaitan:** Memakai Bab 3B (Kernel subgrup); hasil kernel trivial iff injektif menyiapkan Bab 3D (Preimage satu titik).

</details>

<details>
<summary><strong>D. Preimage satu titik</strong></summary>

**Catatan:** Semua fiber nonempty merupakan koset kernel.

**Brief:**
- **Tujuan:** Pembaca mampu mendeskripsikan fiber pada pembahasan preimage satu titik.
- **Poin bahasan:** • Preimage satu titik; • φ⁻¹(φ(g))=g kerφ. Rujukan: R03-S06.
- **Definisi & notasi:** φ⁻¹(φ(g))=g kerφ.
- **Rumus & prosedur:** Buktikan dua inklusi melalui kesamaan citra.
- **Contoh & latihan:** Fiber 1 pada Z12→Z4 ialah {1,5,9}.
- **Batas & asumsi:** Belum mendefinisikan grup hasil bagi sebelum normalitas.
- **Keterkaitan:** Memakai Bab 3C (Kernel trivial iff injektif); hasil preimage satu titik menyiapkan Bab 3E (Rumus ukuran homomorfisme hingga).

</details>

<details>
<summary><strong>E. Rumus ukuran homomorfisme hingga</strong></summary>

**Catatan:** Finiteness diperlukan untuk rasio kardinalitas integer.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan penghitungan fiber pada pembahasan rumus ukuran homomorfisme hingga.
- **Poin bahasan:** • Rumus ukuran homomorfisme hingga; • card(G)=card(kerφ)card(imφ). Rujukan: R03-S06.
- **Definisi & notasi:** card(G)=card(kerφ)card(imφ).
- **Rumus & prosedur:** Gabungkan partisi domain dan ukuran koset.
- **Contoh & latihan:** 12=3·4 untuk map Z12→Z4.
- **Batas & asumsi:** Belum mendefinisikan grup hasil bagi sebelum normalitas.
- **Keterkaitan:** Memakai Bab 3D (Preimage satu titik); hasil rumus ukuran homomorfisme hingga menyiapkan Bab 4 (Homomorfisme dari generator siklik).

</details>

</details>

<details>
<summary><strong>Bab 4: Homomorfisme dari generator siklik</strong></summary>

**Catatan:** Citra generator menentukan peta tetapi harus menghormati relasi periode.

<details>
<summary><strong>A. Peta dari Z</strong></summary>

**Catatan:** Tidak ada relasi periode yang membatasi b di domain Z.

**Brief:**
- **Tujuan:** Pembaca mampu membangun peta dari satu pilihan b pada pembahasan peta dari z.
- **Poin bahasan:** • Peta dari Z; • φ(k)=b^k. Rujukan: R03-S03, R03-S06.
- **Definisi & notasi:** φ(k)=b^k.
- **Rumus & prosedur:** Gunakan penjumlahan eksponen untuk homomorfisme.
- **Contoh & latihan:** Z→C5 ditentukan oleh citra 1.
- **Batas & asumsi:** Teori siklik Buku 13 dipakai sebagai prasyarat.
- **Keterkaitan:** Memakai Bab 3 (Kernel dan injektivitas); hasil peta dari z menyiapkan Bab 4B (Peta dari Cn).

</details>

<details>
<summary><strong>B. Peta dari Cn</strong></summary>

**Catatan:** Tidak setiap pilihan citra memberi fungsi pada kelas residu.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan syarat bebas wakil pada pembahasan peta dari cn.
- **Poin bahasan:** • Peta dari Cn; • b^n=e. Rujukan: R03-S03, R03-S06.
- **Definisi & notasi:** b^n=e.
- **Rumus & prosedur:** Bandingkan eksponen yang berbeda kelipatan n.
- **Contoh & latihan:** C6→C4 dapat mengirim generator ke unsur orde1 atau2.
- **Batas & asumsi:** Teori siklik Buku 13 dipakai sebagai prasyarat.
- **Keterkaitan:** Memakai Bab 4A (Peta dari Z); hasil peta dari cn menyiapkan Bab 4C (Menghitung peta Cn ke Cm).

</details>

<details>
<summary><strong>C. Menghitung peta Cn ke Cm</strong></summary>

**Catatan:** Jumlah peta berbeda dari jumlah peta onto.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan pilihan citra generator pada pembahasan menghitung peta cn ke cm.
- **Poin bahasan:** • Menghitung peta Cn ke Cm; • n k=0 mod m. Rujukan: R03-S03, R03-S06.
- **Definisi & notasi:** n k=0 mod m.
- **Rumus & prosedur:** Hitung solusi k modulo m.
- **Contoh & latihan:** C6→C4 mempunyai dua peta.
- **Batas & asumsi:** Teori siklik Buku 13 dipakai sebagai prasyarat.
- **Keterkaitan:** Memakai Bab 4B (Peta dari Cn); hasil menghitung peta cn ke cm menyiapkan Bab 4D (Kernel peta siklik).

</details>

<details>
<summary><strong>D. Kernel peta siklik</strong></summary>

**Catatan:** Citra generator yang sama memberi peta yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kernel lewat orde citra pada pembahasan kernel peta siklik.
- **Poin bahasan:** • Kernel peta siklik; • Eksponen yang masuk identitas. Rujukan: R03-S03, R03-S06.
- **Definisi & notasi:** Eksponen yang masuk identitas.
- **Rumus & prosedur:** Cari periode b pada domain.
- **Contoh & latihan:** C12→C4,generator↦generator mempunyai kernel orde3.
- **Batas & asumsi:** Teori siklik Buku 13 dipakai sebagai prasyarat.
- **Keterkaitan:** Memakai Bab 4C (Menghitung peta Cn ke Cm); hasil kernel peta siklik menyiapkan Bab 4E (Peta siklik tak terdefinisi).

</details>

<details>
<summary><strong>E. Peta siklik tak terdefinisi</strong></summary>

**Catatan:** Formula integer belum tentu peta kelas residu.

**Brief:**
- **Tujuan:** Pembaca mampu menolak formula bebas wakil yang gagal pada pembahasan peta siklik tak terdefinisi.
- **Poin bahasan:** • Peta siklik tak terdefinisi; • [x]_m↦[x]_n. Rujukan: R03-S03, R03-S06.
- **Definisi & notasi:** [x]_m↦[x]_n.
- **Rumus & prosedur:** Bandingkan wakil 0 dan m.
- **Contoh & latihan:** Z4→Z6 dengan formula identitas wakil gagal.
- **Batas & asumsi:** Teori siklik Buku 13 dipakai sebagai prasyarat.
- **Keterkaitan:** Memakai Bab 4D (Kernel peta siklik); hasil peta siklik tak terdefinisi menyiapkan Bab 5 (Normalitas melalui konjugasi).

</details>

</details>

<details>
<summary><strong>Bab 5: Normalitas melalui konjugasi</strong></summary>

**Catatan:** Normalitas adalah syarat invariansi subgroup terhadap seluruh induk.

<details>
<summary><strong>A. Definisi normal</strong></summary>

**Catatan:** Komutativitas mempermudah tetapi tidak diperlukan.

**Brief:**
- **Tujuan:** Pembaca mampu menguji invariansi subgroup pada pembahasan definisi normal.
- **Poin bahasan:** • Definisi normal; • N◁G iff gNg⁻¹=N semua g. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** N◁G iff gNg⁻¹=N semua g.
- **Rumus & prosedur:** Periksa kedua inklusi atau gunakan g dan g⁻¹.
- **Contoh & latihan:** Setiap subgroup abelian normal.
- **Batas & asumsi:** Homomorfisme dan subgrup dari bab sebelumnya sudah tersedia.
- **Keterkaitan:** Memakai Bab 4 (Homomorfisme dari generator siklik); hasil definisi normal menyiapkan Bab 5B (Koset kiri sama koset kanan).

</details>

<details>
<summary><strong>B. Koset kiri sama koset kanan</strong></summary>

**Catatan:** Kesamaan satu koset belum normalitas global.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan equivalence normalitas pada pembahasan koset kiri sama koset kanan.
- **Poin bahasan:** • Koset kiri sama koset kanan; • gN=Ng semua g. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** gN=Ng semua g.
- **Rumus & prosedur:** Kalikan kesamaan himpunan pada sisi yang benar.
- **Contoh & latihan:** Gunakan normalitas 2Z di Z.
- **Batas & asumsi:** Homomorfisme dan subgrup dari bab sebelumnya sudah tersedia.
- **Keterkaitan:** Memakai Bab 5A (Definisi normal); hasil koset kiri sama koset kanan menyiapkan Bab 5C (Kernel selalu normal).

</details>

<details>
<summary><strong>C. Kernel selalu normal</strong></summary>

**Catatan:** Kernel memberi cara efektif menemukan subgroup normal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan invariansi kernel pada pembahasan kernel selalu normal.
- **Poin bahasan:** • Kernel selalu normal; • φ(gng⁻¹)=e. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** φ(gng⁻¹)=e.
- **Rumus & prosedur:** Petakan konjugat dan sederhanakan citranya.
- **Contoh & latihan:** A3=ker sgn dalam S3.
- **Batas & asumsi:** Homomorfisme dan subgrup dari bab sebelumnya sudah tersedia.
- **Keterkaitan:** Memakai Bab 5B (Koset kiri sama koset kanan); hasil kernel selalu normal menyiapkan Bab 5D (Subgrup indeks dua).

</details>

<details>
<summary><strong>D. Subgrup indeks dua</strong></summary>

**Catatan:** Tidak perlu menganggap semua subgroup indeks kecil normal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan normalitas dari partisi pada pembahasan subgrup indeks dua.
- **Poin bahasan:** • Subgrup indeks dua; • [G:H]=2 ⇒ H◁G. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** [G:H]=2 ⇒ H◁G.
- **Rumus & prosedur:** Koset selain H adalah komplemen H pada kedua sisi.
- **Contoh & latihan:** A3 normal dalam S3.
- **Batas & asumsi:** Homomorfisme dan subgrup dari bab sebelumnya sudah tersedia.
- **Keterkaitan:** Memakai Bab 5C (Kernel selalu normal); hasil subgrup indeks dua menyiapkan Bab 5E (Normalitas tidak transitif).

</details>

<details>
<summary><strong>E. Normalitas tidak transitif</strong></summary>

**Catatan:** Arah induk harus disebut pada setiap tanda normal.

**Brief:**
- **Tujuan:** Pembaca mampu menyediakan tandingan rantai pada pembahasan normalitas tidak transitif.
- **Poin bahasan:** • Normalitas tidak transitif; • N◁H dan H◁G belum N◁G. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** N◁H dan H◁G belum N◁G.
- **Rumus & prosedur:** Gunakan subgroup orde2 dari V4 di A4.
- **Contoh & latihan:** ⟨(12)(34)⟩ normal di V4 tetapi tidak di A4.
- **Batas & asumsi:** Homomorfisme dan subgrup dari bab sebelumnya sudah tersedia.
- **Keterkaitan:** Memakai Bab 5D (Subgrup indeks dua); hasil normalitas tidak transitif menyiapkan Bab 6 (Operasi himpunan pada subgroup normal).

</details>

</details>

<details>
<summary><strong>Bab 6: Operasi himpunan pada subgroup normal</strong></summary>

**Catatan:** Pembuktian set-level mendahului pemakaian pada quotient.

<details>
<summary><strong>A. Irisan subgroup normal</strong></summary>

**Catatan:** Tidak perlu N dan M saling memuat.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan preservasi irisan pada pembahasan irisan subgroup normal.
- **Poin bahasan:** • Irisan subgroup normal; • N∩M◁G. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** N∩M◁G.
- **Rumus & prosedur:** Konjugasi mempertahankan keanggotaan dua set.
- **Contoh & latihan:** Irisan dua kernel kembali normal.
- **Batas & asumsi:** N,M normal dalam G bila diperlukan; belum klasifikasi grup.
- **Keterkaitan:** Memakai Bab 5 (Normalitas melalui konjugasi); hasil irisan subgroup normal menyiapkan Bab 6B (Produk subgroup).

</details>

<details>
<summary><strong>B. Produk subgroup</strong></summary>

**Catatan:** Produk set belum otomatis subgroup tanpa syarat.

**Brief:**
- **Tujuan:** Pembaca mampu menguji closure ketika N normal pada pembahasan produk subgroup.
- **Poin bahasan:** • Produk subgroup; • HN={hn}. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** HN={hn}.
- **Rumus & prosedur:** Pindahkan n melewati h menggunakan konjugasi.
- **Contoh & latihan:** Dalam S3, H=⟨(12)⟩,N=A3 memberi HN=S3.
- **Batas & asumsi:** N,M normal dalam G bila diperlukan; belum klasifikasi grup.
- **Keterkaitan:** Memakai Bab 6A (Irisan subgroup normal); hasil produk subgroup menyiapkan Bab 6C (Normalitas produk dua normal).

</details>

<details>
<summary><strong>C. Normalitas produk dua normal</strong></summary>

**Catatan:** Irisan dan produk normal mempunyai peran berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan subgroup dan invariansi pada pembahasan normalitas produk dua normal.
- **Poin bahasan:** • Normalitas produk dua normal; • NM◁G. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** NM◁G.
- **Rumus & prosedur:** Konjugasikan kedua faktor sekaligus.
- **Contoh & latihan:** Di Z12, jumlah subgroup orde3 dan orde4 adalah seluruh grup.
- **Batas & asumsi:** N,M normal dalam G bila diperlukan; belum klasifikasi grup.
- **Keterkaitan:** Memakai Bab 6B (Produk subgroup); hasil normalitas produk dua normal menyiapkan Bab 6D (Image subgroup normal).

</details>

<details>
<summary><strong>D. Image subgroup normal</strong></summary>

**Catatan:** Surjektivitas diperlukan jika normalitas diminta di seluruh codomain.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan normalitas relatif image pada pembahasan image subgroup normal.
- **Poin bahasan:** • Image subgroup normal; • φ(N)◁imφ. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** φ(N)◁imφ.
- **Rumus & prosedur:** Ambil konjugator yang mempunyai preimage.
- **Contoh & latihan:** Peta embedding tidak menjamin image normal dalam codomain lebih besar.
- **Batas & asumsi:** N,M normal dalam G bila diperlukan; belum klasifikasi grup.
- **Keterkaitan:** Memakai Bab 6C (Normalitas produk dua normal); hasil image subgroup normal menyiapkan Bab 6E (Preimage subgroup normal).

</details>

<details>
<summary><strong>E. Preimage subgroup normal</strong></summary>

**Catatan:** Arah preimage lebih kuat daripada image.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan tarik balik normalitas pada pembahasan preimage subgroup normal.
- **Poin bahasan:** • Preimage subgroup normal; • φ⁻¹(L)◁G bila L◁K. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** φ⁻¹(L)◁G bila L◁K.
- **Rumus & prosedur:** Petakan konjugat lalu gunakan invariansi L.
- **Contoh & latihan:** Preimage {0} pada map ke Z4 ialah kernel.
- **Batas & asumsi:** N,M normal dalam G bila diperlukan; belum klasifikasi grup.
- **Keterkaitan:** Memakai Bab 6D (Image subgroup normal); hasil preimage subgroup normal menyiapkan Bab 7 (Mengapa quotient membutuhkan normalitas).

</details>

</details>

<details>
<summary><strong>Bab 7: Mengapa quotient membutuhkan normalitas</strong></summary>

**Catatan:** Perubahan wakil harus tidak mengubah kelas hasil produk.

<details>
<summary><strong>A. Wakil berbeda dalam satu kelas</strong></summary>

**Catatan:** Setiap pemindahan faktor N perlu alasan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan uji bebas wakil pada pembahasan wakil berbeda dalam satu kelas.
- **Poin bahasan:** • Wakil berbeda dalam satu kelas; • aN=a′N. Rujukan: R03-S05.
- **Definisi & notasi:** aN=a′N.
- **Rumus & prosedur:** Nyatakan a′=an1 dan b′=bn2.
- **Contoh & latihan:** Bandingkan abN dengan an1bn2N.
- **Batas & asumsi:** Koset dan partisi Buku 12; komposisi kanan dahulu Buku 13.
- **Keterkaitan:** Memakai Bab 6 (Operasi himpunan pada subgroup normal); hasil wakil berbeda dalam satu kelas menyiapkan Bab 7B (Kegagalan pada S3).

</details>

<details>
<summary><strong>B. Kegagalan pada S3</strong></summary>

**Catatan:** Bukan setiap set koset membawa produk alami.

**Brief:**
- **Tujuan:** Pembaca mampu membangun dua hasil dari wakil sama pada pembahasan kegagalan pada s3.
- **Poin bahasan:** • Kegagalan pada S3; • H=⟨(12)⟩ bukan normal. Rujukan: R03-S05.
- **Definisi & notasi:** H=⟨(12)⟩ bukan normal.
- **Rumus & prosedur:** Ambil e dan (12) sebagai wakil H, lalu b=(13).
- **Contoh & latihan:** bH berbeda dari (12)bH.
- **Batas & asumsi:** Koset dan partisi Buku 12; komposisi kanan dahulu Buku 13.
- **Keterkaitan:** Memakai Bab 7A (Wakil berbeda dalam satu kelas); hasil kegagalan pada s3 menyiapkan Bab 7C (Normalitas memperbaiki produk).

</details>

<details>
<summary><strong>C. Normalitas memperbaiki produk</strong></summary>

**Catatan:** Bukti harus menangani perubahan kedua wakil.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan well-defined multiplication pada pembahasan normalitas memperbaiki produk.
- **Poin bahasan:** • Normalitas memperbaiki produk; • n1b=b(b⁻¹n1b). Rujukan: R03-S05.
- **Definisi & notasi:** n1b=b(b⁻¹n1b).
- **Rumus & prosedur:** Gunakan konjugat berada dalam N dan gabungkan faktor akhir.
- **Contoh & latihan:** Turunkan an1bn2N=abN.
- **Batas & asumsi:** Koset dan partisi Buku 12; komposisi kanan dahulu Buku 13.
- **Keterkaitan:** Memakai Bab 7B (Kegagalan pada S3); hasil normalitas memperbaiki produk menyiapkan Bab 7D (Aksioma pada quotient).

</details>

<details>
<summary><strong>D. Aksioma pada quotient</strong></summary>

**Catatan:** Aksioma baru boleh dibahas sesudah bebas wakil.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan struktur grup pada pembahasan aksioma pada quotient.
- **Poin bahasan:** • Aksioma pada quotient; • (aN)(bN)=abN. Rujukan: R03-S05.
- **Definisi & notasi:** (aN)(bN)=abN.
- **Rumus & prosedur:** Warisi asosiativitas dan berikan identitas serta invers.
- **Contoh & latihan:** Identitas N dan invers a⁻¹N.
- **Batas & asumsi:** Koset dan partisi Buku 12; komposisi kanan dahulu Buku 13.
- **Keterkaitan:** Memakai Bab 7C (Normalitas memperbaiki produk); hasil aksioma pada quotient menyiapkan Bab 7E (Notasi aditif quotient).

</details>

<details>
<summary><strong>E. Notasi aditif quotient</strong></summary>

**Catatan:** Kelas identitas adalah himpunan, bukan integer nol literal.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan ke penjumlahan koset pada pembahasan notasi aditif quotient.
- **Poin bahasan:** • Notasi aditif quotient; • G/N untuk G abelian. Rujukan: R03-S05.
- **Definisi & notasi:** G/N untuk G abelian.
- **Rumus & prosedur:** Jaga perbedaan unsur induk dan kelas.
- **Contoh & latihan:** Pada Z/3Z, (1+3Z)+(2+3Z)=3Z.
- **Batas & asumsi:** Koset dan partisi Buku 12; komposisi kanan dahulu Buku 13.
- **Keterkaitan:** Memakai Bab 7D (Aksioma pada quotient); hasil notasi aditif quotient menyiapkan Bab 8 (Proyeksi alami dan ukuran quotient).

</details>

</details>

<details>
<summary><strong>Bab 8: Proyeksi alami dan ukuran quotient</strong></summary>

**Catatan:** Proyeksi membuang informasi tepat sebanyak kernel yang dipilih.

<details>
<summary><strong>A. Proyeksi alami</strong></summary>

**Catatan:** Onto berarti setiap kelas punya wakil.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan π onto dan homomorfisme pada pembahasan proyeksi alami.
- **Poin bahasan:** • Proyeksi alami; • π(g)=gN. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** π(g)=gN.
- **Rumus & prosedur:** Gunakan definisi operasi quotient.
- **Contoh & latihan:** Z→Z/5Z mempunyai proyeksi residu.
- **Batas & asumsi:** N◁G; quotient bukan subset kanonik G.
- **Keterkaitan:** Memakai Bab 7 (Mengapa quotient membutuhkan normalitas); hasil proyeksi alami menyiapkan Bab 8B (Kernel proyeksi).

</details>

<details>
<summary><strong>B. Kernel proyeksi</strong></summary>

**Catatan:** Setiap subgroup normal muncul sebagai suatu kernel.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi informasi yang dihapus pada pembahasan kernel proyeksi.
- **Poin bahasan:** • Kernel proyeksi; • kerπ=N. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** kerπ=N.
- **Rumus & prosedur:** π(g)=N iff g∈N.
- **Contoh & latihan:** Pada Z12/H, kernel H={0,4,8}.
- **Batas & asumsi:** N◁G; quotient bukan subset kanonik G.
- **Keterkaitan:** Memakai Bab 8A (Proyeksi alami); hasil kernel proyeksi menyiapkan Bab 8C (Ukuran quotient finite).

</details>

<details>
<summary><strong>C. Ukuran quotient finite</strong></summary>

**Catatan:** Ukuran kelas dan banyak kelas berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kelas berbeda pada pembahasan ukuran quotient finite.
- **Poin bahasan:** • Ukuran quotient finite; • card(G/N)=[G:N]. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** card(G/N)=[G:N].
- **Rumus & prosedur:** Gunakan Lagrange, bukan menghitung wakil sebagai unsur baru.
- **Contoh & latihan:** Z12/{0,4,8} mempunyai empat unsur.
- **Batas & asumsi:** N◁G; quotient bukan subset kanonik G.
- **Keterkaitan:** Memakai Bab 8B (Kernel proyeksi); hasil ukuran quotient finite menyiapkan Bab 8D (Quotient trivial).

</details>

<details>
<summary><strong>D. Quotient trivial</strong></summary>

**Catatan:** Menghapus seluruh grup berbeda dari menghapus identitas saja.

**Brief:**
- **Tujuan:** Pembaca mampu menangani batas ekstrem pada pembahasan quotient trivial.
- **Poin bahasan:** • Quotient trivial; • G/G dan G/{e}. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** G/G dan G/{e}.
- **Rumus & prosedur:** Bangun map eksplisit ke grup trivial dan G.
- **Contoh & latihan:** Tunjukkan G/{e} memuat satu kelas tiap unsur.
- **Batas & asumsi:** N◁G; quotient bukan subset kanonik G.
- **Keterkaitan:** Memakai Bab 8C (Ukuran quotient finite); hasil quotient trivial menyiapkan Bab 8E (Orde unsur quotient).

</details>

<details>
<summary><strong>E. Orde unsur quotient</strong></summary>

**Catatan:** Orde citra dapat turun setelah informasi dihapus.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kapan pangkat kelas identitas pada pembahasan orde unsur quotient.
- **Poin bahasan:** • Orde unsur quotient; • ord(gN) membagi ord(g) jika finite. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** ord(gN) membagi ord(g) jika finite.
- **Rumus & prosedur:** Cari k terkecil dengan g^k∈N.
- **Contoh & latihan:** Dalam Z12/⟨4⟩, kelas 2 berorde2.
- **Batas & asumsi:** N◁G; quotient bukan subset kanonik G.
- **Keterkaitan:** Memakai Bab 8D (Quotient trivial); hasil orde unsur quotient menyiapkan Bab 9 (Isomorfisme dan informasi yang dipertahankan).

</details>

</details>

<details>
<summary><strong>Bab 9: Isomorfisme dan informasi yang dipertahankan</strong></summary>

**Catatan:** Isomorfisme memerlukan peta eksplisit dua arah yang menghormati operasi.

<details>
<summary><strong>A. Definisi isomorfisme</strong></summary>

**Catatan:** Kesamaan ukuran saja bukan isomorfisme.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan struktur sama pada pembahasan definisi isomorfisme.
- **Poin bahasan:** • Definisi isomorfisme; • Bijection homomorfisme. Rujukan: R03-S06.
- **Definisi & notasi:** Bijection homomorfisme.
- **Rumus & prosedur:** Periksa operasi, injektivitas dan onto.
- **Contoh & latihan:** Z4→U(5),[k]↦2^k.
- **Batas & asumsi:** Klasifikasi abelian menyeluruh ditunda Buku 16.
- **Keterkaitan:** Memakai Bab 8 (Proyeksi alami dan ukuran quotient); hasil definisi isomorfisme menyiapkan Bab 9B (Invers suatu isomorfisme).

</details>

<details>
<summary><strong>B. Invers suatu isomorfisme</strong></summary>

**Catatan:** Inverse-function memerlukan bijektivitas, berbeda dari preimage set.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan pelestarian operasi invers pada pembahasan invers suatu isomorfisme.
- **Poin bahasan:** • Invers suatu isomorfisme; • φ⁻¹ juga homomorfisme. Rujukan: R03-S06.
- **Definisi & notasi:** φ⁻¹ juga homomorfisme.
- **Rumus & prosedur:** Tarik kembali φ(a)φ(b)=φ(ab).
- **Contoh & latihan:** Jelaskan mengapa inverse map sah sebagai peta grup.
- **Batas & asumsi:** Klasifikasi abelian menyeluruh ditunda Buku 16.
- **Keterkaitan:** Memakai Bab 9A (Definisi isomorfisme); hasil invers suatu isomorfisme menyiapkan Bab 9C (Orde unsur invariant).

</details>

<details>
<summary><strong>C. Orde unsur invariant</strong></summary>

**Catatan:** Invariant memberi penolakan tanpa mencoba semua bijeksi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan preservasi periode pada pembahasan orde unsur invariant.
- **Poin bahasan:** • Orde unsur invariant; • ordφ(g)=ord g untuk isomorfisme. Rujukan: R03-S06.
- **Definisi & notasi:** ordφ(g)=ord g untuk isomorfisme.
- **Rumus & prosedur:** Gunakan kedua arah peta.
- **Contoh & latihan:** C4 tidak isomorfik C2×C2 karena orde unsur.
- **Batas & asumsi:** Klasifikasi abelian menyeluruh ditunda Buku 16.
- **Keterkaitan:** Memakai Bab 9B (Invers suatu isomorfisme); hasil orde unsur invariant menyiapkan Bab 9D (Komutativitas invariant).

</details>

<details>
<summary><strong>D. Komutativitas invariant</strong></summary>

**Catatan:** Hukum universal berpindah lewat isomorfisme.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pemindahan hukum pada pembahasan komutativitas invariant.
- **Poin bahasan:** • Komutativitas invariant; • G abelian iff K abelian. Rujukan: R03-S06.
- **Definisi & notasi:** G abelian iff K abelian.
- **Rumus & prosedur:** Gunakan onto untuk memilih preimage dua unsur K.
- **Contoh & latihan:** S3 tidak isomorfik grup abelian orde6.
- **Batas & asumsi:** Klasifikasi abelian menyeluruh ditunda Buku 16.
- **Keterkaitan:** Memakai Bab 9C (Orde unsur invariant); hasil komutativitas invariant menyiapkan Bab 9E (Relasi isomorfik).

</details>

<details>
<summary><strong>E. Relasi isomorfik</strong></summary>

**Catatan:** Notasi ≅ berbeda dari kesamaan literal himpunan.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun operasi peta yang diperlukan pada pembahasan relasi isomorfik.
- **Poin bahasan:** • Relasi isomorfik; • Refleksif, simetris, transitif. Rujukan: R03-S06.
- **Definisi & notasi:** Refleksif, simetris, transitif.
- **Rumus & prosedur:** Gunakan identitas, invers dan komposisi.
- **Contoh & latihan:** Rangkai dua isomorfisme eksplisit.
- **Batas & asumsi:** Klasifikasi abelian menyeluruh ditunda Buku 16.
- **Keterkaitan:** Memakai Bab 9D (Komutativitas invariant); hasil relasi isomorfik menyiapkan Bab 10 (Teorema isomorfisme pertama).

</details>

</details>

<details>
<summary><strong>Bab 10: Teorema isomorfisme pertama</strong></summary>

**Catatan:** Codomain hasil teorema adalah image, bukan selalu seluruh target peta.

<details>
<summary><strong>A. Mendefinisikan map faktor</strong></summary>

**Catatan:** Rumus harus menerima kelas, bukan wakil terselubung.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan isomorfisme Z/6Z→Z6 dari proyeksi integer dan memastikan inputnya kelas, bukan wakil tunggal.
- **Poin bahasan:** • Menentukan kernel proyeksi integer; • Menetapkan domain kelas dan target image; • Membedakan infinite domain asal dari quotient finite. Rujukan: R03-S06.
- **Definisi & notasi:** Untuk φ:Z→Z6, φ(x)=[x]6 bagi semua x∈Z; kerφ=6Z dan barφ(x+6Z)=[x]6.
- **Rumus & prosedur:** Hitung kernel φ; nyatakan input x+6Z dan output [x]6; pisahkan ukuran domain asal dari jumlah kelas.
- **Contoh & latihan:** Tulis φ:Z→Z6, kerφ=6Z dan barφ:Z/6Z→Z6; periksa x=1 dan x=7 mewakili kelas sama.
- **Batas & asumsi:** Z dan Z6 memakai tambah; 6Z normal karena Z abelian; Z infinite sehingga tidak menggunakan rasio ukuran dua grup finite.
- **Keterkaitan:** Memakai B14-03A Definisi &amp; notasi tentang kernel dan B14-08A proyeksi alami. Menyiapkan B14-10B bebas wakil; arithmetic congruence tetap prasyarat Teori Bilangan.

</details>

<details>
<summary><strong>B. Bebas wakil map faktor</strong></summary>

**Catatan:** Kernel tepat mengendalikan kesamaan citra.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan nilai peta faktor pada (Z2×Z4)/(0×{0,2}) tidak berubah ketika wakil diganti.
- **Poin bahasan:** • Menghitung kernel pada produk koordinat; • Menyatakan equality kelas dengan selisih kernel; • Membuktikan konsistensi dua wakil berbeda. Rujukan: R03-S06.
- **Definisi & notasi:** Bagi semua a∈Z2,b∈Z4, φ(a,b)=(a,[b]2)∈Z2×Z2; N=kerφ={(0,0),(0,2)}, dan barφ((a,b)+N)=(a,[b]2).
- **Rumus & prosedur:** Jika u+N=v+N, maka u−v∈N; petakan selisih dan dapatkan φ(u)=φ(v). Uji eksplisit perubahan koordinat kedua sebesar2.
- **Contoh & latihan:** Bandingkan (1,1)+N dan (1,3)+N: keduanya menuju (1,1). Untuk onto, cari preimage setiap pasangan target.
- **Batas & asumsi:** Produk memakai tambah koordinat dan N normal; codomain Z2×Z2 adalah image penuh, bukan image proper. Tiap koordinat harus direduksi pada modulusnya.
- **Keterkaitan:** Memakai B14-04B syarat bebas wakil dan B14-03D Definisi &amp; notasi tentang fiber. Hasil menyiapkan uji homomorfisme faktor B14-10C; klasifikasi produk abelian tetap Buku16.

</details>

<details>
<summary><strong>C. Homomorfisme faktor</strong></summary>

**Catatan:** Well-defined dan homomorfisme adalah dua pemeriksaan berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan peta faktor sgn:S4/A4→C2 mempertahankan produk dengan menguji kelas, bukan hanya wakil.
- **Poin bahasan:** • Memakai multiplicativity tanda; • Menerjemahkan produk coset normal; • Membedakan well-defined dan pelestarian operasi. Rujukan: R03-S06.
- **Definisi & notasi:** C2 di sini ditulis multiplicative {1,−1}. Untuk semua σ∈S4, barφ(σA4)=sgn(σ); A4=ker sgn.
- **Rumus & prosedur:** Tulis barφ((σA4)(τA4))=sgn(στ)=sgnσ sgnτ; sebutkan normalitas yang menjamin produk kelas sah.
- **Contoh & latihan:** Ambil σ=(12),τ=(123). Bandingkan barφ((σA4)(τA4)) dengan barφ(σA4)barφ(τA4).
- **Batas & asumsi:** Komposisi kanan dahulu; A4 normal di S4; sign dibaca dari theorem parity, bukan didefinisikan ulang sebagai formula yang belum dibuktikan.
- **Keterkaitan:** Alat: B13-14E Rumus &amp; prosedur tanda produk dan B14-07D operasi quotient. Menyiapkan B14-10D pembuktian bijeksi ke image; representasi linear bukan topik unit.

</details>

<details>
<summary><strong>D. Bijektivitas ke image</strong></summary>

**Catatan:** Tidak boleh mengganti image dengan codomain tanpa onto.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan GL2(Q)/SL2(Q)→Q* bijektif melalui kernel determinant dan matriks preimage tiap rational nonzero.
- **Poin bahasan:** • Mengidentifikasi kernel determinant; • Membuktikan injektif pada coset; • Membangun witness surjektivitas untuk semua q nonzero. Rujukan: R03-S06.
- **Definisi & notasi:** Untuk semua A∈GL2(Q), φ(A)=det A∈Q*=Q\{0}; kerφ=SL2(Q) dan barφ(A SL2(Q))=det A.
- **Rumus & prosedur:** Untuk injektif gunakan det(B⁻¹A)=1; untuk onto, bagi setiap q∈Q* pilih diag(q,1). Jangan mengganti dua bukti itu dengan perbandingan kardinalitas.
- **Contoh & latihan:** Untuk q=3/2, diag(3/2,1) memberi preimage. Buktikan det A=det B iff B⁻¹A∈SL2(Q).
- **Batas & asumsi:** Matriks2×2 atas Q harus invertibel; SL2(Q) normal sebagai kernel. Domain dan target infinite sehingga equality ukuran finite bukan argumen bijeksi.
- **Keterkaitan:** Memakai B14-03C Rumus &amp; prosedur kernel trivial dan Buku08 multiplicativity determinant. Menyiapkan contoh matrix homomorphism B14-15B–C; teori representasi Buku31 tidak dibuka.

</details>

<details>
<summary><strong>E. Contoh codomain terlalu besar</strong></summary>

**Catatan:** Peta injektif belum berarti isomorfisme ke seluruh codomain.

**Brief:**
- **Tujuan:** Pembaca mampu menguji batas teorema pada pembahasan contoh codomain terlalu besar.
- **Poin bahasan:** • Contoh codomain terlalu besar; • φ:Z4→Z8,[x]↦[2x]. Rujukan: R03-S06.
- **Definisi & notasi:** φ:Z4→Z8,[x]↦[2x].
- **Rumus & prosedur:** Hitung kernel dan image sebenarnya.
- **Contoh & latihan:** Image {0,2,4,6}; quotient domain tetap orde4, bukan8.
- **Batas & asumsi:** φ:G→K homomorfisme; bukti lengkap map quotient diwajibkan.
- **Keterkaitan:** Memakai Bab 10D (Bijektivitas ke image); hasil contoh codomain terlalu besar menyiapkan Bab 11 (Pemfaktoran peta melalui quotient).

</details>

</details>

<details>
<summary><strong>Bab 11: Pemfaktoran peta melalui quotient</strong></summary>

**Catatan:** Informasi yang dihapus proyeksi harus juga dihapus oleh peta tujuan.

<details>
<summary><strong>A. Syarat turun ke quotient</strong></summary>

**Catatan:** Syarat containment harus mengarah ke kernel.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kapan map faktor ada pada pembahasan syarat turun ke quotient.
- **Poin bahasan:** • Syarat turun ke quotient; • N⊆kerφ. Rujukan: R03-S06.
- **Definisi & notasi:** N⊆kerφ.
- **Rumus & prosedur:** Bandingkan citra gn dan g untuk n∈N.
- **Contoh & latihan:** Z→Z4 turun melalui Z/8Z.
- **Batas & asumsi:** Tanpa terminologi teori kategori; N◁G.
- **Keterkaitan:** Memakai Bab 10 (Teorema isomorfisme pertama); hasil syarat turun ke quotient menyiapkan Bab 11B (Konstruksi faktor umum).

</details>

<details>
<summary><strong>B. Konstruksi faktor umum</strong></summary>

**Catatan:** Formula sama dapat memiliki domain berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan konsistensi peta faktor umum pada pembahasan konstruksi faktor umum.
- **Poin bahasan:** • Konstruksi faktor umum; • ψ(gN)=φ(g). Rujukan: R03-S06.
- **Definisi & notasi:** ψ(gN)=φ(g).
- **Rumus & prosedur:** Gunakan n∈N di kernel lalu operasi φ.
- **Contoh & latihan:** Z/8Z→Z4 mengirim kelas x ke kelas x.
- **Batas & asumsi:** Tanpa terminologi teori kategori; N◁G.
- **Keterkaitan:** Memakai Bab 11A (Syarat turun ke quotient); hasil konstruksi faktor umum menyiapkan Bab 11C (Keunikan pemfaktoran).

</details>

<details>
<summary><strong>C. Keunikan pemfaktoran</strong></summary>

**Catatan:** Keunikan bersumber dari onto proyeksi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan peta faktor tunggal pada pembahasan keunikan pemfaktoran.
- **Poin bahasan:** • Keunikan pemfaktoran; • ψπ=φ. Rujukan: R03-S06.
- **Definisi & notasi:** ψπ=φ.
- **Rumus & prosedur:** Setiap kelas adalah π(g), sehingga nilainya dipaksa.
- **Contoh & latihan:** Jelaskan keunikan pada tiap kelas residu.
- **Batas & asumsi:** Tanpa terminologi teori kategori; N◁G.
- **Keterkaitan:** Memakai Bab 11B (Konstruksi faktor umum); hasil keunikan pemfaktoran menyiapkan Bab 11D (Kegagalan syarat kernel).

</details>

<details>
<summary><strong>D. Kegagalan syarat kernel</strong></summary>

**Catatan:** Kontrol relasi lebih penting daripada kesamaan rumus.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan wakil bertabrakan pada pembahasan kegagalan syarat kernel.
- **Poin bahasan:** • Kegagalan syarat kernel; • N tidak terkandung kerφ. Rujukan: R03-S06.
- **Definisi & notasi:** N tidak terkandung kerφ.
- **Rumus & prosedur:** Ambil n∈N dengan citra nonidentitas.
- **Contoh & latihan:** Z→Z4 tidak turun melalui Z/6Z.
- **Batas & asumsi:** Tanpa terminologi teori kategori; N◁G.
- **Keterkaitan:** Memakai Bab 11C (Keunikan pemfaktoran); hasil kegagalan syarat kernel menyiapkan Bab 11E (Kernel faktor umum).

</details>

<details>
<summary><strong>E. Kernel faktor umum</strong></summary>

**Catatan:** Kernel tingkat kedua adalah subgroup quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung informasi tersisa pada pembahasan kernel faktor umum.
- **Poin bahasan:** • Kernel faktor umum; • kerψ=(kerφ)/N. Rujukan: R03-S06.
- **Definisi & notasi:** kerψ=(kerφ)/N.
- **Rumus & prosedur:** Kelas berada kernel iff wakil berada kerφ.
- **Contoh & latihan:** Z/8Z→Z4 mempunyai kernel {0,4}.
- **Batas & asumsi:** Tanpa terminologi teori kategori; N◁G.
- **Keterkaitan:** Memakai Bab 11D (Kegagalan syarat kernel); hasil kernel faktor umum menyiapkan Bab 12 (Korespondensi subgrup di atas kernel).

</details>

</details>

<details>
<summary><strong>Bab 12: Korespondensi subgrup di atas kernel</strong></summary>

**Catatan:** Subgrup quotient berhubungan dengan subgrup induk yang memuat N.

<details>
<summary><strong>A. Pasangan peta subgroup</strong></summary>

**Catatan:** Subgrup yang tidak memuat N tidak masuk daftar atas.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun dua arah correspondence pada pembahasan pasangan peta subgroup.
- **Poin bahasan:** • Pasangan peta subgroup; • H↦H/N dan L↦π⁻¹(L). Rujukan: R03-S06.
- **Definisi & notasi:** H↦H/N dan L↦π⁻¹(L).
- **Rumus & prosedur:** Tetapkan syarat N⊆H.
- **Contoh & latihan:** Pada Z12/N, pilih N={0,6}.
- **Batas & asumsi:** N◁G; bukan semua subgrup G otomatis memenuhi syarat.
- **Keterkaitan:** Memakai Bab 11 (Pemfaktoran peta melalui quotient); hasil pasangan peta subgroup menyiapkan Bab 12B (Dua komposisi saling membalik).

</details>

<details>
<summary><strong>B. Dua komposisi saling membalik</strong></summary>

**Catatan:** Tanpa containment, preimage membesar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan bijeksi correspondence pada pembahasan dua komposisi saling membalik.
- **Poin bahasan:** • Dua komposisi saling membalik; • π⁻¹(H/N)=H. Rujukan: R03-S06.
- **Definisi & notasi:** π⁻¹(H/N)=H.
- **Rumus & prosedur:** Gunakan containment N dalam H pada setiap inklusi.
- **Contoh & latihan:** Periksa untuk H=⟨2⟩ di Z12.
- **Batas & asumsi:** N◁G; bukan semua subgrup G otomatis memenuhi syarat.
- **Keterkaitan:** Memakai Bab 12A (Pasangan peta subgroup); hasil dua komposisi saling membalik menyiapkan Bab 12C (Inklusi terpelihara).

</details>

<details>
<summary><strong>C. Inklusi terpelihara</strong></summary>

**Catatan:** Bijection saja belum menjamin hubungan inklusi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan preservasi order pada pembahasan inklusi terpelihara.
- **Poin bahasan:** • Inklusi terpelihara; • H1⊆H2 iff H1/N⊆H2/N. Rujukan: R03-S06.
- **Definisi & notasi:** H1⊆H2 iff H1/N⊆H2/N.
- **Rumus & prosedur:** Tarik atau dorong anggota melalui π.
- **Contoh & latihan:** Susun rantai subgrup di Z12/{0,6}.
- **Batas & asumsi:** N◁G; bukan semua subgrup G otomatis memenuhi syarat.
- **Keterkaitan:** Memakai Bab 12B (Dua komposisi saling membalik); hasil inklusi terpelihara menyiapkan Bab 12D (Normalitas berkorespondensi).

</details>

<details>
<summary><strong>D. Normalitas berkorespondensi</strong></summary>

**Catatan:** Normalitas relatif terhadap induk yang benar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan melalui konjugasi kelas pada pembahasan normalitas berkorespondensi.
- **Poin bahasan:** • Normalitas berkorespondensi; • H◁G iff H/N◁G/N. Rujukan: R03-S06.
- **Definisi & notasi:** H◁G iff H/N◁G/N.
- **Rumus & prosedur:** Terjemahkan gHg⁻¹ ke quotient.
- **Contoh & latihan:** Pakai subgroup abelian sebagai verifikasi kecil.
- **Batas & asumsi:** N◁G; bukan semua subgrup G otomatis memenuhi syarat.
- **Keterkaitan:** Memakai Bab 12C (Inklusi terpelihara); hasil normalitas berkorespondensi menyiapkan Bab 12E (Indeks dalam correspondence).

</details>

<details>
<summary><strong>E. Indeks dalam correspondence</strong></summary>

**Catatan:** Ukuran subgroup quotient sendiri berbeda dari indeks ini.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan dua pencacahan koset pada pembahasan indeks dalam correspondence.
- **Poin bahasan:** • Indeks dalam correspondence; • [G:H]=[G/N:H/N]. Rujukan: R03-S06.
- **Definisi & notasi:** [G:H]=[G/N:H/N].
- **Rumus & prosedur:** Bangun bijeksi gH↦(gN)(H/N).
- **Contoh & latihan:** Pada Z24,N=⟨12⟩,H=⟨4⟩ kedua indeks4.
- **Batas & asumsi:** N◁G; bukan semua subgrup G otomatis memenuhi syarat.
- **Keterkaitan:** Memakai Bab 12D (Normalitas berkorespondensi); hasil indeks dalam correspondence menyiapkan Bab 13 (Teorema isomorfisme kedua).

</details>

</details>

<details>
<summary><strong>Bab 13: Teorema isomorfisme kedua</strong></summary>

**Catatan:** Map H ke HN/N mempunyai kernel H∩N.

<details>
<summary><strong>A. Subgroup produk HN</strong></summary>

**Catatan:** Produk set harus dibuktikan subgroup sebelum di-quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan domain quotient yang sah pada pembahasan subgroup produk hn.
- **Poin bahasan:** • Subgroup produk HN; • HN≤G. Rujukan: R03-S06.
- **Definisi & notasi:** HN≤G.
- **Rumus & prosedur:** Gunakan normalitas N dan closure hasil produk.
- **Contoh & latihan:** S3=⟨(12)⟩A3.
- **Batas & asumsi:** N◁G dan H≤G; H tidak harus normal di G.
- **Keterkaitan:** Memakai Bab 12 (Korespondensi subgrup di atas kernel); hasil subgroup produk hn menyiapkan Bab 13B (Map dari H ke HN/N).

</details>

<details>
<summary><strong>B. Map dari H ke HN/N</strong></summary>

**Catatan:** Wakil h cukup walau anggota HN berbentuk hn.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi image map terbatas pada pembahasan map dari h ke hn/n.
- **Poin bahasan:** • Map dari H ke HN/N; • h↦hN. Rujukan: R03-S06.
- **Definisi & notasi:** h↦hN.
- **Rumus & prosedur:** Setiap hnN sama dengan hN.
- **Contoh & latihan:** Tunjukkan peta ini onto HN/N.
- **Batas & asumsi:** N◁G dan H≤G; H tidak harus normal di G.
- **Keterkaitan:** Memakai Bab 13A (Subgroup produk HN); hasil map dari h ke hn/n menyiapkan Bab 13C (Kernel H∩N).

</details>

<details>
<summary><strong>C. Kernel H∩N</strong></summary>

**Catatan:** Intersection berasal dari domain map yang dibatasi.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kernel pembatasan pada pembahasan kernel h∩n.
- **Poin bahasan:** • Kernel H∩N; • hN=N iff h∈N. Rujukan: R03-S06.
- **Definisi & notasi:** hN=N iff h∈N.
- **Rumus & prosedur:** Gabungkan syarat h∈H dan h∈N.
- **Contoh & latihan:** Pada H=⟨(12)⟩,N=A3, intersection trivial.
- **Batas & asumsi:** N◁G dan H≤G; H tidak harus normal di G.
- **Keterkaitan:** Memakai Bab 13B (Map dari H ke HN/N); hasil kernel h∩n menyiapkan Bab 13D (Isomorfisme kedua eksplisit).

</details>

<details>
<summary><strong>D. Isomorfisme kedua eksplisit</strong></summary>

**Catatan:** Tidak perlu H normal untuk kesimpulan ini.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan theorem pertama pada pembahasan isomorfisme kedua eksplisit.
- **Poin bahasan:** • Isomorfisme kedua eksplisit; • H/(H∩N)≅HN/N. Rujukan: R03-S06.
- **Definisi & notasi:** H/(H∩N)≅HN/N.
- **Rumus & prosedur:** Tulis h(H∩N)↦hN dan buktikan tipe.
- **Contoh & latihan:** S3/A3 berorde2 dan diperoleh dari H.
- **Batas & asumsi:** N◁G dan H≤G; H tidak harus normal di G.
- **Keterkaitan:** Alat: B14-10D Rumus &amp; prosedur isomorfisme pertama dan B14-06B tentang HN≤G. Kernel pembatasan pada B14-13C memberi H∩N; hasil diuji pada contoh baru B14-13E. Klasifikasi grup tetap Buku16.

</details>

<details>
<summary><strong>E. Contoh aditif dengan intersection besar</strong></summary>

**Catatan:** Ukuran sama harus disertai peta, bukan pengganti bukti.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kedua sisi pada pembahasan contoh aditif dengan intersection besar.
- **Poin bahasan:** • Contoh aditif dengan intersection besar; • G=Z12,H=⟨2⟩,N=⟨3⟩. Rujukan: R03-S06.
- **Definisi & notasi:** G=Z12,H=⟨2⟩,N=⟨3⟩.
- **Rumus & prosedur:** HN=H+N dan H∩N=⟨6⟩.
- **Contoh & latihan:** Kedua quotient mempunyai orde3.
- **Batas & asumsi:** N◁G dan H≤G; H tidak harus normal di G.
- **Keterkaitan:** Memakai Bab 13D (Isomorfisme kedua eksplisit); hasil contoh aditif dengan intersection besar menyiapkan Bab 14 (Teorema isomorfisme ketiga).

</details>

</details>

<details>
<summary><strong>Bab 14: Teorema isomorfisme ketiga</strong></summary>

**Catatan:** Quotient bertingkat menghapus relasi yang sama secara dua tahap.

<details>
<summary><strong>A. Normalitas H/N</strong></summary>

**Catatan:** Rantai subgroup saja belum cukup untuk semua quotient.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa prasyarat quotient kedua pada pembahasan normalitas h/n.
- **Poin bahasan:** • Normalitas H/N; • H/N◁G/N. Rujukan: R03-S06.
- **Definisi & notasi:** H/N◁G/N.
- **Rumus & prosedur:** Gunakan correspondence normalitas.
- **Contoh & latihan:** G=Z24,N=⟨12⟩,H=⟨4⟩.
- **Batas & asumsi:** N⊆H dengan N,H normal di G; normalitas tidak transitif umum.
- **Keterkaitan:** Memakai Bab 13 (Teorema isomorfisme kedua); hasil normalitas h/n menyiapkan Bab 14B (Map quotient bertingkat).

</details>

<details>
<summary><strong>B. Map quotient bertingkat</strong></summary>

**Catatan:** Containment menjamin konsistensi dua tingkat.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan konsistensi peta quotient bertingkat pada pembahasan map quotient bertingkat.
- **Poin bahasan:** • Map quotient bertingkat; • gN↦gH. Rujukan: R03-S06.
- **Definisi & notasi:** gN↦gH.
- **Rumus & prosedur:** Gunakan N⊆H agar perubahan wakil tetap dalam H.
- **Contoh & latihan:** Kelas 1+N dan 13+N menuju kelas yang sama mod H.
- **Batas & asumsi:** N⊆H dengan N,H normal di G; normalitas tidak transitif umum.
- **Keterkaitan:** Memakai Bab 14A (Normalitas H/N); hasil map quotient bertingkat menyiapkan Bab 14C (Kernel map bertingkat).

</details>

<details>
<summary><strong>C. Kernel map bertingkat</strong></summary>

**Catatan:** Kernel terdiri atas kelas, bukan anggota H mentah.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi tahap yang dihapus pada pembahasan kernel map bertingkat.
- **Poin bahasan:** • Kernel map bertingkat; • kerψ=H/N. Rujukan: R03-S06.
- **Definisi & notasi:** kerψ=H/N.
- **Rumus & prosedur:** ψ(gN)=H iff g∈H.
- **Contoh & latihan:** Pada contoh Z24, kernel faktor berorde3.
- **Batas & asumsi:** N⊆H dengan N,H normal di G; normalitas tidak transitif umum.
- **Keterkaitan:** Memakai Bab 14B (Map quotient bertingkat); hasil kernel map bertingkat menyiapkan Bab 14D (Isomorfisme ketiga).

</details>

<details>
<summary><strong>D. Isomorfisme ketiga</strong></summary>

**Catatan:** Rumus membutuhkan map dan syarat, bukan pembagian simbol.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan dari theorem pertama pada pembahasan isomorfisme ketiga.
- **Poin bahasan:** • Isomorfisme ketiga; • (G/N)/(H/N)≅G/H. Rujukan: R03-S06.
- **Definisi & notasi:** (G/N)/(H/N)≅G/H.
- **Rumus & prosedur:** Gunakan onto map gN↦gH.
- **Contoh & latihan:** Pada contoh, ukuran 12/3=4.
- **Batas & asumsi:** N⊆H dengan N,H normal di G; normalitas tidak transitif umum.
- **Keterkaitan:** Memakai Bab 14C (Kernel map bertingkat); hasil isomorfisme ketiga menyiapkan Bab 14E (Mengaudit rantai normal yang tidak cukup).

</details>

<details>
<summary><strong>E. Mengaudit rantai normal yang tidak cukup</strong></summary>

**Catatan:** Kegagalan prasyarat tidak diperbaiki oleh notasi quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menolak diagram tidak sah pada pembahasan mengaudit rantai normal yang tidak cukup.
- **Poin bahasan:** • Mengaudit rantai normal yang tidak cukup; • N◁H◁G belum G/N terdefinisi. Rujukan: R03-S06.
- **Definisi & notasi:** N◁H◁G belum G/N terdefinisi.
- **Rumus & prosedur:** Cari apakah N normal dalam G secara langsung.
- **Contoh & latihan:** Gunakan N=⟨(12)(34)⟩,H=V4,G=A4.
- **Batas & asumsi:** N⊆H dengan N,H normal di G; normalitas tidak transitif umum.
- **Keterkaitan:** Memakai Bab 14D (Isomorfisme ketiga); hasil mengaudit rantai normal yang tidak cukup menyiapkan Bab 15 (Homomorfisme tanda dan determinan).

</details>

</details>

<details>
<summary><strong>Bab 15: Homomorfisme tanda dan determinan</strong></summary>

**Catatan:** Contoh berbeda menegaskan bahwa teorema peta tidak tergantung jenis unsur.

<details>
<summary><strong>A. Peta tanda</strong></summary>

**Catatan:** Peta onto perlu unsur bertanda negatif.

**Brief:**
- **Tujuan:** Pembaca mampu menguji kernel dan onto pada pembahasan peta tanda.
- **Poin bahasan:** • Peta tanda; • sgn:Sn→{1,−1}. Rujukan: R03-S04, R03-S06.
- **Definisi & notasi:** sgn:Sn→{1,−1}.
- **Rumus & prosedur:** Gunakan multiplicativity dan satu transposisi untuk n≥2.
- **Contoh & latihan:** Kernel An memberi Sn/An≅C2.
- **Batas & asumsi:** Determinan Buku 08 dan tanda Buku 13 prasyarat; tanpa representasi grup.
- **Keterkaitan:** Memakai Bab 14 (Teorema isomorfisme ketiga); hasil peta tanda menyiapkan Bab 15B (Determinan sebagai peta grup).

</details>

<details>
<summary><strong>B. Determinan sebagai peta grup</strong></summary>

**Catatan:** Tidak memakai matriks singular sebagai anggota domain.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun contoh image dan kernel pada pembahasan determinan sebagai peta grup.
- **Poin bahasan:** • Determinan sebagai peta grup; • det:GLn(Q)→Q*. Rujukan: R03-S04, R03-S06.
- **Definisi & notasi:** det:GLn(Q)→Q*.
- **Rumus & prosedur:** Gunakan det(AB), matriks diagonal dan det1.
- **Contoh & latihan:** Ker det=SLn(Q).
- **Batas & asumsi:** Determinan Buku 08 dan tanda Buku 13 prasyarat; tanpa representasi grup.
- **Keterkaitan:** Memakai Bab 15A (Peta tanda); hasil determinan sebagai peta grup menyiapkan Bab 15C (Onto determinan).

</details>

<details>
<summary><strong>C. Onto determinan</strong></summary>

**Catatan:** Witness onto membuat theorem pertama tepat codomain.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan image penuh pada pembahasan onto determinan.
- **Poin bahasan:** • Onto determinan; • diag(q,1,…,1). Rujukan: R03-S04, R03-S06.
- **Definisi & notasi:** diag(q,1,…,1).
- **Rumus & prosedur:** Untuk q nonzero, bangun matriks preimage.
- **Contoh & latihan:** GL2(Q)/SL2(Q)≅Q*.
- **Batas & asumsi:** Determinan Buku 08 dan tanda Buku 13 prasyarat; tanpa representasi grup.
- **Keterkaitan:** Memakai Bab 15B (Determinan sebagai peta grup); hasil onto determinan menyiapkan Bab 15D (Pembatasan determinan).

</details>

<details>
<summary><strong>D. Pembatasan determinan</strong></summary>

**Catatan:** Pembatasan domain dapat mengecilkan image.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan image pembatasan pada pembahasan pembatasan determinan.
- **Poin bahasan:** • Pembatasan determinan; • det pada subgroup tertentu. Rujukan: R03-S04, R03-S06.
- **Definisi & notasi:** det pada subgroup tertentu.
- **Rumus & prosedur:** Hitung nilai yang benar-benar tersedia.
- **Contoh & latihan:** Pada GL2(Z), image determinant hanya {1,−1}.
- **Batas & asumsi:** Determinan Buku 08 dan tanda Buku 13 prasyarat; tanpa representasi grup.
- **Keterkaitan:** Memakai Bab 15C (Onto determinan); hasil pembatasan determinan menyiapkan Bab 15E (Matriks unipotent aditif).

</details>

<details>
<summary><strong>E. Matriks unipotent aditif</strong></summary>

**Catatan:** Konstruksi ini contoh peta, bukan klasifikasi grup matriks.

**Brief:**
- **Tujuan:** Pembaca mampu membangun isomorfisme contoh pada pembahasan matriks unipotent aditif.
- **Poin bahasan:** • Matriks unipotent aditif; • t↦[1,t;0,1]. Rujukan: R03-S04, R03-S06.
- **Definisi & notasi:** t↦[1,t;0,1].
- **Rumus & prosedur:** Kalikan dua matriks untuk memperoleh parameter jumlah.
- **Contoh & latihan:** Q aditif isomorfik subgroup shear rasional.
- **Batas & asumsi:** Determinan Buku 08 dan tanda Buku 13 prasyarat; tanpa representasi grup.
- **Keterkaitan:** Memakai Bab 15D (Pembatasan determinan); hasil matriks unipotent aditif menyiapkan Bab 16 (Quotient abelian dan komutator).

</details>

</details>

<details>
<summary><strong>Bab 16: Quotient abelian dan komutator</strong></summary>

**Catatan:** Quotient menjadi abelian tepat ketika semua komutator dilenyapkan.

<details>
<summary><strong>A. Ukuran kegagalan commute</strong></summary>

**Catatan:** Komutator berada grup asal, bukan selisih matriks.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan kriteria komutator pada pembahasan ukuran kegagalan commute.
- **Poin bahasan:** • Ukuran kegagalan commute; • [a,b]=e iff ab=ba. Rujukan: R03-S05, R03-S06, R03-S09.
- **Definisi & notasi:** [a,b]=e iff ab=ba.
- **Rumus & prosedur:** Kalikan faktor pada sisi yang tepat.
- **Contoh & latihan:** Hitung komutator (12),(23) di S3.
- **Batas & asumsi:** G grup; a,b∈G arbitrary dan tidak diasumsikan commute. Konvensi [a,b]=aba⁻¹b⁻¹ tetap; tidak membahas bracket Lie.
- **Keterkaitan:** Memakai Bab 15 (Homomorfisme tanda dan determinan); hasil ukuran kegagalan commute menyiapkan Bab 16B (Subgroup komutator).

</details>

<details>
<summary><strong>B. Subgroup komutator</strong></summary>

**Catatan:** Tidak mengasumsikan satu komutator mewakili semua anggota subgroup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan perlunya pembangkitan pada pembahasan subgroup komutator.
- **Poin bahasan:** • Subgroup komutator; • [G,G]=⟨[a,b]:a,b∈G⟩. Rujukan: R03-S05, R03-S06, R03-S09.
- **Definisi & notasi:** [G,G]=⟨[a,b]:a,b∈G⟩.
- **Rumus & prosedur:** Bedakan set komutator dan subgroup yang dibangkitkannya.
- **Contoh & latihan:** Dalam grup abelian semua komutator identitas.
- **Batas & asumsi:** G grup dan [G,G] berarti subgroup yang dibangkitkan seluruh komutator, bukan set komutator tunggal; produk kata selalu finite.
- **Keterkaitan:** Memakai Bab 16A (Ukuran kegagalan commute); hasil subgroup komutator menyiapkan Bab 16C (Normalitas subgroup komutator).

</details>

<details>
<summary><strong>C. Normalitas subgroup komutator</strong></summary>

**Catatan:** Normalitas menghasilkan quotient yang sah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan invariansi pembangkit pada pembahasan normalitas subgroup komutator.
- **Poin bahasan:** • Normalitas subgroup komutator; • g[a,b]g⁻¹=[gag⁻¹,gbg⁻¹]. Rujukan: R03-S05, R03-S06, R03-S09.
- **Definisi & notasi:** g[a,b]g⁻¹=[gag⁻¹,gbg⁻¹].
- **Rumus & prosedur:** Konjugasi membawa komutator ke komutator.
- **Contoh & latihan:** Gunakan formula tanpa tabel enumerasi.
- **Batas & asumsi:** Untuk semua g,a,b∈G, konjugasi g[a,b]g⁻¹ adalah komutator. Gunakan invariansi semua generator untuk normalitas [G,G] di G.
- **Keterkaitan:** Memakai Bab 16B (Subgroup komutator); hasil normalitas subgroup komutator menyiapkan Bab 16D (Quotient abelian iff komutator masuk N).

</details>

<details>
<summary><strong>D. Quotient abelian iff komutator masuk N</strong></summary>

**Catatan:** Syarat membahas seluruh komutator, bukan satu pasangan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kriteria quotient abelian melalui komutator pada pembahasan quotient abelian iff komutator masuk n.
- **Poin bahasan:** • Quotient abelian iff komutator masuk N; • [G,G]⊆N. Rujukan: R03-S05, R03-S06, R03-S09.
- **Definisi & notasi:** [G,G]⊆N.
- **Rumus & prosedur:** Terjemahkan kesamaan aNbN=bNaN.
- **Contoh & latihan:** Untuk S3, quotient oleh A3 abelian.
- **Batas & asumsi:** G grup dan N◁G, sehingga G/N sah sebagai grup. [G,G] subgroup dibangkitkan seluruh [a,b]=aba⁻¹b⁻¹ untuk a,b∈G; tidak perlu G finite.
- **Keterkaitan:** Memakai Bab 16C (Normalitas subgroup komutator); hasil quotient abelian iff komutator masuk n menyiapkan Bab 16E (Faktor peta ke grup abelian).

</details>

<details>
<summary><strong>E. Faktor peta ke grup abelian</strong></summary>

**Catatan:** Tidak mengembangkan teori kategori atau derived length.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan pemfaktoran abelian pada pembahasan faktor peta ke grup abelian.
- **Poin bahasan:** • Faktor peta ke grup abelian; • [G,G]⊆kerφ. Rujukan: R03-S05, R03-S06, R03-S09.
- **Definisi & notasi:** [G,G]⊆kerφ.
- **Rumus & prosedur:** Petakan komutator dan gunakan bab pemfaktoran.
- **Contoh & latihan:** Tunjukkan setiap peta S3 ke grup abelian mematikan 3-siklus.
- **Batas & asumsi:** φ:G→K homomorfisme dengan K abelian; karena [G,G]◁G dan [G,G]⊆kerφ, peta turun ke quotient. Bukan asumsi G sendiri abelian.
- **Keterkaitan:** Memakai Bab 16D (Quotient abelian iff komutator masuk N); hasil faktor peta ke grup abelian menyiapkan Bab 17 (Menentukan kesalahan peta dan quotient).

</details>

</details>

<details>
<summary><strong>Bab 17: Menentukan kesalahan peta dan quotient</strong></summary>

**Catatan:** Evaluasi menuntut diagnosis syarat yang gagal sebelum menjalankan teorema.

<details>
<summary><strong>A. Rumus fungsi yang ambigu</strong></summary>

**Catatan:** Kegagalan terjadi sebelum uji homomorfisme.

**Brief:**
- **Tujuan:** Pembaca mampu mengaudit well-definedness pada pembahasan rumus fungsi yang ambigu.
- **Poin bahasan:** • Rumus fungsi yang ambigu; • Wakil kelas menentukan output berbeda. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Wakil kelas menentukan output berbeda.
- **Rumus & prosedur:** Uji dua wakil dari input sama.
- **Contoh & latihan:** Z6→Z4,[x]↦[x] gagal pada 0 dan6.
- **Batas & asumsi:** Tidak mengklaim semua relasi ekuivalensi kompatibel dengan operasi.
- **Keterkaitan:** Memakai Bab 16 (Quotient abelian dan komutator); hasil rumus fungsi yang ambigu menyiapkan Bab 17B (Kernel dan codomain tertukar).

</details>

<details>
<summary><strong>B. Kernel dan codomain tertukar</strong></summary>

**Catatan:** Angka kernel bukan kelas di codomain.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan salah tipe ketika kernel φ:Z→{1,−1} ditempatkan di codomain dan memperbaikinya menjadi 2Z⊆Z.
- **Poin bahasan:** • Mencatat domain tiap himpunan; • Menghitung kernel infinite; • Membedakan kernel dan image dua unsur. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Untuk semua k∈Z, φ(k)=(−1)^k dengan domain aditif Z dan target perkalian {1,−1}; kerφ=2Z⊆Z dan imφ={1,−1}.
- **Rumus & prosedur:** Tulis domain tiap persamaan dan set.
- **Contoh & latihan:** Koreksi klaim kerφ={1}: nilai1 adalah identitas target, sedangkan kernel terdiri atas semua integer genap.
- **Batas & asumsi:** Notasi inverse-image tidak mengasumsikan φ bijektif; unsur kernel adalah integer genap, bukan tanda positif.
- **Keterkaitan:** Memakai B14-03A Definisi &amp; notasi dan B14-02E arah image/preimage. Menguji ketepatan tipe sebelum B14-17E memilih theorem; tidak mengulang map residu pada definisi kernel.

</details>

<details>
<summary><strong>C. Normalitas image tanpa onto</strong></summary>

**Catatan:** Normalitas bergantung induk, bukan hanya peta.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun counterexample pada pembahasan normalitas image tanpa onto.
- **Poin bahasan:** • Normalitas image tanpa onto; • φ(N) normal hanya dalam image secara umum. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** φ(N) normal hanya dalam image secara umum.
- **Rumus & prosedur:** Embed C2 sebagai subgroup transposisi di S3.
- **Contoh & latihan:** Domain C2 normal dalam dirinya, image tidak normal S3.
- **Batas & asumsi:** Tidak mengklaim semua relasi ekuivalensi kompatibel dengan operasi.
- **Keterkaitan:** Memakai Bab 17B (Kernel dan codomain tertukar); hasil normalitas image tanpa onto menyiapkan Bab 17D (Isomorfisme tanpa peta).

</details>

<details>
<summary><strong>D. Isomorfisme tanpa peta</strong></summary>

**Catatan:** Invariant penolak lebih cepat daripada daftar semua peta.

**Brief:**
- **Tujuan:** Pembaca mampu menguji klaim ≅ melalui invariant pada pembahasan isomorfisme tanpa peta.
- **Poin bahasan:** • Isomorfisme tanpa peta; • Ukuran sama belum cukup. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Ukuran sama belum cukup.
- **Rumus & prosedur:** Bandingkan orde unsur sebelum mencari bijeksi.
- **Contoh & latihan:** C4 dan C2×C2 tidak isomorfik.
- **Batas & asumsi:** Tidak mengklaim semua relasi ekuivalensi kompatibel dengan operasi.
- **Keterkaitan:** Memakai Bab 17C (Normalitas image tanpa onto); hasil isomorfisme tanpa peta menyiapkan Bab 17E (Pilihan teorema isomorfisme).

</details>

<details>
<summary><strong>E. Pilihan teorema isomorfisme</strong></summary>

**Catatan:** Nama theorem tidak menggantikan konstruksi map.

**Brief:**
- **Tujuan:** Pembaca mampu memilih theorem sesuai data pada pembahasan pilihan teorema isomorfisme.
- **Poin bahasan:** • Pilihan teorema isomorfisme; • Kernel, intersection, rantai normal. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Kernel, intersection, rantai normal.
- **Rumus & prosedur:** Nyatakan map dan kernel sebelum memilih label theorem.
- **Contoh & latihan:** Untuk Z24,N=⟨12⟩,H=⟨4⟩ pilih quotient bertingkat.
- **Batas & asumsi:** Tidak mengklaim semua relasi ekuivalensi kompatibel dengan operasi.
- **Keterkaitan:** Memakai Bab 17D (Isomorfisme tanpa peta); hasil pilihan teorema isomorfisme menyiapkan Bab 18 (Sertifikat homomorfisme hingga yang lengkap).

</details>

</details>

<details>
<summary><strong>Bab 18: Sertifikat homomorfisme hingga yang lengkap</strong></summary>

**Catatan:** Rangkaian bukti akhir menghubungkan fungsi, kernel, normalitas dan quotient.

<details>
<summary><strong>A. Map penggandaan pada Z12</strong></summary>

**Catatan:** Perkalian parameter tetap adalah operasi aditif peta.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kernel dan image bersama pada pembahasan map penggandaan pada z12.
- **Poin bahasan:** • Map penggandaan pada Z12; • φ([x])=[2x]. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** φ([x])=[2x].
- **Rumus & prosedur:** Uji bebas wakil, homomorfisme lalu hitung solusi 2x=0.
- **Contoh & latihan:** Kernel {0,6}, image {0,2,4,6,8,10}.
- **Batas & asumsi:** Pemeriksaan contoh hingga bukan bukti semua grup atau audit independen.
- **Keterkaitan:** Memakai Bab 17 (Menentukan kesalahan peta dan quotient); hasil map penggandaan pada z12 menyiapkan Bab 18B (Isomorfisme faktor penggandaan).

</details>

<details>
<summary><strong>B. Isomorfisme faktor penggandaan</strong></summary>

**Catatan:** Bijection harus mengikuti quotient yang dihitung.

**Brief:**
- **Tujuan:** Pembaca mampu membangun bijeksi eksplisit pada pembahasan isomorfisme faktor penggandaan.
- **Poin bahasan:** • Isomorfisme faktor penggandaan; • Z12/{0,6}≅imφ. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Z12/{0,6}≅imφ.
- **Rumus & prosedur:** Petakan kelas x ke kelas 2x dan periksa dua wakil.
- **Contoh & latihan:** Kedua sisi berorde6.
- **Batas & asumsi:** Pemeriksaan contoh hingga bukan bukti semua grup atau audit independen.
- **Keterkaitan:** Memakai Bab 18A (Map penggandaan pada Z12); hasil isomorfisme faktor penggandaan menyiapkan Bab 18C (Subgrup image dan preimage).

</details>

<details>
<summary><strong>C. Subgrup image dan preimage</strong></summary>

**Catatan:** Pilihan codomain image memperjelas syarat onto.

**Brief:**
- **Tujuan:** Pembaca mampu memindahkan satu subgroup konkret pada pembahasan subgrup image dan preimage.
- **Poin bahasan:** • Subgrup image dan preimage; • Hasil correspondence pada map onto image. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Hasil correspondence pada map onto image.
- **Rumus & prosedur:** Cari preimage {0,4,8} dalam image genap Z12.
- **Contoh & latihan:** Preimage adalah {0,2,4,6,8,10}.
- **Batas & asumsi:** Pemeriksaan contoh hingga bukan bukti semua grup atau audit independen.
- **Keterkaitan:** Memakai Bab 18B (Isomorfisme faktor penggandaan); hasil subgrup image dan preimage menyiapkan Bab 18D (Pangkat dalam quotient penggandaan).

</details>

<details>
<summary><strong>D. Pangkat dalam quotient penggandaan</strong></summary>

**Catatan:** Isomorfisme memberi rute cek yang independen dari daftar koset.

**Brief:**
- **Tujuan:** Pembaca mampu menguji kompatibilitas invariant pada pembahasan pangkat dalam quotient penggandaan.
- **Poin bahasan:** • Pangkat dalam quotient penggandaan; • Orde kelas dibaca dari image. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Orde kelas dibaca dari image.
- **Rumus & prosedur:** Bandingkan ord(x+kerφ) dengan ord(2x).
- **Contoh & latihan:** Kelas 1 berorde6 dan kelas2 berorde3.
- **Batas & asumsi:** Pemeriksaan contoh hingga bukan bukti semua grup atau audit independen.
- **Keterkaitan:** Memakai Bab 18C (Subgrup image dan preimage); hasil pangkat dalam quotient penggandaan menyiapkan Bab 18E (Rangkaian solusi tanpa lompatan).

</details>

<details>
<summary><strong>E. Rangkaian solusi tanpa lompatan</strong></summary>

**Catatan:** Kebenaran hasil numerik tidak membenarkan langkah bertipe salah.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun bukti dapat dilacak pada pembahasan rangkaian solusi tanpa lompatan.
- **Poin bahasan:** • Rangkaian solusi tanpa lompatan; • Fungsi→image→kernel→quotient→isomorfisme. Rujukan: R03-S05, R03-S06.
- **Definisi & notasi:** Fungsi→image→kernel→quotient→isomorfisme.
- **Rumus & prosedur:** Catat syarat setiap map dan tunjukkan kapan onto dipakai.
- **Contoh & latihan:** Tulis solusi map penggandaan Z12 dengan peta faktor penuh.
- **Batas & asumsi:** Pemeriksaan contoh hingga bukan bukti semua grup atau audit independen.
- **Keterkaitan:** Memakai Bab 18D (Pangkat dalam quotient penggandaan); hasil rangkaian solusi tanpa lompatan menyiapkan Buku 15.

</details>

</details>
