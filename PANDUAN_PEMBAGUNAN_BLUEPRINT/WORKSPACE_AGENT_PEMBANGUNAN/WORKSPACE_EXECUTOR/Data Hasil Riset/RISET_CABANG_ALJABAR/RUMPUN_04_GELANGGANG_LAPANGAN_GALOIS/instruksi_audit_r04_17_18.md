# Mandat audit independen — R04 Buku17–18

## 1. Identitas produk

Repository `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`; branch produk `arena/b05be8bf-panduan-kerja-arena-agent`. Commit produk adalah commit penyerahan yang ditunjuk Operator/Executor di chat. Jangan memakai snapshot R03 sebagai produk R04. Branch Auditor boleh berbeda dan tidak disamakan dengan branch Executor.

Status: dibangun/diperiksa mandiri, **belum lulus audit**. Rumpun04 keseluruhan belum selesai; Buku19–22 belum dibangun. Empat temuan sistemik R03 tetap terbuka dan bukan lingkup untuk ditutup lewat audit ini.

## 2. Target lengkap dan cakupan

Audit seluruh isi, bukan hanya sampel:

- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 17.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 18.md`

Acukan metadata yang disimpan pada `spec_buku_17.json` dan `spec_buku_18.json`, beserta `export_buku_17.json` dan `export_buku_18.json`. Semua berkas data berikut relatif terhadap:

`PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/`

Produk berisi37 Bab,195 Brief; hitung ulang dari target nyata. Baca seluruh tujuh label setiap Brief serta Catatan, judul dan metadata asli. Jangan menganggap tanda PASS uji lokal adalah approval Auditor.

## 3. Referensi wajib dan sumber kebenaran

- Panduan induk `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md`, terutama Pasal6–8,17–19,26E,39–40.
- `indeks_riset_r04.md`, catatan/bekal Buku17–18, `sumber_riset_r04.json`.
- `sumber_pembangunan_r04.json`: pembacaan tambahan, konvensi ring nol/unital, cakupan proof sumber dan penurunan lokal.
- `field_brief_buku_17.txt`, `field_brief_buku_18.txt`: sumber authoring, bukan Markdown tangan.
- `baseline_pembangunan_r04.json`: judul/batas/hash dan isi kerangka asli, protected files.
- `hasil_pembangunan_r04.json`, `registry_contoh_r04.json`, `review_authoring_r04.json`: bukti Executor yang harus diuji, bukan dipercayai begitu saja.
- `README_STATUS_R04.md` pada workspace Executor, khususnya bagian1,4–7.

Judson rings/poly merupakan dua bab satu karya. GitHub adalah hosting, bukan penentu otoritas. Jangan menghitung ID sumber sebagai karya independen. Jika perlu pembanding teori lain, pilih penulis/lembaga tepercaya dan catat bagian yang sungguh dibaca. Jangan mengklaim pencarian web jika akses hanya GitHub.

## 4. Lensa pertama — kebenaran materi dan pembahasan

Periksa kuantor, hipotesis lokal, arah implikasi, formula, proof yang dijanjikan, contoh dan latihan. Prioritas:

- Ring umum tanpa1, ring ber-1 boleh ring nol, subring umum versus unital; bedakan dari definisi with unity sumber yang mensyaratkan1≠0. Field/domain harus nonnol. Peta umum versus unital tidak boleh bergeser.
- Pembatalan aditif versus multiplicative; unit dua sisi; finite pada argumen injektif⇒surjektif; nilpoten/idempoten/zero divisor tidak diperlakukan sebagai partisi.
- Polynomial formal versus fungsi finite; derajat product dan syarat koefisien; gcd monik. Periksa lemma B18-13F sebelum criterion B18-13G agar tidak bergantung theorem Buku19 yang belum diajarkan.
- Kernel/image/preimage dan ambient tiap ideal; perbedaan ideal kiri, kanan, dua sisi; contoh M2(Q) serta T2(Q).
- Product quotient bebas wakil; second iso membutuhkan S subring dan I ideal, third membutuhkan J⊆I; input/output kelas ganda benar.
- Maximal/prime proper, ring komutatif ber-1; contoh M2(Q) tidak boleh dianggap bantahan theorem commutative.
- CRT: map, kernel, onto, witness av+bu, I∩J=IJ hanya dengan syarat; induction finite tidak melompati comaximal intersection. Periksa mod4,6 dan polynomial dua titik.

Hitung ulang klaim numerik seluruh contoh sejauh feasible dan laporkan mana yang belum diverifikasi. Fixture dipilih Executor bukan pengganti pembuktian atau verifikasi independen setiap angka. Jangan memaksakan proof umum dari sampel finite.

## 5. Lensa kedua — overlap dan pengulangan

Bandingkan seluruh Brief, bukan hanya uniqueness string:

- Apakah setiap Tujuan menyatakan tugas/objek/kondisi/hasil, bukan judul yang ditambah verba?
- Apakah tiga Poin benar-benar berbeda dan dapat menjadi kerangka penulisan, bukan judul+Definisi yang diulang?
- Apakah Batas lokal menyebut syarat theorem terkait, bukan sekadar batas Bab yang disalin?
- Apakah Keterkaitan menyebut alat/hasil nyata, bukan urutan mekanis? Cocokkan ID dengan isi unit yang dirujuk, termasuk nonadjacent prerequisite.
- Reuse matrix units harus mengubah tugas: rumus indeks, selisih product/trace, ideal satu sisi, isolasi entri. Nilai tambah ini perlu dibuktikan, bukan diterima dari pernyataan Executor.
- Bandingkan pasangan B17-18 dengan B18-13E: konstruksi langsung versus identifikasi quotient; ring produk versus CRT; contoh residu versus klasifikasi ideal. Bedakan preview, rujukan singkat dan pengajaran ulang penuh.
- Cegah pengambilalihan Buku19–22, Noetherian/dekomposisi primer Buku24, spektrum Buku25, atau kode/kripto Buku34–37.

Tambahkan sampel manual20 Brief per buku untuk Poin dan sekurang-kurangnya10% Tujuan, serta satu dependency per Bab. Catat pemilihan dan hasil. Sampel melengkapi audit penuh, bukan membatasi cakupan ke sampel.

## 6. Struktur, generik, kualitas dan kelayakan

Periksa H1 asli, satu H2 sesuai nomor buku, nesting Bab/Subbab, satu Catatan per unit, tepat satu Brief, label berurutan, tujuh label inti terisi, Catatan kosong dan metadata warisan tidak hilang. Bab18/19 bervariasi dan Subbab5/6/7 harus beralasan substantif, bukan filler.

Lensa generik, duplikat, tumpang tindih, kualitas dan kelayakan Pasal26E tetap berlaku. Nilai kesiapan Brief untuk ditulis tanpa menebak, kepadatan topik, kedalaman S1, prasyarat tersembunyi dan mutu bahasa. Jangan hanya mengandalkan regex.

## 7. Mode audit dan cara menjalankan pemeriksaan

MODE AUDIT SAJA. Tulis hasil hanya di workspace Auditor sendiri. Jangan edit target, field, spec/export, baseline, hasil uji atau status milik Executor. Jangan menjalankan `build` atau `uji_pembangunan_r04.py` sebagai Auditor karena keduanya menulis artefak Executor. Baca kode sebagai referensi; lakukan hitung ulang di workspace sendiri.

Validasi read-only yang boleh dijalankan dari workspace Executor:

```bash
python3 -B bangun_r04.py validate
```

Gunakan `-B` agar tidak menulis bytecode ke workspace Executor. Jangan mengubah validator untuk meloloskan produk. Jangan merge/close PR17. Jangan menulis instruksi repair sebagai fakta target yang sudah diubah.

## 8. Keluaran dan kriteria keputusan

Laporan Auditor memuat matriks cakupan seluruh Brief dan daftar angka/proposisi yang diverifikasi versus belum, di workspace Auditor. Temuan wajib dipisahkan dari saran opsional, dengan ID, prioritas P0/P1/P2 sesuai Pasal22, lokasi/jangkar nyata, bukti, alasan, perbaikan spesifik dan cara verifikasi. Jangan mengada-adakan salah matematika ketika yang terbukti hanya kurangnya bukti atau masalah editorial.

Laporkan path lengkap, branch Auditor, commit audit, snapshot produk dan bagian yang dirujuk melalui Operator, sesuai Pasal40; jangan menyalin artefak repository ke chat. Status kelayakan/approval independen hanya setelah pemeriksaan aktual. Bila ada temuan, Executor memperbaiki ronde ini; bila lolos, lanjutkan Buku19–20 sesuai alur ronde, kemudian Buku21–22. Rumpun04 tidak dinyatakan selesai sebelum seluruh buku benar-benar dibangun dan diaudit.
