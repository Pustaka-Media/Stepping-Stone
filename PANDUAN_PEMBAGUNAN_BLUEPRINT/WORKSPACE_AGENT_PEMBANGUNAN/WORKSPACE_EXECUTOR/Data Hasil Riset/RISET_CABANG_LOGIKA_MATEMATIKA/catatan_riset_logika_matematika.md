# RISET CABANG LOGIKA MATEMATIKA — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_logika_matematika.json` (5 sumber, 34 buku/6 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Bahasa penalaran — proposisional → predikat → bukti → himpunan → relasi/fungsi → argumen; fondasi semua cabang Matematika

## 2. Miskonsepsi utama untuk Brief
- **01. Logika Proposisional**: p→q disamakan q→p (konvers); implikasi dianggap sebab-akibat temporal; p↔q dianggap sama dengan p→q
- **02. Logika Predikat dan Inferensi**: ∀x∃y = ∃y∀x; negasi kuantor lupa flip (¬∀=∃¬); modus ponens tertukar abduksi
- **03. Pembuktian Matematis**: induksi tanpa basis; bukti dengan contoh sebagai generalisasi; kontraposisi vs kontradiksi tertukar
- **04. Teori Himpunan**: A⊂A? (subset vs proper); ∅∈{∅} vs ∅⊂{∅} bingung; tak hingga = tak hingga (beda countability)
- **05. Relasi dan Fungsi**: relasi simetris dianggap antisimetris kebalikan; fungsi dianggap persamaan saja; bijektif cukup injektif (butuh surjektif juga)
- **06. Penalaran dan Argumen**: benar = valid (premis bisa salah tapi argumen valid); generalisasi tergesa; argumen melingkar (petitio principii)

## 3. Rumpun (6) — rincian di JSON `daftar_buku`
- **01. Logika Proposisional** (01-07)
- **02. Logika Predikat dan Inferensi** (08-13)
- **03. Pembuktian Matematis** (14-19)
- **04. Teori Himpunan** (20-25)
- **05. Relasi dan Fungsi** (26-30)
- **06. Penalaran dan Argumen** (31-34)

## 4. Batas utama
- ke Matematika Diskrit: kombinatorika & graf di Diskrit; Logika hanya fondasi hitung diskrit (kombinasi sebagai alat)
- ke Ilmu Komputer: logika informatika (pemrograman, SAT) → Ilmu Komputer; di sini teori murni
- ke Filsafat: epistemologi argumen filosofis bukan fokus; di sini argumen matematis formal

## 5. Celah
- C1: Logika modal & temporal — → Filsafat/Ilmu Komputer
- C2: Teori model & proof theory lanjut — S2

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `proposisi, konjungsi, disjungsi, implikasi, ekuivalensi, tautologi...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://archive-cds.telkomuniversity.ac.id/course/info.php?id=3152 — `hasil_pencarian_tercatat`
- **S2** — https://bimtek-spada.kemdikbud.go.id/lmsbimtek/course/index.php?categoryid=458 — `hasil_pencarian_tercatat`
- **S3** — https://mathweb.ucsd.edu/~sbuss/IntroMathLogic/Fullbook_Draft.pdf — `PERLU VERIFIKASI`
- **S4** — https://www.cl.cam.ac.uk/teaching/1213/DiscMathI/1213notes-mono.pdf — `PERLU VERIFIKASI`
- **S5** — https://en.wikipedia.org/wiki/Mathematical_logic — `PERLU VERIFIKASI`
