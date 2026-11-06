# Mandat audit Buku28 — dua lensa

## 1. Identitas snapshot dan akses

Peran penerima **Auditor**, bukan Executor. Repository `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`; branch sumber `arena/b05be8bf-panduan-kerja-arena-agent`; gunakan **commit penyerahan pembangunan Buku28 pada chat**, bukan baseline `53fb7c19e2873df0a0a1ae9d5903d5674c3a34e5` yang masih skeleton. Branch Auditor mengikuti platform Auditor sendiri; tidak perlu menyamakannya. Verifikasi commit dan berkas aktual sebelum mulai. Jangan bergantung pada ringkasan chat.

Target tunggal: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md`. Sumber, spec, export, baseline, registry, graf, review dan laporan ada di `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS/`. Ringkasan lingkup: `README_STATUS_R06_B28.md` §1–5.

Auditor menulis laporan hanya di workspace Auditor, tidak memperbaiki target/Executor atau menimpa provenance. Jangan merge/close PR17. Audit ini tidak otomatis menutup audit R05/R05b atau seluruh Rumpun06.

## 2. Lensa kebenaran — seluruh unit

Periksa **seluruh95 Brief/18 Bab**, bukan sampling registry. Untuk setiap unit nilai Tujuan, Poin, definisi, langkah proof/prosedur, contoh, asumsi, Catatan dan keterkaitan. Rujuk ID B28-NNA dan label, plus baris target yang aktual. Ukur tingkat dampak, bukan hanya beda istilah.

Prioritas kritis:
-01–04: nonkosong, left-zero/right-zero, identitas sepihak, penyerap; U(S) selalu satu baru versus S¹ lama bila tersedia; universal property untuk f semigrup ke target monoid; cancellative finite tidak dipindah ke N0.
-05–08: irisan/preimage bisa kosong, submonoid unital ambient, kernel relasi pasangan bukan fiber1; dua sisi equivalent bentuk serentak; partisi truncated yang gagal bukan kesalahan asosiativitas.
-09–11: perkalian quotient bebas wakil, f̄ domain kelas/kodomain tepat dan unik relatif diagram; isomorfisme menuju citra; generated congruence dan join tidak union; surjeksi/inklusi kernel korespondensi; ideal dua sisi untuk Rees, bukan ideal ring.
-12–13: tuple konstruksi bebas tetap aljabar, A+ nonkosong; evaluasi eksistensi dan uniqueness; normal form contoh butuh reduksi dan model pemisah. Tidak ada klaim solver word problem umum.
-14–15: fg=f∘g; S→T(S) tidak selalu faithful, S→T(S¹) diperbaiki; proof distinctness window m…m+r−1, reduksi residu, keberadaan/keunikan idempoten hanya monogenik positif; ekor grup dengan identitas lokal berbeda1 global.
-16–18: orientasi L/R pada left-zero dan rectangular band, J/H tidak diubah menjadi theorem struktur tak terbukti; semilattice antisimetri perlu komutatif, monoton bukan converse homomorfisme; truncated versus modulo dan quotient dua tahap.

`penutupan_celah_bukti_buku_28.md` §1–7 memberi argumen lokal untuk diperiksa, **bukan otoritas yang harus diterima**. Ledger sumber membatasi pembacaan; sumber formal yang diimpor tidak dianggap telah dibaca/dieksekusi. Jangan mengesahkan theorem hanya karena fixture finite lulus atau sebuah nama sumber tercantum.

## 3. Lensa overlap dan kepemilikan

Periksa unit dalam Bab, antar Bab serta tetangga seri. Bedakan pengulangan bekal yang diperlukan dari duplikasi tugas tulis. Utamakan fungsi baru, bukan sekadar kata berbeda.

- Buku12 pembatalan menggunakan invers; Buku28 membedakan cancellative dari invers, membangun counterexample dan hasil finite. Definisi identitas/pangkat ringkas boleh recall, bukan mengulang naskah grup.
- Buku14 kernel grup berupa fiber1 dan quotient memakai normalitas. Buku28 kernel relasi, congruence dua sisi dan quotient tanpa invers. Isomorfisme pertama punya pola serupa yang harus dijustifikasi oleh perubahan objek/hipotesis, bukan dianggap otomatis tidak overlap.
- Buku15 reguler grup berujung permutasi. Buku28 seluruh fungsi dan kasus tanpa1 dengan S¹. Tidak membangun orbit/stabilizer.
- Ideal semigrup/Rees tidak mengulang ideal ring Buku18; closure kongruensi dan meet band bukan pengambilalihan kisi umum Buku33; Boolean Buku32 tidak diajarkan.
- Konstruksi A*/A+ memakai tuple generator untuk universal property, bukan bahasa formal/automata/grammar atau implementasi dari Diskrit/Ilmu Komputer.
- Buku29 multilinear,30 Lie dan31 representasi grup tidak dibangun terselubung.

Review Executor bukan audit pairwise semua tetangga. Jika overlap belum dapat diperiksa lengkap, tandai batas itu dan jangan beri PASS global tanpa bukti.

## 4. Reproduksi dan batas mesin

Dari workspace Executor jalankan tanpa mengedit berkas historis:

```bash
python3 bangun_buku_28.py validate
python3 uji_buku_28.py
git diff --check
```

Bandingkan hash target/field pada `hasil_pembangunan_buku_28.json`, `review_authoring_buku_28.json` dan `sumber_pembangunan_buku_28.json`. Baseline mencatat judul/batas/skeleton sebelum dibangun dan hash semua990 berkas lama di luar target;702 adalah berkas produksi dan43 alat historis. Buku29–33 dan semua Blueprint lama dilindungi.

Parser target terpisah menguji layout/label, bukan makna. Export mirror spec. Graf224 edge deklaratif bukan proof kebutuhan setiap bekal.1046 fixture adalah kelompok cek model berlabel kecil dan contoh terpilih, bukan1046 theorem atau semua95 contoh. Anchor teks guard editorial. Tidak ada Lean/Sage/GAP yang dijalankan. Jika jumlah/hasil aktual berbeda, laporkan perbedaannya dari file aktual.

## 5. Hasil audit dan keputusan

Setiap finding: ID unik, lensa, prioritas, path/ID/label/baris, kutipan minimum, alasan salah/overlap, hipotesis/contoh saksi, dampak, usulan perbaikan dan cara verifikasi. Pisahkan ERROR matematika dari isi yang perlu diperjelas, dan variasi kosmetik dari hilangnya materi.

Laporkan coverage aktual seluruh unit, hasil kedua lensa, keterbatasan serta status terbuka/ditangani/terverifikasi. PASS lokal Executor bukan persetujuan independen. Jangan menutup otomatis R05b/R05 atau seluruh Rumpun06. Serahkan path lengkap laporan Auditor, branch, commit dan bagian kepada Operator sesuai Pasal40.
