# Mandat audit dua lensa — Buku25–27

## 1. Checkout, scope dan batas kewenangan

Gunakan repository `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`, branch `arena/b05be8bf-panduan-kerja-arena-agent`, dan commit penyerahan pembangunan25–27 yang dirujuk Executor di chat. Baseline sebelum pembangunan adalah `0cf15a5e7b5f5db8d15fc98b7b12ea681b924940`; jangan keliru mengaudit baseline sebagai hasil baru.

Audit seluruh57 Bab/299 Brief: Buku25=94, Buku26=101, Buku27=104. Ketiga target di `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/05. Modul, Komutatif & Geometri Aljabar/Blueprint Buku {25,26,27}.md`. Operator secara eksplisit meminta ketiganya sekarang. Ini bukan penutupan audit23–24; tidak mengubah status temuan lama tanpa pemeriksaan.

Baca `WORKSPACE_EXECUTOR/README_STATUS_R05_25_27.md` §1–5. Semua berkas pendukung lain ada di direktori mandat ini. Jangan mengubah target atau workspace Executor dalam audit. Tulis laporan hanya di workspace Auditor yang ditetapkan panduan; reproduksi yang membangun ulang gunakan checkout terpisah. PR17 tidak boleh di-merge/ditutup.

## 2. Lensa kebenaran, bukti dan pedagogi

Periksa seluruh tujuh label setiap Brief, Catatan, peran, variasi18–24Bab/5–7Subbab, kecukupan proof dan level S1 GLOBAL. Bedakan definisi, theorem berproof, preview, bekal diterima eksplisit dan contoh. Jangan menilai299 Brief dari31 unit critical review atau148 fixtures.

Prioritas Buku25: transitive witness02C; well-defined03B/C; universal04B/C; ideal saturation06D dan prime correspondence07; maximal lokal08D/residue09B; typed module fractions10; kernel/image11; Noetherian existence13; topology/continuity16; local-global17. Periksa bahwa theorem existence, radical converse, finite subcover dan deteksi yang dibuktikan memakai Noetherian, bukan general Zorn tersembunyi. Nilai apakah pembatasan scope disampaikan cukup jelas tanpa menjadikannya klaim general theorem salah.

Prioritas Buku26: tensor quotient04 dan right exact05; homotopy08; choice arbitrary lift09C; comparison10; Tor/Ext independence dan arah panah11/13; kernel versus cokernel12/14; connecting proof15; free terms16; horseshoe17; universal vanishing criteria18. Periksa apakah AC diterima sebagai latar eksplisit cukup untuk scope, bukan dihapus dari pembacaan. Jangan menyalin panah Ext keliru dari snapshot Stacks. Minta proof-lift/homotopy, bukan gcd grid sebagai dasar invariansi. Higher vanishing integer tidak boleh digeneralisasi ke dual numbers.

Prioritas Buku27: ideal vanishing versus defining quotient03/08; Zariski lemma05 dengan finite integral/determinant trick; maximal via ACC06A; weak→strong07; irreducible/domain09; components10; duality12; parabola14; cusp15; tangent/cotangent16; local regularity17; regular map pada opens dan birational18. Periksa hypothesis algebraically closed, finite variables, characteristic dan reduced/prime ideal. Jalur lokal Nullstellensatz tidak memakai Chevalley; audit seluruh langkahnya. Morphism polynomial global Bab11 tidak boleh diam-diam dijadikan klaim semua inverse pada open polynomial global; perluasan regular fractions pada18 dinyatakan eksplisit.

Baca `penutupan_celah_bukti_r05_25_27.md` §1–6 dan `sumber_pembangunan_r05_25_27.json`. Satu karya Stacks bukan triangulasi teori independen; M2 hanya pembanding historis, tidak dijalankan. Transparansi batas sumber bukan pengesahan kecukupan isi. Catat sumber tambahan yang memang diperlukan bila ada celah material.

## 3. Lensa overlap dan ownership

Bandingkan intra/antar-Bab, tiga buku baru, Buku23–24 yang telah dibangun, serta buku pemilik materi. Pisahkan penggunaan bekal, pembuktian subcase untuk menutup prasyarat, dan pembangunan ulang textbook lain.

Buku23 owns modul/free/presentasi;24 Noetherian/Hilbert/primary decomposition;25 localization/Spec;26 exact/Tor/Ext homologi modul;27 algebraic sets/kurva/cincin koordinat. Matriks/vektor Buku08/09, dasar ring quotient Buku18, teori fractions lebih luas Buku19, Gröbner38, kriptografi kurva36, homology spaces Topologi dan geometri bilangan Teori Bilangan tidak diambil alih. Buku19–22 belum dibangun; klaim bekal dari sana harus dibatasi atau langkah yang dipakai disediakan, bukan diasumsikan targetnya telah berisi proof.

Periksa khusus B25-11E→B26-19E; primary witness B24-19E→B25-12E; data ker/coker B26-07F→12F/19A; parabola evaluasi→kernel→iso; cusp bijective/noniso→tangent→local inverse→birational. Contoh berulang harus mengganti tugas dan merujuk, bukan menyalin proof panjang. Nilai variasi Poin/Tujuan secara terpisah dari substansi; tidak ada klaim pembuka seragam telah divariasikan.

Keterkaitan memakai Alat/Pemakai/Orientasi/Catatan. Source links disimpan pada spec untuk provenance normalisasi. Audit apakah rujukan maju yang dipisah Orientasi benar-benar hanya preview, bukan proof prerequisite tersembunyi. Graf595 edge hanya konsistensi deklaratif; jangan dianggap audit semantik dependency lengkap.

## 4. Reproduksi, hash dan batas hasil lokal

Dari workspace Executor jalankan `python3 bangun_r05_25_27.py validate` dan `python3 uji_pembangunan_r05_25_27.py`. Uji terakhir membangun ulang9file; gunakan checkout audit terpisah bila workspace harus read-only. `baseline_pembangunan_r05_25_27.json` harus mempertahankan skeleton/hash sebelum build dan700 Blueprint luar scope termasuk23–24 serta37 alat lama.

`hasil_pembangunan_r05_25_27.json`:148 fixture subset,16 mutant ditolak,9file idempotent,595 klaim pemakai, nol missing backlink/forward Alat.128fixtures adalah counts cyclic64pairs; finite localization dienumerasi hanya contoh Z6. `registry_contoh_r05_25_27.json` menjelaskan coverage; tidak semua299 contoh atau general proof otomatis diuji. Anchor hypothesis adalah regresi teks, bukan theorem prover. Export salinan spec, bukan jalur independen. Pembacaan nesting/label target menguji sintaks/nilai saja. PASS lokal tidak menutup audit.

Jangan menjalankan validator riset/builder23–24 lama sebagai gate target baru atau mengedit baseline lama agar ia lulus. Fase historis memang melindungi25–27 sebagai kerangka saat itu. Riwayat laporan, sumber dan hash lama harus tetap provenance, bukan diganti status baca baru.

## 5. Laporan dan gerbang berikutnya

Temuan wajib memuat severity, lensa, lokasi/ID Brief, alasan, dampak dan perbaikan yang dapat diperiksa. Pisahkan matematika salah, proof tidak cukup, prasyarat terbuka, scope/level, sumber, overlap dan kosmetik. Cantumkan commit aktual yang diperiksa serta cakupan audit; jangan menyimpulkan seluruh299 dari subset fixture atau review Executor.

Nyatakan keputusan kelayakan tiga buku dan syarat penutupan secara eksplisit. Jangan menulis seolah mandate pembangunan otomatis meluluskan audit23–24, R02/R03 atau Rumpun05 keseluruhan. Executor berhenti setelah target25–27 yang diminta dan menunggu hasil Auditor/Operator sebelum pekerjaan berikutnya.
