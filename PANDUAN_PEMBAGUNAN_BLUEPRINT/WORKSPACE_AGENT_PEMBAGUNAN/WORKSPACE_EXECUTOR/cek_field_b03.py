# -*- coding: utf-8 -*-
"""cek_field_b03.py - penegak mutu tingkat FIELD, bekerja tanpa calc_b3.json.

Dipakai: python3 cek_field_b03.py
Kode keluar: 0 = bersih; 1 = ada temuan memblokir; 2 = masukan tak terbaca.

MENGAPA BERKAS INI ADA
    cek_sendiri.py membaca sebuah spec JSON. Spec Buku 03 (calc_b3.json) tidak dapat
    dibangun karena baris indeksnya hilang dan belum dikirim ulang Auditor, sedangkan
    suntik.py sengaja menolak berjalan selama penanda PENDING_INDEKS_DARI_AUDITOR ada.
    Akibatnya 300 field Bab 1-6 tidak terperiksa sama sekali. Berkas ini menutup celah itu
    dengan membaca b03_brief_*.py langsung, sehingga field tetap dapat diuji tanpa spec.

    Cakupan: Q8a sampai Q8k, R1 menurut pemisahan resmi amar 3.1, dan larangan karakter.
    TIDAK mencakup: pemeriksaan tingkat indeks (fokus, capaian, batas, judul subbab) dan
    Q8g bab sintesis, karena keduanya membutuhkan spec. Itu tetap tugas cek_sendiri.py
    sesudah indeks diterima.

AMBANG dipetik dari amar Auditor §2 tanggal 2026-10-15. Bila ambang itu berubah, ubah di
sini dan catat alasannya; menurunkan ambang adalah temuan terhadap audit.
"""
import glob
import importlib.util
import json
import os
import re
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
B1 = os.path.join(HERE, "calc_b1.json")

MIN_CHAR = 60
MIN_PERSAMAAN = 90
MIN_BUTIR = 25
MIN_UNIK = 30
RELASI = ("=", "≤", "≥", "∈", "⊂", "≠")
PENANDA_LANGKAH = ("pertama", "lalu", "kemudian", "selanjutnya", "substitusikan",
                   "kalikan", "bagilah", "kurangkan", "tambahkan", "faktorkan",
                   "rasionalkan", "nyatakan", "uraikan", "sederhanakan", "uji",
                   "simpulkan")
KECUALI_Q8A = ("Persamaan atau metode",)
DELEGASI = re.compile(r"tidak dibahas di sini karena tuntas di:|tidak ada materi yang didelegasikan")
SELF_BAB = re.compile(r"Bab (\d+) buku ini(?:, Subbab ([A-Z]))?")
SELF_SUB = re.compile(r"Subbab ([A-Z]) di bab ini")
CROSS = re.compile(r"Buku (\d+) Bab (\d+)(?:, Subbab ([A-Z]))?")
FUNGSI = re.compile(r"[A-Za-z]\(")
BERLAKU = re.compile(r"domain|untuk|dengan syarat|berlaku|pada selang|pada interval")
# "[" tidak ikut dilarang karena notasi selang tutup seperti [1; 3] memang memakainya.
LARANGAN_FRAG = ("…", "...", "$", "\\", "](", "<b>", "<i>", "<br")
CJK = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff]")
DESIMAL_TITIK = re.compile(r"\d+\.\d+")


def muat_brief():
    gabung = OrderedDict()
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for nb, sm in mod.BRIEF.items():
            gabung.setdefault(nb, OrderedDict())
            for huruf in sorted(sm):
                gabung[nb][huruf] = sm[huruf]
    return gabung


def klausul(teks):
    """Pecah seperti kalimat() pada rules.py: pada titik dan titik koma."""
    bagian, buf = [], ""
    for ch in teks:
        buf += ch
        if ch in ".;":
            bagian.append(buf.strip())
            buf = ""
    if buf.strip():
        bagian.append(buf.strip())
    return [b for b in bagian if len(b) > MIN_UNIK]


def muat_buku01():
    if not os.path.exists(B1):
        return {}, "calc_b1.json tidak ada; uji keunikan lintas buku dilewati"
    b = json.load(open(B1, encoding="utf-8"))["books"][0]
    k = {}
    for c in b["bab"]:
        for x in c["subbab"]:
            for lab, v in x["brief"].items():
                for kl in klausul(v):
                    k.setdefault(kl, f"Buku 01 Bab {c['number']}")
        for w in ("fokus", "capaian", "batas"):
            for kl in klausul(c.get(w, "")):
                k.setdefault(kl, f"Buku 01 Bab {c['number']} tingkat bab")
    for lab, v in b.get("meta", {}).items():
        for kl in klausul(v):
            k.setdefault(kl, "Buku 01 META")
    return k, None


def main():
    try:
        brief = muat_brief()
    except Exception as e:
        print(f"MASUKAN TAK TERBACA: {e}")
        return 2
    k01, peringatan = muat_buku01()

    temuan = OrderedDict()

    def catat(kelas, lokasi, pesan=""):
        temuan.setdefault(kelas, []).append(f"{lokasi}{(' | ' + pesan) if pesan else ''}")

    n_field = n_sub = 0
    lihat_lokal = {}
    for nb in sorted(brief):
        for huruf in sorted(brief[nb]):
            n_sub += 1
            f = brief[nb][huruf]
            lok = f"B{nb}/{huruf}"
            # --- Q8a panjang minimum
            for lab, v in f.items():
                n_field += 1
                if lab not in KECUALI_Q8A and len(v) < MIN_CHAR:
                    catat("Q8a field <60 karakter", lok, f"[{lab}] {len(v)} karakter")
            if len(f.get("Keterkaitan", "")) < MIN_CHAR:
                catat("Q8a Keterkaitan <60 karakter", lok)
            # --- Q8b persamaan: panjang, relasi atau notasi fungsi
            p = f.get("Persamaan atau metode", "")
            if len(p) < MIN_PERSAMAAN:
                catat("Q8b Persamaan <90 karakter", lok, f"{len(p)} karakter")
            if not (any(r in p for r in RELASI) or FUNGSI.search(p)):
                catat("Q8b tanpa relasi matematis", lok)
            # --- Q8c butir kesalahan umum
            butir = [b.strip() for b in f.get("Kesalahan umum", "").split(";") if b.strip()]
            if len(butir) < 2:
                catat("Q8c butir Kesalahan umum <2", lok, f"{len(butir)} butir")
            for i, b in enumerate(butir, 1):
                if len(b) < MIN_BUTIR:
                    catat("Q8c butir <25 karakter", lok, f"butir {i}: {len(b)} karakter")
            # --- Q8d dua contoh berangka
            c = f.get("Contoh penerapan", "")
            if not ("Contoh pertama" in c and "contoh kedua" in c):
                catat("Q8d dua contoh tidak lengkap", lok)
            if len(re.findall(r"\d", c)) < 2:
                catat("Q8d contoh berangka kurang", lok)
            # --- Q8e final: relasi atau penanda langkah
            nrel = sum(p.count(r) for r in ("=", "≤", "≥"))
            nlang = sum(1 for m in PENANDA_LANGKAH if m in p)
            if nrel < 3 and nlang < 3:
                catat("Q8e final: relasi <3 dan penanda langkah <3", lok,
                      f"relasi={nrel}, langkah={nlang}")
            # --- Q8i tepat dua rujukan di Keterkaitan
            k = f.get("Keterkaitan", "")
            internal = len(SELF_BAB.findall(k)) + len(SELF_SUB.findall(k))
            keluar = len(CROSS.findall(k))
            if internal + keluar != 2:
                catat("Q8i jumlah rujukan != 2", lok, f"internal={internal}, keluar={keluar}")
            if internal < 1:
                catat("Q8i tanpa rujukan internal sah", lok)
            if keluar < 1:
                catat("Q8i tanpa rujukan keluar", lok)
            # --- Q8j delegasi di Asumsi dan batas
            if not DELEGASI.search(f.get("Asumsi dan batas", "")):
                catat("Q8j tanpa kalimat delegasi", lok)
            # --- Q8k domain keberlakuan pada contoh
            if not BERLAKU.search(c):
                catat("Q8k contoh tanpa domain keberlakuan", lok)
            # --- larangan karakter
            for lab, v in f.items():
                for frag in LARANGAN_FRAG:
                    if frag in v:
                        catat("fragmen terlarang", lok, f"[{lab}] '{frag}'")
                if CJK.search(v):
                    catat("karakter CJK", lok, f"[{lab}]")
                if DESIMAL_TITIK.search(v):
                    catat("desimal titik", lok, f"[{lab}]")
            # --- kumpulkan klausul untuk Q8h
            for lab, v in f.items():
                for kl in klausul(v):
                    lihat_lokal.setdefault(kl, []).append(f"{lok}[{lab}]")

    # --- Q8h keunikan per klausus, di dalam Buku 03 dan terhadap Buku 01
    for kl, lok in lihat_lokal.items():
        if len(lok) > 1:
            catat("Q8h duplikat internal Buku 03", ", ".join(lok), f"'{kl[:52]}'")
        if kl in k01:
            catat("Q8h duplikat terhadap Buku 01", f"{lok[0]} vs {k01[kl]}",
                  f"'{kl[:52]}'")

    # --- R1 menurut pemisahan resmi amar 3.1: HANYA field Keterkaitan yang dihitung
    for nb in sorted(brief):
        maju = tanpa_frasa = 0
        for huruf in sorted(brief[nb]):
            k = brief[nb][huruf].get("Keterkaitan", "")
            for m in SELF_BAB.finditer(k):
                if int(m.group(1)) > nb:
                    maju += 1
                    if "didefinisikan pada" not in k[max(0, m.start() - 40):m.end() + 40]:
                        tanpa_frasa += 1
        if maju > 3:
            catat("R1 rujukan maju di Keterkaitan melebihi tiga", f"B{nb}", f"{maju} rujukan")
        if tanpa_frasa:
            catat("R1 rujukan maju tanpa frasa 'didefinisikan pada'", f"B{nb}",
                  f"{tanpa} rujukan")
    # --- delegasi maju di luar Keterkaitan: tidak dihitung R1, tetapi wajib berfrasa
    FRASA_DELEGASI = re.compile(r"yang menjadi wewenang|berada pada|tuntas di:")
    for nb in sorted(brief):
        for huruf in sorted(brief[nb]):
            for lab in ("Asumsi dan batas",):
                v = brief[nb][huruf].get(lab, "")
                for m in SELF_BAB.finditer(v):
                    if int(m.group(1)) > nb:
                        # Jendela sempit menghasilkan positif palsu: amar 3.2 mengesahkan
                        # pola gabungan "tuntas di: <frasa penjelas> yang didefinisikan pada
                        # Bab N buku ini", sehingga frasa delegasi dapat terletak jauh
                        # sebelum rujukannya. Karena itu seluruh awalan field diperiksa.
                        if not FRASA_DELEGASI.search(v[:m.start()]):
                            catat("delegasi maju tanpa frasa amar 3.1",
                                  f"B{nb}/{huruf}[{lab}]", f"menuju Bab {m.group(1)}")

    print("=" * 74)
    print("CEK FIELD B03 - penegak mutu tingkat field tanpa calc_b3.json")
    print("=" * 74)
    print(f"Subbab diperiksa : {n_sub} pada {len(brief)} bab")
    print(f"Field diperiksa  : {n_field}")
    print(f"Klausul >30 karakter yang diuji keunikannya : {len(lihat_lokal)}")
    print(f"Klausul Buku 01 sebagai pembanding          : {len(k01)}")
    if peringatan:
        print(f"PERINGATAN: {peringatan}")
    if not temuan:
        print("\nTIDAK ADA TEMUAN")
        print("PUTUSAN: BERSIH")
        return 0
    total = sum(len(v) for v in temuan.values())
    print(f"\nKelas temuan: {len(temuan)} | total butir: {total}")
    for kelas, butir in temuan.items():
        print(f"\n[{kelas}] {len(butir)}")
        for b in butir[:6]:
            print(f"    - {b}")
        if len(butir) > 6:
            print(f"    ... dan {len(butir) - 6} lainnya")
    print(f"\nRingkasan cek_field_b03: {total} temuan pada {len(temuan)} kelas")
    return 1


if __name__ == "__main__":
    sys.exit(main())
