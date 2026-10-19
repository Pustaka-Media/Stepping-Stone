"""Susun sumber field dan spec Buku 07. Renderer terpisah adalah satu-satunya penulis target."""
import json
from pathlib import Path
import re

WORK = Path(__file__).resolve().parent
ROOT = WORK.parents[2]
DATA = WORK / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER'
LABELS = ['Tujuan', 'Poin bahasan', 'Definisi & notasi', 'Rumus & prosedur',
          'Contoh & latihan', 'Batas & asumsi', 'Keterkaitan']


def build():
    annotations = []
    for line in (DATA / 'catatan_keterkaitan_07.txt').read_text().splitlines():
        if line.startswith('@ '):
            annotations.append([])
        elif line and not line.startswith('#'):
            pair = line.split(' ~ ')
            assert len(pair) == 2, line
            annotations[-1].append(pair)
    chapters = []
    for line in (DATA / 'field_brief_buku_07.txt').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        if line.startswith('@ '):
            title, note, sources = line[2:].split(' ~ ')
            chapters.append({'title': title, 'note': note, 'sources': sources.split(','),
                             'subchapters': []})
            continue
        fields = line.split(' ~ ')
        assert len(fields) == 7, (len(fields), line)
        title, goal, points, definitions, procedure, examples, limits = fields
        c = chapters[-1]
        i, j = len(chapters), len(c['subchapters'])
        note, connection = annotations[i-1][j]
        brief = dict(zip(LABELS, [f'Pembaca mampu {goal}.', points + '.', definitions + '.',
                                  procedure + '.', examples + '.', limits, connection]))
        c['subchapters'].append({'title': title, 'note': note, 'brief': brief,
                                'research_ids': c['sources'],
                                'research_use': 'Dasar konsep dan metode; contoh serta penerapan lokal dirancang Executor dan diperiksa pada registry angka.'})
    assert len(annotations) == len(chapters)
    assert all(len(a) == len(c['subchapters']) for a,c in zip(annotations,chapters))
    # Preserve identity and scope from the untouched initial stub, not from an invented title.
    original_path = ROOT / 'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 07.md'
    import subprocess
    original = subprocess.check_output(['git', 'show', 'ce04c38:' + str(original_path.relative_to(ROOT))], cwd=ROOT).decode()
    title = re.search(r'<summary><h1>(.*?)</h1></summary>', original)[1]
    legacy_scope = re.search(r'\*\*Catatan:\*\* (.*)', original)[1]
    spec = {'number': 7, 'title': title,
            'metadata': {'fokus': 'Penyelesaian dan klasifikasi SPL melalui transformasi persamaan yang reversibel.',
                         'posisi_dalam_seri': 'Buku pertama Rumpun 02 Aljabar Linier; sesudah Aljabar Elementer dan sebelum operasi matriks Buku 08.',
                         'jalur_inti_dan_pengayaan': 'Inti Bab 1–13; penerapan Bab 14–16; kesadaran numerik Bab 17; diagnosis dan integrasi Bab 18–19.',
                         'tujuan_buku': 'Menyajikan seluruh solusi atau bukti ketidakadaan solusi dan menafsirkan hasil dalam model.',
                         'level': 'S1 pengantar; perhitungan eksak pada ℝ',
                         'prasyarat': 'Buku 01 untuk notasi dan Buku 03 untuk operasi persamaan; tidak memerlukan determinan.',
                         'batas_cakupan': legacy_scope,
                         'cakupan': 'SPL, eliminasi, REF/RREF, parameterisasi, ruang nol, solusi afin, rank, parameter koefisien, model dan verifikasi.',
                         'hasil_belajar': 'Mengklasifikasi dan menyatakan seluruh solusi SPL, membuktikan kelengkapan, serta memisahkan solusi eksak dan kelayakan model.',
                         'pola_evaluasi': 'Contoh terstruktur, kasus batas, diagnosis jejak salah, dan tugas integratif.',
                         'tidak_dibahas': ['determinan dan invers matriks Buku 08', 'ruang vektor abstrak Buku 09',
                                            'eigen dan bentuk kanonik Buku 11', 'optimasi/pertidaksamaan linear',
                                            'penurunan least squares dan algoritme numerik produksi']},
            'chapters': chapters}
    for name, obj in [('brief_buku_07.json', {'number': 7, 'chapters': chapters}), ('spec_buku_07.json', spec)]:
        (DATA / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
    print('Spec:', len(chapters), 'Bab;', sum(len(c['subchapters']) for c in chapters), 'Brief')
    return spec

if __name__ == '__main__':
    build()
