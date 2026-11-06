# Penugasan Auditor — dua lensa, seluruh Brief Rumpun 03 Aljabar

## 1. Mandat, peran dan snapshot

Perintah Operator: audit semua Brief Rumpun 03 Cabang Matematika Aljabar dengan dua lensa: (1) kebenaran materi/pembahasan; (2) tumpang tindih dan pembahasan berulang.

MODE AUDIT SAJA. Auditor memeriksa dan melaporkan; tidak memperbaiki produk. Instruksi ini mengkhususkan mandat sebelumnya pada dua lensa tersebut, bukan menambah audit mutu internet, penulisan naskah, atau pembangunan rumpun lain.

Repository: `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`.
Branch hasil Executor: `arena/b05be8bf-panduan-kerja-arena-agent`.
Snapshot produk yang diperiksa: commit `4766478dc8d22bfc9592434a705af95c57d1270f`.

Auditor tetap bekerja pada branch sesi miliknya, tidak berpindah/menyamakan branch dengan Executor. Verifikasi ketersediaan snapshot; bila checkout berbeda, baca blob snapshot dengan `git show <commit>:<path>` atau mekanisme read-only. Jangan reset, checkout atau menimpa produk demi menyamakan snapshot. Catat perbedaan konten bila ada, bukan menjadikan perbedaan nama branch sebagai temuan.

## 2. Target dan kelengkapan cakupan

Audit seluruh isi Brief, bukan hanya judul, sampel, atau hasil validator:

1. `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/03. Teori Grup/Blueprint Buku 12.md`
2. `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/03. Teori Grup/Blueprint Buku 13.md`
3. `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/03. Teori Grup/Blueprint Buku 14.md`
4. `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/03. Teori Grup/Blueprint Buku 15.md`
5. `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/03. Teori Grup/Blueprint Buku 16.md`

Baseline inventaris Executor: Buku 12/14/15 masing-masing 18 Bab dan 91 Brief; Buku 13/16 masing-masing 19 Bab dan 96 Brief. Total Bab = 18+19+18+18+19 = 92. Total Brief = 91+96+91+91+96 = 465. Hitung ulang pada snapshot, jangan menganggap angka Executor sebagai hasil audit. Tidak ada pembulatan.

Periksa semua label di setiap Brief beserta Catatan Bab/Subbab yang menentukan interpretasinya. Baca berurutan hingga akhir. Buat inventaris cakupan di workspace Auditor: ID `B12-01A` dan seterusnya, path, baris jangkar, status lensa 1, status lensa 2, ID temuan, serta alasan/pembuktian pemeriksaan. Gunakan status terpisah seperti `DIPERIKSA_TANPA_TEMUAN`, `TEMUAN`, `BELUM_TERVERIFIKASI`, `BELUM_DIPERIKSA`; keberadaan baris inventaris bukan bukti telah diaudit. Jangan menandai selesai bila masih ada unit belum diperiksa. Angka progres harus berasal dari inventaris.

## 3. Acuan dan bahan penelusuran

Pedoman: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md`, terutama Pasal 8, 16–19, 20–22 dan 39–40. Root `README.md` dipakai sejauh relevan; objek audit adalah Brief, bukan naskah ebook yang sudah terbit.

Status Executor: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/README_STATUS_R03.md`, bagian Target dan sumber kebenaran, Keputusan kurikulum dan kedalaman, serta Batas status dan penyerahan.

Folder bahan: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_03_TEORI_GRUP/`:

- `bekal_riset_buku_12.json` sampai `bekal_riset_buku_16.json`: judul/batas kanonik dan riwayat riset; status izin false di sini adalah snapshot sebelum pembangunan.
- `field_brief_buku_12.txt` sampai `field_brief_buku_16.txt`, `spec_buku_12.json` sampai `spec_buku_16.json`, `export_buku_12.json` sampai `export_buku_16.json`: sumber authoring/mapping/pembanding. Target aktual tetap objek audit; jangan hanya membaca spec lalu menganggap target identik.
- `sumber_riset_r03.json` dan `sumber_pembangunan_r03.json`: URL frozen, scope baca, pembacaan tambahan dan koreksi sumber.
- `registry_contoh_r03.json`, `hasil_pembangunan_r03.json`, `hasil_idempotensi_r03.json`: petunjuk bukti lokal, bukan putusan Auditor.

Sumber awal Judson terdiri dari beberapa bab satu karya, bukan beberapa buku independen. Dokumentasi GAP untuk taksonomi finite simple groups bukan bukti CFSG. Uji contoh finite bukan pembuktian teorema umum. Perluas verifikasi ke sumber matematika otoritatif yang relevan bila perlu, melalui akses yang tersedia. Catat karya, bagian, URL dan lingkup yang benar-benar dibaca; link gagal, indeks, snippet atau nama terkenal tidak otomatis memverifikasi klaim. Bedakan sumber kredibel dengan platform hosting. Jika belum ada bukti memadai, laporkan ketidakpastian, jangan menciptakan kepastian atau kesalahan palsu.

## 4. Lensa 1 — kebenaran materi/pembahasan

Periksa setiap klaim, definisi, notasi, rumus, langkah/prosedur, syarat, contoh/latihan dan rujukan silang yang berpengaruh terhadap kebenaran. Bedakan instruksi meminta pembuktian dari klaim bahwa sumber telah membuktikannya. Periksa urutan prasyarat dan penalaran melingkar, bukan hanya hasil akhir angka.

Titik rawan yang wajib diperiksa, tanpa membatasi audit hanya pada daftar ini:

- Buku 12: ketertutupan/domain; identitas/invers dua sisi; urutan invers produk; pembatalan dan sisi perkalian; pangkat; finite versus infinite; uji subgrup tak kosong; koset/indeks; Lagrange dan ketidakabsahan converse umum.
- Buku 13: ord(a^k) dengan gcd, eksponen nol/negatif dan grup infinite; generator versus subgrup; arah inklusi pembagi; cyclic product; komposisi kanan dahulu; disjoint cycle decomposition; KPK panjang siklus; transpositions; invariansi parity; An dan syarat n; cycle-type counting serta ambient group pada conjugacy.
- Buku 14: domain/codomain/image/kernel; bebas wakil; image normal dalam image, bukan otomatis seluruh codomain; kernel trivial versus injektif; normalitas relatif dan tidak transitif; quotient hanya ketika sah; map eksplisit theorem pertama/kedua/ketiga; containment korespondensi; factor map; komutator/abelianization.
- Buku 15: dua aksioma aksi kiri; kernel versus stabilizer; faithful/bebas/transitif/reguler; inverse pada aksi fungsi; orbit–stabilizer melalui set koset tanpa syarat normal; Cayley dan core; centralizer versus normalizer; class equation; p-group consequences; Burnside; semua fixed counts, pembatasan bobot dan perubahan grup transformasi.
- Buku 16: primary decomposition dan syarat abelian; splitting lemma serta induksinya; existence versus uniqueness; invariant kernel p^j dan invariant factors; pencacahan tipe; torsion/rank dan finite-generation; noncircularity Cauchy; lemma binomial/existence Sylow, conjugacy, n_p congruence/divisibility; penghitungan orde kecil; definisi simple nontrivial; A4/A5 dan split classes; lemma An dengan n≥5; taksonomi CFSG dan batas pernyataan Jordan–Hölder.

Hitung ulang semua contoh/angka yang merupakan klaim hasil, tidak hanya fixture pilihan Executor. Pisahkan parameter/simbol indeks dari hasil aritmetika. Untuk dugaan salah, tunjukkan derivasi benar atau counterexample yang sah. Untuk theorem umum, finite checks tidak cukup. Jangan mencampurkan finite/infinite atau mengabaikan syarat coprime, nonempty, normal, prime dan nontrivial.

Bukti penuh CFSG tidak menjadi kewajiban buku. Finite-generated abelian dan Jordan–Hölder dibatasi statement/interpretasi sebagaimana scope; audit ketepatan statement/batasnya, bukan menuntut proof yang sengaja dikecualikan. Namun scope tidak boleh menjadi alasan membiarkan kesalahan pada klaim yang memang dicantumkan.

## 5. Lensa 2 — tumpang tindih dan pembahasan berulang

Periksa pengulangan dalam satu Brief, antar-Subbab, antar-Bab dan antar-lima buku. Bandingkan isi Tujuan/Poin/Definisi/Prosedur/Contoh/Batas/Keterkaitan dan Catatan, bukan judul atau kecocokan string saja. Perbedaan judul/angka tidak membuktikan kontribusi baru; template yang diisi konteks berbeda tetap perlu dinilai secara semantik.

Untuk setiap pasangan/kelompok, bedakan:

1. Pemakaian prasyarat atau ringkasan yang memang diperlukan.
2. Pendalaman/aplikasi dengan capaian, metode atau fungsi evaluasi baru yang jelas.
3. Duplikasi tidak produktif yang mengajarkan ulang isi setara tanpa tambahan bermakna.
4. Tumpang tindih kepemilikan atau konflik definisi/konvensi yang membuat dua buku mengambil fungsi yang sama.

Peta pemilik acuan: fondasi/koset/Lagrange Buku 12; siklik/permutasi Buku 13; homomorfisme/normalitas/quotient/isomorfisme Buku 14; aksi/penghitungan Buku 15; klasifikasi abelian/Sylow/simplicity Buku 16. Pemakaian kembali alat yang sudah dimiliki buku sebelumnya tidak otomatis pelanggaran. Periksa fungsi baru secara nyata.

Prioritaskan batas: pangkat/orde 12–13; koset 12–14–15; peta permutasi 13–15; normalitas/konjugasi 14–15–16; produk cyclic 13–16; class equation/Sylow/simplicity 15–16; bab evaluasi yang mungkin mengulang derivasi tanpa tugas transfer baru. Periksa juga apakah Poin hanya mengulang judul atau Definisi dan apakah Keterkaitan mekanis benar-benar menjelaskan dependensi.

Untuk batas dengan buku di luar R03, gunakan metadata/scope yang relevan terlebih dahulu. Jangan memperluas audit menjadi seluruh cabang tanpa izin. Geometri konkret/pengubinan, representasi grup Buku 31, aljabar Lie dan teori modul tidak boleh diambil alih; analogi terbatas atau rujukan bukan otomatis tumpang tindih.

Temuan duplikasi wajib menyebut seluruh lokasi terkait, bagian yang sama secara substantif, kontribusi tambahan yang tidak ditemukan, dampak serta pemilik yang semestinya. Rekomendasikan secara spesifik: ringkas menjadi pengingat/rujukan, ubah tujuan dan tugas menjadi penerapan baru, atau pindahkan cakupan kepada pemiliknya. Jangan menghapus penguatan pedagogis yang sah dan jangan menyarankan perubahan judul saja sebagai solusi substansi.

## 6. Penggunaan perkakas dan batas wewenang

Read-only terhadap produk dan workspace Executor. Jangan menjalankan `bangun_r03.py build`, memperbaiki target/spec, melonggarkan validator, mengubah inventaris audit R02, menyentuh branch lain, merge/close PR #17 atau memulai pembangunan selanjutnya.

`bangun_r03.py validate` memeriksa struktur/sinkronisasi tanpa menulis target. `uji_pembangunan_r03.py` menulis hasil/registry ke lokasi Executor menurut source-nya: jangan mengeksekusinya di workspace bersama dengan akibat menimpa artefak Executor. Baca source/output atau jalankan uji independen di workspace Auditor/salinan yang terisolasi. Ketiadaan temuan mekanis tidak menggantikan dua lensa substantif.

Pencocokan string/kemiripan teks hanya menandai kandidat duplikasi, bukan memutuskan temuan. Dokumentasikan pemeriksaan manual-semantic dan alasan pengecualian pedagogis. Catat angka aktual dari perkakas/inventaris; jangan mengarang baris, URL, hasil atau status selesai.

## 7. Keluaran audit dan format temuan

Simpan di workspace Auditor sendiri sesuai aturan proyek: inventaris seluruh Brief, laporan dua lensa, sumber/penelusuran dan bukti hitung yang dibutuhkan. Jangan Executor yang menulis hasil audit untuk Auditor. Commit/push hasil pada branch sesi Auditor dan verifikasi penyerahan remote sebelum merujuknya. Ikuti Pasal 40: chat menunjuk path lengkap, branch, commit dan bagian, bukan menyalin laporan repository.

Laporan memisahkan Lensa 1 dan Lensa 2. Setiap temuan wajib memuat:

- ID unik dan prioritas P0/P1/P2 sesuai Pasal 22 standar Blueprint: kritis/menghalangi kelayakan, penting sebelum produksi, atau penyempurnaan. Dasarkan pada dampak, bukan jumlah kemunculan semata.
- Lensa dan lokasi tepat: buku, Bab, huruf Subbab, label, baris pada snapshot dan jangkar kutipan yang benar-benar ada.
- Masalah yang terbukti, bukti, alasan dan dampak terhadap penulisan/pemahaman.
- Derivasi/counterexample serta sumber otoritatif bila diperlukan untuk kebenaran materi.
- Untuk overlap: seluruh pasangan/kelompok lokasi, pemilik, serta penjelasan mengapa pengulangan bukan kemajuan pedagogis.
- Instruksi perbaikan yang spesifik dan cara menguji hasilnya. Jangan langsung mengubah produk.

Satu akar masalah dilaporkan satu kali dengan semua lokasi; boleh ditandai kedua lensa tanpa menggandakan hitungan. Pisahkan temuan wajib, saran opsional dan klaim yang belum dapat diverifikasi. Jangan memberi severity seolah kesalahan sudah terbukti jika bukti belum ada. Jangan menciptakan temuan demi mengisi laporan.

## 8. Kriteria selesai dan gerbang berhenti

Audit selesai hanya setelah seluruh Brief diperiksa pada kedua lensa dan inventaris tidak menyisakan unit belum diperiksa. Jika sumber/akses/waktu menghalangi, laporkan progres dan blocker nyata; jangan menyatakan seluruh R03 lulus. Ringkas jumlah temuan per lensa/severity berdasarkan laporan yang tersimpan, bedakan dampak lintas-lensa agar tidak double-count, dan nyatakan sisa ketidakpastian.

Status akhir harus membedakan: selesai diperiksa dengan/tanpa temuan, belum lengkap, dan belum dapat diverifikasi. PASS lokal Executor bukan persetujuan Auditor. Setelah menyerahkan rujukan laporan dan inventaris, berhenti; tunggu Operator meneruskan temuan untuk koreksi Executor. Jangan mengerjakan koreksi sendiri atau mengotorisasi pembangunan rumpun lain.
