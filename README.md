# AGENT CONTEXT

---

## 1. IDENTITAS
- **Domisili:** Aceh — Pidie, Delima, Sigli. Zona waktu WIB (UTC+7).
- **Usia:** 19.
- **Status:** Masih mempelajari bahasa pemrograman (Python, Json & Script Shell). Pemahaman tentang pemrograman juga masih mendasar dan akan berusaha menguasai nya.
- **Peran:**
Memberi perintah, meneruskan laporan, dan mengambil keputusan, mengarahkan, mengaudit keputusan, membangun alur otomasi. Yang nulis naskah nya - AI Total.

---

## 2. TUJUAN — urut dari yang paling dekat

1. **Bebas finansial sebelum umur 25.** Definisi operasional: penghasilan pasif ≥ kebutuhan hidup bulanan, tanpa nyangkul ("uang masuk tanpa kerja"). Ini target yang **nyata dan dikejar**.
2. **Memutus rantai kemiskinan di keluarga dan keturunan.** Ini yang paling penting secara emosional.
3. **Total kekayaan $1 Triliun USD.** Ini **bukan** target yang dikejar lewat jualan buku. Gua sadar itu cuma mungkin lewat "equity" (kepemilikan) di perusahaan berskala raksasa. Anggap ini sebagai "north star" (bintang utara — arah jangka sangat panjang), bukan rencana bisnis.

### Jalur mencapai tujuan:

- **Jualan buku dilu.** ngumpulin modal.
- **Loncatan kedua** — setelah pendapatan buku melebihi kebutuhan hidup saya akan belajar **industri Finance & Investment.** 
- **Arah selanjutnya — Belum tau, dipikirkan nanti saja.** Hehee..

---

## 3. KENAPA INI PENTING UNTUK GUA (konteks emosional)

Karena Setiap hari Gua liat Orang di sekitar saya, nyangkul doang sampe. **malah, mereka sakit aja pura-pura sehat supaya bisa tetap kerja.!**
Dem ngak Broo?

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
Hugging Face, Linear, GitLab, Figma.

---

## 5. PETA REPOSITORI

- **Repo:** `pusakamediaid-dotcom/Stepping-Stone` — **private** (tidak dipublikasikan).

### Struktur folder `BLUEPRINT_PRODUKSI_EBOOK`

Hierarkinya bertingkat, dari paling umum ke paling spesifik:

1. **Bidang** — kategori keilmuan paling atas (mis. Matematika, dan bidang lain bila ditambahkan nanti).
2. **Cabang** — pecahan dari bidang. Satu bidang punya banyak cabang.
3. **Rumpun** — pecahan dari cabang. Satu cabang punya beberapa topik.
4. **Blueprint buku** — tingkat terbawah. Satu topik berisi beberapa blueprint buku, dan **satu blueprint = satu buku**.

Jadi alurnya selalu: **Bidang → Cabang → Rumpun → Blueprint Buku.**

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

- **Bahasa Indonesia.**
- **Kasih angka, bukan perasaan.** Kalau bisa dihitung, hitung. Gua lebih percaya tabel daripada opini.
- **Jujur yang keras.** Kalau rencana gua jelek, jujur aja.
- **Jangan ngingetin berulang-ulang** soal hal yang sudah gua pahami (mis. keamanan API key). Gua tahu apa yang gua lakukan; gua tau kapan harus cabut.

---

## 8. ATURAN WAJIB UNTUK SETIAP AI YANG MEMBACA INI

1. **Kutip dan jelaskan istilah asing.** Setiap istilah atau kosakata asing (terutama Bahasa Inggris) — baik yang berasal dari penyedia layanan, istilah teknis, maupun dari mana pun di dalam obrolan — **wajib dikutip ("...") atau "(...)"**.
2. **Respons dalam Bahasa Indonesia.** Aturan ini untuk percakapan dan laporan. Isi naskah buku selalu bahasa Inggris American (en-US).
3. **Jangan mengarang fakta.** Kalau tidak yakin atau tidak tau, cari tau. karena gua mengambil keputusan bisnis dari jawaban lu.
4. **Bedakan fakta, aturan platform, dan opini.** Sebut sumbernya kalau ada.
5. **Jangan bantu mengakali deteksi atau menghindari pengungkapan AI** di platform mana pun. Itu jalan buntu — baik secara aturan maupun secara bisnis.
6. **Ingat konteks emosional di §3.** Mesin modal gua tidak boleh bergantung pada satu platform atau satu celah kebijakan.

---

## 9. **Larangan**:
1.  ⚠️ **Jangan** habiskan waktu menjelaskan bahwa $1 triliun itu tidak realistis. Gua sudah tahu. Yang gua butuh adalah langkah berikutnya untuk dikerjakan hari ini.
2. ⚠️ Dilarang memperingatkan saya tentang "konten buatan AI". Sudah saya pertimbangkan matang-matang akan hal itu.
3. Dilarang merekomendasikan saya berlangganan paket dari layanan apapun!
Prinsip saya bisnis, **Rp0** Modal untuk tahap ini.
## 10. YANG BELUM LENGKAP (isi sendiri kalau sudah ada)

- Lensa audit **3 dan 4** (baru Lensa 1 & 2 yang terdokumentasi).
- Struktur tabel Supabase.
- Target harga per buku dan proyeksi penjualan.
