import argparse
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[4]
LABELS = ['Tujuan', 'Poin bahasan', 'Definisi & notasi', 'Rumus & prosedur',
          'Contoh & latihan', 'Batas & asumsi', 'Keterkaitan']
TARGET = Path('BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier')

def check_spec(spec):
    assert spec['number'] in range(7, 12), 'Hanya Buku 07–11 dalam cakupan pipeline ini'
    assert spec['title'].strip() and spec['metadata']['batas_cakupan'].strip()
    assert 18 <= len(spec['chapters']) <= 24
    assert len({len(c['subchapters']) for c in spec['chapters']}) > 1
    ledger = Path(__file__).resolve().parents[1] / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/sumber_riset.json'
    source_ids = {s['id'] for s in json.loads(ledger.read_text())['sumber']}
    titles, goals, notes, links = set(), set(), set(), set()
    assert len({c['title'] for c in spec['chapters']}) == len(spec['chapters'])
    for c in spec['chapters']:
        assert c['title'] and c['note'] and c['sources']
        assert set(c['sources']) <= source_ids, 'ID sumber Bab tidak dikenal'
        assert 5 <= len(c['subchapters']) <= 7
        for sub in c['subchapters']:
            assert sub['title'] and sub['note'] and sub['research_ids']
            assert set(sub['research_ids']) <= set(c['sources']), 'ID sumber Sub Bab tidak ditelusurkan ke Bab'
            brief = sub['brief']
            assert list(brief) in [LABELS, LABELS + ['Kesalahan umum']]
            assert all(isinstance(v, str) and v.strip() and v != '—' for v in brief.values())
            assert sub['title'] not in titles, 'Judul Sub Bab duplikat'
            assert brief['Tujuan'] not in goals, 'Tujuan Brief duplikat'
            assert sub['note'] not in notes, 'Catatan Sub Bab duplikat'
            assert brief['Keterkaitan'] not in links, 'Keterkaitan duplikat'
            assert sub['note'] not in brief.values(), 'Catatan disalin persis dari Brief'
            titles.add(sub['title']); goals.add(brief['Tujuan'])
            notes.add(sub['note']); links.add(brief['Keterkaitan'])
            for v in [sub['title'], sub['note'], *brief.values()]:
                assert '\n' not in v, 'Satu paragraf per label'
                assert not re.search(r'(?i)\b(TODO|TBD|placeholder|v2)\b|\d{4}-\d{2}-\d{2}', v)
    return sum(len(c['subchapters']) for c in spec['chapters'])

def esc(text):
    return html.escape(text, quote=False)

def render(spec):
    lines = [f"# {spec['title']}", '', f"## Daftar Bab Buku {spec['number']:02}", '']
    for i, c in enumerate(spec['chapters'], 1):
        lines += ['<details>', f"<summary><strong>Bab {i}: {esc(c['title'])}</strong></summary>", '',
                  f"**Catatan:** {esc(c['note'])}", '']
        for j, sub in enumerate(c['subchapters']):
            lines += ['<details>', f"<summary><strong>{chr(65+j)}. {esc(sub['title'])}</strong></summary>", '',
                      f"**Catatan:** {esc(sub['note'])}", '', '**Brief:**']
            lines += [f'- **{label}:** {esc(value)}' for label, value in sub['brief'].items()]
            lines += ['', '</details>', '']
        lines += ['</details>', '']
    text = '\n'.join(lines)
    check_render(text, spec)
    return text

def check_render(text, spec):
    assert text.startswith(f"# {spec['title']}\n\n## Daftar Bab Buku {spec['number']:02}\n")
    assert len(re.findall(r'^## ', text, re.M)) == 1
    assert not re.search(r'^### ', text, re.M)
    # Parse nesting, not merely equality of opening and closing counts.
    stack, chapters, subs = [], 0, 0
    for line in text.splitlines():
        if line == '<details>':
            stack.append(None)
            assert len(stack) <= 2
        elif line.startswith('<summary>'):
            if len(stack) == 1:
                chapters += 1
                assert re.match(rf'<summary><strong>Bab {chapters}: ', line)
            else:
                assert len(stack) == 2 and re.match(r'<summary><strong>[A-G]\. ', line)
                subs += 1
            stack[-1] = True
        elif line == '</details>':
            assert stack and stack[-1] is True
            stack.pop()
    assert not stack
    assert chapters == len(spec['chapters'])
    assert subs == text.count('**Brief:**') == check_spec(spec)
    assert not re.search(r'^\s*\|.*\|\s*$', text, re.M), 'Tabel Markdown tidak diizinkan'

def parse_target(text, seed):
    """Read rendered content; keep hidden metadata/research mapping from structured seed.

    Hidden metadata cannot be recovered from Markdown alone. New topics require a
    source mapping in the seed instead of silently inventing references.
    """
    from copy import deepcopy
    result = deepcopy(seed)
    result['title'] = text.splitlines()[0].removeprefix('# ')
    result['chapters'] = []
    chapter_seeds = {c['title']: c for c in seed['chapters']}
    depth, chapter, sub = 0, None, None
    for line in text.splitlines()[1:]:
        if line == '<details>':
            depth += 1
        elif line == '</details>':
            depth -= 1
            if depth == 1:
                sub = None
        elif line.startswith('<summary>'):
            if depth == 1:
                match = re.fullmatch(r'<summary><strong>Bab (\d+): (.*?)</strong></summary>', line)
                assert match and int(match[1]) == len(result['chapters']) + 1
                title = html.unescape(match[2])
                assert title in chapter_seeds, 'Bab baru perlu metadata dan peta sumber'
                chapter = deepcopy(chapter_seeds[title])
                chapter['subchapters'] = []
                result['chapters'].append(chapter)
            else:
                match = re.fullmatch(r'<summary><strong>[A-G]\. (.*?)</strong></summary>', line)
                assert depth == 2 and match
                title = html.unescape(match[1])
                sub_seeds = {s['title']: s for s in chapter_seeds[chapter['title']]['subchapters']}
                assert title in sub_seeds, 'Sub Bab baru perlu metadata dan peta sumber'
                sub = deepcopy(sub_seeds[title])
                sub['brief'] = {}
                chapter['subchapters'].append(sub)
        elif line.startswith('**Catatan:** '):
            assert depth in (1,2)
            (sub if depth == 2 else chapter)['note'] = html.unescape(line[len('**Catatan:** '):])
        elif line.startswith('- **'):
            match = re.fullmatch(r'- \*\*(.*?):\*\* (.*)', line)
            assert depth == 2 and match and match[1] not in sub['brief']
            sub['brief'][match[1]] = html.unescape(match[2])
    assert depth == 0
    check_spec(result)
    assert render(result) == text, 'Target tidak mengikuti format kanonik'
    return result

def main():
    p = argparse.ArgumentParser()
    cmd = p.add_subparsers(dest='command', required=True)
    for name in ['run', 'validate']:
        sub = cmd.add_parser(name); sub.add_argument('spec', type=Path)
    ex = cmd.add_parser('export'); ex.add_argument('target', type=Path)
    ex.add_argument('--buku', required=True, type=int); ex.add_argument('--keluar', required=True, type=Path)
    args = p.parse_args()
    if args.command == 'export':
        # Parse visible content, while retaining hidden metadata and source mapping.
        folder = Path(__file__).resolve().parents[1] / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER'
        source = folder / f'spec_buku_{args.buku:02}.json'
        spec = json.loads(source.read_text())
        spec = parse_target(args.target.resolve().read_text(), spec)
        args.keluar.parent.mkdir(parents=True, exist_ok=True)
        args.keluar.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + '\n')
        print('Export target + metadata sumber:', args.keluar)
        return
    spec = json.loads(args.spec.read_text())
    count = check_spec(spec); output = render(spec)
    target = ROOT / TARGET / f"Blueprint Buku {spec['number']:02}.md"
    if args.command == 'run':
        target.write_text(output)
        print(f'RUN Buku {spec["number"]:02}: {len(spec["chapters"])} Bab, {count} Brief → {target.relative_to(ROOT)}')
    else:
        assert target.read_text() == output, 'Target tidak sinkron dengan spec'
        print(f'VALID Buku {spec["number"]:02}: {len(spec["chapters"])} Bab, {count} Brief')

if __name__ == '__main__':
    main()
