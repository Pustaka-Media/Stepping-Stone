#!/usr/bin/env python3
"""Pemeriksaan tambahan Subrumpun 02, baca-saja (bukan pengganti audit isi).

Jalankan dari mana saja:
  python3 .github/scripts/verify_subrumpun02.py [--format json]

Gerbang resmi tidak diubah. Cakupan terbatas: struktur, kutipan numerik lokal,
kesamaan C&L persis, persamaan numerik lengkap, dan keluarga kunci yang dikenali.
Latihan di luar keluarga tersebut dilaporkan sebagai BELUM DIPERIKSA, bukan lulus.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
import html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
DIRECTORY = ROOT / "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aritmatika/02. Sistem Bilangan & Penulisan"
LABELS = ("Tujuan", "Poin bahasan", "Definisi & notasi", "Rumus & prosedur",
          "Contoh & latihan", "Batas Cakupan", "Keterkaitan")
VERBS = frozenset("Mengenal Memahami Menentukan Menulis Menerapkan Menandai Membaca Membandingkan Mengurutkan Memeriksa Menjumlahkan Memakai Menjumlah Mengurangi Menyusun Memilih Hitung Menjelaskan Menguraikan Mengelompokkan Memecah Mendengar Menempatkan Menghitung Menaksir Menilai Mengubah Memperhatikan Membulatkan Mencatat Menafsirkan Menambah Mengalikan Membagi Menyajikan Mengenali Menghubungkan Menukar".split())
PADDING_MARKERS = ("Penekanan lain subbab ini", "penekanan ini membedakannya dari subbab lain", "menjadi penanda khasnya")

CHAPTER = re.compile(r"<summary><h2>Bab (\d+): (.*?)</h2></summary>", re.S)
SUBCHAPTER = re.compile(r"<summary><h3>([A-G])\. (.*?)</h3></summary>", re.S)
LABEL = re.compile(r"<h4>(.*?)</h4>(.*?)(?=<h4>|</details>|\Z)", re.S)
NUMBER = r"\d+(?:\.\d{3})*(?:,\d+)?"


def plain(value: str) -> str:
    # Hanya tag HTML yang sah; jangan hapus teks di antara tanda < dan > matematika.
    value = re.sub(r"<!--[\s\S]*?-->", " ", value)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"</?[A-Za-z][^>]*>", " ", value))).strip()


def norm(value: str) -> str:
    return re.sub(r"\s+", "", plain(value)).replace("−", "-").casefold()


def normalized_example(value: str, include_words: bool = False) -> str:
    """Sinyal duplikasi angka, bukan vonis semantik: angka menjadi #."""
    value = plain(value).casefold().replace("−", "-")
    value = re.sub(r"\d+(?:\.\d{3})*(?:,\d+)?", "#", value)
    if include_words:
        value = re.sub(
            r"\b(?:se(?:blas|kian|ratus|ribu|juta|pertama)|dua puluh|tiga puluh|"
            r"empat puluh|lima puluh|enam puluh|tujuh puluh|delapan puluh|"
            r"sembilan puluh|satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|"
            r"sepuluh|nol|ratus|ribu|juta|miliar)\b",
            "#",
            value,
        )
    return re.sub(r"\s+", " ", value).strip()


@dataclass
class Brief:
    book: int
    chapter: int
    letter: str
    title: str
    chapter_title: str
    start: int
    end: int
    raw: str
    labels: dict[str, str]

    @property
    def code(self) -> str:
        return f"B{self.book:02d}-{self.chapter:02d}{self.letter}"


def briefs(text: str, book: int) -> list[Brief]:
    chapters = list(CHAPTER.finditer(text))
    result = []
    for i, chapter in enumerate(chapters):
        end = chapters[i + 1].start() if i + 1 < len(chapters) else len(text)
        children = list(SUBCHAPTER.finditer(text, chapter.end(), end))
        for j, child in enumerate(children):
            stop = children[j + 1].start() if j + 1 < len(children) else end
            raw = text[child.start():stop]
            labels = {plain(m[1]): m[2] for m in LABEL.finditer(raw)}
            result.append(Brief(book, int(chapter[1]), child[1], plain(child[2]),
                                plain(chapter[2]), child.start(), stop, raw, labels))
    return result


def example_parts(value: str) -> tuple[str, str, str, str]:
    value = plain(value)
    m = re.fullmatch(r"Contoh:\s*(.*?)\.\s*Pengerjaan:\s*(.*?)\.\s*Latihan:\s*(.*?)\.\s*Kunci:\s*(.*?)\.", value)
    if not m:
        raise ValueError("format Contoh/Pengerjaan/Latihan/Kunci tidak dikenali")
    return m[1], m[2], m[3], m[4]


def numeric(value: str) -> Fraction:
    return Fraction(value.replace(".", "").replace(",", ".").replace("−", "-"))


def calculate(expression: str) -> Fraction:
    """Aritmetika eksak via AST daftar-izin, tanpa eval atau pemanggilan fungsi."""
    expression = html.unescape(expression).strip().replace("−", "-").replace("×", "*").replace("÷", "/").replace("^", "**")
    # Ganti setiap literal dengan nama penampung pecahan eksak, termasuk ribuan ID.
    numbers: dict[str, Fraction] = {}

    def literal(match: re.Match) -> str:
        name = f"n{len(numbers)}"
        numbers[name] = numeric(match[0])
        return name

    expression = re.sub(NUMBER, literal, expression)
    # Nilai mutlak dengan pasangan |...|, bukan operasi bitwise Python.
    while "|" in expression:
        m = re.search(r"\|([^|]+)\|", expression)
        if not m:
            raise ValueError("tanda nilai mutlak tidak berpasangan")
        # Kerjakan bagian dalam dengan evaluator AST yang sama.
        name = f"n{len(numbers)}"
        numbers[name] = abs(_evaluate(ast.parse(m[1].strip(), mode="eval").body, numbers))
        expression = expression[:m.start()] + name + expression[m.end():]
    return _evaluate(ast.parse(expression, mode="eval").body, numbers)


def _evaluate(node: ast.AST, values: dict[str, Fraction]) -> Fraction:
    if isinstance(node, ast.Name) and node.id in values:
        return values[node.id]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        result = _evaluate(node.operand, values)
        return -result if isinstance(node.op, ast.USub) else result
    if isinstance(node, ast.BinOp):
        left, right = _evaluate(node.left, values), _evaluate(node.right, values)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            return left / right
        if isinstance(node.op, ast.Pow) and right.denominator == 1 and abs(right) <= 100:
            return left ** int(right)
    raise ValueError("bukan ekspresi numerik yang didukung")


def expression_pattern(depth: int = 3) -> str:
    atom = NUMBER
    if depth:
        inner = expression_pattern(depth - 1)
        atom = rf"(?:{NUMBER}|\(\s*{inner}\s*\)|\|\s*{inner}\s*\|)"
    operand = rf"[+−-]?\s*{atom}(?:\s*\^\s*[+−-]?\d+)?"
    return rf"{operand}(?:\s*[+−×÷*/-]\s*{operand})*"


EXPRESSION = expression_pattern()
EQUATION = re.compile(rf"(?<![\w.,]){EXPRESSION}(?:\s*=\s*{EXPRESSION})+(?!\d|[.,]\d)")
ARITHMETIC = re.compile(rf"(?<![\w.,]){EXPRESSION}(?!\d|[.,]\d)")


def numeric_equations(value: str):
    text = plain(value)
    for match in EQUATION.finditer(text):
        previous = text[:match.start()].rstrip()
        after = text[match.end():].lstrip()
        # Jangan menerima suffix/prefix dari ekspresi lebih panjang atau pembagian bersisa.
        if previous and previous[-1] in "+−-×÷*/=0123456789":
            continue
        if after and (after[0] in "+−-×÷*/^0123456789" or re.match(r"(?:jam\s+)?sisa\b", after)):
            continue
        # Angka basis bukan bilangan desimal, walau memakai digit 0 dan 1.
        if re.match(r"(?:₂|₃|₈|₁₆|\s*(?:biner|pada basis))", text[match.end():]):
            continue
        hypothetical = hypothetical_at(text, match.start())
        # Konversi berbasis dua bukan kesetaraan dua tulisan desimal.
        if re.search(r"(?:dalam biner|biner:)\s*$", previous, re.I):
            pieces = [part.strip() for part in match[0].split("=")]
            if len(pieces) == 2 and all(re.fullmatch(r"\d+", part) for part in pieces):
                try:
                    yield match[0].strip(), int(pieces[0]) == int(pieces[1], 2), hypothetical
                except ValueError:
                    yield match[0].strip(), False, hypothetical
                continue
        try:
            parts = [calculate(part) for part in match[0].split("=")]
        except (ValueError, SyntaxError, ZeroDivisionError):
            continue
        yield match[0].strip(), all(part == parts[0] for part in parts), hypothetical


ROMAN_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_value(value: str) -> int:
    if not re.fullmatch(r"M{0,3}(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})", value) or not value:
        raise ValueError("Romawi baku tidak sah (1–3999)")
    total, highest = 0, 0
    for char in reversed(value):
        amount = ROMAN_VALUES[char]
        total += -amount if amount < highest else amount
        highest = max(highest, amount)
    return total


def words_value(value: str) -> int:
    units = {word: i for i, word in enumerate(("nol", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan"))}
    units.update({"sepuluh": 10, "sebelas": 11, "seratus": 100})
    scales = {"ribu": 1000, "juta": 10**6, "miliar": 10**9, "triliun": 10**12}
    total = current = 0
    words = value.casefold().split()
    i = 0
    while i < len(words):
        word = words[i]
        if word in units:
            amount = units[word]
            if i + 1 < len(words) and words[i + 1] in ("puluh", "ratus", "belas"):
                multiplier = words[i + 1]
                amount = amount + 10 if multiplier == "belas" else amount * {"puluh": 10, "ratus": 100}[multiplier]
                i += 1
            current += amount
        elif word == "seribu":
            total += 1000
        elif word in scales:
            total += current * scales[word]
            current = 0
        else:
            raise ValueError(f"kata bilangan tidak dikenal: {word}")
        i += 1
    return total + current


def verify_key(question: str, answer: str) -> tuple[str, bool] | None:
    """Hanya keluarga soal eksplisit; tidak menebak arti soal lain."""
    q, a = question.strip(), answer.strip()
    # Pembungkus cerita lama tidak mengubah inti matematika; kualitas konteksnya
    # tetap termasuk audit isi, bukan bukti lulus dari penghitungan angka ini.
    q = re.sub(r"^(?:\w+ di .*?menjumpai keadaan serupa: |periksa pengerjaan siswa berikut: )", "", q)
    m = re.fullmatch(r"hitung(?: cepat)? (.+?)(?: (?:dalam konteks|pada konteks|sebagai) .+)?", q)
    if m:
        try:
            return "aritmetika", calculate(m[1]) == calculate(a)
        except (ValueError, SyntaxError, ZeroDivisionError):
            pass
    m = re.fullmatch(r"ubah (\d+) menit menjadi jam dan menit", q)
    if m and re.fullmatch(r"\d+ jam \d+ menit", a):
        hour, minute = map(int, re.findall(r"\d+", a))
        return "jam-menit", 60 * hour + minute == int(m[1]) and 0 <= minute < 60
    m = re.fullmatch(r"tuliskan (\d+) dalam angka Romawi", q)
    if m:
        try:
            return "Romawi", roman_value(a) == int(m[1])
        except ValueError:
            return "Romawi", False
    m = re.fullmatch(r"bacalah angka Romawi ([IVXLCDM]+)", q)
    if m:
        return "Romawi", roman_value(m[1]) == int(a)
    m = re.fullmatch(r"ubah (\d+) ke (biner|oktal|heksadesimal)", q)
    if m:
        base = {"biner": 2, "oktal": 8, "heksadesimal": 16}[m[2]]
        try:
            return "basis", int(a, base) == int(m[1])
        except ValueError:
            return "basis", False
    m = re.fullmatch(r"ubah bilangan (biner|oktal|heksadesimal) ([0-9A-F]+) ke desimal", q)
    if m:
        return "basis", int(m[2], {"biner": 2, "oktal": 8, "heksadesimal": 16}[m[1]]) == int(a)
    m = re.fullmatch(r"(?:bacalah(?: lalu tuliskan kembali)? bilangan) ([\d.]+)(?: dengan kata-kata)?", q)
    if m:
        return "terbilang", numeric(m[1]) == words_value(a)
    m = re.fullmatch(r"tuliskan bilangan dari ucapan '(.*?)'", q)
    if m:
        return "terbilang", words_value(m[1]) == numeric(a)
    m = re.fullmatch(rf"tuliskan ({NUMBER}) dalam notasi ilmiah", q)
    if m:
        scientific = re.fullmatch(r"(\d+(?:,\d+)?) × 10\^\(?([−-]?\d+)\)?", a)
        return "notasi ilmiah", bool(scientific and 1 <= numeric(scientific[1]) < 10 and calculate(a) == numeric(m[1]))
    m = re.fullmatch(r"(?:bulatkan(?: hasil pengukuran)? )([\d.]+)(?: gram)? ke (ribuan|jutaan) terdekat", q)
    if m:
        step = 1000 if m[2] == "ribuan" else 10**6
        expected = ((numeric(m[1]) + step // 2) // step) * step
        return "pembulatan", expected == numeric(a.removesuffix(" gram"))
    m = re.fullmatch(r"pada tabel tertulis ([\d.]+) kg dan ([\d.]+) kg; berapa selisihnya", q)
    if m:
        return "selisih", abs(numeric(m[1]) - numeric(m[2])) == numeric(a.removesuffix(" kg"))
    m = re.fullmatch(r"tentukan lawan dari ([−-]?\d+)", q)
    if m:
        return "lawan", -numeric(m[1]) == numeric(a)
    m = re.fullmatch(r"hitung nilai mutlak dari ([−-]?\d+)", q)
    if m:
        return "nilai mutlak", abs(numeric(m[1])) == numeric(a)
    m = re.fullmatch(r"urutkan (.+) dari terkecil", q)
    if m and re.fullmatch(r"[\d., −-]+", m[1]) and re.fullmatch(r"[\d., −-]+", a):
        left = [numeric(x.strip()) for x in m[1].split(", ")]
        right = [numeric(x.strip()) for x in a.split(", ")]
        return "urutan", sorted(left) == right
    m = re.fullmatch(r"mana yang lebih dingin, ([−-]?\d+)°C atau ([−-]?\d+)°C", q)
    if m:
        lo, hi = sorted((numeric(m[1]), numeric(m[2])))
        # Soal 'lebih' harus memiliki dua suhu yang berbeda.
        return "suhu", lo < hi and numeric(a.removesuffix("°C")) == lo
    return verify_more_key(q, a)


def verify_more_key(q: str, a: str) -> tuple[str, bool] | None:
    """Keluarga tambahan dihitung dari angka soal, bukan dari generator naskah."""
    signed = rf"[−+-]?{NUMBER}"
    def first(value):
        m = re.search(signed, value)
        if not m:
            raise ValueError('jawaban tidak memuat angka')
        return numeric(m[0])
    def temperatures(value):
        return [numeric(m) for m in re.findall(rf'({signed})°C', value)]
    m = re.fullmatch(rf'bandingkan ({signed}) dan ({signed})', q)
    if m:
        result = re.fullmatch(rf'({signed}) lebih kecil dari ({signed})', a)
        left, right = sorted((numeric(m[1]), numeric(m[2])))
        return 'banding', bool(result and left < right and numeric(result[1]) == left and numeric(result[2]) == right)
    m = re.fullmatch(r'urutkan (.+?)(?: dari terkecil)?', q)
    if m and re.fullmatch(r'[\d., −+dan]+', m[1]):
        values = [numeric(x) for x in re.findall(signed, m[1])]
        output = [numeric(x) for x in re.findall(signed, a)]
        return 'urutan', sorted(values) == output
    m = re.fullmatch(r'mulai dari nol, melangkah (\d+) satuan ke kiri lalu (\d+) satuan ke kanan; di bilangan berapa langkah berhenti', q)
    if m:
        return 'garis bilangan', first(a) == -int(m[1]) + int(m[2])
    m = re.fullmatch(r'tentukan semua bilangan x dengan \|x\| = (\d+)', q)
    if m:
        r = int(m[1])
        output = re.findall(r'x = ([−-]?\d+)', a)
        return 'persamaan mutlak', {int(x.replace('−','-')) for x in output} == {r, -r}
    m = re.fullmatch(r'periksa apakah x = ([−-]?\d+) dan x = ([−-]?\d+) memenuhi \|x\| = (\d+)', q)
    if m and 'keduanya memenuhi' in a:
        return 'persamaan mutlak', abs(numeric(m[1])) == abs(numeric(m[2])) == numeric(m[3])
    m = re.fullmatch(r'hitung jarak antara ([−-]?\d+) dan ([−-]?\d+) pada garis bilangan', q)
    if m:
        return 'jarak', first(a) == abs(numeric(m[1])-numeric(m[2]))
    m = re.fullmatch(r'tentukan hasil bagi bulat dan sisa dari ([−-]?\d+) oleh (\d+) dengan sisa tak negatif', q)
    if m:
        n,b = int(m[1].replace('−','-')),int(m[2])
        output = re.fullmatch(r'q = ([−-]?\d+) dan r = (\d+)', a)
        return 'pembagian bersisa', bool(output and b > 0 and (int(output[1].replace('−','-')), int(output[2])) == divmod(n,b))
    m = re.fullmatch(rf'suhu turun dari ({signed})°C menjadi ({signed})°C; berapa penurunan suhunya', q)
    if m:
        return 'suhu turun', first(a) == numeric(m[1])-numeric(m[2]) >= 0
    m = re.fullmatch(rf'suhu pagi ({signed})°C lalu naik (\d+)°C; berapa suhu siang itu', q)
    if m:
        return 'suhu naik', first(a) == numeric(m[1])+int(m[2])
    m = re.fullmatch(rf'suhu berubah dari ({signed})°C menjadi ({signed})°C; berapa perubahan suhunya', q)
    if m:
        change = numeric(m[2])-numeric(m[1])
        expected_direction = 'naik' if change>0 else ('turun' if change<0 else 'tetap')
        return 'perubahan suhu', first(a) == abs(change) and a.startswith(expected_direction)
    m = re.fullmatch(rf'(?:nilai berubah dari|suhu berubah dari) ({signed})(?:°C)? (?:menjadi|ke) ({signed})(?:°C)?; (?:tentukan perubahan dan tandanya|tentukan perubahan dan besar selisih)', q)
    if m:
        change = numeric(m[2])-numeric(m[1])
        direction = 'naik' if change>0 else ('turun' if change<0 else 'tetap')
        valid = first(a) == change and direction in a
        if 'besar selisih' in q:
            tail = re.search(r'besar selisih (\d+)', a)
            valid = valid and tail is not None and numeric(tail[1])==abs(change)
        return 'perubahan', bool(valid)
    m = re.fullmatch(rf'suhu berubah dari ({signed})°C menjadi ({signed})°C; tulis kesimpulan kenaikan dan suhu akhirnya', q)
    if m:
        output = re.fullmatch(rf'suhu naik ({signed}) derajat Celsius dan berakhir pada ({signed})°C',a)
        return 'kesimpulan suhu', bool(output and numeric(output[1])==numeric(m[2])-numeric(m[1]) and numeric(output[2])==numeric(m[2]))
    if ('rata-rata' in q or 'rata-ratanya' in q) and len(temperatures(q))>1:
        data_text, separator, claim_text = q.partition(' adalah ')
        values=temperatures(data_text)
        outputs=temperatures(a)
        mean=sum(values)/len(values)
        valid=bool(outputs and outputs[-1]==mean)
        if separator and temperatures(claim_text):
            claimed=temperatures(claim_text)[0]
            valid=valid and a.startswith('benar' if claimed==mean else 'keliru')
        return 'rata-rata', valid
    if q.startswith('susun tabel suhu ') and q.endswith('lalu tentukan suhu terendahnya'):
        values=temperatures(q)
        return 'minimum suhu (angka saja)', first(a)==min(values)
    m = re.fullmatch(rf'berita menulis suhu turun (\d+) derajat dari ({signed})°C; berapa suhu akhirnya',q)
    if m:
        return 'berita suhu', first(a)==numeric(m[2])-int(m[1])
    m = re.fullmatch(rf'suhu turun (\d+) derajat dari ({signed})°C; (?:berapa suhu akhirnya|jelaskan suhu akhirnya)',q)
    if m:
        return 'berita suhu', first(a)==numeric(m[2])-int(m[1])
    m = re.fullmatch(rf'suhu ({signed})°C naik (\d+) derajat; seorang siswa menjawab .+; perbaiki',q)
    if m:
        return 'satuan suhu', a.endswith('°C') and first(a)==numeric(m[1])+int(m[2])
    m = re.fullmatch(rf'ringkas berita rekaan: suhu pagi ({signed})°C, kemudian turun (\d+) derajat',q)
    if m:
        output=re.fullmatch(rf'dari ({signed})°C suhu turun (\d+) derajat menjadi ({signed})°C',a)
        return 'ringkasan suhu', bool(output and numeric(output[1])==numeric(m[1]) and output[2]==m[2] and numeric(output[3])==numeric(m[1])-int(m[2]))
    m = re.fullmatch(rf'saldo tabungan ({NUMBER}) rupiah lalu dipakai membayar utang ({NUMBER}) rupiah; berapa saldo akhirnya',q)
    if m:
        return 'saldo', first(a)==numeric(m[1])-numeric(m[2])
    m = re.fullmatch(rf'saldo \w+ ({signed}) ribu rupiah lalu ia menabung ({NUMBER}) ribu rupiah; berapa saldonya sekarang',q)
    if m:
        return 'saldo', first(a)==numeric(m[1])+numeric(m[2])
    m = re.fullmatch(r'saldo awal (\d+) ribu rupiah lalu berutang (\d+) ribu rupiah; berapa saldo akhirnya',q)
    if m:
        # Menguji angka pada model yang tertulis; kelayakan model utang tetap audit isi.
        return 'saldo (model tertulis)', first(a)==int(m[1])-int(m[2])
    m = re.fullmatch(rf'.+ mempunyai saldo buku kas ({signed}) rupiah, menerima ({NUMBER}) rupiah, lalu membayar ({NUMBER}) rupiah; tentukan saldo akhir',q)
    if m:
        return 'buku kas', first(a)==numeric(m[1])+numeric(m[2])-numeric(m[3])
    m = re.fullmatch(r'.+ tidak memiliki aset dan berutang (\d+) ribu rupiah; keluarga melunasi (\d+) ribu rupiah tanpa utang baru; tentukan saldo bersihnya',q)
    if m:
        return 'utang bersih', first(a)==-int(m[1])+int(m[2])
    m = re.fullmatch(r'lift bergerak dari lantai ([−-]?\d+) ke lantai (\d+); berapa lantai yang ditempuh',q)
    if m:
        return 'lantai', first(a)==abs(numeric(m[2])-numeric(m[1]))
    m = re.fullmatch(r'lift dari lantai ([−-]?\d+) naik (\d+) lantai lalu turun (\d+) lantai; di lantai berapa berhenti',q)
    if m:
        return 'lantai', first(a)==numeric(m[1])+int(m[2])-int(m[3])
    m = re.fullmatch(r'skor awal (\d+) poin, tambahan (\d+) poin lalu pengurangan (\d+) poin; berapa skor akhirnya',q)
    if m:
        return 'skor', first(a)==int(m[1])+int(m[2])-int(m[3])
    m = re.fullmatch(r'.+ memulai dengan ([−-]?\d+) poin, mendapat bonus (\d+) poin, lalu penalti (\d+) poin; berapa skor akhirnya',q)
    if m:
        return 'skor', first(a)==numeric(m[1])+int(m[2])-int(m[3])
    m = re.fullmatch(r'penyelam berada (\d+) meter di bawah permukaan lalu naik (\d+) meter; berapa (?:kedalamannya sekarang|posisinya)',q)
    if m:
        position=-int(m[1])+int(m[2])
        return 'kedalaman', position<0 and first(a)==-position and a.endswith('di bawah permukaan')
    m = re.fullmatch(r'penyelam berada (\d+) meter di bawah permukaan; berapa meter ia harus naik agar tepat mencapai permukaan',q)
    if m:
        return 'kedalaman', first(a)==int(m[1])
    m = re.fullmatch(r'penyelam pertama di posisi ([−-]?\d+) meter dan kedua di ([−-]?\d+) meter; berapa jarak vertikal mereka',q)
    if m:
        return 'jarak kedalaman', first(a)==abs(numeric(m[1])-numeric(m[2]))
    m = re.fullmatch(r'penyelam dari posisi ([−-]?\d+) meter naik (\d+) meter; simpulkan perubahan dan lokasi akhirnya',q)
    if m:
        output=re.fullmatch(r'naik (\d+) meter dan berakhir (\d+) meter di bawah permukaan',a)
        return 'kesimpulan kedalaman', bool(output and output[1]==m[2] and numeric(m[1])+int(m[2])==-int(output[2]))
    m = re.fullmatch(r'penyelam berada (\d+) meter di bawah permukaan dan pelampung (\d+) meter di atasnya; berapa selisih ketinggiannya',q)
    if m:
        return 'ketinggian', first(a)==int(m[1])+int(m[2])
    m = re.fullmatch(r'grafik menunjukkan ([−-]?\d+)°C lalu ([−-]?\d+)°C; apa arah perubahan dan besarnya',q)
    if m:
        change=numeric(m[2])-numeric(m[1])
        return 'grafik (dua titik)', first(a)==abs(change) and a.startswith('naik' if change>0 else ('turun' if change<0 else 'tetap'))
    m = re.fullmatch(rf'taksir jumlah ({NUMBER}) \+ ({NUMBER}) dengan membulatkan ke ribuan terdekat',q)
    if m:
        def rounded(value): return ((numeric(value)+500)//1000)*1000
        return 'taksiran', first(a)==rounded(m[1])+rounded(m[2])
    m = re.fullmatch(rf'tuliskan (.+) sebagai bilangan biasa',q)
    if m:
        try: return 'notasi ke biasa', calculate(m[1])==numeric(a)
        except (SyntaxError,ValueError): return None
    m = re.fullmatch(r'mana lebih besar, (.+) atau (.+)',q)
    if m:
        try: return 'banding ilmiah', calculate(a)==max(calculate(m[1]),calculate(m[2]))
        except (SyntaxError,ValueError): return None
    m = re.fullmatch(r'bacalah nomor dokumen ([\d-]+) per kelompok tanda hubung',q)
    if m:
        return 'kode (kelompok saja)', a==', lalu '.join(m[1].split('-'))
    scales={'ribu':10**3,'juta':10**6,'miliar':10**9,'triliun':10**12}
    m = re.fullmatch(rf'(?:nyatakan|ubahlah) ({NUMBER}) (ribu|juta|miliar|triliun)(?: (lembar|rupiah))? (?:ke dalam|dalam) (?:(ribu|juta|miliar|triliun)(?: rupiah)?|lembar|rupiah)',q)
    if m:
        output=re.fullmatch(rf'({NUMBER})(?: (ribu|juta|miliar|triliun))?(?: lembar| rupiah)?',a)
        target=scales.get(m[4],1)
        return 'satuan kelompok', bool(output and scales.get(output[2],1)==target and numeric(output[1])*target==numeric(m[1])*scales[m[2]])
    m = re.fullmatch(rf'berita menyebut penduduk wilayah ({NUMBER}) juta jiwa; berapa jiwa itu',q)
    if m:
        return 'satuan kelompok', first(a)==numeric(m[1])*10**6
    m = re.fullmatch(rf'.+ mencatat panen kebunnya ({NUMBER}) kg dan kebun tetangga ({NUMBER}) kg; berapa selisihnya',q)
    if m:
        return 'selisih', first(a)==abs(numeric(m[1])-numeric(m[2]))
    m = re.fullmatch(rf'penduduk kota pertama ({NUMBER}) jiwa dan kota kedua ({NUMBER}) jiwa; berapa selisih penduduknya',q)
    if m:
        return 'selisih', first(a)==abs(numeric(m[1])-numeric(m[2]))
    m = re.fullmatch(rf'dua wilayah terpisah mempunyai penduduk ({NUMBER}) dan ({NUMBER}) jiwa pada tahun sama; berapa totalnya',q)
    if m:
        return 'total penduduk', first(a)==numeric(m[1])+numeric(m[2])
    m = re.fullmatch(r'jumlahkan ([IVXLCDM]+) \+ ([IVXLCDM]+) dengan mengubah ke desimal lebih dulu',q)
    if m:
        return 'jumlah Romawi', roman_value(a)==roman_value(m[1])+roman_value(m[2])
    m = re.fullmatch(r'tuliskan nilai (?:kelompok Babilonia|lambang Maya bertingkat) \((\d+), (\d+)\) pada basis (enam puluh|dua puluh) dalam desimal',q)
    if m:
        base=60 if m[3]=='enam puluh' else 20
        return 'kelompok basis', int(m[1])<base and int(m[2])<base and first(a)==int(m[1])*base+int(m[2])
    m = re.fullmatch(r'lambang Mesir menulis (\d+) lambang ratusan, (\d+) lambang puluhan, dan (\d+) lambang satuan; bilangan berapa itu',q)
    if m:
        return 'aditif Mesir', first(a)==int(m[1])*100+int(m[2])*10+int(m[3])
    m = re.fullmatch(r'uraikan (\d+) menurut nilai tempat basis sepuluh',q)
    if m:
        return 'uraian desimal (nilai saja)', calculate(a)==int(m[1])
    m = re.fullmatch(r'uraikan bilangan basis tiga ([012]+) menurut nilai tempatnya',q)
    if m:
        return 'basis tiga', first(a)==int(m[1],3)
    m = re.fullmatch(r'tuliskan bilangan (\d+) dalam Romawi dan biner untuk proyek kelas',q)
    if m:
        output=re.fullmatch(r'([IVXLCDM]+) dan ([01]+)',a)
        return 'dua sistem', bool(output and roman_value(output[1])==int(m[1])==int(output[2],2))
    m = re.fullmatch(r'tuliskan (\d+) desimal dalam biner dan Romawi',q)
    if m:
        output=re.fullmatch(r'([01]+) biner dan ([IVXLCDM]+) Romawi',a)
        return 'dua sistem', bool(output and int(output[1],2)==int(m[1])==roman_value(output[2]))
    m = re.fullmatch(r'tuliskan (\d+) desimal dalam biner, oktal, dan heksadesimal',q)
    if m:
        output=re.fullmatch(r'([01]+) biner, ([0-7]+) oktal, ([0-9A-F]+) heksadesimal',a)
        return 'tiga sistem', bool(output and int(output[1],2)==int(output[2],8)==int(output[3],16)==int(m[1]))
    m = re.fullmatch(r'ubah ([0-9A-F]+) pada basis (delapan|enam belas) ke desimal',q)
    if m:
        return 'basis', first(a)==int(m[1],8 if m[2]=='delapan' else 16)
    m = re.fullmatch(r'ringkas durasi (\d+) detik sebagai menit dan detik',q)
    if m:
        output=re.fullmatch(r'(\d+) menit (\d+) detik',a)
        return 'menit-detik', bool(output and int(output[1])*60+int(output[2])==int(m[1]) and int(output[2])<60)
    m = re.fullmatch(r'.+ menempuh perjalanan (\d+) menit; nyatakan sebagai jam dan menit',q)
    if m:
        output=re.fullmatch(r'(\d+) jam (\d+) menit',a)
        return 'jam-menit', bool(output and int(output[1])*60+int(output[2])==int(m[1]) and int(output[2])<60)
    # Klaim siswa yang seluruhnya aritmetika: nilai klaim dan angka koreksinya.
    if q.startswith('seorang siswa menulis '):
        expression=q.removeprefix('seorang siswa menulis ').split(';')[0]
        match=EQUATION.match(expression)
        if match and match.start()==0:
            values=[calculate(p) for p in match[0].split('=')]
            valid=all(value==values[0] for value in values)
            if valid:
                return 'pemeriksaan klaim', a.startswith('benar')
            correction=re.search(r'(?:hasil benar|suhu akhir)\s+([−-]?\d+)',a)
            if correction:
                return 'pemeriksaan klaim', a.startswith('keliru') and numeric(correction[1])==values[0]
            same_lhs=norm(match[0].split('=')[0])
            equations=list(numeric_equations(a))
            matching=[(eq,ok) for eq,ok,_ in equations if norm(eq.split('=')[0])==same_lhs]
            if matching:
                return 'pemeriksaan klaim', a.startswith('keliru') and all(ok for _,ok in matching)
    return verify_review_key(q, a)

def verify_review_key(q: str, a: str) -> tuple[str, bool] | None:
    """Soal diagnosis dan konteks dengan angka serta hubungan yang eksplisit."""
    signed=rf'[−+-]?{NUMBER}'
    def first(value):
        m=re.search(signed,value)
        if not m: raise ValueError('jawaban numerik tidak ditemukan')
        return numeric(m[0])
    def temps(value): return [numeric(x) for x in re.findall(rf'({signed})°C',value)]
    def verdict(valid): return a.startswith('benar' if valid else 'keliru')
    m=re.fullmatch(rf'.+ membaca lemari beku A bersuhu ({signed})°C dan B ({signed})°C; lemari mana lebih dingin',q)
    if m:
        left,right=numeric(m[1]),numeric(m[2])
        return 'minimum suhu', left!=right and a.startswith('lemari A' if left<right else 'lemari B') and temps(a)==[min(left,right)]
    m=re.fullmatch(r'jelaskan strategi untuk (.+)',q)
    if m:
        equations=list(numeric_equations(a))
        return 'strategi (hasil saja)', bool(equations and all(ok for _,ok,_ in equations) and calculate(equations[-1][0].split('=')[-1])==calculate(m[1]))
    m=re.fullmatch(rf'seorang siswa membaca ({NUMBER}) sebagai (.+); periksa',q)
    if m:
        valid=numeric(m[1])==words_value(m[2])
        correction=a.partition('yang benar ')[2]
        return 'diagnosis bacaan', verdict(valid) and (valid or bool(correction and words_value(correction)==numeric(m[1])))
    m=re.fullmatch(rf'seorang siswa menulis ([a-z ]+) sebagai ({NUMBER}); (betulkan|periksa)',q)
    if m:
        expected=words_value(m[1]); valid=expected==numeric(m[2])
        if m[3]=='betulkan': return 'diagnosis tulisan', numeric(a)==expected
        correction=a.partition('yang benar ')[2]
        return 'diagnosis tulisan', verdict(valid) and (valid or bool(correction and numeric(correction)==expected))
    m=re.fullmatch(r'seorang siswa menulis ([\d.]+) untuk (.+); betulkan',q)
    if m:
        return 'kelompok digit', bool(re.fullmatch(r'\d{1,3}(?:\.\d{3})*',a) and numeric(a)==words_value(m[2]) and re.sub(r'\D','',m[1])==re.sub(r'\D','',a))
    m=re.fullmatch(rf'seorang siswa menulis ({NUMBER}) miliar sebagai ({NUMBER}); betulkan',q)
    if m:
        return 'diagnosis kelompok', first(a)==numeric(m[1])*10**9
    m=re.fullmatch(rf'jelaskan cara membaca ({NUMBER}) tanpa kehilangan kelompok ribunya',q)
    if m and '; dibaca ' in a:
        group, words=a.split('; dibaca ',1)
        digits=re.findall(r'\d+',group)
        return 'strategi bacaan', words_value(words)==numeric(m[1]) and ''.join(digits)==m[1].replace('.','')
    m=re.fullmatch(rf'tabel panen \(kg\) memuat Desa (\w+): tahun (\d+): ({NUMBER}), tahun (\d+): ({NUMBER}); baca panen Desa (\w+) tahun (\d+)',q)
    if m:
        records={m[2]:numeric(m[3]),m[4]:numeric(m[5])}
        return 'sel tabel', m[1]==m[6] and m[7] in records and first(a)==records.get(m[7]) and a.endswith(' kg')
    m=re.fullmatch(rf'pada tabel dengan satuan ribu kg tertulis panen Desa \w+ sebesar ({NUMBER}); nyatakan dalam kg',q)
    if m:
        return 'pengali tabel', first(a)==numeric(m[1])*1000 and a.endswith(' kg')
    m=re.fullmatch(rf'tabel bersatuan ribu rupiah memuat ({NUMBER}); seorang siswa membacanya sebagai ({NUMBER}) rupiah; betulkan',q)
    if m:
        return 'pengali tabel', first(a)==numeric(m[1])*1000 and a.endswith(' rupiah')
    m=re.fullmatch(rf'laporan memuat ({NUMBER}) bibit; tuliskan ringkas dalam juta bibit',q)
    if m:
        return 'ringkas eksak', first(a)*10**6==numeric(m[1]) and a.endswith(' juta bibit')
    m=re.fullmatch(rf'.+ mencatat penjualan ({NUMBER}) ribu rupiah dan ({NUMBER}) juta rupiah; berapa total dalam juta rupiah',q)
    if m:
        return 'total sesatuan', first(a)==numeric(m[1])/1000+numeric(m[2]) and a.endswith(' juta rupiah')
    scales={'ribu':1000,'juta':10**6,'miliar':10**9,'triliun':10**12}
    m=re.fullmatch(rf'seorang siswa menyatakan ({NUMBER}) (ribu|juta|miliar|triliun) (?:=|sama dengan) ({NUMBER}) (ribu|juta|miliar|triliun); periksa(?: klaimnya)?',q)
    if m:
        left,right=numeric(m[1])*scales[m[2]],numeric(m[3])*scales[m[4]]
        return 'klaim kelompok', verdict(left==right) and (left!=right or first(a)==left)
    m=re.fullmatch(rf'tabel bersatuan ribu rupiah mencatat belanja A ({NUMBER}) dan B ({NUMBER}); berapa total dalam rupiah',q)
    if m:
        return 'total tabel', first(a)==(numeric(m[1])+numeric(m[2]))*1000 and a.endswith(' rupiah')
    m=re.fullmatch(rf'percetakan menerima pesanan ({NUMBER}) dan ({NUMBER}) lembar; taksir total dengan membulatkan setiap pesanan ke ribuan',q)
    if m:
        rounded=lambda value: ((numeric(value)+500)//1000)*1000
        return 'taksiran cerita', first(a)==rounded(m[1])+rounded(m[2])
    m=re.fullmatch(rf'suhu pagi ({signed})°C naik (\d+) derajat; simpulkan suhu akhirnya',q)
    if m:
        value=numeric(m[1])+int(m[2])
        return 'kesimpulan suhu', first(a)==value and ('di bawah nol' in a if value<0 else 'di atas nol' in a if value>0 else 'nol' in a)
    m=re.fullmatch(r'.+ tidak punya aset dan berutang (\d+) ribu rupiah; keluarga melunasi (\d+) ribu tanpa utang baru; simpulkan saldo bersihnya',q)
    if m:
        expected=-int(m[1])+int(m[2])
        output=re.fullmatch(r'saldo bersih ([−-]?\d+) ribu rupiah, utang tersisa (\d+) ribu rupiah',a)
        return 'kesimpulan utang', bool(output and numeric(output[1])==expected and int(output[2])==max(0,-expected))
    m=re.fullmatch(r'seorang siswa menulis skor awal (\d+), bonus (\d+), penalti (\d+) memberi (.+); periksa',q)
    if m:
        expected=int(m[1])+int(m[2])-int(m[3])
        claim=m[4].split('=')
        valid=all(calculate(part)==expected for part in claim)
        return 'klaim skor', verdict(valid) and first(a)==expected
    m=re.fullmatch(r'soal latihan menetapkan batas kedalaman (\d+) meter; posisi penyelam ([−-]?\d+) meter; berapa meter lagi sebelum mencapai batas',q)
    if m:
        limit,position=int(m[1]),numeric(m[2])
        return 'batas kedalaman', -limit<=position<=0 and first(a)==limit+position
    m=re.fullmatch(r'laporan menyatakan penyelam dari ([−-]?\d+) meter naik (\d+) meter dan tetap di bawah permukaan; apakah laporan konsisten',q)
    if m:
        position=numeric(m[1])+int(m[2])
        # Kasus di atas permukaan: tolak cerita dengan asumsi tetap di air.
        if position>0:
            return 'domain penyelam', a.startswith('tidak') and first(a)==position and 'di atas permukaan' in a
        return None
    m=re.fullmatch(r'.+ mengamati penyelam di ([−-]?\d+) meter, naik (\d+) meter, lalu turun (\d+) meter; di mana posisi akhirnya',q)
    if m:
        position=numeric(m[1])+int(m[2])-int(m[3])
        return 'gerak penyelam', position<0 and first(a)==-position and a.endswith('di bawah permukaan')
    m=re.fullmatch(r'grafik menghubungkan titik .+; simpulkan arahnya',q)
    if m and len(temps(q))==3:
        x,y,z=temps(q)
        output=re.fullmatch(r'(naik|turun) (\d+) derajat lalu (naik|turun) (\d+) derajat; perubahan total (naik|turun) (\d+) derajat',a)
        def change(direction,amount): return int(amount)*(1 if direction=='naik' else -1)
        return 'grafik tiga titik', bool(output and change(output[1],output[2])==y-x and change(output[3],output[4])==z-y and change(output[5],output[6])==z-x)
    m=re.fullmatch(r'nilai turun dari ([−-]?\d+) ke ([−-]?\d+); siswa menyebut perubahan ([−-]?\d+) dan jarak (\d+); periksa',q)
    if m:
        change=numeric(m[2])-numeric(m[1])
        if numeric(m[3])==change and int(m[4])==abs(change):
            return 'dua klaim', a=='kedua klaim benar'
        return None
    m=re.fullmatch(r'penyelam A berada pada posisi ([−-]?\d+) meter dan B ([−-]?\d+) meter; siapa lebih dalam',q)
    if m:
        x,y=numeric(m[1]),numeric(m[2])
        return 'banding kedalaman', x!=y and a.startswith('penyelam A' if x<y else 'penyelam B') and first(a)==-min(x,y)
    m=re.fullmatch(r'saldo A ([−-]?\d+) ribu rupiah dan B ([−-]?\d+) ribu rupiah, keduanya hanya utang; siapa lebih berutang',q)
    if m:
        x,y=numeric(m[1]),numeric(m[2])
        return 'banding utang', x<0 and y<0 and x!=y and a.startswith('A,' if x<y else 'B,') and first(a)==-min(x,y)
    m=re.fullmatch(r'seorang siswa menyatakan ([−-]?\d+) lebih kecil daripada ([−-]?\d+); periksa memakai garis bilangan',q)
    if m:
        return 'klaim urutan', verdict(numeric(m[1])<numeric(m[2]))
    m=re.fullmatch(r'berita rekaan menyebut suhu turun (\d+) derajat dari ([−-]?\d+)°C; berapa suhu akhirnya',q)
    if m:
        return 'berita suhu', first(a)==numeric(m[2])-int(m[1])
    m=re.fullmatch(r'suhu turun dari ([−-]?\d+)°C menjadi ([−-]?\d+)°C; sebut suhu akhir dan besar penurunannya',q)
    if m:
        output=re.fullmatch(r'suhu akhir ([−-]?\d+)°C; turun (\d+) derajat Celsius',a)
        return 'suhu akhir dan selisih', bool(output and numeric(output[1])==numeric(m[2]) and int(output[2])==numeric(m[1])-numeric(m[2]))
    m=re.fullmatch(r'seorang siswa menulis suhu turun (\d+) derajat dari ([−-]?\d+)°C berakhir pada ([−-]?\d+)°C; periksa jawabannya',q)
    if m:
        expected=numeric(m[2])-int(m[1])
        return 'klaim suhu', verdict(expected==numeric(m[3])) and first(a)==expected
    m=re.fullmatch(r'.+ membaca prakiraan rekaan: dari ([−-]?\d+)°C suhu turun (\d+) derajat; dengan aturan latihan yang sama, apakah syarat terpenuhi',q)
    if m:
        expected=numeric(m[1])-int(m[2])
        return 'ambang suhu (nol)', a.startswith('ya' if expected<0 else 'tidak') and first(a)==expected
    m=re.fullmatch(r'seorang siswa menulis suhu (.+?) derajat di bawah nol sebagai \+\d+°C; betulkan',q)
    if m:
        return 'tanda verbal', first(a)==-words_value(m[1]) and a.endswith('°C')
    m=re.fullmatch(r'seorang siswa menulis urutan (.+?) dari terkecil; betulkan',q)
    if m:
        values=[numeric(x.strip()) for x in m[1].split(', ')]
        output=[numeric(x.strip()) for x in a.split(', ')]
        return 'diagnosis urutan', output==sorted(values)
    m=re.fullmatch(r'seorang siswa menyebut selisih suhu ([−-]?\d+)°C dan ([−-]?\d+)°C hanya (\d+) derajat; betulkan',q)
    if m:
        return 'selisih suhu', first(a)==abs(numeric(m[1])-numeric(m[2]))
    m=re.fullmatch(r'lift dari lantai ([−-]?\d+) naik (\d+) lantai; siswa menyatakan berakhir di ([−-]?\d+); periksa',q)
    if m:
        expected=numeric(m[1])+int(m[2])
        return 'klaim lift', verdict(expected==numeric(m[3])) and first(a)==expected
    m=re.fullmatch(r'seorang siswa menulis (\d+|[a-z ]+) sebagai ([IVXLCDM]+); periksa(?: menurut konvensi modern)?',q)
    if m:
        expected=int(m[1]) if m[1].isdigit() else words_value(m[1])
        try: valid=roman_value(m[2])==expected
        except ValueError: valid=False
        return 'klaim Romawi', verdict(valid)
    m=re.fullmatch(r'hitung ([IVXLCDM]+) dikurangi ([IVXLCDM]+) dan jelaskan bagaimana menuliskan hasil nol',q)
    if m:
        return 'nol Romawi', roman_value(m[1])-roman_value(m[2])==0 and first(a)==0 and 'tidak ada lambang Romawi' in a
    m=re.fullmatch(r'seorang siswa (?:menyatakan pasangan|membaca dua tingkat Maya) \((\d+), (\d+)\) (?:pada basis enam puluh bernilai|sebagai) (\d+) desimal; periksa',q)
    if m:
        base=60 if 'basis enam puluh' in q else 20
        expected=int(m[1])*base+int(m[2]); valid=expected==int(m[3])
        equation=list(numeric_equations(a))
        return 'klaim basis bertingkat', verdict(valid) and bool(equation) and all(ok for _,ok,_ in equation) and calculate(equation[-1][0].split('=')[-1])==expected
    m=re.fullmatch(r'seorang siswa mengubah (\d+)(?: desimal)? (?:menjadi|ke biner dan menulis) ([01]+)(?: biner)?; periksa',q)
    if m:
        expected=int(m[1]);valid=int(m[2],2)==expected
        if valid: return 'klaim biner', verdict(True)
        correction=re.search(r'(?:ditulis|yang benar) ([01]+) biner',a)
        return 'klaim biner', verdict(False) and bool(correction and int(correction[1],2)==expected)
    m=re.fullmatch(r'seorang siswa mengaku (\d+) adalah tulisan biner untuk (\d+); periksa',q)
    if m:
        legal=set(m[1])<=set('01')
        valid=legal and int(m[1],2)==int(m[2])
        correct=re.search(r'ditulis ([01]+) dalam biner',a)
        return 'digit basis', verdict(valid) and bool(correct and int(correct[1],2)==int(m[2]))
    m=re.fullmatch(r'seorang siswa (?:menyebut|menyatakan) ([01]+) biner bernilai (\d+)(?: desimal)?(?: karena membalik bobot)?; periksa',q)
    if m:
        expected=int(m[1],2); valid=expected==int(m[2])
        corrected=re.search(r'biner bernilai (\d+) desimal',a)
        return 'klaim nilai biner', verdict(valid) and (valid or bool(corrected and int(corrected[1])==expected))
    m=re.fullmatch(r'seorang siswa mengalikan (\d+) yang ditulis ([01]+) biner dengan dua dan memperoleh ([01]+) biner; periksa',q)
    if m:
        expected=2*int(m[1]);valid=int(m[2],2)==int(m[1]) and int(m[3],2)==expected
        return 'geser biner', verdict(valid) and 'ke kiri' in a and int(m[3],2)==expected
    m=re.fullmatch(r'jelaskan nilai ([0-7]+) pada basis delapan dan ([0-9A-F]+) pada basis enam belas',q)
    if m:
        output=re.fullmatch(r'([0-7]+) oktal bernilai (\d+) desimal; ([0-9A-F]+) heksadesimal bernilai (\d+) desimal',a)
        return 'beda basis', bool(output and output[1]==m[1] and output[3]==m[2] and int(output[2])==int(m[1],8) and int(output[4])==int(m[2],16))
    m=re.fullmatch(r'panitia memberi label ([IVXLCDM]+) pada (\d+) paket; tuliskan jumlah paket yang sama dalam biner',q)
    if m:
        output=re.fullmatch(r'([01]+) biner',a)
        return 'konversi label', bool(output and int(output[1],2)==int(m[2])==roman_value(m[1]))
    return verify_refined_key(q, a)


def verify_refined_key(q: str, a: str) -> tuple[str, bool] | None:
    def first(value):
        m=re.search(r'[−+-]?\d+',value)
        if not m: raise ValueError('jawaban numerik tidak ditemukan')
        return numeric(m[0])
    m=re.fullmatch(r'utang kelompok (\d+) ribu rupiah ditulis sebagai saldo ([−-]?\d+); ([a-z ]+) anggota menanggung sama besar; berapa saldo bagian tiap anggota',q)
    if m:
        members=words_value(m[3])
        return 'pembagian utang', members>0 and numeric(m[2])==-int(m[1]) and first(a)==numeric(m[2])/members
    m=re.fullmatch(r'.+ melihat penunjuk termometer ([a-z ]+) selang di bawah nol; tiap selang bernilai (\d+) derajat Celsius; berapa suhu terbaca',q)
    if m:
        return 'skala termometer', first(a)==-words_value(m[1])*int(m[2]) and a.endswith('°C')
    m=re.fullmatch(r'nilai bergerak dari ([−-]?\d+) ke ([−-]?\d+); ringkas nilai awal, akhir, arah perubahan, dan jaraknya',q)
    if m:
        x,y=numeric(m[1]),numeric(m[2])
        output=re.fullmatch(r'awal ([−-]?\d+), akhir ([−-]?\d+), (naik|turun) (\d+) satuan, dan jarak (\d+) satuan',a)
        return 'ringkasan perubahan', bool(output and numeric(output[1])==x and numeric(output[2])==y and output[3]==('naik' if y>x else 'turun') and int(output[4])==abs(y-x)==int(output[5]))
    m=re.fullmatch(r'dalam model Maya basis dua puluh murni, bagaimana (\d+) satuan ditambah (\d+) satuan dicatat sebagai dua tingkat',q)
    if m:
        output=re.fullmatch(r'\((\d+), (\d+)\), yaitu (\d+) desimal',a)
        expected=int(m[1])+int(m[2])
        return 'pengelompokan vigesimal', bool(output and (int(output[1]),int(output[2]))==divmod(expected,20) and int(output[3])==expected)
    m=re.fullmatch(r'satu digit Maya memuat ([a-z ]+) garis dan ([a-z ]+) titik; berapa nilainya',q)
    if m:
        bars,dots=words_value(m[1]),words_value(m[2])
        return 'digit Maya', bars<=3 and dots<=4 and first(a)==5*bars+dots
    m=re.fullmatch(r'dua tingkat Maya ditransliterasikan \((\d+), (\d+)\); berapa nilainya',q)
    if m:
        return 'nilai tempat Maya', int(m[1])<20 and int(m[2])<20 and first(a)==int(m[1])*20+int(m[2])
    m=re.fullmatch(r'tingkat atas Maya memuat ([a-z ]+) garis tanpa titik dan bawah ([a-z ]+) garis ([a-z ]+) titik; baca nilainya',q)
    if m:
        top=words_value(m[1])*5;bottom=words_value(m[2])*5+words_value(m[3])
        return 'dua tingkat Maya', top<20 and bottom<20 and first(a)==top*20+bottom
    m=re.fullmatch(r'model Mesir menulis (\d+) dengan ([a-z ]+) lambang ratusan, ([a-z ]+) puluhan, dan ([a-z ]+) satuan; berapa lambang diperlukan',q)
    if m:
        hundreds,tens,ones=map(words_value,(m[2],m[3],m[4]))
        return 'banyak lambang Mesir', int(m[1])==hundreds*100+tens*10+ones and first(a)==hundreds+tens+ones
    m=re.fullmatch(r'model Mesir memakai ([a-z ]+) lambang puluhan dan ([a-z ]+) satuan; Yunani menulis ([κγλδ]+)ʹ; apakah nilainya sama',q)
    if m:
        egypt=words_value(m[1])*10+words_value(m[2])
        greek=sum({'κ':20,'γ':3,'λ':30,'δ':4}[c] for c in m[3])
        return 'Mesir dan Yunani', a.startswith('ya' if egypt==greek else 'tidak') and first(a)==egypt==greek
    m=re.fullmatch(r'.+ membuat kartu nilai (\d+) dengan model ([a-z ]+) cap puluhan dan ([a-z ]+) cap satuan; berapa cap yang ia pakai',q)
    if m:
        tens,ones=words_value(m[2]),words_value(m[3])
        return 'banyak cap', int(m[1])==tens*10+ones and first(a)==tens+ones
    return verify_applied_key(q, a)


def verify_applied_key(q: str, a: str) -> tuple[str, bool] | None:
    def first(value):
        m=re.search(rf'[−+-]?{NUMBER}',value)
        if not m: raise ValueError('angka jawaban tidak ditemukan')
        return numeric(m[0])
    m=re.fullmatch(r'garis bilangan mempunyai jarak ([a-z ]+) satuan per selang; berapa selang dari nol untuk menandai ([−-]?\d+)',q)
    if m:
        step=words_value(m[1]);position=numeric(m[2])
        output=re.fullmatch(r'([a-z ]+) selang ke (kiri|kanan)',a)
        return 'skala garis bilangan', bool(output and step>0 and words_value(output[1])*step==abs(position) and output[2]==('kiri' if position<0 else 'kanan'))
    m=re.fullmatch(r'suhu ruang dingin ([−-]?\d+)°C kemudian turun (\d+) derajat; berapa suhu akhirnya',q)
    if m:
        return 'cerita suhu', first(a)==numeric(m[1])-int(m[2]) and a.endswith('°C')
    m=re.fullmatch(rf'.+ memiliki (\d+) kardus berisi ({NUMBER}) lembar, (\d+) bundel berisi ({NUMBER}) lembar, dan (\d+) lembar lepas; berapa jumlahnya',q)
    if m:
        return 'nilai tempat kemasan', first(a)==int(m[1])*numeric(m[2])+int(m[3])*numeric(m[4])+int(m[5])
    m=re.fullmatch(rf'pengelola mencatat ({NUMBER}) pengunjung; tuliskan untuk laporan yang dibulatkan ke ribuan',q)
    if m:
        rounded=((numeric(m[1])+500)//1000)*1000
        return 'laporan ribuan', a.startswith('sekitar ') and first(a)==rounded
    m=re.fullmatch(rf'data rekaan populasi ({NUMBER}) jiwa dibulatkan ke jutaan untuk ringkasan; tuliskan',q)
    if m:
        rounded=((numeric(m[1])+500_000)//10**6)*10**6
        return 'laporan jutaan', a.startswith('sekitar ') and a.endswith(' juta jiwa') and first(a)*10**6==rounded
    m=re.fullmatch(rf'untuk taksiran jumlah dengan pembulatan setiap suku ke ribuan, siswa menyebut ({NUMBER}) dan ({NUMBER}) memberi ({NUMBER}); periksa',q)
    if m:
        rounded=lambda x: ((numeric(x)+500)//1000)*1000
        expected=rounded(m[1])+rounded(m[2]);valid=expected==numeric(m[3])
        # Jawaban klaim benar juga menyebut hasil taksiran; nilai di akhir kalimat.
        output=re.search(rf'taksirannya ({NUMBER})$',a)
        return 'klaim taksiran', a.startswith('benar' if valid else 'keliru') and bool(output and numeric(output[1])==expected)
    m=re.fullmatch(rf'.+ mencatat tahun \d+, harga \w+ ({NUMBER}) rupiah, harga \w+ ({NUMBER}) rupiah, dan stok \d+ unit; berapa total harga \w+ dan \w+',q)
    if m:
        return 'seleksi data harga', first(a)==numeric(m[1])+numeric(m[2])
    m=re.fullmatch(r'saldo (\d+) ribu rupiah, setoran (\d+) ribu, penarikan (\d+) ribu; catatan menyebut saldo akhir ([−+-]?\d+) ribu; periksa',q)
    if m:
        expected=int(m[1])+int(m[2])-int(m[3]);valid=expected==numeric(m[4])
        return 'klaim rekening', a.startswith('benar' if valid else 'keliru') and first(a)==expected
    m=re.fullmatch(r'.+ mempunyai saldo rekening rekaan ([−-]?\d+) ribu rupiah; berapa setoran agar saldonya tepat nol',q)
    if m:
        return 'setoran ke nol', numeric(m[1])<0 and first(a)==-numeric(m[1])
    m=re.fullmatch(r'kepala tabel memakai °C; kota (\w+) ([a-z ]+) derajat di bawah nol dan (\w+) ([a-z ]+) derajat di atas nol; isi kedua sel',q)
    if m:
        output=re.fullmatch(r'(\w+) = ([−-]?\d+) dan (\w+) = \+?(\d+)',a)
        return 'sel tabel bertanda', bool(output and output[1]==m[1] and output[3]==m[3] and numeric(output[2])==-words_value(m[2]) and numeric(output[4])==words_value(m[4]))
    m=re.fullmatch(r'.+ membuat label nomor (\d+) untuk koleksi kelas; tuliskan dalam angka Romawi',q)
    if m:
        return 'label Romawi', roman_value(a)==int(m[1])
    m=re.fullmatch(r'model data kelas menyimpan nilai desimal (\d+) pada satu byte; tuliskan sebagai dua digit heksadesimal',q)
    if m:
        return 'byte heksadesimal', bool(0<=int(m[1])<=255 and re.fullmatch(r'[0-9A-F]{2}',a) and int(a,16)==int(m[1]))
    m=re.fullmatch(r'kotak kelas berlabel jumlah ([IVXLCDM]+) mendapat tambahan ([IVXLCDM]+) benda; berapa label jumlah akhirnya',q)
    if m:
        return 'cerita Romawi', roman_value(a)==roman_value(m[1])+roman_value(m[2])
    m=re.fullmatch(r'untuk presentasi kelas, isi baris tabel nilai (\d+) pada kolom desimal, Romawi, dan biner',q)
    if m:
        output=re.fullmatch(r'desimal (\d+), Romawi ([IVXLCDM]+), biner ([01]+)',a)
        return 'tabel tiga sistem', bool(output and int(output[1])==roman_value(output[2])==int(output[3],2)==int(m[1]))
    m=re.fullmatch(r'tuliskan tanggal rekaan (\d+)-(\d+)-(\d+) dengan hari, bulan, dan tahun masing-masing dalam Romawi',q)
    if m:
        from datetime import date
        day,month,year=map(int,m.groups())
        date(year,month,day)  # validitas domain tanggal ikut diuji
        output=re.fullmatch(r'([IVXLCDM]+)-([IVXLCDM]+)-([IVXLCDM]+)',a)
        return 'tanggal Romawi', bool(output and [roman_value(x) for x in output.groups()]==[day,month,year])
    return None



def hypothetical_at(text: str, offset: int) -> bool:
    clause = re.split(r'\.\s|;', text[:offset])[-1].casefold()
    markers = ('siswa menulis', 'dan menulis', 'siswa menyatakan', 'siswa menyebut', 'siswa mengaku', 'menganggap')
    return any(marker in clause for marker in markers) and 'yang benar' not in clause and 'padahal' not in clause


def typed_claims(value: str):
    """Klaim bertipe: tidak menyamakan tulisan basis dua dengan desimal."""
    text = plain(value)
    patterns = (
        ('jam-menit', r'(\d+) menit = (\d+) jam (\d+) menit',
         lambda m: int(m[1]) == 60*int(m[2])+int(m[3]) and int(m[3])<60),
        ('hasil bagi menit', r'(\d+) ÷ 60 = (\d+) jam sisa (\d+) menit',
         lambda m: (int(m[2]),int(m[3])) == divmod(int(m[1]),60)),
        ('Romawi', r'(?<![\w−-])(\d+)\s*=\s*([IVXLCDM]+)\b',
         lambda m: int(m[1]) == roman_value(m[2])),
        ('Romawi balik', r'\b([IVXLCDM]+)\s*=\s*(\d+)\b',
         lambda m: roman_value(m[1]) == int(m[2])),
        ('biner', r'(?<![\w−-])(\d+)\s*=\s*([01]+)\s*(?:pada basis 2|biner)\b',
         lambda m: int(m[1]) == int(m[2],2)),
        ('perbandingan', rf'(?<![\w.])([−-]?{NUMBER})\s*([<>≤≥])\s*([−-]?{NUMBER})(?!\d|[.,]\d)',
         lambda m: {'<':numeric(m[1])<numeric(m[3]), '>':numeric(m[1])>numeric(m[3]),
                    '≤':numeric(m[1])<=numeric(m[3]), '≥':numeric(m[1])>=numeric(m[3])}[m[2]]),
        ('perbandingan verbal', rf'(?<![\w.])([−-]?{NUMBER})(?:°C)? (lebih kecil (?:dari|daripada)|lebih besar (?:dari|daripada)|lebih dingin daripada) ([−-]?{NUMBER})(?:°C)?(?!\d|[.,]\d)',
         lambda m: numeric(m[1])>numeric(m[3]) if m[2].startswith('lebih besar') else numeric(m[1])<numeric(m[3])),
    )
    for kind, pattern, predicate in patterns:
        for match in re.finditer(pattern,text):
            if hypothetical_at(text,match.start()):
                continue
            try:
                valid=predicate(match)
            except ValueError:
                valid=False
            yield kind,match[0],valid



def run(directory: Path = DIRECTORY) -> dict:
    errors: list[dict] = []
    counts = Counter()
    unverified = []
    duplicate = defaultdict(list)
    normalized_duplicates = {False: defaultdict(list), True: defaultdict(list)}
    books = []

    def error(code: str, kind: str, message: str):
        errors.append({"kode": code, "jenis": kind, "bukti": message})

    for book in range(6, 10):
        path = directory / f"Blueprint Buku {book:02d}.md"
        text = path.read_text(encoding="utf-8")
        parsed = briefs(text, book)
        chapters=list(CHAPTER.finditer(text))
        books.append({"buku": book, "bab": len(chapters), "brief": len(parsed)})
        if len(chapters)!=18:
            error(f"B{book:02d}","struktur",f"jumlah bab {len(chapters)}, seharusnya 18")
        introduction=plain(text[:chapters[0].start()]) if chapters else ""
        for index, chapter in enumerate(chapters):
            title=plain(chapter[2])
            if title.casefold() not in introduction.casefold():
                error(f"B{book:02d}","daftar bab",f"judul bab {chapter[1]} tidak disebut di cakupan awal")
            end=chapters[index+1].start() if index+1<len(chapters) else len(text)
            paragraph=re.search(r'<strong>Catatan:</strong>(.*?)</p>',text[chapter.end():end],re.S)
            children=[b for b in parsed if b.chapter==int(chapter[1])]
            note=plain(paragraph[1]) if paragraph else ""
            if f"seluruh {len(children)} subbabnya" not in note or any(b.title not in note for b in children):
                error(f"B{book:02d}-{int(chapter[1]):02d}","catatan bab","tidak menyebut seluruh judul subbab aktual")
        if len(parsed) != 106:
            error(f"B{book:02d}", "struktur", f"jumlah Brief {len(parsed)}, seharusnya 106")
        if text.count("<details>") != text.count("</details>"):
            error(f"B{book:02d}", "struktur", "jumlah toggle buka/tutup tidak seimbang")
        if "\\n" in text:
            error(f"B{book:02d}", "teks", "literal backslash-n")
        for bad in ("ppositif", "posititf", "opositif", "osititf"):
            if bad in text:
                error(f"B{book:02d}", "teks", f"salah ketik {bad}")
        for brief in parsed:
            counts["brief"] += 1
            counts["label"] += len(brief.labels)
            if brief.title.split()[0] not in VERBS:
                error(brief.code,"judul",f"kata pertama bukan kata kerja yang dikenali: {brief.title}")
            if any(marker in plain(brief.raw) for marker in PADDING_MARKERS):
                counts["brief_dengan_penanda_pembeda_generik"] += 1
            label_counts=Counter(plain(m[1]) for m in LABEL.finditer(brief.raw))
            if any(amount>1 for amount in label_counts.values()):
                error(brief.code,"label","label berulang dalam satu Brief")
            for name in LABELS:
                if not plain(brief.labels.get(name, "")):
                    error(brief.code, "label", f"label {name} hilang/kosong")
            if len(re.findall(r"<li>", brief.labels.get("Poin bahasan", ""))) != 3:
                error(brief.code, "label", "Poin bahasan bukan 3 butir")
            if '<ul>' not in brief.labels.get('Poin bahasan', '') or '</ul>' not in brief.labels.get('Poin bahasan', ''):
                error(brief.code, 'label', 'Poin bahasan tidak dibungkus daftar ul')
            source = plain(brief.labels.get("Keterkaitan", ""))
            if "Sumber:" not in source or not re.search(r"\b(?:Bab \d+|Buku \d+)\b", source):
                error(brief.code, "rujukan", "Sumber: atau rujukan Buku/Bab tidak ada")
            if not re.search(r'<p>\s*<strong>Sumber:</strong>',brief.labels.get('Keterkaitan','')):
                error(brief.code,'rujukan','Sumber: belum menjadi paragraf berlabel terpisah')
            else:
                counts['sumber_terpisah'] += 1
            cnl = brief.labels.get("Contoh & latihan", "")
            duplicate[plain(cnl)].append(brief.code)
            for include_words in (False, True):
                normalized_duplicates[include_words][normalized_example(cnl, include_words)].append(brief.code)
            try:
                example, working, question, key = example_parts(cnl)
            except ValueError as exc:
                error(brief.code, "format", str(exc))
                continue
            quoted = re.findall(r'<li>(.*?)</li>', brief.labels.get("Poin bahasan", ""), re.S)
            if len(quoted) >= 2:
                for match in re.finditer(r'["“]([^"”]+)["”]', plain(quoted[1])):
                    counts["kutipan_butir2"] += 1
                    if norm(match[1]) not in norm(cnl):
                        error(brief.code, "subset", f"butir-2: {match[1]}")
            for name in ("Rumus & prosedur", "Kesalahan umum"):
                for quote in re.finditer(r'(?:latihan|soal|pengerjaan|contoh)\s+[“"]([^”"]+)[”"]', plain(brief.labels.get(name, "")), re.I):
                    if re.search(r"\d",quote[1]):
                        counts["kutipan_label"] += 1
                        if norm(quote[1]) not in norm(cnl):
                            error(brief.code,"subset",f"{name}: {quote[1]}")
                for match in ARITHMETIC.finditer(plain(brief.labels.get(name, ""))):
                    expression = match[0].strip()
                    if not re.search(r"\d\s*[+−×÷*/^<>=-]", expression):
                        continue
                    counts["ekspresi_subset"] += 1
                    if norm(expression) not in norm(cnl):
                        error(brief.code, "subset", f"{name}: {expression}")
            for name, content in brief.labels.items():
                for expression, valid, hypothetical in numeric_equations(content):
                    counts["persamaan_hipotesis" if hypothetical else "persamaan_numerik"] += 1
                    if not valid and not hypothetical:
                        error(brief.code, "persamaan", f"{name}: {expression}")
                for kind, expression, valid in typed_claims(content):
                    counts[f"klaim_{kind}"] += 1
                    if not valid:
                        error(brief.code,"klaim",f"{name}: {expression}")
            try:
                checked = verify_key(question, key)
            except (ValueError, ZeroDivisionError) as exc:
                error(brief.code, "kunci", f"{question} | {key}: {exc}")
                checked = None
            if checked is None:
                unverified.append(brief.code)
            else:
                family, valid = checked
                counts["kunci_terhitung"] += 1
                counts[f"kunci_{family}"] += 1
                if not valid:
                    error(brief.code, "kunci", f"{question} | {key}")
            # Kesimpulan contoh tidak boleh memakai kunci dari latihan yang berbeda.
            if "; kesimpulannya, jawaban akhir yang ditulis ialah" in working:
                error(brief.code, "kesimpulan", "kesimpulan perakit memakai kunci latihan, bukan hasil contoh")
    for codes in duplicate.values():
        if len(codes) > 1:
            error(", ".join(codes), "duplikasi_persis", "Contoh & latihan identik")

    def duplication_report(groups):
        members = sorted((sorted(codes) for codes in groups.values() if len(codes) > 1))
        return {"kelompok": len(members), "brief": sum(map(len, members)), "anggota": members}

    hidden_duplication = {
        "angka_saja": duplication_report(normalized_duplicates[False]),
        "angka_dan_kata_bilangan": duplication_report(normalized_duplicates[True]),
    }
    for name, report in hidden_duplication.items():
        counts[f"duplikasi_normalisasi_{name}_kelompok"] = report["kelompok"]
        counts[f"duplikasi_normalisasi_{name}_brief"] = report["brief"]
    return {"buku": books, "hitungan": dict(sorted(counts.items())), "jumlah_error": len(errors),
            "error": errors, "kunci_belum_diperiksa": unverified,
            "duplikasi_terselubung": hidden_duplication,
            "batas": "Tidak menilai kesesuaian seluruh judul/isi, duplikasi semantik, akurasi sejarah, atau semua keluarga soal. Penanda pembeda generik dan duplikasi normalisasi angka adalah sinyal audit, bukan vonis salah atau penutup temuan. Gerbang dan verifikasi Auditor tetap wajib."}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()
    result = run()
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("Pemeriksaan tambahan Subrumpun 02 (bukan vonis audit isi)")
        for key, value in result["hitungan"].items():
            print(f"  {key}: {value}")
        print(f"  kunci belum diperiksa: {len(result['kunci_belum_diperiksa'])}")
        print(f"  ERROR: {result['jumlah_error']}")
        for item in result["error"]:
            print(f"  {item['kode']} [{item['jenis']}]: {item['bukti']}")
        print(result["batas"])
    return 1 if result["jumlah_error"] else 0


if __name__ == "__main__":
    sys.exit(main())
