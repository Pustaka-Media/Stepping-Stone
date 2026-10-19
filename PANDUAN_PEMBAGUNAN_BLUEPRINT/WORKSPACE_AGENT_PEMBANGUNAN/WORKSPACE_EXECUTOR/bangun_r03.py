"""Pipeline R03 terpisah: field terarah -> spec -> render -> export balik -> validasi.
Tidak melonggarkan atau mengganti pipeline/validator R02.
"""
import argparse
from copy import deepcopy
from fractions import Fraction
import hashlib
import html
import json
from pathlib import Path
import re

W = Path(__file__).resolve().parent
ROOT = W.parents[2]
D = W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_03_TEORI_GRUP'
LABELS = ['Tujuan', 'Poin bahasan', 'Definisi & notasi', 'Rumus & prosedur', 'Contoh & latihan', 'Batas & asumsi', 'Keterkaitan']
BASELINE = '6befe6a96720aaa0d988fd0c1dc9044bea53c043'
BRANCH = 'arena/b05be8bf-panduan-kerja-arena-agent'
PREREQS = {12: 'Bilangan, himpunan, fungsi dan pembuktian dasar; matriks Buku 08 hanya contoh.', 13: 'Aksioma, pangkat, orde, subgrup dan Lagrange Buku 12.', 14: 'Subgrup/koset Buku 12 dan siklik/permutasi/tanda Buku 13.', 15: 'Buku 12–14: koset, permutasi, homomorfisme dan normalitas.', 16: 'Buku 12–15; ruang vektor Buku 09 hanya untuk interpretasi A/pA. Detail finite fields Buku 22 dirujuk, bukan prasyarat survei nama keluarga.'}


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=lambda x: str(x) if isinstance(x, Fraction) else (_ for _ in ()).throw(TypeError(type(x).__name__)))+'\n')


def read_fields(n):
    original = json.loads((D/f'bekal_riset_buku_{n}.json').read_text())
    chapters = []
    for line_no, line in enumerate((D/f'field_brief_buku_{n}.txt').read_text().splitlines(), 1):
        if not line.strip():
            continue
        fields = [x.strip() for x in line.split('|')]
        if line.startswith('@ '):
            assert len(fields) == 4, (n, line_no)
            title, src, note, bound = fields
            sources = ['R03-'+x if x.startswith('P') else 'R03-S'+x for x in src.split(',')]
            chapters.append(dict(title=title[2:], note=note, sources=sources, metadata=dict(fokus=title[2:], capaian=[], batas=bound), subchapters=[]))
        else:
            if len(fields) == 6 and '~' not in fields[2]:
                fields = fields[:2]+[fields[2]+'~'+fields[3]]+fields[4:]
            assert len(fields) == 5 and '~' in fields[2], (n, line_no, fields)
            title, definition, instruction, example, note = fields
            goal, procedure = instruction.split('~', 1)
            goal = goal[0].lower()+goal[1:]
            chapter = chapters[-1]
            brief = dict(zip(LABELS, [
                f'Pembaca mampu {goal} pada pembahasan {title.lower()}.',
                f'• {title}; • {definition}. Rujukan: '+', '.join(chapter['sources'])+'.',
                definition+'.', procedure, example,
                chapter['metadata']['batas'], 'DIISI_DARI_URUTAN']))
            chapter['metadata']['capaian'].append(brief['Tujuan'])
            chapter['subchapters'].append(dict(title=title, note=note, research_ids=chapter['sources'][:], source_line=line_no, brief=brief))
    for i, c in enumerate(chapters):
        for j, sub in enumerate(c['subchapters']):
            prev = f'Bab {i+1}{chr(64+j)} ({c["subchapters"][j-1]["title"]})' if j else (f'Bab {i} ({chapters[i-1]["title"]})' if i else PREREQS[n].rstrip('.'))
            nxt = f'Bab {i+1}{chr(66+j)} ({c["subchapters"][j+1]["title"]})' if j+1 < len(c['subchapters']) else (f'Bab {i+2} ({chapters[i+1]["title"]})' if i+1 < len(chapters) else ('Buku '+str(n+1) if n < 16 else 'Buku 17 untuk struktur dua operasi; representasi tetap Buku 31'))
            sub['brief']['Keterkaitan'] = f'Memakai {prev}; hasil {sub["title"].lower()} menyiapkan {nxt}.'
    corrections = json.loads((D/'koreksi_audit_r03.json').read_text())['perubahan']
    matched = set()
    for i, chapter in enumerate(chapters, 1):
        for j, sub in enumerate(chapter['subchapters']):
            ref = f'B{n}-{i:02}{chr(65+j)}'
            if ref not in corrections:
                continue
            patch = corrections[ref]
            assert sub['title'] == patch['title_before'], ref
            assert sub['brief'] == patch['brief_before'], ('Sumber baseline berubah', ref)
            assert set(patch['brief']) <= set(LABELS), ref
            sub['brief'].update(patch['brief'])
            if 'title' in patch:
                sub['title'] = patch['title']
            if 'note' in patch:
                sub['note'] = patch['note']
            matched.add(ref)
        chapter['metadata']['capaian'] = [s['brief']['Tujuan'] for s in chapter['subchapters']]
    assert matched == {k for k in corrections if k.startswith(f'B{n}-')}, 'ID koreksi tidak dikenal'
    return dict(number=n, title=original['judul_asli'], target=original['target'], baseline_target_sha256=original['sha_target_sebelum'], baseline_commit=BASELINE,
                metadata=dict(fokus=original['judul_asli'], level='S1 GLOBAL', posisi=f'Rumpun 03 Teori Grup, Buku {n}', prasyarat=PREREQS[n], jalur_inti='Urutan Bab yang dirender; kasus dan bukti lokal mengikuti syarat di Brief.', pengayaan='Bukti penuh CFSG tidak dibuka; proof theorem yang ditandai belum terverifikasi tidak diekspansi sebagai fakta bersumber penuh.', tujuan=[c['note'] for c in chapters], cakupan=[c['title'] for c in chapters], batas_cakupan=original['batas_asli'], hasil_belajar=[c['metadata']['capaian'] for c in chapters], pola_evaluasi='Pembuktian terarah, tandingan, sertifikat peta/operasi dan hitungan exact; contoh finite bukan proof theorem umum.'),
                kartu_riset_dasar=[t['id'] for t in original['topik']], chapters=chapters)


def check_spec(spec):
    n = spec['number']
    assert n in range(12, 17)
    original = json.loads((D/f'bekal_riset_buku_{n}.json').read_text())
    assert spec['title'] == original['judul_asli'] and spec['target'] == original['target']
    assert spec['metadata']['batas_cakupan'] == original['batas_asli']
    assert spec['baseline_target_sha256'] == original['sha_target_sebelum']
    assert 18 <= len(spec['chapters']) <= 24
    assert len({len(c['subchapters']) for c in spec['chapters']}) > 1
    sources = {s['id'] for s in json.loads((D/'sumber_riset_r03.json').read_text())['sumber']} | {s['id'] for s in json.loads((D/'sumber_pembangunan_r03.json').read_text())['sumber_baru']}
    names, goals, notes, links = set(), set(), set(), set()
    assert len({c['title'] for c in spec['chapters']}) == len(spec['chapters'])
    for c in spec['chapters']:
        assert c['note'] and c['sources'] and set(c['sources']) <= sources
        assert 5 <= len(c['subchapters']) <= 7
        for sub in c['subchapters']:
            b = sub['brief']
            assert list(b) == LABELS or list(b) == LABELS+['Kesalahan umum']
            assert set(sub['research_ids']) <= set(c['sources'])
            assert all(isinstance(v, str) and v.strip() and v != '—' for v in b.values())
            for value, seen in [(sub['title'], names), (b['Tujuan'], goals), (sub['note'], notes), (b['Keterkaitan'], links)]:
                assert value not in seen, (n, value)
                seen.add(value)
            assert sub['note'] not in b.values()
            for text in [sub['title'], sub['note'], *b.values()]:
                assert '\n' not in text
                assert not re.search(r'(?i)\b(TODO|TBD|placeholder|v2|DIISI_DARI_URUTAN)\b|\d{4}-\d{2}-\d{2}', text)
                assert not any(bad in text for bad in ['Jelaskan konsep dasar.', 'Bahas materi secara lengkap.', 'Berikan contoh yang relevan.'])
    return len(goals)


def render(spec):
    check_spec(spec)
    esc = lambda s: html.escape(s, quote=False)
    lines = [f'# {spec["title"]}', '', f'## Daftar Bab Buku {spec["number"]:02}', '']
    for i, c in enumerate(spec['chapters'], 1):
        lines += ['<details>', f'<summary><strong>Bab {i}: {esc(c["title"])}</strong></summary>', '', '**Catatan:** '+esc(c['note']), '']
        for j, sub in enumerate(c['subchapters']):
            lines += ['<details>', f'<summary><strong>{chr(65+j)}. {esc(sub["title"])}</strong></summary>', '', '**Catatan:** '+esc(sub['note']), '', '**Brief:**']
            lines += [f'- **{key}:** {esc(value)}' for key, value in sub['brief'].items()]
            lines += ['', '</details>', '']
        lines += ['</details>', '']
    return '\n'.join(lines)


def parse_target(text, seed):
    result = deepcopy(seed)
    assert text.splitlines()[0] == '# '+seed['title']
    assert text.splitlines()[2] == f'## Daftar Bab Buku {seed["number"]:02}'
    assert len(re.findall(r'^## ', text, re.M)) == 1
    result['chapters'] = []
    depth = 0
    for line in text.splitlines()[3:]:
        if line == '<details>':
            depth += 1
            assert depth in (1, 2)
        elif line == '</details>':
            assert depth > 0
            depth -= 1
        elif line.startswith('<summary>'):
            if depth == 1:
                m = re.fullmatch(r'<summary><strong>Bab (\d+): (.*?)</strong></summary>', line)
                assert m and int(m[1]) == len(result['chapters'])+1
                c = deepcopy(seed['chapters'][len(result['chapters'])]); c['title'] = html.unescape(m[2]); c['subchapters'] = []
                result['chapters'].append(c)
            else:
                assert depth == 2
                m = re.fullmatch(r'<summary><strong>([A-G])\. (.*?)</strong></summary>', line)
                assert m and m[1] == chr(65+len(c['subchapters']))
                sub = deepcopy(seed['chapters'][len(result['chapters'])-1]['subchapters'][len(c['subchapters'])])
                sub['title'] = html.unescape(m[2]); sub['brief'] = {}; c['subchapters'].append(sub)
        elif line.startswith('**Catatan:** '):
            assert depth in (1, 2)
            (c if depth == 1 else sub)['note'] = html.unescape(line[len('**Catatan:** '):])
        elif line == '**Brief:**':
            assert depth == 2 and not sub['brief']
        elif line.startswith('- **'):
            assert depth == 2
            m = re.fullmatch(r'- \*\*(.*?):\*\* (.+)', line); assert m
            assert m[1] not in sub['brief']
            sub['brief'][m[1]] = html.unescape(m[2])
        else:
            assert not line.strip(), line
    assert depth == 0
    check_spec(result)
    assert render(result) == text, 'Round-trip render berbeda'
    return result


def build():
    all_specs = [read_fields(n) for n in range(12, 17)]
    assert len({len(s['chapters']) for s in all_specs}) > 1
    for spec in all_specs:
        check_spec(spec)
    for spec in all_specs:
        n = spec['number']
        dump(D/f'spec_buku_{n}.json', spec)
        target = ROOT/spec['target']
        target.write_text(render(spec))
        exported = parse_target(target.read_text(), spec)
        assert exported == spec
        dump(D/f'export_buku_{n}.json', exported)
        print(n, len(spec['chapters']), check_spec(spec), hashlib.sha256(target.read_bytes()).hexdigest())


def main():
    p = argparse.ArgumentParser(); p.add_argument('command', choices=['build', 'validate', 'export']); args = p.parse_args()
    if args.command == 'build':
        build()
    else:
        for n in range(12, 17):
            s = json.loads((D/f'spec_buku_{n}.json').read_text()); text = (ROOT/s['target']).read_text()
            exported = parse_target(text, s)
            assert exported == s
            assert s == read_fields(n), 'Spec berbeda dari field authoring'
            if args.command == 'export':
                dump(D/f'export_buku_{n}.json', exported)
            print('VALID', n, check_spec(s))


if __name__ == '__main__':
    main()
