"""Scoped R13 writer/validator for Algebra Rumpun 07, Books 34–38.

This is an isolated companion to the repository's older blueprint_tools
package. It accepts only the five approved R07 targets and writes a target
only from a validated structured spec via the `run` command.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
PIPELINE = PACKAGE.parent
EXECUTOR = PIPELINE.parent
ROOT = EXECUTOR.parents[2]
DATA = EXECUTOR / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_07_TERAPAN_KOMPUTASI'
OUTLINE = DATA / 'rancangan_konten_r13_b34_38.json'
OLD_SOURCES = DATA / 'sumber_riset_r07.json'
SOURCE_LEDGER = DATA / 'sumber_pembangunan_r07_34_38.json'
TARGET_DIR = Path('BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/07. Terapan & Komputasi')
LABELS = ['Tujuan', 'Poin bahasan', 'Definisi & notasi', 'Rumus & prosedur',
          'Contoh & latihan', 'Batas & asumsi', 'Keterkaitan']
OPTIONAL_LABEL = 'Kesalahan umum'
OPTIONAL_MISCONCEPTION_IDS = {
    'B34-04B', 'B34-07D', 'B35-11E', 'B35-16D', 'B36-10E', 'B36-11D',
    'B36-16B', 'B37-07A', 'B37-07E', 'B38-10E', 'B38-14E', 'B38-15D',
}
BOOKS = range(34, 39)


def sentence_count(value: str, bullet_list: bool = False) -> int:
    text = value.strip()
    if bullet_list and '•' in text:
        return text.count('•')
    return sum(bool(re.search(r'\w', part)) for part in re.split(r'(?<=[.!?])\s+', text))


def source_aliases(source_list: list[str]) -> list[str]:
    ordered = sorted(source_list, key=lambda source: int(re.search(r'(\d+)$', source).group(1)))
    return [f'S{i+1} [{source}]' for i, source in enumerate(ordered)]


def sha_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def esc(value) -> str:
    return html.escape(str(value), quote=False)


def source_ids() -> set[str]:
    old = json.loads(OLD_SOURCES.read_text(encoding='utf-8'))['sumber']
    extra = json.loads(SOURCE_LEDGER.read_text(encoding='utf-8'))['sumber_baru']
    old_ids = [s['id'] for s in old]
    extra_ids = [s['id'] for s in extra]
    assert len(old_ids) == len(set(old_ids)), 'ID sumber R07 lama duplikat'
    assert len(extra_ids) == len(set(extra_ids)), 'ID sumber tambahan duplikat'
    assert not (set(old_ids) & set(extra_ids)), 'ID sumber lama dan tambahan bertumpuk'
    return set(old_ids) | set(extra_ids)


def require_build_permission(original: dict, number: int) -> None:
    if original.get('izin_membangun') is not True:
        raise PermissionError(f'BUILD_REFUSED: izin_membangun must be true for Buku {number}')
    ledger = json.loads(SOURCE_LEDGER.read_text(encoding='utf-8'))
    authorization = ledger.get('operator_authorization')
    scope_books = authorization.get('scope_books') if isinstance(authorization, dict) else None
    valid = (
        isinstance(authorization, dict)
        and authorization.get('decision_maker') == 'Operator'
        and authorization.get('choice') == 'full_with_research'
        and authorization.get('explicit') is True
        and scope_books == [34, 35, 36, 37, 38]
        and authorization.get('decision_date') is None
        and authorization.get('date_status') == 'NOT_VERIFIED'
        and number in scope_books
    )
    if not valid:
        raise PermissionError('BUILD_REFUSED: Operator full_with_research authorization does not match this target')


def check_spec(spec: dict) -> int:
    number = spec['number']
    assert number in BOOKS, 'Pipeline R13 hanya menerima Buku 34–38'
    original_path = DATA / f'bekal_riset_buku_{number}.json'
    original = json.loads(original_path.read_text(encoding='utf-8'))
    require_build_permission(original, number)
    assert spec['title'] == original['judul_asli']
    assert spec['target'] == original['target']
    assert spec['original_bounds'] == original['batas_asli']
    assert spec['baseline_target_sha256'] == original['sha_target_sebelum']
    expected_target = TARGET_DIR / f'Blueprint Buku {number}.md'
    assert Path(spec['target']) == expected_target, 'Target di luar lima Blueprint R07'
    metadata = spec['metadata']
    assert metadata['fokus'] == original['judul_asli']
    assert metadata['batas_cakupan'] == original['batas_asli']
    assert all(metadata.get(key) for key in ['level','posisi','prasyarat','jalur_inti','pengayaan','tujuan',
                                             'cakupan','batas_cakupan','hasil_belajar','pola_evaluasi'])
    assert 18 <= len(spec['chapters']) <= 24

    outline = json.loads(OUTLINE.read_text(encoding='utf-8'))['books'][str(number)]
    assert len(spec['chapters']) == len(outline['chapters'])
    unit_counts = [len(c['units']) for c in spec['chapters']]
    assert all(5 <= count <= 7 for count in unit_counts)
    assert len(set(unit_counts)) > 1, 'Sebaran subbab harus bervariasi secara substantif'

    known_sources = source_ids()
    seen_chapter_titles: set[str] = set()
    seen_unit_ids: set[str] = set()
    seen_unit_titles: set[str] = set()
    seen_goals: set[str] = set()
    seen_notes: set[str] = set()
    seen_links: set[str] = set()
    count = 0
    chapter_outcomes=[]
    for ci, (chapter, outline_chapter) in enumerate(zip(spec['chapters'], outline['chapters']), 1):
        assert chapter['title'] == outline_chapter['title']
        assert chapter['title'] not in seen_chapter_titles
        seen_chapter_titles.add(chapter['title'])
        assert chapter['note'] and chapter['definition'] and chapter['bounds']
        assert chapter['fokus'] == outline_chapter['concept']
        assert chapter['batas'] == outline_chapter['limit']
        assert chapter['terms'] == outline_chapter['terms']
        assert chapter['sources'] and set(chapter['sources']) <= known_sources
        assert len(chapter['units']) == len(outline_chapter['terms'])
        for ui, unit in enumerate(chapter['units']):
            count += 1
            expected_id = f'B{number}-{ci:02d}{chr(65+ui)}'
            assert unit['id'] == expected_id
            assert unit['title'] == outline_chapter['terms'][ui]
            assert unit['id'] not in seen_unit_ids
            seen_unit_ids.add(unit['id'])
            assert unit['title'] not in seen_unit_titles
            seen_unit_titles.add(unit['title'])
            assert unit['note'] and unit['orientation'] and unit['link_note']
            assert set(unit['source_ids']) <= known_sources
            assert set(unit['source_ids']) <= set(chapter['sources'])
            assert unit['source_ids']
            assert unit['case_id'] == unit['id']+'-EX'
            brief = unit['brief']
            expected_labels = LABELS + ([OPTIONAL_LABEL] if unit['id'] in OPTIONAL_MISCONCEPTION_IDS else [])
            assert list(brief) == expected_labels, (unit['id'], list(brief), expected_labels)
            assert all(isinstance(value, str) and value.strip() for value in brief.values())
            assert all('\n' not in value for value in [unit['title'], unit['note'], *brief.values()])
            assert brief['Tujuan'] not in seen_goals
            assert unit['note'] not in seen_notes
            assert brief['Keterkaitan'] not in seen_links
            seen_goals.add(brief['Tujuan'])
            seen_notes.add(unit['note'])
            seen_links.add(brief['Keterkaitan'])
            assert len(re.findall(r'•', brief['Poin bahasan'])) == 3
            assert unit['case_id'] in brief['Contoh & latihan']
            local_evidence_tag = rf'\[(?:DERIVASI LOKAL|Bukti lokal terikat teks): {re.escape(unit["case_id"])}\]'
            assert re.search(local_evidence_tag, brief['Contoh & latihan']), (unit['id'], brief['Contoh & latihan'])
            for label, value in brief.items():
                assert sentence_count(value, bullet_list=label == 'Poin bahasan') <= 3, (unit['id'], label, value)
                assert all(alias in value for alias in source_aliases(unit['source_ids'])), (unit['id'], label, value)
            assert not re.search(r'(?i)\b(TODO|TBD|placeholder)\b', ' '.join(brief.values()))
            forbidden_blueprint_metadata = r'(?i)(PANDUAN_PEMBAGUNAN_BLUEPRINT|WORKSPACE_EXECUTOR|/home/user/|\.py\b|\.json\b|commit[: ]|sha-?256)'
            assert not re.search(forbidden_blueprint_metadata, ' '.join(brief.values()))
        outcomes=[unit['brief']['Tujuan'] for unit in chapter['units']]
        assert chapter['capaian']==outcomes
        chapter_outcomes.append(outcomes)
    assert metadata['cakupan']==[chapter['title'] for chapter in spec['chapters']]
    assert metadata['hasil_belajar']==chapter_outcomes
    assert spec['metadata']['unit_count'] == count
    assert sum(len(c['units']) for c in spec['chapters']) == count
    return count


def render(spec: dict) -> str:
    check_spec(spec)
    lines = [f"# {spec['title']}", '', f"## Daftar Bab Buku {spec['number']:02}", '']
    for ci, chapter in enumerate(spec['chapters'], 1):
        lines += ['<details>', f"<summary><strong>Bab {ci}: {esc(chapter['title'])}</strong></summary>", '',
                  f"**Catatan:** {esc(chapter['note'])}", '']
        for ui, unit in enumerate(chapter['units']):
            lines += ['<details>', f"<summary><strong>{chr(65+ui)}. {esc(unit['title'])}</strong></summary>", '',
                      f"**Catatan:** {esc(unit['note'])}", '', '**Brief:**']
            lines += [f'- **{esc(label)}:** {esc(value)}' for label, value in unit['brief'].items()]
            lines += ['', '</details>', '']
        lines += ['</details>', '']
    text = '\n'.join(lines)
    check_render(text, spec)
    return text


def check_render(text: str, spec: dict) -> None:
    assert text.startswith(f"# {spec['title']}\n\n## Daftar Bab Buku {spec['number']:02}\n")
    assert len(re.findall(r'^## ', text, re.M)) == 1
    assert not re.search(r'^### ', text, re.M)
    stack: list[bool] = []
    chapters = subchapters = 0
    for line in text.splitlines():
        if line == '<details>':
            stack.append(False)
            assert len(stack) <= 2
        elif line.startswith('<summary>'):
            assert stack
            if len(stack) == 1:
                chapters += 1
                assert re.match(rf'<summary><strong>Bab {chapters}: ', line)
            else:
                subchapters += 1
                assert re.match(r'<summary><strong>[A-G]\. ', line)
            stack[-1] = True
        elif line == '</details>':
            assert stack and stack[-1]
            stack.pop()
    assert not stack
    assert chapters == len(spec['chapters'])
    assert subchapters == sum(len(c['units']) for c in spec['chapters'])
    assert subchapters == text.count('**Brief:**')
    assert not re.search(r'^\s*\|.*\|\s*$', text, re.M), 'Tabel Markdown tidak diizinkan'
    forbidden_blueprint_metadata = r'(?i)(PANDUAN_PEMBAGUNAN_BLUEPRINT|WORKSPACE_EXECUTOR|/home/user/|\.py\b|\.json\b|commit[: ]|sha-?256)'
    assert not re.search(forbidden_blueprint_metadata, text), 'Metadata workspace/commit tidak boleh masuk naskah Blueprint'


def extract_briefs(text: str) -> list[dict[str, str]]:
    briefs: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for line in text.splitlines():
        if line == '**Brief:**':
            assert current is None, 'Brief baru sebelum blok sebelumnya ditutup'
            current = {}
        elif current is not None and line == '</details>':
            briefs.append(current)
            current = None
        elif current is not None and line.startswith('- **'):
            match = re.fullmatch(r'- \*\*(.+?):\*\* (.*)', line)
            assert match, f'Label Brief tidak terbaca: {line}'
            label, value = match.groups()
            label = html.unescape(label)
            assert label not in current, f'Label Brief duplikat: {label}'
            current[label] = html.unescape(value)
    assert current is None, 'Blok Brief tidak ditutup'
    return briefs


def check_target_content(text: str, spec: dict) -> None:
    check_render(text, spec)
    expected = [unit['brief'] for chapter in spec['chapters'] for unit in chapter['units']]
    actual = extract_briefs(text)
    assert actual == expected, 'Brief target berbeda dari spec/manual mirror'


def load_spec(path: Path) -> dict:
    spec = json.loads(path.read_text(encoding='utf-8'))
    check_spec(spec)
    return spec


def do_run(spec_path: Path) -> None:
    spec = load_spec(spec_path)
    output = render(spec)
    target = ROOT / spec['target']
    target_hash = sha_file(target)
    allowed_existing = {spec['baseline_target_sha256'], hashlib.sha256(output.encode('utf-8')).hexdigest()}
    prior_mirror = DATA / f"export_buku_{spec['number']}_r13.json"
    if target_hash not in allowed_existing and prior_mirror.exists():
        prior_spec = load_spec(prior_mirror)
        prior_hash = hashlib.sha256(render(prior_spec).encode('utf-8')).hexdigest()
        if prior_spec['baseline_target_sha256'] == spec['baseline_target_sha256'] and prior_hash == target_hash:
            allowed_existing.add(prior_hash)
    assert target_hash in allowed_existing, ('target changed after its registered baseline/mirror', spec['target'], target_hash)
    target.write_text(output, encoding='utf-8')
    assert target.read_text(encoding='utf-8') == output
    print(f"RUN Buku {spec['number']:02}: {len(spec['chapters'])} Bab, {check_spec(spec)} Brief → {spec['target']}")


def do_validate(spec_path: Path) -> None:
    spec = load_spec(spec_path)
    target = ROOT / spec['target']
    check_target_content(target.read_text(encoding='utf-8'), spec)
    print(f"VALID_LOKAL_BUKAN_AUDIT_INDEPENDEN Buku {spec['number']:02}: {len(spec['chapters'])} Bab, {check_spec(spec)} Brief")


def do_export(spec_path: Path, target_path: Path, output_path: Path) -> None:
    spec = load_spec(spec_path)
    target = target_path if target_path.is_absolute() else ROOT / target_path
    assert target == ROOT / spec['target']
    check_target_content(target.read_text(encoding='utf-8'), spec)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    assert json.loads(output_path.read_text(encoding='utf-8')) == spec
    print(f"EXPORT mirror lokal Buku {spec['number']:02}: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('run', 'validate'):
        sub = commands.add_parser(name)
        sub.add_argument('spec', type=Path)
    export = commands.add_parser('export')
    export.add_argument('spec', type=Path)
    export.add_argument('--target', required=True, type=Path)
    export.add_argument('--keluar', required=True, type=Path)
    args = parser.parse_args()
    if args.command == 'run':
        do_run(args.spec.resolve())
    elif args.command == 'validate':
        do_validate(args.spec.resolve())
    else:
        do_export(args.spec.resolve(), args.target, args.keluar)


if __name__ == '__main__':
    main()
