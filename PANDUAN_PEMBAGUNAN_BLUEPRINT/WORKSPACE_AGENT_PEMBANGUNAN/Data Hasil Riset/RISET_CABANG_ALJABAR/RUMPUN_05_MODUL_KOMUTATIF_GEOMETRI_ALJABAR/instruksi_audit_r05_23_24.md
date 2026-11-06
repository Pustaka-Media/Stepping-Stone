# Mandat audit dua lensa — Rumpun05 Buku23–24

## 1. Identitas dan target

Gunakan branch `arena/b05be8bf-panduan-kerja-arena-agent` dan commit penyerahan yang dirujuk Executor di chat. Target kanonik: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/05. Modul, Komutatif & Geometri Aljabar/Blueprint Buku 23.md` dan `Blueprint Buku 24.md`. Audit seluruh37 Bab/196 Brief (95+101), bukan hanya contoh atau17 unit critical review. Buku25–27 tidak dibangun. Penutupan Rumpun04 oleh Operator bukan klaim Buku19–22 telah dibangun.

Berkas pendukung di direktori dokumen ini; status alur pada `WORKSPACE_EXECUTOR/README_STATUS_R05.md` §1–5. Jangan mengubah target atau workspace Executor dalam audit; tulis temuan di workspace Auditor yang ditetapkan panduan.

## 2. Lensa kebenaran dan kelayakan

Periksa seluruh tujuh label, nonempty Catatan, variasi5–7Subbab dan18–24Bab, kecukupan langkah, ketepatan kuantor serta tingkat S1 GLOBAL. Uji batas ring nol, satuan, commutative/nonzero, domain, primary proper dan finiteness. Bedakan proof, statement orientasi, definisi dan fixture finite.

Prioritas: B23-07E well-defined quotient sebelum first iso;11–12 finite support dan degenerasi ring nol;14D Q nonfree;15A reduction modulo maximal ideal;17F descend relations;18B kernel tepat(x²). Buku24:03E–04E lifting finite generators;06–07 Hilbert tanpa membagi nonunit;09C criterion quotient cyclic fp;14–16 primary existence;18–19 dua containment Ass=radicals, isolated recovery dan embedded nonuniqueness.

Baca `penutupan_celah_bukti_r05.md` §1–5 dan `sumber_pembangunan_r05.json` untuk menilai apakah proof lokal benar-benar cukup. Stacks algebra.tex tidak memuat primary decomposition; jangan menilai seolah theorem primary dikutip darinya. Dokumentasi M2 tidak dijalankan dan bukan proof. Pembacaan sumber primary-teoretis independen kedua belum dilakukan; tentukan kekurangan yang masih material, jangan menganggap transparansi provenance sendiri cukup untuk meloloskan isi.

## 3. Lensa overlap dan ownership

Bandingkan intra-Bab, antar-Bab, antar-Buku dan buku pemilik lain. Bedakan pemakaian bekal dengan pembangunan ulang. Buku23 owns generator/free/relation;09 owns vector spaces;08 matrices;18 ideals/quotient;19 PID/UFD;24 primary/Hilbert;25 localization/Spec;26 exact/Tor/Ext;27 geometry;38 Gröbner. Tidak membuka textbook pemilik lain sebagai materi inti kedua.

Periksa06E statement vs07E proof,09C cyclic vs16B arbitrary finite generators,17A presentasi; B24-02E vs09D cross-reference DCC;13C criterion quotient vs17D certificate component. Contoh yang kembali harus mempunyai tugas berbeda dan merujuk, bukan menyalin proof panjang. Periksa ketepatan tautan, arah prasyarat serta orientasi rujukan maju. Pembuka Tujuan masih seragam; nilai substansi dan variasi struktur Poin/peran secara terpisah dari kosmetik bahasa.

## 4. Reproduksi dan batas alat

Dari workspace Executor jalankan `python3 bangun_r05.py validate` dan `python3 uji_pembangunan_r05.py`. Uji terakhir membangun ulang enam berkas secara idempotent; gunakan checkout audit terpisah bila workspace harus sepenuhnya read-only. Bandingkan `baseline_pembangunan_r05.json`: judul/batas asli dan701 Blueprint luar scope termasuk25–27 harus tidak berubah. Lima alat historis harus byte-identical dengan commit baseline.

`hasil_pembangunan_r05.json` mencatat153 fixture exact terpilih (144 adalah grid exponent12×12),9 mutant dan6 file idempotent. Registry bukan seluruh196 contoh. Grid tidak membuktikan membership universal. Export hanya salinan spec; tidak ada klaim parser/renderer independen. Pembacaan label dalam test hanya pemeriksaan sintaks/nilai. PASS lokal bukan keputusan audit. Jangan mererun validator riset historis untuk mengganti provenance kerangka dengan status produksi.

## 5. Bentuk hasil dan gerbang ronde berikutnya

Berikan temuan dengan severity, ID Brief/Bab, kutipan lokasi secukupnya, alasan matematika/overlap, dampak dan perbaikan yang bisa diperiksa. Bedakan klaim salah, proof hilang, prasyarat belum diberikan, pengulangan isi, masalah sumber dan kosmetik. Catat hash commit yang benar-benar diaudit; jangan menimpa hash verifikasi fase lama. Nyatakan status seluruh lingkup, bukan menyimpulkan seluruh196 Brief dari fixture subset. Executor berhenti setelah dua buku dan menunggu keputusan audit/Operator sebelum ronde25–26. PR17 tidak boleh di-merge/ditutup.
