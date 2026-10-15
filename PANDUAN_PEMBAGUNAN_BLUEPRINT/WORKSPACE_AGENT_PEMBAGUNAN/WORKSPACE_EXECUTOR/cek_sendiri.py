# -*- coding: utf-8 -*-
"""cek_sendiri.py - penegak metrik kedalaman Q8 Auditor + aturan Pasal 4.

Dipakai: python3 cek_sendiri.py <spec.json> [nomor_buku]
Alasan keberadaan: validate.py hanya menegakkan keunikan PER FIELD dan tidak
menegakkan Q8. Auditor menetapkan (Q8, cara penegakan) bahwa pemeriksaan mandiri
Eksekutor adalah bagian dari definisi "lulus", dan (S-2) bahwa skrip ini permanen.

Keluaran: daftar temuan per kelas + baris ringkasan. Kode keluar 0 = bersih,
1 = ada temuan kelas WAJIB (memblokir), 2 = berkas tidak dapat dibaca.

Dipulihkan byte-per-byte dari konteks percakapan setelah sandbox di-re-clone
(2026-10-15) dan dipindahkan ke dalam repo sesuai aturan baru Operator.
"""
import json
import re
import sys
from collections import defaultdict

LABELS = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
          "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
          "Kesalahan umum", "Keterkaitan")

# --- ambang Q8 -------------------------------------------------------------
MIN_CHAR = 60                 # Q8 a: tiap field Brief
MIN_CHAR_KECUALI = ("Keterkaitan", "Persamaan atau metode")
MIN_CHAR_PERSAMAAN = 90       # Q8 b
MIN_BUTIR_KESALAHAN = 2       # Q8 c
MIN_LANGKAH_METODE = 3        # Q8 e
AMBANG_UNIK = 30              # Q8 h: keunikan per kalimat, >30 karakter
MIN_RUJUK = 2                 # Q8 i: 1 internal + 1 keluar

RELASI_MATH = re.compile(r"[=≤≥∈⊂≠]|\b[A-Za-z][A-Za-z0-9_]*\(")   # Q8b: relasi ATAU notasi fungsi
RELASI_HITUNG = re.compile(r"[=≤≥]")                              # Q8e final (i): tiga tanda relasi
RELASI_DEFINISI = re.compile(r"[=∈⊂]")                            # Q8e pengecualian subbab konseptual
FRASA_KONSEPTUAL = "subbab konseptual tanpa penurunan"
KANONIK_LANGKAH = ("pertama", "lalu", "kemudian", "selanjutnya", "substitusikan", "kalikan",
                   "bagilah", "kurangkan", "tambahkan", "faktorkan", "rasionalkan", "nyatakan",
                   "uraikan", "sederhanakan", "uji", "simpulkan")
MIN_LANGKAH = 3                                                   # Q8e final (ii)
KATA_KERJA_TURUNAN = ("substitusikan", "kalikan", "bagi", "faktorkan", "kuadratkan",
                      "kurangkan", "jumlahkan", "selesaikan", "sederhanakan", "ambil",
                      "pindahkan", "keluarkan", "samakan", "hilangkan", "coret",
                      "tukar", "hitung", "terapkan", "gunakan", "misalkan", "andaikan",
                      "ulis", "baca", "periksa", "bandingkan", "kalikan kedua ruas")
LARANGAN = (("LaTeX", re.compile(r"\$|\\frac|\\sqrt|\\theta|\\cdot|\\le\b|\\ge\b|\\neq")),
            ("pranala Markdown", re.compile(r"\[[^\]]*\]\([^)]*\)")),
            ("elipsis", re.compile(r"\.\.\.|…")))
RUJUK_INTERNAL = re.compile(r"Bab (\d+) buku ini|Subbab ([A-Z]) di bab ini")
RUJUK_MAJU = re.compile(r"Bab (\d+) buku ini")
RUJUK_LINTAS = re.compile(r"Buku (\d+) Bab (\d+)")
FRASA_R1 = "didefinisikan pada"
MAKS_RUJUK_MAJU = 3         # R1: maksimal tiga rujukan internal bernomor lebih besar per bab
RUJUK_KELUAR = re.compile(r"Buku (\d+) Bab (\d+)|berkas [A-Za-z]+ buku \d+|[A-Za-z]+ buku \d+ Bab \d+")
DELEGASI = re.compile(r"tidak dibahas di sini karena tuntas di:|tidak ada materi yang didelegasikan")


def kalimat(v):
    """Pecah nilai field menjadi kalimat/klausa untuk uji keunikan Q8 h."""
    for s in re.split(r"[;.]\s*", v):
        s = s.strip()
        if len(s) > AMBANG_UNIK:
            yield s


def periksa(spec, nomor_buku=None):
    temuan = defaultdict(list)
    unik = defaultdict(list)
    # Peta seluruh buku pada spec, dipakai uji R3: rujukan lintas buku harus menunjuk bab yang ada.
    peta_bab = {bb.get("number"): {x.get("number") for x in bb.get("bab", [])}
                for bb in spec.get("books", [])}
    buku_list = spec.get("books", [])
    if nomor_buku is not None:
        buku_list = [b for b in buku_list if b.get("number") == nomor_buku]

    for buku in buku_list:
        bn = buku.get("number")
        nomor_bab = {x.get("number") for x in buku.get("bab", [])}
        for bab in buku.get("bab", []):
            nb = bab.get("number")
            for w, v in (("fokus", bab.get("fokus", "")), ("capaian", bab.get("capaian", "")),
                         ("batas", bab.get("batas", "")), ("title", bab.get("title", ""))):
                for s in kalimat(v):
                    unik[s].append(f"B{bn}/{nb} {w}")
            # Indeks §5: fokus, capaian, dan batas wajib satu baris dan >=60 karakter.
            # Judul bab dan judul subbab dikecualikan karena judul memang frasa pendek.
            for w in ("fokus", "capaian", "batas"):
                v = bab.get(w, "")
                if len(v) < MIN_CHAR:
                    temuan[f"indeks {w} <{MIN_CHAR} karakter"].append(f"B{bn}/{nb} ({len(v)})")
            subs = bab.get("subbab", [])
            judul_e = None
            for i, sub in enumerate(subs):
                huruf = chr(65 + i)
                lokasi = f"B{bn}/{nb}{huruf}"
                for s in kalimat(sub.get("title", "")):
                    unik[s].append(f"{lokasi} title")
                brief = sub.get("brief", {})
                for L in LABELS:
                    v = brief.get(L, "")
                    if not v:
                        temuan["label kosong"].append(f"{lokasi} [{L}]")
                        continue
                    for nama, pola in LARANGAN:
                        if pola.search(v):
                            temuan[f"larangan {nama}"].append(f"{lokasi} [{L}]")
                    if "\n" in v:
                        temuan["lebih dari satu baris"].append(f"{lokasi} [{L}]")
                    # R3: rujukan lintas buku ke bab yang tidak ada pada buku tujuan
                    for m in RUJUK_LINTAS.finditer(v):
                        bm, cb = int(m.group(1)), int(m.group(2))
                        if bm in peta_bab and cb not in peta_bab[bm]:
                            temuan["R3 rujukan lintas buku ke bab yang tidak ada"].append(
                                f"{lokasi} [{L}] -> Buku {bm:02d} Bab {cb} (buku itu punya bab {min(peta_bab[bm])}-{max(peta_bab[bm])})")
                    for s in kalimat(v):
                        unik[s].append(f"{lokasi} [{L}]")

                    panjang = len(v)
                    if L == "Persamaan atau metode":
                        if panjang < MIN_CHAR_PERSAMAAN:
                            temuan["Q8b Persamaan <90 karakter"].append(f"{lokasi} ({panjang})")
                        if not RELASI_MATH.search(v):
                            temuan["Q8b tanpa relasi matematis"].append(lokasi)
                        # Q8e final (putusan F-7): patuh bila (i) >=3 tanda relasi =,<=,>=
                        # ATAU (ii) >=3 penanda langkah kanonik. Subbab konseptual dikecualikan
                        # bila Istilah dan definisi >=90 karakter, memuat =, masuk-himpunan atau
                        # himpunan-bagian, dan Kedalaman menyebut frasa pengecualian resmi.
                        ked = brief.get("Kedalaman", "")
                        if FRASA_KONSEPTUAL in ked:
                            idef = brief.get("Istilah dan definisi", "")
                            if len(idef) < MIN_CHAR_PERSAMAAN or not RELASI_DEFINISI.search(idef):
                                temuan["Q8e pengecualian konseptual tidak sah"].append(
                                    f"{lokasi} (Istilah {len(idef)} karakter)")
                        else:
                            nrel = len(RELASI_HITUNG.findall(v))
                            nlang = sum(v.lower().count(k) for k in KANONIK_LANGKAH)
                            if nrel < MIN_LANGKAH and nlang < MIN_LANGKAH:
                                temuan["Q8e final: relasi <3 dan penanda langkah <3"].append(
                                    f"{lokasi} (relasi={nrel}, langkah={nlang})")
                    elif L not in MIN_CHAR_KECUALI:
                        if panjang < MIN_CHAR:
                            temuan[f"Q8a field <{MIN_CHAR} karakter"].append(f"{lokasi} [{L}] ({panjang})")

                    if L == "Kesalahan umum":
                        butir = [x.strip() for x in v.split(";") if x.strip()]
                        if len(butir) < MIN_BUTIR_KESALAHAN:
                            temuan["Q8c butir Kesalahan umum <2"].append(f"{lokasi} ({len(butir)})")
                    if L == "Contoh penerapan":
                        angka = re.findall(r"\d", v)
                        if len(angka) < 2:
                            temuan["Q8d contoh berangka kurang"].append(lokasi)
                        if not re.search(r"domain|untuk|dengan syarat|berlaku|pada selang|pada interval", v.lower()):
                            temuan["Q8k contoh tanpa domain keberlakuan"].append(lokasi)
                    if L == "Asumsi dan batas" and not DELEGASI.search(v):
                        temuan["Q8j tanpa kalimat delegasi"].append(lokasi)
                    if L == "Keterkaitan":
                        if panjang < MIN_CHAR:
                            temuan[f"Q8a Keterkaitan <{MIN_CHAR} karakter"].append(f"{lokasi} ({panjang})")
                        internal = [m for m in RUJUK_INTERNAL.finditer(v)]
                        sah = [m for m in internal
                               if (m.group(1) and int(m.group(1)) != nb and int(m.group(1)) in nomor_bab)
                               or (m.group(2) and m.group(2) != huruf)]
                        keluar = RUJUK_KELUAR.findall(v)
                        if len(sah) + (1 if keluar else 0) < MIN_RUJUK:
                            temuan["Q8i rujukan <2 (internal+keluar)"].append(
                                f"{lokasi} internal={len(sah)} keluar={len(keluar)}")
                        if not sah:
                            temuan["Q8i tanpa rujukan internal sah"].append(lokasi)
                        if not keluar:
                            temuan["Q8i tanpa rujukan keluar"].append(lokasi)
                # Q8 f: subbab E = kasus batas berobjek spesifik, unik antarbab
                if huruf == "E":
                    judul_e = sub.get("title", "")
                    if not judul_e.lower().startswith("kasus batas"):
                        temuan["Q8f subbab E bukan kasus batas"].append(f"{lokasi}: {judul_e}")
            # R1: arah rujukan internal. N wajib lebih kecil dari nomor bab, kecuali maksimal
            # tiga per bab dan wajib memakai frasa "didefinisikan pada".
            teks_bab = [bab.get(f, "") for f in ("title", "fokus", "capaian", "batas")]
            for sub in subs:
                teks_bab.append(sub.get("title", ""))
                teks_bab.extend(sub.get("brief", {}).values())
            maju = []
            for v in teks_bab:
                for m in RUJUK_MAJU.finditer(v):
                    if int(m.group(1)) > nb:
                        maju.append((int(m.group(1)), v[max(0, m.start() - 70):m.end() + 25]))
            if len(maju) > MAKS_RUJUK_MAJU:
                temuan["R1 rujukan internal maju melebihi tiga per bab"].append(
                    f"B{bn}/{nb} ({len(maju)} rujukan maju)")
            for n_maju, konteks in maju:
                if FRASA_R1 not in konteks:
                    temuan["R1 rujukan maju tanpa frasa 'didefinisikan pada'"].append(
                        f"B{bn}/{nb} -> Bab {n_maju} | ...{konteks.strip()[:90]}")
            if judul_e:
                kunci = judul_e.lower().replace("kasus batas:", "").strip()
                unik[f"E::{kunci}"].append(f"B{bn}/{nb}")

    dup = {k: v for k, v in unik.items() if len(v) > 1 and not k.startswith("E::")}
    dup_e = {k: v for k, v in unik.items() if len(v) > 1 and k.startswith("E::")}
    for k, v in dup.items():
        temuan["Q8h kalimat duplikat >30 karakter"].append(f"{v} :: {k[:70]}")
    for k, v in dup_e.items():
        temuan["Q8f topik subbab E dipakai dua bab"].append(f"{v} :: {k[:70]}")
    return temuan


MEMBLOKIR = ("label kosong", "larangan", "lebih dari satu baris", "Q8h", "Q8f topik", "R1", "R3")


def utama():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    try:
        spec = json.load(open(sys.argv[1], encoding="utf-8"))
    except OSError as e:
        print("gagal membaca spec:", e)
        return 2
    nb = int(sys.argv[2]) if len(sys.argv) > 2 else None
    temuan = periksa(spec, nb)
    total = 0
    for kelas in sorted(temuan):
        items = temuan[kelas]
        total += len(items)
        penanda = "BLOKIR" if any(kelas.startswith(m) for m in MEMBLOKIR) else "catatan"
        print(f"[{penanda}] {kelas}: {len(items)}")
        for it in items[:6]:
            print(f"    - {it}")
        if len(items) > 6:
            print(f"    ... dan {len(items) - 6} lainnya")
    blokir = sum(len(v) for k, v in temuan.items() if any(k.startswith(m) for m in MEMBLOKIR))
    print(f"Ringkasan cek_sendiri: {total} temuan, {blokir} memblokir")
    return 1 if blokir else 0


if __name__ == "__main__":
    sys.exit(utama())
