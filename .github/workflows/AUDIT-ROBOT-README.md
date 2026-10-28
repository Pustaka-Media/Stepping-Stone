# Robot Penjaga Gerbang Blueprint

**1 robot, 2 file, 1 folder.** Menolak merge kalau blueprint melanggar Memori Induk
(Pasal 3A layout, Pasal 6 jumlah bab, Pasal 7 jumlah subbab, Pasal 8 label Brief).

Robot ini **hanya memeriksa**. Tidak pernah menulis atau mengubah blueprint —
sesuai aturan Operator bahwa penulisan tetap lewat `python3 -m blueprint_tools run`.

---

## 1. Isi paket (semua di dalam `.github/workflows/`)

| Berkas | Fungsi |
|---|---|
| `.github/workflows/audit_blueprint.py` | Mesin pemeriksa (Python murni, tanpa library tambahan) |
| `.github/workflows/audit_rules.json` | Semua angka & aturan. **Di sini tempat menambah aturan baru** |
| `.github/workflows/audit-blueprint.yml` | Robot GitHub Actions yang menolak merge |
| `.github/workflows/AUDIT-ROBOT-README.md` | Dokumen ini |
| `.github/workflows/LAPORAN-AUDIT-2026-10-28.md` | Hasil audit 500 berkas |

## 2. Cara pasang (10 menit, sekali saja)

```text
1. Berkas sudah ada di repo, semuanya di dalam .github/workflows/
   (sudah di-merge ke main lewat PR #22).

2. Push ke main.

3. Buka: Settings → Branches → Add branch protection rule
   - Branch name pattern : main
   - Centang "Require status checks to pass before merging"
   - Pilih status check  : "Periksa kepatuhan blueprint"

4. Selesai. Mulai sekarang setiap PR yang menyentuh BLUEPRINT_PRODUKSI_EBOOK
   akan diperiksa otomatis. Kalau ada ERROR, tombol merge dikunci.
```

## 3. Cara pakai manual (tanpa GitHub)

Jalankan dari **akar repo**.

```bash
# audit seluruh blueprint
python3 .github/workflows/audit_blueprint.py --config .github/workflows/audit_rules.json

# audit satu berkas
python3 .github/workflows/audit_blueprint.py "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/01. Aljabar Elementer/Blueprint Buku 01.md"

# audit hanya yang berubah (seperti di PR)
python3 .github/workflows/audit_blueprint.py --changed-only --config .github/workflows/audit_rules.json

# simpan hasil untuk alat lain
python3 .github/workflows/audit_blueprint.py --format json --out hasil.json --config .github/workflows/audit_rules.json
python3 .github/workflows/audit_blueprint.py --format md   --out ringkasan.md --config .github/workflows/audit_rules.json
```

Kode keluar: **0 = lulus** (boleh merge), **1 = ditolak**, **2 = salah konfigurasi**.

## 4. Cara menambah aturan baru (tanpa menyentuh kode)

Semua aturan tambahan ditulis di `audit_rules.json`, bagian `aturan_tambahan`.
Robot langsung memakainya.

Tipe yang sudah tersedia:

| tipe | Arti | Parameter |
|---|---|---|
| `larang_regex` | Pola ini TIDAK boleh muncul | `pola` |
| `wajib_regex` | Pola ini WAJIB muncul | `pola` |
| `larang_kata` | Kata ini TIDAK boleh muncul | `kata` (daftar) |
| `wajib_kata` | Kata ini WAJIB muncul | `kata` (daftar) |
| `min_kata` | Panjang minimum berkas | `nilai` |

Contoh menambah aturan:

```json
{
  "id": "010",
  "nama": "Setiap buku wajib menyebut prasyarat",
  "tipe": "wajib_regex",
  "pola": "\\*\\*Keterkaitan:\\*\\*",
  "pesan": "Blueprint tidak menyebut keterkaitan dengan buku sebelumnya.",
  "tingkat": "ERROR"
}
```

`tingkat`: `ERROR` = menolak merge, `WARN` = cuma dilaporkan.

## 5. Daftar kode pelanggaran

| Kode | Arti |
|---|---|
| `P3A-02` | Judul buku tidak ditulis sebagai `# judul` di baris pertama |
| `P3A-05` | Tidak ada `## Daftar Bab Buku NN` |
| `P3A-07` | Nomor di H2 tidak sama dengan nomor di nama berkas |
| `P6-01` | Tidak ada bab sama sekali |
| `P6-02` | Nomor bab tidak berurutan 1..N |
| `P6-03` | Jumlah bab di luar 18–24 |
| `P7-01` | Bab tanpa subbab |
| `P7-02` | Jumlah subbab di luar 5–7 |
| `P7-03` | Huruf subbab tidak berurutan A, B, C… |
| `P7-04` | Semua bab berjumlah subbab sama (Pasal 7 wajib variasi) |
| `P8-01` / `P8-02` | Subbab tanpa Brief / punya lebih dari 1 Brief |
| `P8-03` | Label Brief ada yang hilang |
| `P8-08` | Tujuan / Poin bahasan / Batas & asumsi masih `—` |
| `P8-09` | Brief generik ("Jelaskan konsep dasar", dll.) |
| `P8-10` | Brief masih memakai **10 komponen lama** yang sudah dihapus Pasal 8 |
| `P11-01` | Toggle `<details>` tidak seimbang |
| `STUB` | Berkas < 1000 byte — masih tulang kosong |
| `REPO-01` | Judul buku duplikat antar berkas |

## 6. Batas kejujuran robot ini

- Yang diperiksa **struktur & kelengkapan**, bukan **kebenaran matematika** isi Brief.
  Mutu substansi tetap tugas Auditor.
- Kalau gaya penulisan blueprint berubah (misalnya ringkasan bab bukan lagi
  `<strong>Bab N: …</strong>`), robot harus ikut disesuaikan. Jangan dilonggarkan
  aturannya — sesuaikan polanya.
- Melonggarkan validator dilarang Memori Induk (Bagian 3A butir 17). Karena itu
  skrip ini menolak opsi `--lenient-empty`.

## 7. Kapan robot menggagalkan build

| Kejadian | Perilaku |
|---|---|
| Pull request yang menyentuh blueprint | **Gagal (merah) kalau ada ERROR** — tombol merge terkunci |
| Run manual (`workflow_dispatch`) | Sama seperti PR: gagal kalau ada ERROR |
| Push ke `main` | **Hanya melapor** (kuning), tidak menggagalkan build |

Alasannya: saat kode sudah masuk `main`, menggagalkan build tidak mencegah apa pun —
hanya membuat `main` merah permanen sampai 467 berkas dibenerin. Gerbang yang
sebenarnya menjaga adalah status check di pull request.

Kalau kamu tetap ingin `main` ikut merah, ubah langkah **Putusan akhir** di
`audit-blueprint.yml`: hapus blok `if [ "${{ github.event_name }}" = "push" ]`
sebelum `exit 0` terakhir.
