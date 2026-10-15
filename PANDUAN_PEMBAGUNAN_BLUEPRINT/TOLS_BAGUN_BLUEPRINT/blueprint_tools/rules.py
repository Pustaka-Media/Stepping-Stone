"""Aturan dan konstanta yang diambil dari PANDUAN_PEMBAGUNAN_BLUEPRINT.md.

Layout yang berlaku adalah layout Operator 2026-10-16: satu berkas memuat satu
buku, judul buku menjadi heading tingkat-1, lalu Bab, satu paragraf Catatan,
Subbab, satu paragraf Catatan, dan Brief sepuluh label.

Batas minimum mengikuti Pasal 6 (bab per buku) dan Pasal 7 (subbab per bab).
Jumlah yang lebih besar selalu diterima.

Pasal 5 (minimum 12 buku per file) DICABUT oleh Operator 2026-10-16 karena
bertentangan dengan struktur katalog per-buku; konstantanya dihapus dari sini
dan pemeriksaannya dikeluarkan dari validate.py. Bagian 3A aturan lama tentang
satu bagian teratas `DAFTAR JUDUL EBOOK` juga dicabut dan diganti.

Status 1.1.0 (ronde 12): perkara P-2 (laporan audit enam lensa ronde 12 T7-3)
DIPUTUS Operator 2026-10-17 dengan pilihan CABUT. Panduan diselaraskan pada
ronde yang sama sehingga tidak ada lagi teks normatif yang mewajibkan 12 buku
per file: baris 153 dan banner pasal dicabut menyebut pencabutan itu, butir 10
ketentuan jumlah bab tidak lagi merujuk Pasal 5, checklist Pemeriksaan
Struktural diganti satu berkas satu buku, dan instruksi kerja nomor 4 memakai
satu buku per berkas. Teks lama Pasal 5 disimpan sebagai catatan sejarah di
dalam blok yang sudah berbanner DICABUT. Konstanta `MIN_BUKU_PER_FILE` tidak
boleh dikembalikan tanpa putusan Operator yang baru, dan uji paket
`test_pasal_5_dicabut_tidak_ada_ambang_buku_per_file` menegakkannya.
"""

# Pasal 8: sepuluh komponen Brief, selalu dalam urutan ini.
BRIEF_LABELS = (
    "Tujuan",
    "Cakupan",
    "Kedalaman",
    "Istilah dan definisi",
    "Notasi",
    "Persamaan atau metode",
    "Asumsi dan batas",
    "Contoh penerapan",
    "Kesalahan umum",
    "Keterkaitan",
)

# Label paragraf tunggal di bawah judul Bab dan di bawah judul Subbab.
CATATAN_LABEL = "Catatan"

MIN_BAB_PER_BUKU = 15       # Pasal 6
MIN_SUBBAB_PER_BAB = 5      # Pasal 7
TARGET_SUBBAB_MAX = 7       # Pasal 7: sasaran 5-7; di atas itu hanya informasi
MAX_SUBBAB_PER_BAB = 26     # label huruf A-Z

MIN_TEXT_LEN = 25           # panjang minimum teks Brief dan Catatan
MIN_DUP_LEN = 30            # teks lebih pendek dari ini boleh berulang

# Pola yang tidak boleh muncul di isi.
FORBIDDEN_FRAGMENTS = ("…", "...")

# Kalimat Larangan Brief (Pasal 8), dicocokkan persis.
BANNED_SENTENCES = (
    "Jelaskan konsep dasar.",
    "Bahas materi secara lengkap.",
    "Berikan contoh yang relevan.",
    "Jelaskan penerapan dalam kehidupan sehari-hari.",
    "Uraikan teori dan rumus.",
    "Bahas kelebihan dan kekurangan.",
)
# Frasa templat yang tidak boleh muncul di bagian mana pun dari isi.
BANNED_PHRASES = (
    "Definisikan objek dan domain yang benar-benar digunakan",
)
