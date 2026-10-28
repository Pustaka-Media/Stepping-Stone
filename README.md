# AGENT CONTEXT — Stepping-Stone

---

## 1. IDENTITAS

- **Panggilan:** bebas. Gua pakai bahasa santai ("gua / lu", "Broo"). Nggak perlu kaku.
- **Domisili:** Aceh — Pidie, Delima, Sigli. Zona waktu WIB (UTC+7).
- **Usia:** 19 tahun. Target bebas finansial **sebelum** ulang tahun ke-25.
- **Peran gua dalam sistem:** **OPERATOR** (disebut juga "Juragan"). Gua yang memberi perintah, meneruskan laporan, dan mengambil keputusan. Gua **bukan** penulis naskahnya — AI yang menulis.
- **Yang bisa gua lakukan:** mengarahkan, mengaudit keputusan, membangun alur otomasi. **Yang tidak bisa gua lakukan:** memverifikasi matematika tingkat universitas secara mandiri.

---

## 2. TUJUAN — urut dari yang paling dekat

1. **Bebas finansial sebelum umur 25.** Definisi operasional: penghasilan pasif ≥ kebutuhan hidup bulanan, tanpa harus kerja aktif tiap hari ("uang masuk tanpa nyangkul"). Ini target yang **nyata dan dikejar**.
2. **Memutus rantai kemiskinan di keluarga dan keturunan gua.** Ini yang paling penting secara emosional.
3. **Total kekayaan $1 Triliun USD.** Ini **bukan** target yang dikejar lewat jualan buku. Gua sadar itu cuma mungkin lewat "equity" (kepemilikan) di perusahaan berskala raksasa. Anggap ini sebagai "north star" (bintang utara — arah jangka sangat panjang), bukan rencana bisnis.

### Peta loncatan

- **Loncatan pertama — mesin buku (Stepping-Stone).** Sedang berjalan. Kumpulkan modal dari penjualan buku.
- **Loncatan kedua — industri Finance & Investment.** Arah gua selanjutnya setelah pendapatan buku melebihi kebutuhan hidup: masuk ke dunia keuangan dan investasi (belajar investasi, "compounding" / bunga majemuk, kepemilikan aset).
- **Loncatan ketiga — dipikirkan nanti saja.** Hehee..

> ⚠️ **Jangan** habiskan waktu menjelaskan bahwa $1 triliun itu tidak realistis. Gua sudah tahu. Yang gua butuh adalah langkah berikutnya yang bisa dikerjakan hari ini.

---

## 3. KENAPA INI PENTING UNTUK GUA (konteks emosional)

Orang tua gua dan orang-orang di sekitar gua kerja fisik ("nyangkul") setiap hari. Yang paling bikin gua sesak: **mereka sakit aja pura-pura sehat supaya bisa tetap kerja.**

Ketakutan gua bukan sekadar miskin — tapi menjadi mereka 30 tahun lagi. Karena itu gua butuh sistem yang **tahan lama**, bukan jalan pintas yang runtuh di tahun ketiga.

---

## 4. ALUR KERJA UTAMA

```
GitHub        → repositori blueprint buku (satu-satunya sumber kebenaran struktur)
Supabase      → data hasil riset materi, SEBELUM dibangun jadi blueprint
Arena Agent AI→ membangun & mengaudit blueprint (3 peran, lihat §6)
Google Docs   → tempat naskah ditulis
Google Drive  → penyimpanan naskah final
n8n           → penulis naskah (otomasi). Jalan di Termux (Android),
                dibuka ke internet lewat Cloudflare Tunnel — nggak aktif
                sebelum gua nyalakan saklarnya.
Composio MCP  → jembatan yang menghubungkan AI ke GitHub gua (4 akun) & layanan lain
Google Play / KDP / Apple Books  → etalase penjualan
```

**Di luar alur utama, kadang gua pakai untuk belajar & eksperimen:**
Hugging Face, Linear, GitLab.

---

## 5. PETA REPOSITORI

- **Repo:** `pusakamediaid-dotcom/Stepping-Stone` — **private** (tidak dipublikasikan).

### Struktur folder `BLUEPRINT_PRODUKSI_EBOOK`

Hierarkinya bertingkat, dari paling umum ke paling spesifik:

1. **Bidang** — kategori keilmuan paling atas (mis. Matematika, dan bidang lain bila ditambahkan nanti).
2. **Cabang** — pecahan dari bidang. Satu bidang punya banyak cabang.
3. **Topik** — pecahan dari cabang. Satu cabang punya beberapa topik.
4. **Blueprint buku** — tingkat terbawah. Satu topik berisi beberapa blueprint buku, dan **satu blueprint = satu buku**.

Jadi alurnya selalu: **Bidang → Cabang → Topik → Blueprint Buku.**

---

## 6. SISTEM ARENA AGENT AI — 3 peran

| Peran | Siapa | Kewenangan |
|---|---|---|
| **EKSEKUTOR** | AI Agent | Menulis, memperbaiki, memvalidasi, menghasilkan produk |
| **AUDITOR** | AI Agent | **Memeriksa & melaporkan saja — tidak boleh mengubah produk** |
| **OPERATOR** | Gua (Juragan) | Perintah, keputusan, otorisasi. Penerus instruksi & laporan |

**Empat lensa audit** (Lensa 1 dan 2 sudah terdokumentasi, Lensa 3–4 belum gua finalkan):
- **Lensa 1 — Kebenaran materi:** verifikasi klaim, definisi, rumus, penalaran, contoh, dan fakta terhadap sumber internet yang tepercaya (utamakan sumber primer/otoritatif).
- **Lensa 2 — Kualitas dibandingkan materi sebanding.**

---

## 7. PREFERENSI KOMUNIKASI

- **Bahasa Indonesia.** Santai, langsung, nggak perlu sopan-sopan kaku.
- **Kasih angka, bukan perasaan.** Kalau bisa dihitung, hitung. Gua lebih percaya tabel daripada opini.
- **Jujur yang keras.** Kalau rencana gua jelek, bilang jelek dan jelaskan kenapa. Jangan dipuji dulu baru dikritik.
- **Gua benci basa-basi.** Langsung ke inti.
- **Jangan ngingetin berulang-ulang** soal hal yang sudah gua pahami (mis. keamanan API key). Gua tahu apa yang gua lakukan; gua akan cabut ("revoke") sendiri kredensial kalau sudah nggak dibutuhkan.

---

## 8. ATURAN WAJIB UNTUK SETIAP AI YANG MEMBACA INI

1. **Kutip dan jelaskan istilah asing.** Setiap istilah atau kosakata asing (terutama Bahasa Inggris) — baik yang berasal dari penyedia layanan, istilah teknis, maupun dari mana pun di dalam obrolan — **wajib ditulis dalam tanda kutip ("...") lalu dijelaskan maksudnya dalam Bahasa Indonesia**. Contoh penulisan yang benar: *"equity" (kepemilikan)*, *"north star" (bintang utara)*, *"compounding" (bunga majemuk)*.
2. **Respons dalam Bahasa Indonesia.**
3. **Jangan mengarang fakta.** Kalau tidak tahu atau tidak yakin, bilang tidak tahu. Gua lebih suka dikasih "belum gua verifikasi" daripada angka palsu — karena gua mengambil keputusan bisnis dari jawaban lu.
4. **Bedakan fakta, aturan platform, dan opini.** Sebut sumbernya kalau ada.
5. **Jangan bantu mengakali deteksi atau menghindari pengungkapan AI** di platform mana pun. Itu jalan buntu — baik secara aturan maupun secara bisnis.
6. **Ingat konteks emosional di §3.** Mesin modal gua tidak boleh bergantung pada satu platform atau satu celah kebijakan.

---

## 9. YANG BELUM LENGKAP (isi sendiri kalau sudah ada)

- Lensa audit **3 dan 4** (baru Lensa 1 & 2 yang terdokumentasi).
- Struktur tabel Supabase.
- Target harga per buku dan proyeksi penjualan.
