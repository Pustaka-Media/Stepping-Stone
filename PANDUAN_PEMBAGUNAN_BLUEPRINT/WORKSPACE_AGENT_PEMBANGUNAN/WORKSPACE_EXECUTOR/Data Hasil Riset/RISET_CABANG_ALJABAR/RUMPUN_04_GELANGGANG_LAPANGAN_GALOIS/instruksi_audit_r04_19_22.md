# Mandat Auditor — pembangunan Buku19–22

## 1. Snapshot dan kewenangan

Audit commit penyerahan pembangunan19–22 yang dirujuk di chat,branch sumber arena/b05be8bf-panduan-kerja-arena-agent,repository pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT. Baseline84228e63c6c4811428000f5820aaa790df4f6ddf masih skeleton,bukan hasil. Auditor mengikuti branch platformnya sendiri. Baca file aktual,bukan ringkasan chat.

Target: BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku19–22 (nama aktual berkas memakai spasi: `Blueprint Buku 19.md` hingga `Blueprint Buku 22.md`). Artefak Executor di PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/,README_STATUS_R04_19_22.md §1–5 dan Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/.

Jangan edit target/Executor,menimpa riwayat,merge atau close PR17. Laporan Auditor di workspace Auditor saja. Mandat ini tidak otomatis menutup temuan17–18,R05/R05b atau audit rumpun lain.

## 2. Lensa kebenaran

Periksa seluruh394 Brief baru,78 Bab,bukan hanya subset fixture. Untuk tiap ID/label cek definisi,asumsi,langkah proof,contoh,Tujuan dan Catatan. Poin adalah langkah taskcard yang perlu dikembangkan penulis,bukan klaim naskah telah selesai. Notasi/Batas dibagi per Bab; nilai apakah cukup spesifik bagi unit dan apakah perlu tambahan definisi lokal. Jangan menilai lengkap hanya karena tujuh label ada.

Buku19:domain nonnol,cancellation,associate zero case,gcd versus Bézout,minimum ED→PID,ACC dan existence/uniqueness noncircular,Gauss dan lift tanpa mengasumsikan Bézout arbitrary UFD,dua model nonconverse,normalisasi unit/monik. Buku20:quotient irreducible,F[α]=F(α),basis/tower kedua arah,finite coefficient argument algebraicity,embedding extensions,splitting uniqueness untuk reducible,inseparability,perfect Frobenius,Zorn construction closure dan surjectivity uniqueness. Closure ditempatkan sebelum normality.

Buku21:embedding versus automorphism,Dedekind/Artin independent dari correspondence,arbitrary characteristic hanya finite normal separable,restriction onto hanya subfield normal; solvable series subnormal bukan semua subgroup normal dalam puncak. Periksa necessity radical via semua conjugate radicands,roots unity,quotient ke splitting field; converse cyclic prime resolvent lalu root-of-unity base change. Char0 wajib untuk iff. Verifikasi root count quintic dan group S5,serta bekal A5 dari Buku16. Buku22:cardinality versus characteristic,existence/unique splitting roots,finite cyclic group proof,irreducible versus primitive,β³ isomorphism dua quartic,divisibility subfields,minimal orbit,trace nonzero meski Tr1=0,norm onto.

Proof lokal dan koreksi source pada penutupan_celah_bukti_r04_19_22.md §2–6 adalah objek audit,bukan otoritas yang wajib diterima. Ledger membatasi pembacaan Judson satu karya; tidak ada independent theoretical triangulation atau Sage/GAP/Lean execution.

## 3. Lensa overlap dan kualitas

Periksa dalam Bab,antar Bab,empat buku,serta batas dengan17–18 dan pemilik lain. Recall quotient17–18 dan factoring Buku05 harus punya fungsi baru. ACC khusus PID tidak mengambil Noetherian umum Buku24. Pecahan domain alat lift,localization umum Buku25. Konstruksi field umum20 dan operasi finite22 berbeda tujuan. Kubik real20 untuk normality,21 untuk automorphism/fixed-field consequences. Grup solvable/A5 hanya bekal Buku16. Tidak mengimpor geometric constructions,polynomial codes,kriptografi atau infinite Galois topology.

Tujuan memakai pembuka seragam,Catatan menyorot langkah akhir task,Definisi/Batas dibagi per Bab,Poin dan Rumus saling terkait. Nilai kecukupan substansi nyata,bukan uniqueness string; temuan kosmetik dibedakan dari kehilangan isi. Graf pedagogis bukan bukti seluruh lemma dependency sudah lengkap. Periksa sendiri bekal theorem yang tidak ditandai oleh rantai sebelumnya.

## 4. Reproduksi dan batas mesin

Dari Executor jalankan `python3 bangun_r04_lanjutan.py validate`, `python3 uji_r04_lanjutan.py`, `git diff --check`. Untuk rebuild gunakan `python3 bangun_r04_lanjutan.py build`; penulisan target melewati module blueprint_tools di cwd pipeline_r04_lanjutan. Package R02 dan tools lama tetap hash-identical; tidak dipakai dengan guard dilonggarkan.

Cocokkan target/card hashes di laporan,ledger sumber dan review. Periksa baseline1001 berkas di luar scope dan appendix README lama. Export mirror spec. Parser target berbeda dari render tapi membandingkan nilai terhadap seed,bukan semantic audit independen.383 fixture subset,31 mutant,13 file idempotent; anchor teks bukan prover. Arithmetic sign quintic bukan bukti real root count penuh. Semua proof Zorn/Artin/radical iff tetap diperiksa manual.

## 5. Laporan dan keputusan

Setiap finding:ID,lensa,prioritas,path/ID Brief/label/baris,kutipan minimum,saksi atau alasan,dampak,perbaikan dan cara verifikasi. Laporkan coverage seluruh394 Brief,batas pembandingan195 Brief lama17–18,hasil kedua lensa,dan apa yang belum terverifikasi. Jangan mengubah PASS lokal menjadi lulus audit atau penutupan otomatis seluruh R04. Serah-terima memakai path lengkap laporan Auditor,branch,commit dan bagian sesuai Pasal40.
