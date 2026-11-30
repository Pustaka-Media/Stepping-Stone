# SUMBER_MATERI — Gudang Bahan Sebelum Menulis

Folder ini bukan tempat menulis Blueprint. Folder ini tempat menyimpan **bahan** yang membuat Blueprint tidak generik: sumber asli, penanda lisensi, dan peta bahan per bab.

Alasannya sederhana dan keras: selama ini 3.663 Blueprint dibangun dari kepala penulis, bukan dari bahan. Itu sebabnya 3.585 di antaranya berhenti sebagai kerangka kosong, dan 9 buku yang isinya lengkap pun masih gagal format. Bahan yang terdokumentasi memaksa penulis menyebut angka, prosedur, dan sumber — tiga hal yang tidak bisa dipalsukan.

---

## 1. Jawaban singkat: di mana bahannya dicari

Delapan pintu masuk yang sudah saya uji sendiri pada 2026-11-30, bukan dari ingatan:

| Sumber | Yang diambil | Status uji | Hasil uji |
|---|---|---|---|
| OpenAlex | metadata + tautan teks terbuka, 250 juta karya | **berhasil** | 222 buku berbahasa Indonesia bertipe buku dan akses terbuka untuk kata "aljabar"; 17.032 buku OA berbahasa Indonesia seluruhnya |
| Crossref | DOI resmi, buku ajar terbitan kampus Indonesia | **berhasil** | 545.137 hasil untuk "aljabar linear"; memuat monograf Umsida Press ber-DOI |
| DOAJ | artikel jurnal akses terbuka + kode subjek LCC | **berhasil** | 470 artikel untuk "aljabar" |
| arXiv | pradraf matematika, fisika, ilmu komputer | **berhasil** | 12.026 hasil untuk frasa "linear algebra" |
| OpenStax (GitHub) | teks penuh buku, sudah terpotong per bab | **berhasil** | 100 repositori terbaca; bundel Calculus 144.466 KB, College Algebra 197.465 KB, Anatomy & Physiology 511.024 KB |
| Europe PMC | biomedis, subset akses terbuka | **berhasil** | 162 hasil untuk "kardiologi" |
| Wikibuku Indonesia | istilah Indonesia baku | **berhasil** | hanya 28 halaman untuk "aljabar" — terlalu kecil untuk jadi tulang punggung |
| Internet Archive | buku ajar klasik domain publik | **berhasil** | 19.707 teks berjudul memuat "algebra" |
| DOAB, OAPEN, GARUDA, Semantic Scholar | buku akademik OA, artikel Indonesia | **gagal diuji dari lingkungan saya** | harus diuji dari n8n sebelum dipakai |

Rincian endpoint, kuota, dan parameter ada di `00_registry/sumber_whitelist.json`. Jangan menambah sumber tanpa mendaftarkannya di sana lebih dulu; sumber di luar daftar tidak melewati gerbang lisensi.

---

## 2. Temuan yang mengubah rencana

Saya memeriksa berkas `LICENSE` pada 10 repositori OpenStax satu per satu. Hasilnya:

| Lisensi | Jumlah judul | Boleh disalin untuk produk berbayar |
|---|---:|---|
| CC BY-NC-SA 4.0 | 9 | tidak |
| CC BY 4.0 | 1 (`osbooks-physics`) | ya |

Lalu saya panen 7 rekaman nyata untuk cabang Aljabar dari 4 sumber berbeda, dan memeriksa tingkat lisensinya:

| Tingkat | Jumlah | Arti |
|---|---:|---|
| T1 (domain publik / CC0) | 0 | boleh disalin bebas |
| T2 (CC BY) | 0 | boleh disalin dengan atribusi |
| T4 (akses terbuka tanpa lisensi tegas) | 6 | boleh dirujuk, **tidak boleh disalin** |
| T5 (tertutup) | 1 | ditolak |

**Kesimpulan yang harus Anda terima sekarang:** rencana "panen bahan terbuka lalu jadikan bahan bangun" tidak bisa berjalan sebagai penyalinan. Hampir semua bahan berbahasa Indonesia yang berstatus akses terbuka **tidak membawa lisensi yang membolehkan penyalinan**. (`Open access` artinya "boleh dibaca", bukan "boleh diambil".)

Yang masih tetap sah dan sangat berguna dari bahan T4:

1. **Peta cakupan** — memastikan setiap bab buku kita membahas hal yang memang ada di lapangan, bukan karangan.
2. **Angka dan nama** — definisi, notasi, rumus, dan prosedur baku tidak dilindungi hak cipta; yang dilindungi adalah susunan kalimatnya.
3. **Bukti kekhususan** — nama penulis, tahun, halaman, pasal, dan hasil penelitian. Inilah yang membedakan Brief berisi dari Brief kosong.

Jadi bahan dipakai untuk **menentukan isi dan menyebut sumber**, bukan untuk **menyalin kalimat**. Gerbang G7 dan G12 di `00_registry/gerbang_kualitas.json` menegakkan aturan itu secara mekanis.

---

## 3. Kelangkaan bahan per bidang (terukur, 2026-11-30)

Angka = karya akses terbuka bertipe buku di OpenAlex dibagi jumlah Blueprint bidang itu. Nilai di bawah 2 berarti bahan terbuka lebih sedikit daripada jumlah buku yang harus dibangun.

| Bidang | Blueprint | Karya OA | Rasio | Lapis |
|---|---:|---:|---:|---|
| 01. MATEMATIKA | 500 | 10.146 | 20,29 | A |
| 02. TEKNIK MESIN | 489 | 422 | **0,86** | C |
| 03. FISIKA | 407 | 5.936 | 14,58 | A |
| 04. KELISTRIKAN | 289 | 411 | **1,42** | C |
| 05. KEDOKTERAN DAN ILMU KESEHATAN | 420 | 6.961 | 16,57 | A |
| 06. BIOLOGI | 257 | 5.296 | 20,61 | A |
| 07. KIMIA | 218 | 3.830 | 17,57 | A |
| 08. ILMU KOMPUTER | 265 | 1.815 | 6,85 | B |
| 09. ILMU LINGKUNGAN | 211 | 585 | 2,77 | B |
| 10. TEKNIK SIPIL | 196 | 679 | 3,46 | B |
| 11. PENDIDIKAN | 162 | 33.055 | 204,04 | A |
| 12. PSIKOLOGI | 249 | 5.185 | 20,82 | A |

Dua hal yang perlu diucapkan lurus:

- **Teknik Mesin punya Blueprint terbanyak (489 buku, 13,4% seluruh target) tetapi bahan terbukanya paling tipis (0,86 karya per buku).** Di bidang inilah risiko "Blueprint generik" paling besar. Bidang ini harus jadi prioritas terakhir, bukan pertama.
- Angka Pendidikan (204,04) terlihat luar biasa, tetapi istilah `education` ikut menangkap buku kedokteran dan teknik yang memuat kata pendidikan. Jangan percaya angka itu tanpa penyaringan lanjutan.

---

## 4. Isi folder

```
SUMBER_MATERI/
├─ README.md                          berkas ini
├─ 00_registry/
│  ├─ sumber_whitelist.json           13 sumber: endpoint, kuota, lisensi, status uji
│  ├─ peta_bidang.json                12 bidang: LCC, sumber utama, cara pakai, larangan
│  ├─ peta_cabang.json                95 cabang + 578 rumpun + jumlah buku + kunci pembeda
│  ├─ skema_rekaman.json              JSON Schema satu rekaman bahan
│  └─ gerbang_kualitas.json           12 gerbang (G0-G12) + 15 frasa terlarang
├─ 01_panduan/
│  ├─ pipeline_n8n.md                 DDL Supabase, endpoint, simpul, ketahanan, kapasitas
│  └─ n8n_panen_openalex.json         alur n8n siap impor (13 simpul, sudah diuji)
├─ 02_pilot_01_aljabar_elementer/
│  ├─ peta_materi.json                peta bahan 19 bab Buku 01 + status per bab
│  └─ contoh_rekaman.jsonl            7 rekaman nyata, lolos validasi skema
├─ 03_korpus/                         tempat teks penuh (di luar Git, lihat README-nya)
├─ BAHAN_PEMBANGUNAN_BLUEPRINT/       cermin struktur untuk n8n (lihat README-nya)
│  ├─ manifest.json                   12 bidang, 95 cabang bernomor, 578 rumpun, 3.663 slot
│  └─ <bidang>/<nn. cabang>/<rumpun>/
│     ├─ _indeks_bahan.json           daftar buku + status + nama berkas bahan
│     └─ Blueprint Buku NN.bahan.json diisi n8n (1 contoh sudah ada)
└─ alat/                              dua skrip pembangun, keduanya idempoten
   ├─ bangun_peta_cabang.py
   └─ bangun_bahan_folder.py
```

Perintah untuk membangun ulang `peta_cabang.json` setelah struktur blueprint berubah:

```bash
python3 SUMBER_MATERI/alat/bangun_peta_cabang.py    # 95 cabang + 578 rumpun
python3 SUMBER_MATERI/alat/bangun_bahan_folder.py   # cermin BAHAN_PEMBANGUNAN_BLUEPRINT
```

Keluaran `peta_cabang.json`: 12 bidang, 95 cabang, 578 rumpun, 3.663 buku, 8 rumpun sudah berbahan, 15 cabang berstatus pemetaan manual.

Keluaran `BAHAN_PEMBANGUNAN_BLUEPRINT`: 578 berkas indeks, 3.663 slot bahan, 1 contoh bahan terisi. Kedua skrip tidak pernah menghapus berkas bahan hasil n8n.

---

## 5. Lima mekanisme anti-generik, anti-tumpang-tindih, anti-duplikat

| Kode | Mekanisme | Angka ambang |
|---|---|---|
| G5 | Kemiripan himpunan sumber antar-buku sekumpulan (`Jaccard`) | ≤ 0,30; bila lebih, buku kedua wajib menambah 3 sumber baru |
| G6 | Kunci unik rekaman: DOI → ISBN → hash judul+tahun+penulis | tidak boleh ada dua baris dengan kunci sama |
| G7 | Setiap Brief wajib memuat sumber | ≥ 1 sumber T1/T2 atau ≥ 2 sumber T4 dengan lokasi |
| G9 | Kemiripan teks Brief bertetangga (`shingle` 5 kata) | ≤ 0,20 dalam buku; ≤ 0,15 antar-buku serumpun |
| G11 | Jumlah subbab antar-bab tidak boleh seragam seluruhnya | rentang 5–7 subbab, minimal 2 nilai berbeda |

Tambahan yang tidak boleh dilewatkan: **kunci pengecualian per cabang** (G2). Cabang Aljabar mengecualikan "kalkulus", "aritmetika sekolah dasar", "trigonometri", "statistika"; cabang Topologi mengecualikan "topologi jaringan komputer". Tanpa kunci pengecualian, dua cabang bersaudara akan memanen karya yang sama dan menghasilkan dua buku bersaudara yang isinya kembar.

---

## 6. Hasil uji hari ini (bukti, bukan janji)

| Yang diuji | Cara | Hasil |
|---|---|---|
| Skema rekaman | `jsonschema` Draft 2020-12 terhadap 7 rekaman | 7 valid, 0 galat |
| Silang rujukan | semua `id_rekaman` di peta_materi harus ada di jsonl | 0 rujukan menggantung |
| Logika simpul n8n | menjalankan JS simpul `Siapkan Antrean` dan `Gerbang` dengan data tiruan berbentuk asli | 3 kueri tersusun; tingkat lisensi terbaca benar (T2, T3, T4); 1 rekaman ditolak tepat oleh G2b karena judul memuat kata terlarang cabang |
| Kelengkapan alur n8n | pembacaan ulang berkas | 13 simpul, 12 sambungan, JSON sah |

Uji n8n dijalankan di luar n8n memakai Node.js 22 pada data tiruan. Artinya: **logika lolos uji, impor ke n8n belum.** Setelah Anda impor, jalankan sekali dengan `Execute Workflow` dan kirimkan keluaran simpul `Gerbang`.

---

## 7. Kapasitas: angka, bukan perasaan

| Ukuran | Nilai |
|---|---:|
| Blueprint target | 3.663 |
| Permintaan API per buku | 7 |
| Total permintaan | 25.641 |
| Waktu panen pada 1 permintaan/detik | ± 7,1 jam |
| Biaya OpenAlex | $3,66 (masih di dalam kuota gratis berkunci) |
| Brief yang sudah ada di repo | 4.262 dari ± 440.000 (0,97%) |
| Dokumen yang boleh diunduh (perkiraan) | 10–15% dari 25.641 |

Panen bahan selesai dalam hitungan malam. Menulis 437.738 Brief sisanya adalah pekerjaan yang jauh lebih besar, dan di situlah mutu ditentukan. Jangan tertukar antara "sudah punya bahan" dan "sudah punya buku".

---

## 8. Batas yang saya pegang

1. Saya tidak menyalin teks dari sumber T3, T4, atau T5 ke dalam Blueprint. Yang saya bawa hanya peta cakupan, angka, nama, dan nomor halaman.
2. Saya tidak menulis Brief tanpa sumber. Bila bahan tidak ada, bab ditandai `bahan tidak tersedia` dan buku ditahan. Menulis dengan karangan lebih merusak daripada tidak menulis.
3. Saya tidak mengklaim sumber yang belum saya uji sebagai "siap pakai". DOAB, OAPEN, GARUDA, dan Semantic Scholar berstatus `gagal_diuji` sampai ada bukti sebaliknya.
4. Saya tidak memakai vektor/embedding. Pencarian memakai `tsvector` PostgreSQL yang gratis dan tanpa kunci API.

---

## 9. Ronde berikutnya (menunggu perintah Anda)

| Ronde | Isi | Perkiraan hasil |
|---|---|---|
| R1 | Impor `n8n_panen_openalex.json`, jalankan 1 kali, perbaiki bila ada galat, buat tabel Supabase dari DDL | alur panen hidup |
| R2 | Panen penuh cabang Aljabar (38 buku, 7 rumpun) | ± 270 rekaman, hitungan tumpang tindih nyata |
| R3 | Saya susun peta bahan per bab untuk 7 rumpun Aljabar dan tandai buku mana yang sudah layak ditulis | daftar buku layak vs ditahan |
| R4 | Tulis ulang 5 buku Aljabar yang gagal format (Buku 23–27) memakai bahan dari R2, dengan gerbang G7–G12 aktif | 5 buku naik dari "perlu revisi" ke lulus |
| R5 | Bidang berikutnya menurut lapis bahan, bukan menurut urutan abjad | — |

Ronde 4 sengaja dipilih lebih dulu daripada mengejar bidang baru: 5 buku itu sudah punya 495 Brief lengkap dan hanya gagal format. Memperbaikinya memberi kemenangan cepat yang nyata, bukan menambah 400 stub baru.
