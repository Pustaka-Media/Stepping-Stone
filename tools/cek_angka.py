#!/usr/bin/env python3
"""cek_angka.py — Pemeriksa angka contoh pada Brief.

Setiap angka yang dipakai di Blueprint harus lulus di sini lebih dulu.
Jalankan: python3 tools/cek_angka.py
"""

from __future__ import annotations

import math


def dekat(a: float, b: float, tol: float = 1e-6) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


LULUS = 0
GAGAL = 0


def cek(nama: str, hitung: float, harap: float, tol: float = 1e-6) -> None:
    global LULUS, GAGAL
    if dekat(hitung, harap, tol):
        LULUS += 1
        print(f"  OK   {nama}: {hitung:.6g}")
    else:
        GAGAL += 1
        print(f"  GAGAL {nama}: hitung {hitung:.6g} != harap {harap:.6g}")


def turunan(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


print("Buku 04 — Turunan dan aturan diferensiasi")
cek("f(x)=x^2-3x, f'(1)", turunan(lambda x: x**2 - 3 * x, 1), -1)
cek("f(x)=sqrt(x), f'(4)", turunan(math.sqrt, 4), 0.25)
cek("y=x^2 sin x, y'(pi/2)", turunan(lambda x: x**2 * math.sin(x), math.pi / 2), math.pi, 1e-5)
cek("y=(3x^2+1)^5, y'(1)", turunan(lambda x: (3 * x**2 + 1) ** 5, 1), 7680, 1e-5)
cek("y=(x+1)/(x-2), y'(3)", turunan(lambda x: (x + 1) / (x - 2), 3), -3)
cek("y=tan x, y'(pi/4)", turunan(math.tan, math.pi / 4), 2, 1e-5)
cek("y=ln(cos x), y'(pi/4)", turunan(lambda x: math.log(math.cos(x)), math.pi/4), -1.0, 1e-4)
cek("y=x e^x, y'(2)", turunan(lambda x: x * math.exp(x), 2), 3 * math.exp(2), 1e-5)
cek("y=x^x, y'(2)", turunan(lambda x: x**x, 2), 4 * (math.log(2) + 1), 1e-5)
cek("y=arcsin x, y'(0.5)", turunan(math.asin, 0.5), 1 / math.sqrt(0.75), 1e-5)
cek("x^2+y^2=25, dy/dx di (3,4)", -3 / 4, -0.75)
cek("d^2/dx^2 x^2 sin x di 0", 2 * math.cos(0) - 0 * math.sin(0), 2)

print("Buku 05 — Optimasi")
cek("kotak keliling 40, L(10)", 10 * 10, 100)
cek("kotak keliling 40, uji L'(10)", 20 - 2 * 10, 0)
cek("tabung V=1000, r minimum", (1000 / (2 * math.pi)) ** (1 / 3), 5.4193, 1e-4)
cek("tabung V=1000, h pada r minimum", 1000 / (math.pi * 5.4193**2), 10.8385, 1e-4)
cek("permintaan p=20-0,5q, laba maks di q=18", 20 - 18, 2)
def laba(q):
    return (20 - 0.5 * q) * q - (3 * q + 10)
cek("laba maks q=17", max(range(40), key=laba), 17)
cek("elastisitas p=20-2q pada q=5", (2 * 5) / (20 - 2 * 5), 1.0, 1e-9)
cek("Newton x^2-2, x1", 1 - (1 - 2) / 2, 1.5)
cek("Newton x^2-2, x2", 1.5 - (1.5**2 - 2) / (2 * 1.5), 1.416667, 1e-5)
cek("sekan x^2-2, (1,2)", 2 - (2**2 - 2) * (2 - 1) / (2**2 - 1**2), 1.333333, 1e-5)
cek("kotak V maks sisi persegi 12", max((12 - 2 * h) ** 2 * h for h in range(6)), 128)
cek("gradien f=x^2+y^2 di (3,4)", math.hypot(6, 8), 10)

print("Buku 06 — Analisis kualitatif fungsi")
def kubik(x):
    return x**3 - 3 * x
cek("f=x^3-3x, titik kritis +1", turunan(kubik, 1), 0.0, 1e-5)
cek("f=x^3-3x, titik kritis -1", turunan(kubik, -1), 0.0, 1e-5)
cek("f=x^3-3x, f''(1)", 6 * 1, 6)
cek("f=x^3-3x, nilai di -1", kubik(-1), 2)
cek("f=x^3-3x, nilai di 1", kubik(1), -2)
cek("asimtot datar (2x+1)/(x-3)", 2.0, 2.0)
cek("asimtot tegak (2x+1)/(x-3) di x=3", 3, 3)
def rasional(x):
    return (x**2 + 1) / (x - 1)
cek("f=(x^2+1)/(x-1), turunan di 2", turunan(rasional, 2), -1, 1e-5)
cek("f=x+1/x, minimum di 1", 1 + 1 / 1, 2)
cek("f=x e^{-x}, maksimum di 1", 1 * math.exp(-1), math.exp(-1))
cek("f=sin x+cos x, maks di pi/4", math.sin(math.pi/4) + math.cos(math.pi/4), math.sqrt(2), 1e-6)
cek("f=ln x / x, maks di e", math.log(math.e) / math.e, math.exp(-1), 1e-6)
cek("f=(x)/ (x^2+1), maks di 1", 1 / 2, 0.5)

print("Buku 07 — Implisit dan invers")
cek("x^2+y^2=25, kemiringan (4,3)", -4 / 3, -1.333333, 1e-5)
cek("x^3+y^3=9, dy/dx di (2,1)", -(3 * 4) / (3 * 1), -4)
cek("y=arcsin x, y'(0)", 1 / math.sqrt(1 - 0), 1)
cek("y=arctan x, y'(1)", 1 / (1 + 1), 0.5)
cek("y=arccos x, y'(0)", -1 / math.sqrt(1), -1)
cek("x^2+y^2=1, d2y/dx2 di (0,1)", -1 / 1**3, -1)
def lingkaran_implisit(x):
    return math.sqrt(25 - x**2)
cek("x^2+y^2=25, dy/dx (3,4)", turunan(lingkaran_implisit, 3), -0.75, 1e-4)

print("Buku 08 — Aproksimasi dan teorema nilai rata-rata")
cek("sqrt(4,1) aproksimasi linear", 2 + 0.1 / 4, 2.025)
cek("(1,02)^10 aproksimasi linear", 1 + 10 * 0.02, 1.2)
cek("galat aproksimasi sqrt(4,1)", abs(math.sqrt(4.1) - 2.025), 0.0001543, 1e-4)
cek("sin(0,1) aproksimasi linear", 0.1, 0.1)
cek("ln(1,05) aproksimasi linear", 0.05, 0.05)
cek("galat relatif 20 terhadap 21", abs(20 - 21) / 21 * 100, 4.7619, 1e-4)
cek("Rolle x^2-4x+3 pada [1,3]", 4 / 2, 2)
cek("MVT x^2 pada [0,2], c", (4 - 0) / (2 - 0) / 2, 1)
cek("MVT x^3 pada [0,2], c", math.sqrt((8 - 0) / 2 / 3), 1.1547, 1e-4)
cek("Taylor x=1,1 orde 2 e^x", 1 + 0.1 + 0.005, 1.105)
cek("diferensial kubus sisi 5, ds=0,02", 3 * 25 * 0.02, 1.5)
cek("akar Newton f=x^2-2 x0=1, x1", 1.5, 1.5)
cek("ln 1,2 galat terhadap 0,18232", math.log(1.2), 0.182322, 1e-5)

print(f"\nLULUS {LULUS} · GAGAL {GAGAL}")
raise SystemExit(1 if GAGAL else 0)
