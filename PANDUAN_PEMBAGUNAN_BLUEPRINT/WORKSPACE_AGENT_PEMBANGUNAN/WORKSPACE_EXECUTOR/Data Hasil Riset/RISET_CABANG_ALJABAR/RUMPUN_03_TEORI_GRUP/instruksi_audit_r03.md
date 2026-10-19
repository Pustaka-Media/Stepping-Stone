# Instruksi audit independen — seluruh Brief Rumpun 03

## Mandat dan rujukan

Repository `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`, branch Executor `arena/b05be8bf-panduan-kerja-arena-agent`. Baseline sebelum pembangunan `6befe6a96720aaa0d988fd0c1dc9044bea53c043`; commit hasil penyerahan disebut Operator pada rujukan chat. Branch Auditor tidak harus sama dan bukan objek temuan.

Audit **seluruh** Bab/Subbab/Brief Buku 12–16, bukan sampel. Target berada di `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/03. Teori Grup/Blueprint Buku 12.md` sampai `Blueprint Buku 16.md`. Path lengkap kelima target, batas serta hasil terukur tercatat pada `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/README_STATUS_R03.md`, bagian Target dan sumber kebenaran.

Baca standar induk `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md`, khususnya Pasal 6–8, 16–19, 30–33, 39–40. Auditor hanya memeriksa dan melaporkan, tidak mengubah Blueprint, data authoring, pipeline atau hasil Executor.

## Pemeriksaan wajib

1. Hitung ulang seluruh Bab, subbab, Brief, Catatan dan label. Parse nesting actual target, bukan hanya jumlah tag. H1 judul asli dan satu H2 `Daftar Bab Buku NN`; tidak ada metadata/tanggal/revisi di render.
2. Cocokkan target terhadap `spec_buku_NN.json`, `export_buku_NN.json`, sumber `field_brief_buku_NN.txt`, serta batas kanonik pada `bekal_riset_buku_NN.json` historis. Metadata scope tidak boleh hilang ketika format stub menjadi Blueprint lengkap.
3. Periksa kebenaran setiap definisi, rumus, syarat finite/nonempty/normal dan konvensi kanan dahulu. Verifikasi khusus: nonnormal coset multiplication; image bukan codomain; containment korespondensi; normalitas tidak transitif; arah inverse pada aksi fungsi; center bukan simplicity.
4. Pada Buku 16 periksa proof outline finite abelian splitting/uniqueness, noncircularity Cauchy (tuple-rotation lokal), Sylow subset proof dan counting lemma, A5 class sizes serta batas lemma An. General proof tidak boleh disahkan hanya oleh contoh finite.
5. Bedakan sumber awal, pembacaan tambahan dan derivasi lokal. `sumber_pembangunan_r03.json` tidak mengubah riwayat `sumber_riset_r03.json`; CFSG taxonomy GAP bukan bukti CFSG. Finite-generated/Jordan–Hölder dibatasi statement; jangan menuntut proof CFSG penuh yang dikecualikan scope.
6. Periksa nilai pedagogis setiap Bab/Subbab: tidak kosmetik, tidak duplikasi tanpa peran baru. Lagrange/orde yang dipakai ulang sebagai alat harus dibedakan dari pembelajaran ulang. Nilai apakah Tujuan, Poin, Catatan dan Keterkaitan masih terlalu mekanis/bertumpuk secara semantik walau tidak identik literal.
7. Bandingkan spesifisitas/metode/contoh dengan bagian sumber terbuka yang nyata, bukan penilaian generik bahwa buku harus lebih baik dari internet. Jangan menghitung beberapa bab Judson sebagai karya independen.
8. Periksa semua contoh dan angka. `registry_contoh_r03.json` memuat seluruh lokasi dan fixture terpilih; tidak memberi jaminan otomatis setiap angka/proposisi. Gunakan verifikasi independen untuk sisa contoh, bukan hanya mengulangi harapan fixture Executor.
9. Pastikan pembagian pemilik: siklik/permutasi 13, peta/normal/quotient 14, aksi/penghitungan 15, klasifikasi/simplicity 16, geometri konkret bukan di sini, representasi 31. Periksa prasyarat dan rujukan silang benar-benar tersedia.
10. Jangan mengubah/menganggap selesai audit R02, menggabungkan PR #17 atau membangun rumpun lain.

## Reproduksi bukti lokal

Dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`:

```bash
python3 bangun_r03.py validate
python3 uji_pembangunan_r03.py
git diff --check
```

Perintah uji menulis hasil lokal Executor bila dijalankan pada checkout Executor. Auditor yang hanya mengaudit dapat membaca source/output yang telah diserahkan atau menjalankannya pada salinan terpisah; jangan menimpa artefak Executor di repository bersama. Tidak menjalankan generator R02 atau skrip siapkan audit lama.

## Hasil audit yang diminta

Tulis temuan spesifik dengan lokasi Bab/Subbab/label, bukti, dampak, rujukan eksternal bila diperlukan, instruksi perbaikan dan cara verifikasi. Pisahkan fakta teknis dari penilaian editorial. Nyatakan rentang yang benar-benar diperiksa dan keterbatasan sumber. PASS lokal bukan status Auditor. Ikuti format laporan/pemisahan peran aktif dan Pasal 40: simpan keluaran pada workspace Auditor sendiri, commit/push branch Auditor, lalu beri rujukan path/commit/bagian; jangan menciptakan sumber kebenaran kedua di chat.
