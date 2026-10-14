# WORKSPACE EXECUTOR — Status dan Inventaris

Folder ini adalah workspace Agent Executor yang membangun Blueprint, dipindahkan ke dalam repo
sesuai **aturan baru Operator (2026-10-15)**: workspace tidak lagi berada di direktori scratch
di luar repo. Alasan pemindahan terbukti pada hari yang sama: sandbox di-re-clone dan seluruh
direktori scratch (`~/kerja_blueprint/` dan `~/arsip_blueprint/`) lenyap.

Target produksi tetap: `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus.md`
Perkakas tetap: `PANDUAN_MENULIS_BLUEPRINT/TOLS_BAGUN_BLUEPRINT/` (dipanggil dengan
`python3 -m blueprint_tools`, dijalankan dari direktori perkakas itu)

## Inventaris

| Berkas | Status | Keterangan |
|---|---|---|
| `calc_b1.json` | PULIH PENUH | spec Buku 01 (24 bab, 120 subbab, 1200 Brief), hasil `export --buku 1`; `validate` = 0 ERROR, 0 WARN, 125 INFO |
| `b03_brief_01_02.py` | PULIH BYTE-EXACT | 100 field Bab 1–2 |
| `b03_brief_03.py` | PULIH BYTE-EXACT | 50 field Bab 3 |
| `b03_brief_04_06.py` | PULIH BYTE-EXACT | 150 field Bab 4–6 |
| `cek_sendiri.py` | PULIH, TERUJI IDENTIK | penegak Q8 a–k + R1 + R3; direproduksi pada `calc_b1.json` dan menghasilkan 9 kelas temuan yang sama persis dengan baseline (59, 1, 2, 96, 120, 77, 5, 43) serta `48 memblokir` |
| `suntik.py` | PULIH + PENGAMAN BARU | penyuntik idempoten `b03_brief_*.py` ke `calc_b3.json`; kini menolak berjalan bila indeks masih memuat penanda `PENDING_INDEKS_DARI_AUDITOR` |
| `rehitung_b03.py` | BELUM DIPULIHKAN | daftar rehitung 116 angka Bab 1–6 |
| `angka_acuan_b03.md` | BELUM DIPULIHKAN | tabel angka acuan §1–§14; §1–§10 ada di konteks, §11–§14 dapat dihitung ulang |
| `indeks_b03.py` | HILANG SEBAGIAN | Bab 1–7 dan seluruh META ada di konteks; **fokus/capaian/batas Bab 8–17 dan 50 judul subbab Bab 8–17 HILANG** |
| `calc_b3.json` | BELUM DIBANGUN ULANG | memerlukan `indeks_b03.py` lengkap lebih dulu |
| `daftar_tunggu_kluster1.md` | DAPAT DIBANGKITKAN ULANG | artefak M-4, diturunkan dari `calc_b1.json` + `cek_sendiri.py` |
| `INSTRUKSI_AUDIT_6_LENSA_B03.md` | BELUM DIPULIHKAN | isi lengkap ada di konteks percakapan dan sudah disampaikan ke Operator |
| `LAPORAN_RONDE_F-e5821b.md` | HILANG PERMANEN | sudah diserahkan ke Auditor lewat Operator pada rondenya |
| `PERMOHONAN_INSTRUKSI_AUDITOR_CALCULUS.md` | HILANG PERMANEN | sudah diserahkan |
| `LAPORAN_DAN_PERMOHONAN_INDEKS_BUKU03.md` | HILANG PERMANEN | sudah diserahkan |

## Bukti pemulihan 300 field

Transkripsi ulang dari konteks percakapan diverifikasi terhadap statistik yang tercatat sebelum
kehilangan. Keenam checksum cocok, sehingga isi field dinyatakan byte-exact:

    field dipulihkan : 300        (tercatat 300)
    total karakter   : 57157      (tercatat 57157)
    min / maks       : 87 / 444   (tercatat 87 / 444)
    rata-rata        : 190        (tercatat 190)
    karakter per bab : {1: 9586, 2: 9898, 3: 9460, 4: 9737, 5: 9308, 6: 9168}  (tercatat sama persis)

Docstring tiap berkas `b03_brief_*.py` ditambah catatan pemulihan, jadi hash berkas tidak sama
dengan hash sebelum kehilangan; yang terbukti identik adalah **isi 300 field**-nya.

## Yang menghambat kelanjutan Buku 03

Indeks final 17 bab Bagian 3 dari Auditor adalah bahan yang tidak dapat saya karang ulang.
Yang masih saya pegang: 17 judul bab, seluruh 10 label META, serta fokus/capaian/batas dan
35 judul subbab untuk Bab 1–7. Yang hilang: **fokus/capaian/batas Bab 8–17 dan 50 judul subbab
Bab 8–17**. Pembangunan Bab 7 ke bawah dapat diteruskan; Bab 8–17 memerlukan indeks itu
dikirim ulang oleh Auditor, atau perintah eksplisit Operator untuk menyusunnya sendiri.

## Kemajuan produksi

Buku 01: 24 bab selesai, ter-`run` ke `Calculus.md`, sha256 `59218501afbb20226723191311e6904746f8efb2b792adfcb364123496e0262b`.
Buku 03: 300 dari 850 field (35,3 %), Bab 1–6, belum di-`run` karena spec belum lengkap.
Buku 02: tertahan, menunggu tanda tangan Operator atas Q2 (judul buku).

## Pembaruan 2026-10-15 (ronde yang sama)

**Re-clone kedua pada hari yang sama.** Setelah commit `028e2f5` di-push, sandbox di-re-clone
lagi di tengah ronde: HEAD mundur ke `c04d78b` dan folder ini menjadi untracked. Kali ini
**nol kehilangan**: seluruh 243 berkas pada `028e2f5` diverifikasi identik blob-per-blob
(`git hash-object` vs `git rev-parse 028e2f5:<path>`) sebelum `git reset --hard 028e2f5`.
Catatan prosedur: `git diff --stat <commit>` **tidak** dapat dipakai untuk verifikasi ini
karena berkas untracked tidak terlihat olehnya dan hasilnya menipu (menampilkan 5.250 baris
penghapusan padahal isi disk utuh). Verifikasi wajib dilakukan per blob.

**Ejaan folder diperbaiki dari cabang ini** (commit `3dfc131`, perintah Operator: "Perbaiki
dari Cabang anda saja, jangan Commit ke main dulu!"): `WROKSPACE_EXECUTOR` -> `WORKSPACE_EXECUTOR`
dan `WROKSPACE_AUDITOR` -> `WORKSPACE_AUDITOR`, memakai `git mv` agar riwayat tersambung.
Path kerja Executor sekarang:

    PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/

**Ralat atas catatan Executor sendiri.** Baseline `cek_sendiri.py` pada Buku 01 sebelumnya
saya catat sebagai "401 temuan / 48 memblokir". Angka 401 itu **salah hitung**: daftar per
kelas yang saya catat sendiri (59 + 1 + 2 + 96 + 120 + 77 + 5 + 43) berjumlah **403**.
Reproduksi setelah pemulihan memberi `403 temuan, 48 memblokir` dengan sembilan kelas yang
cocok satu per satu, jadi perkakasnya identik dan yang keliru adalah catatan jumlahnya.
Kelas `Q8b Persamaan <90 karakter` bernilai 0 dan memang tidak dicetak, karena `defaultdict`
hanya memuat kelas yang punya temuan.

**Keputusan Operator atas indeks yang hilang: TUNDA.** Pemulihan perkakas dan pengerjaan
Bab 7 dilanjutkan; Bab 8-17 dihentikan sampai Auditor mengirim ulang indeks final Bagian 3
(fokus/capaian/batas Bab 8-17 dan 50 judul subbabnya). `suntik.py` diberi pengaman penanda
`PENDING_INDEKS_DARI_AUDITOR` agar spec setengah jadi tidak pernah tersuntik diam-diam.

## Pemeriksaan jejak indeks Buku 03 (2026-10-15, sesudah Pasal 39 disahkan)

Dicari di seluruh repo, bukan hanya di folder ini:

| Yang dicari | Perintah | Hasil |
| --- | --- | --- |
| `calc_b3.json` / `gabung_13.json` di riwayat | `git log --all --diff-filter=A -- '*calc_b3*' '*gabung_13*'` | kosong: tidak pernah di-commit |
| Blob menggantung | `git fsck --lost-found` | kosong |
| Reflog | `git reflog` | 5 entri, memperlihatkan `clone: from ...` lalu `checkout: moving from main to arena/...` lalu `reset: moving to 028e2f5` |
| Judul subbab di dalam berkas brief | `grep` pada `b03_brief_*.py` | tidak ada: berkas brief hanya memuat 10 label Brief, tidak memuat judul subbab |

**Kesimpulan: indeks Buku 03 tidak tersimpan di mana pun dalam repo.** Baris indeks Bagian 3
(fokus/capaian/batas per bab dan judul subbab) hanya pernah hidup di `calc_b3.json` pada
scratch di luar repo dan di dalam konteks percakapan.

Yang **masih dapat direproduksi** dari memori sesi: 17 judul bab Buku 03, seluruh 10 label
META, dan peta rujukan internal §3.3 (1->2; 4->6&14; 5->11; 6->7&8; 7->13; 8->9&16;
9->16&13; 10->9&12; 11->5&4; 12->4; 13->8,3&16; 14->Buku 27 & Buku 35; 15->14, Buku 26,
Buku 32 Bab 8; 16->Buku 35 Bab 3-7 & 8; 17->Buku 02 Bab 17).

Yang **tidak dapat direproduksi** dan tidak boleh dikarang: baris fokus/capaian/batas untuk
Bab 1 sampai 17, judul 35 subbab Bab 1-7, dan judul 50 subbab Bab 8-17. Tiga ratus field
Bab 1-6 yang sudah ditulis tetap sah sebagai isi, tetapi `calc_b3.json` tidak dapat
dibangun ulang secara setia tanpa baris indeksnya, dan `cek_sendiri.py` memeriksa panjang
fokus/capaian/batas pada indeks itu.

Catatan prosedural: temuan ini adalah alasan Pasal 39 huruf D.5 angka 1 mewajibkan spec JSON
hasil `export` disimpan di folder kerja. `calc_b3.json` tidak pernah di-commit, jadi ia
hilang bersama scratch.
