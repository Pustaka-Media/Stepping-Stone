# Status Executor — pembangunan Brief Rumpun04

## 1. Mandat dan status sebenarnya

Operator telah mengizinkan pembangunan Brief setiap Blueprint Rumpun04 dan mengingatkan variasi setiap Subbab. Data Hasil Riset dibaca lebih dahulu: indeks, catatan enam buku, bekal terstruktur Buku17–18 dan ledger sumber. Pelaksanaan mengikuti ronde dua buku Pasal26E panduan induk: **Buku17–18 dibangun dan diperiksa mandiri; menunggu audit. Buku19–22 belum dibangun. Seluruh Rumpun04 belum selesai.**

Repository `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`; branch `arena/b05be8bf-panduan-kerja-arena-agent`. Snapshot awal tercatat di `baseline_pembangunan_r04.json`. Judul dan batas asli tetap; isi kerangka lama disimpan utuh dalam baseline spec. Flag `izin_membangun=false` di bekal historis tidak diubah: ia merekam fase riset sebelum izin Operator terbaru.

Workspace Auditor tidak disentuh. PR17 tidak di-merge/ditutup. Koreksi R03 dan status empat temuan sistemiknya tidak berubah atau dianggap selesai karena pekerjaan R04.

## 2. Target ronde ini

- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 17.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 18.md`

Buku17:18 Bab,94 Subbab/Brief =15 Bab×5 +2 Bab×6 +1 Bab×7. Buku18:19 Bab,101 Subbab/Brief =15 Bab×5 +2 Bab×6 +2 Bab×7. Total37 Bab dan195 Brief, dihitung integer exact, tanpa pembulatan. Pola per Bab serta hash aktual dicetak oleh `uji_pembangunan_r04.py` dan disimpan di `hasil_pembangunan_r04.json`; angka pada hasil perkakas adalah acuan, bukan perkiraan.

Setiap Subbab mempunyai tepat satu Brief dengan tujuh label inti. Catatan Bab/Subbab seluruhnya terisi. Label opsional Kesalahan umum tidak dipaksakan; miskonsepsi khas diintegrasikan dalam batas, tugas diagnosis dan Catatan.

## 3. Variasi substansi, bukan penggantian judul

Sumber `field_brief_buku_17.txt` dan `field_brief_buku_18.txt` memuat per Subbab: judul, tujuan konkret, tiga cakupan, definisi, prosedur, contoh/latihan, batas lokal, kaitan alat/hasil dan Catatan tersendiri. Tidak memakai generator Poin=judul+definisi atau Tujuan=verba+judul.

- Buku17 berganti jenis tugas: sertifikat aksioma, penurunan tanda, solusi persamaan berurutan, argumen fungsi finite, counterexample, enumerasi lengkap, pembuktian closure, pembangkitan minimal, persamaan centralizer dan konstruksi pasangan kuadrat nol.
- Buku18 berganti jenis tugas: verifikasi map, fiber/kernel, absorpsi satu/dua sisi, generator ideal, perubahan wakil, pewarisan hukum quotient, faktor map, empat gerbang first iso, evaluasi, remainder, correspondence, second/third iso, prime/maximal dan witness CRT.
- Jumlah Subbab5/6/7 mengikuti kebutuhan materi, bukan penambahan unit kosong. Jumlah Bab18/19 berbeda antar buku.
- Pemakaian ulang suatu alat diberi fungsi baru: matrix units menurunkan formula indeks, lalu selisih product/trace, ideal satu sisi, dan isolasi entri ideal dua sisi. Dual numbers dibangun langsung di Buku17; Buku18 membuktikan model quotient-nya melalui kernel, bukan mengulang konstruksi. CRT memberi penjelasan struktural idempoten setelah contoh numeriknya dikenalkan.
- Pada review awal, B17-01C diubah menjadi rujukan nonkomutativitas yang sudah diketahui tanpa hitung ulang; B17-10C diperjelas menjadi tugas selisih product dan trace, bukan mengulang dua hasil unit sebelumnya.

Tidak mengklaim variasi semantik disahkan hanya karena uniqueness string. Sampel manual Executor serta batas pemeriksaannya dicatat pada `review_authoring_r04.json`; audit independen seluruh Brief tetap diperlukan.

## 4. Konvensi dan pagar materi

Ring umum boleh tanpa1; subring umum tidak wajib memuat1 ambient. Ring ber-1 pada produksi membolehkan ring nol1=0, berbeda dari istilah with unity sumber yang mengecualikannya; perbedaan pilihan ini dicatat eksplisit dalam ledger. Field/domain selalu komutatif ber-1 nonnol. Subring unital berbagi1; homomorfisme umum menjaga dua operasi, pelestarian1 diberi label unital.

Ideal default dua sisi. Ideal kiri/kanan hanya pada unit yang menamainya. Quotient ring oleh ideal dua sisi, bukan subring arbitrary. Theorem pertama menuju image; prime/maximal proper, commutative dan unital. Syarat finite untuk argumen injektif⇒surjektif serta ukuran quotient ditulis lokal. Comaximal wajib untuk CRT onto.

Buku18-13F membuktikan lemma kombinasi monik berderajat minimum sebelum criterion quotient polynomial field B18-13G. Tidak menunggu theorem ED/PID/UFD Buku19 secara sirkular. Pengembangan umum itu, field of fractions, ekstensi, Galois serta finite fields tetap pemilik buku berikutnya. Noetherian/dekomposisi primer dan spektrum tidak dibuka.

## 5. Sumber dan kedalaman klaim

`Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/sumber_pembangunan_r04.json` mencatat pembacaan tambahan nyata, URL immutable, hash sumber, perbedaan konvensi serta proof lokal. Sumber ring dan polynomial diambil ulang melalui GitHub API pada commit Judson yang sama; SHA cocok ledger riset.

Dua bab Judson tetap satu karya, bukan triangulasi teori independen. GitHub hanya hosting. Sage tidak dijalankan. Proof sumber yang tampil dibedakan dari statement tanpa proof serta penurunan lokal. Fungsi, product, center, pasangan, ideal matriks, second/third iso, correspondence dan CRT ideal umum memiliki jalur argumen lokal yang dijelaskan pada Brief/ledger; tidak diklaim sebagai kutipan proof lengkap Judson.

## 6. Perkakas dan bukti pengujian

Pipeline `bangun_r04.py` terpisah dari R02/R03. Renderer satu-satunya penulis target. Ia membaca field→spec→target→parse/export dan memeriksa equality struktur. Metadata warisan tidak hilang, disimpan pada baseline; metadata buku/Bab baru memuat capaian aktual dan batas asli. Parser memeriksa nesting, posisi, nomor serta render balik exact. Export adalah hasil parse target dengan metadata seed dan byte-identik dengan spec pada snapshot ini; bukan jalur export/renderer independen. Klaim enam berkas byte-identical hanya menguji idempotensi, bukan dua implementasi independen.

Dari workspace Executor:

```bash
python3 bangun_r04.py build
python3 bangun_r04.py validate
python3 uji_pembangunan_r04.py
git diff --check
```

Uji angka memakai `Fraction`, arithmetic modular, konvolusi/remainder polynomial, enumerasi residu dan matrix units; tidak ada floating-point. Acuan angka, metode dan actual tersimpan bersama dalam `registry_contoh_r04.json`. Registry memuat seluruh195 contoh dan token angkanya, tetapi fixture exact hanyalah subset terpilih. **Ini bukan klaim setiap token angka, seluruh proposisi atau semua proof sudah diverifikasi otomatis.** Jumlah actual fixture, mutant yang ditolak dan hash tersedia pada `hasil_pembangunan_r04.json`.

Delapan mutant: label hilang, tujuan duplikat, sumber palsu, Poin kurang tiga, tanggal target, batas asli hilang dan nesting rusak (label hilang diuji dua label). Rebuild memeriksa byte-identical enam berkas target/spec/export. Fingerprint502 berkas di luar lingkup (Blueprint lain serta tiga perkakas lama) diperiksa tetap, bukan diubah untuk meloloskan uji.

Validator riset lama memeriksa kerangka sebelum pembangunan, sehingga bukan validator target baru. Jangan menimpa hasil riset historis untuk berpura-pura kerangka tetap. Gunakan pipeline produksi ini. Tidak ada pelonggaran validator lama.

## 7. Serah-terima dan kelanjutan

Mandat audit: `Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/instruksi_audit_r04_17_18.md`, bagian1–8. Audit mencakup seluruh195 Brief, dengan lensa kebenaran dan overlap serta pemeriksaan generik, kualitas dan kelayakan sesuai panduan.

Buku19–22 tetap berstatus **belum dibangun**, bukan selesai tanpa Brief. Data risetnya masih tersedia dan wajib dibaca lagi sebelum masing-masing tahap authoring; celah proof ED/PID/UFD, klosur, converse radikal dan generalisasi korespondensi yang tercatat harus diselesaikan atau dibatasi jujur. Tidak menyalin template dua buku ini ke seluruh buku berikutnya.

Seluruh hasil ronde wajib commit dan push branch sesi serta verifikasi remote. Commit penyerahan dirujuk di chat agar tidak membuat self-reference hash dalam berkas. Tidak ada kewenangan merge/close PR atau menyatakan audit lulus.

## 8. Tindak lanjut audit dua lensa

Tujuh temuan Operator ditangani melalui sumber field, pelabelan fase riset historis serta penjelasan batas verifikasi. Lihat `Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/tanggapan_audit_r04.md`, bagian1–4. Status ditangani lokal, bukan keputusan penutupan temuan oleh Auditor. Poin kini bervariasi3–5 sesuai gerbang proof/tugas; pembuka Tujuan tetap seragam sebagai gaya instruksional, tidak diklaim seluruh gaya bahasa sudah divariasikan. Buku19–22 tetap belum dibangun.

## 9. Keputusan Operator dan transisi

Operator menyatakan Rumpun04 selesai dan memerintahkan pembangunan Rumpun05. Keputusan ini menutup penantian izin alur kerja pada bagian sebelumnya. Rekaman teknis tetap: Buku17–18 dibangun; Buku19–22 belum dibangun. Penutupan Operator tidak diubah menjadi klaim empat target itu sudah berisi Blueprint atau sudah diaudit. Riwayat laporan dan hash fase lama tidak ditulis ulang. Pembangunan berikutnya dimulai pada Buku23–24; lihat `README_STATUS_R05.md`.

## 10. Mandat penyelesaian dan pembangunan Buku19–22

Mandat terbaru Operator “Selesaikan pembangunan Blueprint di Rumpun 04” membuka kembali sisa target19–22. Rekaman belum dibangun pada§7–9 tetap fakta fase historis,tidak ditimpa. Kini empat target mempunyai Brief melalui pipeline baru terisolasi. Status pembangunan,riset aktual,bukti lokal,pengujian dan batas klaim pada `README_STATUS_R04_19_22.md`§1–5. Laporan mesin dan mandat Auditor pada Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/hasil_pembangunan_r04_19_22.json serta instruksi_audit_r04_19_22.md§1–5. Buku17–18 dan seluruh artefak audit lama tidak diubah.

Ulangi `python3 bangun_r04_lanjutan.py validate` dan `python3 uji_r04_lanjutan.py` dari Executor. Uji lokal bukan audit independen. Rujukan commit hasil di chat; branch arena/b05be8bf-panduan-kerja-arena-agent. PR17 tidak di-merge/ditutup.
