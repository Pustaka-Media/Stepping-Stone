# BAHAN_PEMBANGUNAN_BLUEPRINT — Cermin Struktur untuk n8n

Folder ini adalah cermin `BLUEPRINT_PRODUKSI_EBOOK` dengan **setiap cabang diberi nomor urut**. n8n membaca dan menulis bahan di sini; agen tidak menulis bahan di sini.

Alasannya: n8n butuh alamat yang pasti dan bisa diulang. Nama folder `Aljabar` tidak memberi urutan apa pun; `01. Aljabar` memberi urutan, dan tetap bisa dilacak balik ke folder aslinya lewat `path_blueprint` di dalam `_indeks_bahan.json`.

---

## 1. Pohon dan aturan penomoran

```
BAHAN_PEMBANGUNAN_BLUEPRINT/
├─ manifest.json                          ← peta lengkap untuk n8n
├─ 01. MATEMATIKA/
│  ├─ 01. Aljabar/
│  │  ├─ 01. Aljabar Elementer/
│  │  │  ├─ _indeks_bahan.json            ← dibuat generator, jangan diedit tangan
│  │  │  ├─ Blueprint Buku 01.bahan.json  ← diisi n8n
│  │  │  └─ Blueprint Buku 02.bahan.json  ← (belum ada)
│  │  └─ 02. Aljabar Linier/
│  └─ 02. Aritmatika/
└─ 02. TEKNIK MESIN/
   └─ 01. Konstruksi dan Perancangan Mekanikal/
```

| Tingkat | Sudah bernomor dari aslinya? | Tindakan |
|---|---|---|
| Bidang | ya (`01.` … `12.`) | dipakai apa adanya |
| **Cabang** | **tidak** | **diberi nomor urut di dalam bidangnya: `01.`, `02.`, …** |
| Rumpun | ya (`01.` di dalam cabang) | dipakai apa adanya |

Karena nomor cabang mengulang dari 1 di setiap bidang, `manifest.json` juga menyimpan **nomor global 1–95** (`nomor_cabang_global`) sehingga n8n bisa mengantre dengan satu urutan lurus tanpa memandang bidang.

| Bidang | Cabang | Nomor dalam bidang | Nomor global | Buku |
|---|---:|---|---:|---:|
| 01. MATEMATIKA | 14 | 01–14 | 1–14 | 500 |
| 02. TEKNIK MESIN | 6 | 01–06 | 15–20 | 489 |
| 03. FISIKA | 9 | 01–09 | 21–29 | 407 |
| 04. KELISTRIKAN | 7 | 01–07 | 30–36 | 289 |
| 05. KEDOKTERAN DAN ILMU KESEHATAN | 8 | 01–08 | 37–44 | 420 |
| 06. BIOLOGI | 8 | 01–08 | 45–52 | 257 |
| 07. KIMIA | 7 | 01–07 | 53–59 | 218 |
| 08. ILMU KOMPUTER | 8 | 01–08 | 60–67 | 265 |
| 09. ILMU LINGKUNGAN | 7 | 01–07 | 68–74 | 211 |
| 10. TEKNIK SIPIL | 7 | 01–07 | 75–81 | 196 |
| 11. PENDIDIKAN | 6 | 01–06 | 82–87 | 162 |
| 12. PSIKOLOGI | 8 | 01–08 | 88–95 | 249 |
| **Jumlah** | **95** | — | **1–95** | **3.663** |

Isi sekarang: 12 bidang, 95 cabang, 578 rumpun, 578 berkas `_indeks_bahan.json`, 3.663 slot buku, **1 bahan contoh** (`01. MATEMATIKA/01. Aljabar/01. Aljabar Elementer/Blueprint Buku 01.bahan.json`).

Nomor cabang diturunkan dari urutan abjad. **Bila kelak ada cabang baru disisipkan, nomor akan bergeser.** Karena itu jangan memakai nomor sebagai kunci permanen; kunci permanen tetap `path_blueprint` dan `id_cabang` pada `00_registry/peta_cabang.json`.

---

## 2. Dua jenis berkas, dua pemilik

| Berkas | Siapa yang menulis | Boleh diedit tangan? |
|---|---|---|
| `manifest.json` | `alat/bangun_bahan_folder.py` | tidak |
| `<rumpun>/_indeks_bahan.json` | `alat/bangun_bahan_folder.py` | tidak |
| `<rumpun>/Blueprint Buku NN.bahan.json` | **n8n** (dan agen untuk penajaman) | ya, tetapi lewat n8n |

Generator **tidak pernah** menghapus atau menimpa `Blueprint Buku NN.bahan.json`. Menjalankan ulang generator hanya menyegarkan indeks dan manifest.

---

## 3. Isi `_indeks_bahan.json`

Satu berkas per rumpun. n8n memakainya sebagai daftar kerja.

| Field | Arti |
|---|---|
| `bidang`, `cabang`, `rumpun` | nama asli (tanpa nomor) |
| `cabang_bernomor` | nama folder cabang, contoh `01. Aljabar` |
| `nomor_cabang_dalam_bidang`, `nomor_cabang_global` | dua penomoran |
| `path_blueprint` | alamat folder asli di `BLUEPRINT_PRODUKSI_EBOOK` |
| `path_bahan` | alamat folder cermin ini |
| `pola_berkas_bahan` | `Blueprint Buku {nn:02d}.bahan.json` |
| `jumlah_buku` | jumlah buku pada rumpun itu |
| `ringkasan.bab`, `.subbab`, `.brief` | isi blueprint yang sudah ada |
| `ringkasan.berbahan`, `.kerangka_bab`, `.kerangka_kosong` | sebaran status |
| `buku[].nama_blueprint` | berkas blueprint yang jadi sasaran |
| `buku[].nama_berkas_bahan` | berkas yang harus diisi n8n |
| `buku[].sudah_ada_bahan` | `true` bila bahan sudah ada |
| `buku[].status` | `berbahan` / `kerangka_bab` / `kerangka_kosong` |

Arti status: `berbahan` = sudah punya Brief; `kerangka_bab` = punya bab tetapi belum ada Brief (36 buku Calculus); `kerangka_kosong` = belum ada bab (3.585 buku).

---

## 4. Isi `Blueprint Buku NN.bahan.json`

Contoh nyata: `01. MATEMATIKA/01. Aljabar/01. Aljabar Elementer/Blueprint Buku 01.bahan.json`.

| Field | Isi |
|---|---|
| `buku` | path, judul, bidang, cabang, rumpun, jumlah bab/subbab, status audit struktur |
| `sumber_tersedia[]` | `id_rekaman`, judul, tahun, id_sumber, `tingkat_lisensi`, `boleh_disalin`, status gerbang, `bab_dilayani[]` |
| `bab[]` | nomor bab, judul, `kebutuhan_bahan`, `rekaman[]`, `jumlah_rekaman`, `kueri_disarankan[]`, `status` |
| `gerbang.G10_cakupan_per_bab` | `lulus`, `bab_gagal[]` |
| `keputusan` | `tulis` atau `tahan` |
| `alasan_keputusan` | kalimat sebab, bukan perasaan |
| `jejak` | tanggal, pelaku, berkas asal, versi skema |

Satu rekaman penuh mengikuti `00_registry/skema_rekaman.json`. Berkas bahan per buku hanya **meringkas** rekaman dan menambah pemetaan per bab; rekaman utuhnya tetap di Supabase.

Aturan ukuran: satu `Blueprint Buku NN.bahan.json` maksimal 200 KB. Teks penuh tidak boleh masuk ke berkas ini — tempatnya di Supabase Storage atau `03_korpus/` (di luar Git).

---

## 5. Alur baca-tulis untuk n8n

1. **Baca** `manifest.json` → ambil daftar cabang berurutan `nomor_cabang_global`.
2. **Saring** cabang yang `status_pemetaan` = `manual` pada `00_registry/peta_cabang.json`. Cabang berstatus `otomatis` belum punya kunci pengecualian, jadi berisiko memanen korpus cabang lain.
3. **Baca** `_indeks_bahan.json` pada setiap rumpun cabang itu.
4. **Saring** `buku[]` yang `sudah_ada_bahan` = `false`.
5. **Panen** bahan (lihat `01_panduan/pipeline_n8n.md`), lalu **tulis** `Blueprint Buku NN.bahan.json` di `path_bahan`.
6. **Jalankan ulang** generator supaya `sudah_ada_bahan` ikut berubah:

```bash
python3 SUMBER_MATERI/alat/bangun_bahan_folder.py
```

Hasil terakhir: `bidang=12 cabang=95 rumpun=578 buku=3663 indeks=578 bahan_ada=1`.

---

## 6. Aturan yang tidak boleh dilanggar

1. **Jangan menaruh teks penuh di folder ini.** Batas 200 KB per buku; teks penuh 3–6 MB per dokumen.
2. **Jangan mengganti nama folder bernomor secara manual.** Nomor adalah urutan antre. Ubah strukturnya di `BLUEPRINT_PRODUKSI_EBOOK`, lalu jalankan ulang generator.
3. **Tulis berkas secara atomik.** n8n menulis ke `NN.bahan.json.tmp` lalu ganti nama; jangan menulis langsung ke nama akhir, supaya berkas tidak pernah setengah jadi saat dibaca alur lain.
4. **Satu berkas satu buku.** Jangan menggabungkan beberapa buku dalam satu berkas.
5. **UTF-8 tanpa BOM.** n8n dan `json.load` sama-sama gagal membaca BOM di awal berkas.
6. **Jangan mengosongkan `sumber_tersedia`.** Berkas bahan tanpa satu pun sumber adalah tanda Brief akan dikarang; lebih baik berkasnya tidak ada.
7. **Hormati keputusan `tahan`.** Bila `keputusan` = `tahan`, n8n dilarang menulis ulang blueprint buku itu meskipun slotnya kosong.

---

## 7. Yang belum ada di sini (dan memang belum seharusnya)

- 3.662 berkas `Blueprint Buku NN.bahan.json` belum dibuat. Itu hasil panen, bukan hasil perintah satu kali.
- Belum ada teks penuh satu pun. Sesuai temuan lisensi: 0 dari 7 rekaman contoh boleh disalin.
- Belum ada berkas bahan untuk 36 buku Calculus yang sudah punya kerangka bab, karena panen belum dijalankan.
