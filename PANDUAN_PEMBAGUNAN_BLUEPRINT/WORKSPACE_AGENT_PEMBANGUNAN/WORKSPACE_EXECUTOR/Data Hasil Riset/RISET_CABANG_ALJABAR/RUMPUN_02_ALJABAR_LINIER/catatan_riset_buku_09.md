# Riset terarah Buku 09

## Metode dan status pembacaan

Riset internet dilakukan khusus untuk pembangunan buku ini. Ledger `sumber_riset.json` menyimpan URL, bagian yang benar-benar dibaca, ambilan dan peringatan R02-S16–S25. Sumber lama tidak dihapus. Bukti dan soal lokal merupakan karya authoring Executor, bukan salinan soal sumber. Field `research_use` pada setiap Sub Bab membedakan konsep rujukan dari pengembangan lokal.

| Sumber | Bagian berhasil dibaca | Pemakaian dan pembatas |
|---|---|---|
| S16 Wadsley | chunk 0,1,3,4/14 | Aksioma, span, LI, basis, direct sum, maps, representasi. Chunk 2,5,6,7 gagal; rank–nullity/change basis/duality di bagian lain tidak diklaim dibaca. Inner product jauh di luar batas 30 halaman parser. |
| S17 Cornell Collins | chunk 0/2 | Quotient dimension, well-defined map, first isomorphism. Koreksi label coset menjadi v+ker T dan v+U. |
| S18 Northwestern Cañez | chunk 0/2 | Basis dual, bidual, transpose. Tidak mengambil identifikasi inner product kompleks sebagai linear; klaim real harus hingga untuk onto. |
| S19 Oxford | chunk 0/1 penuh | Pernyataan annihilator/dimensi dan bidual. Bagian “Proof.” kosong: bukti tidak disediakan sumber; bukti finite-dimensional dibuat lokal. |
| S20 ILA coordinates | chunk 0/2 | Ekspansi unik/koordinat. Rumus dua basis diturunkan lokal dari diagram. |
| S21 ILA rank theorem | chunk 0/2 | Bukti matriks melalui jumlah pivot dan variabel bebas. Bukti abstrak melalui basis kernel disusun lokal. |
| S22 ILA orthogonal sets | chunk 0,1/3 | Proyeksi, Gram–Schmidt, span prefiks dan syarat nonnol. |
| S23 ILA dot product | chunk 0/2 | Dot real, norma dan normalisasi. Inner product berbobot/Cauchy–Schwarz dikembangkan lokal. |
| S24 Axler PDF | chunk 0/8 | Frontmatter/daftar isi saja; tidak dijadikan sumber substantif Bab/Sub Bab. |
| S25 Washington Wang | chunk 0,3,5/13 | Medan, sum/direct sum, independensi dan awal basis; chunk 2,4 gagal. Typo LI/LD, syarat LI dan indeks penyebut tidak diikuti. |

Upaya ke halaman VS dan LT `linear.ups.edu` gagal dan tidak menjadi rujukan. Gagal membuka bagian sumber bukan bukti bahwa isinya telah diverifikasi. Tidak perlu memperluas riset ke analisis kompleks atau teori spektral pada putaran ini.

## Keputusan authoring yang diterapkan

- Urutan konkret-ke-abstrak: aksioma → subruang/span/LI → basis/dimensi → koordinat/jumlah → peta/kernel/image → representasi/isomorfisme.
- Lemma pertukaran harus menjelaskan koefisien tak nol yang boleh dibagi; ukuran basis tidak diasumsikan sebelum buktinya.
- Rank–nullity abstrak dibuktikan dengan perluasan basis kernel, bukan hanya menyalin hitungan pivot. Syarat hingga dinyatakan; contoh p↦tp pada ℝ[t] menolak injektif⇔onto tanpa hipotesis.
- Perubahan basis berasal dari persamaan koordinat: R membawa input baru ke lama dan S membawa output baru ke lama; hasilnya S⁻¹MR. Konjugasi hanya kasus operator dengan basis sama pada dua sisi.
- Quotient dan dual merupakan pengayaan. Semua operasi quotient memerlukan pemeriksaan well-defined. First isomorphism menuju image, bukan otomatis seluruh kodomain.
- Basis dual membaca koefisien; annihilator beranggotakan fungsional. Tidak disamakan literal dengan komplemen ortogonal beranggotakan vektor. V→V** alami, sedangkan identifikasi V→V* memerlukan pilihan tambahan.
- Hasil kali dalam dibatasi real hingga untuk dekomposisi/proyeksi umum. Gram–Schmidt dari daftar bebas memberi residu nonnol; input dependen wajib menolak normalisasi residu nol.
- Contoh polinomial memakai koefisien, evaluasi dan basis bergeser tanpa turunan atau integral. Buku 11 tetap pemilik eigen, diagonalisasi dan bentuk kanonik. Buku 10 tetap memuat analisis kompleks/Möbius sesuai batas aslinya, bukan dipangkas karena Buku 09 memakai ℂ secara elementer.
- Tidak membangun least squares, SVD, algoritme numerik produksi atau teori ruang topologis.

## Artefak dan batas verifikasi

`field_brief_buku_09.txt` adalah authoring; builder menghasilkan brief/spec. Hanya `blueprint_tools run` menulis target. Metadata cakupan/level/prasyarat dan jejak sumber tidak ditampilkan sebagai isi tambahan Blueprint.

`angka_buku_09.py` menyimpan harapan literal contoh terpilih, sedangkan `uji_buku_09.py` menghitungnya kembali dengan Fraction dan menguji identitas pada grid deterministik. Hanya Sub Bab dengan lokasi fixture eksplisit diberi `numeric_ref`. Cakupan tersebut bukan pemeriksaan semua digit, semua contoh, atau seluruh pembuktian dalam naskah. Hasil aktual di `hasil_validasi_09.json`; audit substantif independen dan preview Logseq/EPUB masih menunggu.
