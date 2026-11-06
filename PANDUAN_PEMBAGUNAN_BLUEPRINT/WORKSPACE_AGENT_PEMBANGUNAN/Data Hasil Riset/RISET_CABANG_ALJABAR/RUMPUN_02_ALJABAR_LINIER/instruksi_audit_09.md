# Instruksi audit independen Buku 09

Status Executor: dibangun, lulus gerbang lokal; bukan pengesahan Auditor. Jangan menganggap laporan uji sebagai audit bukti lengkap.

## Objek audit

Target `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 09.md`; authoring, brief/spec/export, ledger sumber, catatan riset, fixture dan hasil uji berakhiran `_09` pada folder ini. Jalankan reproduksi dari README_STATUS_R02 dengan Python tanpa `-O`. Jangan menulis langsung ke target; perbaiki field/spec sumber lalu jalankan pipeline.

## Gerbang struktur dan regresi

- Judul dan catatan batas sama dengan stub baseline `a7ce3bf`; metadata tidak ditampilkan sebagai bab tambahan.
- Setiap Sub Bab memiliki tepat satu Brief, tujuh label berurutan, Catatan bermakna dan jejak sumber. Jumlah Bab/Sub Bab memenuhi variasi yang ditentukan.
- Cocokkan target dengan render spec dan ekspor-balik berseed. Parser hanya untuk format kanonik dengan metadata seed, bukan parser Markdown bebas.
- Pastikan Buku 07–08 dan stub 10–11 sama dengan baseline sebelum Buku 09. Validator Buku 08 harus menguji spec aktif Buku 09 atau stub bila spec belum ada, bukan menolak pembangunan sah selamanya.

## Prioritas substantif

1. Medan harus sama di seluruh klaim, khususnya ℂ atas ℝ versus ℂ; konjugasi hanya real-linear. Hindari membawa analisis kompleks ke buku ini.
2. Span aljabar hanya kombinasi berhingga. Daftar kosong bebas dan basis ruang nol, sedangkan daftar berisi nol dependen.
3. Bukti pertukaran membagi hanya koefisien tak nol. Dimensi didefinisikan setelah panjang basis terbukti sama. Perluasan basis dan klasifikasi utama dibatasi hingga.
4. Rumus dimensi jumlah memerlukan basis irisan diperluas dan kebebasan daftar gabungan. Irisan sepasang nol tidak cukup bagi tiga jumlah langsung.
5. Kernel di domain, image di kodomain; serat adalah kosong atau translasi kernel. Kolom pivot untuk basis image harus berasal dari matriks asli.
6. Bukti rank–nullity harus membuktikan citra vektor tambahan bebas dan spanning. Injektif iff onto membutuhkan dimensi sama hingga; contoh ℝ[t] menolak perluasan tanpa syarat.
7. Cek arah M_C←B, P_C←B, S⁻¹MR dan P⁻¹MP lewat rekonstruksi. Basis perantara komposisi harus sama atau diberi transisi.
8. Invers bijektif linear harus dibuktikan linear. Kesamaan dimensi dua ruang berarti ada isomorfisme, bukan kesamaan literal; satu kandidat gagal tidak menolak keberadaan semua kandidat.
9. Operasi quotient dan peta turun wajib well-defined. First isomorphism memiliki kodomain im T; jangan menyalin salah label coset Cornell.
10. Basis dual adalah pembaca koefisien. Annihilator berisi fungsional, bukan vektor; bukti dimensinya lokal karena Oxford hanya memuat placeholder bukti. Dual ganda alami hanya dijamin onto di dimensi hingga.
11. Inner product positif definit real, normalisasi nonnol, Gram–Schmidt menjaga span prefiks. Residu nol dari input dependen dilarang dibagi normanya.
12. Proyeksi aljabar idempoten tidak selalu ortogonal. Dekomposisi V=U⊕U⊥ dibatasi real hingga; ortogonalitas berubah jika inner product berubah. Tidak mengambil least squares, SVD atau teori spektral Buku 11.

## Cakupan angka dan sumber

Fixture Buku 09 hanya contoh terpilih: periksa `lokasi` dan `numeric_ref`, lalu cocokkan manual dengan prosa. Beberapa lokasi berbagi satu fixture; ini tidak membuktikan semua klaim dalam lokasi itu. Harapan literal independen dari fungsi evaluasi. Grid uji rank memakai minor 2×2 sebagai rute pembanding, bukan sekadar menjalankan row reduction dua kali.

Periksa `bagian_dibaca` ledger sebelum mengatribusikan bukti. Chunk gagal Wadsley/Washington tidak dibaca, Axler PDF hanya frontmatter, Oxford bukan sumber teks bukti. Catatan riset membedakan pengembangan lokal. Rujukan yang belum dibaca bukan otomatis salah, tetapi tidak boleh dijadikan bukti verifikasi penuh.

Pratinjau Logseq/EPUB dan audit independen belum dilakukan. Jika menemukan masalah, ganti authoring dengan pernyataan benar, pertahankan format, bangun ulang lalu uji regresi; jangan menambahkan tanggal perbaikan atau label revisi pada Blueprint. PR tetap tidak digabungkan tanpa instruksi pengguna.
