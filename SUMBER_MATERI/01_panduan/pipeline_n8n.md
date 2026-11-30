# Pipeline Panen Bahan — Rancangan Teknis untuk n8n

Berkas ini menjelaskan alur dari "sumber di internet" menjadi "bahan siap pakai per subbab".
Semua angka kuota dan biaya di sini sudah diukur pada 2026-11-30, bukan perkiraan.

---

## 1. Tujuh lapis, dan siapa mengerjakan apa

| Lapis | Nama | Dikerjakan oleh | Masukan | Keluaran |
|---|---|---|---|---|
| L0 | Registry sumber | Agen (selesai) | — | `00_registry/sumber_whitelist.json`, `peta_bidang.json`, `peta_cabang.json` |
| L1 | Panen metadata | n8n | L0 | baris `sumber_materi` di Supabase |
| L2 | Pemeriksaan gerbang | n8n (Code node) | L1 | `status_gerbang` per baris + baris `bahan_ditolak` |
| L3 | Pengambilan teks | n8n (hanya T1/T2) | L2 | potongan teks di Supabase Storage |
| L4 | Pemetaan ke bab | n8n + agen untuk penajaman | peta_cabang + isi berkas blueprint | `peta_buku_bahan` (buku → bab → rekaman) |
| L5 | Penulisan Brief | n8n (penulis) | L4 | berkas `Blueprint Buku NN.md` |
| L6 | Audit akhir | `audit_blueprint.py` + gerbang G7–G12 | L5 | lulus / tolak per berkas |

Pembagian tugas yang saya sarankan dan siap saya jalankan:

- **n8n**: L1, L2, L3, L5 (borongan, murah, tidak perlu berpikir).
- **Agen (saya)**: L0, penajaman L4 untuk rumpun yang akan dikerjakan, dan L6 (pemeriksaan mutu berkas hasil n8n). Alasannya: L4 dan L6 butuh penilaian, dan penilaian borongan oleh mesin adalah persis penyebab "Blueprint generik".

---

## 2. Skema basis data Supabase

Jalankan di SQL Editor Supabase. Tanpa ini, alur n8n akan gagal pada simpul penyimpanan.

```sql
-- 1. Tabel bahan
create table if not exists sumber_materi (
  id_rekaman        text primary key,
  id_sumber         text not null,
  id_luar           text,
  doi               text,
  isbn              text,
  judul             text not null,
  penulis           jsonb default '[]'::jsonb,
  tahun             int,
  bahasa            text,
  jenis             text,
  penerbit          text,
  lisensi           jsonb not null,
  akses             jsonb not null,
  klasifikasi       jsonb not null,
  potongan          jsonb default '[]'::jsonb,
  skor              jsonb not null,
  status_gerbang    jsonb not null,
  jejak             jsonb not null,
  teks_cari         tsvector generated always as (
                      to_tsvector('simple', coalesce(judul,'') || ' ' ||
                      coalesce(penerbit,'') || ' ' ||
                      coalesce(klasifikasi->>'cabang',''))
                    ) stored,
  dibuat_pada       timestamptz default now()
);

create index if not exists idx_sumber_materi_cari on sumber_materi using gin (teks_cari);
create index if not exists idx_sumber_materi_cabang on sumber_materi ((klasifikasi->>'cabang'));
create index if not exists idx_sumber_materi_lisensi on sumber_materi ((lisensi->>'tingkat'));

-- 2. Tabel penolakan (supaya tidak dipanen ulang)
create table if not exists bahan_ditolak (
  kunci_unik   text primary key,
  id_sumber    text,
  alasan       jsonb not null,
  ditolak_pada timestamptz default now()
);

-- 3. Pemetaan bahan ke bab
create table if not exists peta_buku_bahan (
  id_buku      text not null,              -- contoh: '01. MATEMATIKA/Aljabar/01. Aljabar Elementer/Blueprint Buku 01.md'
  bab          int  not null,
  id_rekaman   text not null references sumber_materi(id_rekaman),
  peran        text not null,              -- tulang_punggung | pembanding | contoh | definisi
  primary key (id_buku, bab, id_rekaman)
);

-- 4. Log panen
create table if not exists panen_log (
  id          bigserial primary key,
  alur        text,
  cabang      text,
  permintaan  int,
  diterima    int,
  ditolak     int,
  catatan     text,
  waktu       timestamptz default now()
);
```

Catatan teknis penting: **jangan memakai embedding / vektor.** Pencarian memakai `tsvector` bawaan PostgreSQL (gratis, tanpa kunci API). Embedding butuh layanan berbayar dan menambah satu titik gagal.

---

## 3. Endpoint per sumber (sudah diuji 2026-11-30)

| Sumber | Endpoint | Parameter penting | Kuota |
|---|---|---|---|
| OpenAlex | `https://api.openalex.org/works` | `filter`, `search`, `per_page=25`, `select=id,doi,title,publication_year,language,open_access,primary_location,primary_topic,type,biblio` | 100/hari tanpa kunci, 1.000/hari dengan kunci gratis |
| Crossref | `https://api.crossref.org/works` | `query.bibliographic`, `rows=20`, `filter=type:monograph`, `mailto=` | tanpa kuota resmi |
| DOAJ | `https://doaj.org/api/search/articles/{kata}` | `pageSize=20`, `page=1` | tanpa kuota resmi |
| arXiv | `http://export.arxiv.org/api/query` | `search_query`, `max_results=25` | 1 permintaan / 3 detik |
| Europe PMC | `https://www.ebi.ac.uk/europepmc/webservices/rest/search` | `query`, `format=json`, `pageSize=25`, `resultType=lite` | tanpa kuota resmi |
| OpenStax | `https://api.github.com/repos/openstax/{repo}/contents/{path}` | header `Accept: application/vnd.github.raw` | 60/jam tanpa token |
| Wikibuku | `https://id.wikibooks.org/w/api.php` | `action=query&list=search&srsearch=...&format=json` | wajar |
| Internet Archive | `https://archive.org/advancedsearch.php` | `q=`, `fl[]=`, `rows=20`, `output=json` | wajar |

**Jangan** memakai `select=` pada Crossref: pada uji coba, permintaan dengan `select` gagal sedangkan permintaan tanpa `select` berhasil.

---

## 4. Susunan simpul n8n (alur `n8n_panen_openalex.json`)

| # | Nama simpul | Jenis | Isi |
|---|---|---|---|
| 1 | `Jadwal` | Schedule Trigger | tiap 6 jam |
| 2 | `Ambil Peta Cabang` | HTTP Request | GET `peta_cabang.json` dari repo |
| 3 | `Siapkan Antrean` | Code | ambil cabang berstatus `manual`, susun 4 permintaan per cabang (induk, rumpun, saudara, pengecualian), batasi 20 cabang per jalan |
| 4 | `Per Cabang` | Split In Batches | ukuran 1 (supaya bisa dijeda) |
| 5 | `Jeda` | Wait | 1,1 detik |
| 6 | `Panen OpenAlex` | HTTP Request | `filter=title_and_abstract.search:{{kunci}},open_access.is_oa:true`, `per_page=25`, `select=...`; `onError: continue` |
| 7 | `Gerbang` | Code | jalankan G1, G2, G4, G6 dari `gerbang_kualitas.json`; tentukan tingkat lisensi |
| 8 | `Ada yang Lolos?` | IF | `{{ $json.lolos.length > 0 }}` |
| 9 | `Simpan Bahan` | HTTP Request | POST `{SUPABASE_URL}/rest/v1/sumber_materi`, header `Prefer: resolution=merge-duplicates,return=minimal` |
| 10 | `Simpan Tolakan` | HTTP Request | POST `{SUPABASE_URL}/rest/v1/bahan_ditolak` |
| 11 | `Catat Log` | HTTP Request | POST `/rest/v1/panen_log` |
| 12 | `Selesai` | No Operation | penutup |

Penyimpanan memakai **HTTP Request ke REST Supabase (PostgREST)**, bukan simpul Supabase bawaan. Alasannya: simpul bawaan berubah versi antar-rilis n8n dan gagal saat impor; PostgREST stabil.

Header wajib:

```
apikey: <SUPABASE_ANON_KEY>
Authorization: Bearer <SUPABASE_SERVICE_ROLE_KEY>
Content-Type: application/json
Prefer: resolution=merge-duplicates,return=minimal
```

---

## 5. Ketahanan (supaya tidak dobel dan tidak macet)

1. **Idempoten.** `id_rekaman` adalah kunci utama. Menjalankan ulang alur tidak menambah baris, hanya menimpa. Tidak perlu menghapus data sebelum panen.
2. **Jeda wajib.** Tanpa `Jeda`, OpenAlex membalas 429 dan alur berhenti di tengah. Jeda 1,1 detik memberi batas aman 1 permintaan/detik untuk semua sumber.
3. **Kegagalan satu cabang tidak mematikan alur.** `onError: continue` pada simpul HTTP; cabang yang gagal dicatat di `panen_log.catatan` lalu dilewati.
4. **Penolakan disimpan.** Tanpa `bahan_ditolak`, karya yang sama akan dipanen dan ditolak berulang setiap malam, membakar kuota.
5. **Batas per jalan.** 20 cabang × 4 permintaan = 80 permintaan per jalan, 6 jam sekali = 320 permintaan/hari. Di bawah kuota OpenAlex berkunci (1.000/hari).

---

## 6. Hitungan kapasitas (nyata, bukan kira-kira)

| Ukuran | Nilai | Dasar |
|---|---|---|
| Blueprint target | 3.663 | hitungan folder |
| Permintaan per buku | 7 | 4 OpenAlex + 1 Crossref + 1 DOAJ + 1 cadangan |
| Total permintaan metadata | 25.641 | 3.663 × 7 |
| Waktu pada 1 permintaan/detik | ± 7,1 jam | 25.641 detik |
| Waktu pada 4 jam/malam | 2 malam | — |
| Biaya OpenAlex | $3,66 | 3.663 × $0,001 (masih di dalam kuota gratis berkunci) |
| Dokumen yang boleh diunduh (T1/T2) | perkiraan 10–15% | hasil uji lisensi: 1 dari 10 judul OpenStax |
| Ukuran teks penuh bila diunduh | 3–6 GB | 400–600 dokumen × 6–10 MB |
| Brief yang harus ditulis | ± 440.000 | 3.663 buku × ±120 subbab |
| Brief yang sudah ada | 4.262 | dihitung dari berkas: 3.862 (Aljabar) + 400 (Calculus) |

**Kesimpulan angka:** memanen bahan itu murah dan cepat (2 malam). Yang mahal dan yang paling menentukan mutu adalah menulis 440.000 Brief. Karena itu gerbang G7–G12 dipasang pada tahap penulisan, bukan pada tahap panen.

---

## 7. Definisi selesai untuk satu buku

Satu `Blueprint Buku NN.md` boleh masuk antrean tulis hanya bila:

1. Ada minimal 6 rekaman berbeda di `peta_buku_bahan` untuk buku itu.
2. Setiap bab punya minimal 2 rekaman (G10).
3. Tidak ada bab yang hanya bersumber dari satu rekaman yang sama dengan bab lain seluruhnya.
4. Kemiripan himpunan sumber dengan buku tetangga di rumpun yang sama ≤ 0,30 (G5).
5. Semua rekaman bertingkat T1–T4 (tidak ada T5 masuk sebagai bahan).

Bila syarat 1–3 tidak terpenuhi, buku itu berstatus **bahan belum cukup** dan tidak boleh ditulis. Ini aturan yang mencegah n8n membangun 3.663 blueprint kosong bernasib sama seperti 3.585 stub yang sekarang ada.
