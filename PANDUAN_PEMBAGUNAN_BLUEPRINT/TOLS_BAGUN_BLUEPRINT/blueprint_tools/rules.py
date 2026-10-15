"""Aturan dan konstanta yang diambil dari PANDUAN_PEMBAGUNAN_BLUEPRINT.md.

Batas minimum mengikuti Pasal 5 (buku per file), Pasal 6 (bab per buku),
dan Pasal 7 (subbab per bab). Jumlah yang lebih besar selalu diterima.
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

# Label META wajib setiap buku (identitas, tujuan, cakupan, batas).
META_REQUIRED = ("Fokus", "Tujuan buku", "Cakupan", "Batas cakupan")

MIN_BUKU_PER_FILE = 12      # Pasal 5
MIN_BAB_PER_BUKU = 15       # Pasal 6
MIN_SUBBAB_PER_BAB = 5      # Pasal 7
TARGET_SUBBAB_MAX = 7       # Pasal 7: sasaran 5-7; di atas itu hanya informasi
MAX_SUBBAB_PER_BAB = 26     # label huruf A-Z

MIN_TEXT_LEN = 25           # panjang minimum teks Brief, Fokus, Capaian, Batas
MIN_DUP_LEN = 30            # teks lebih pendek dari ini boleh berulang

DAFTAR_HEADING = "DAFTAR JUDUL EBOOK"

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
