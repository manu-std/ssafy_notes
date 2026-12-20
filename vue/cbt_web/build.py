"""문제은행(txt) → 검증 → questions.json / 단원별 마크다운 / CBT HTML.

usage: python -I build.py <cbt_dir> <problem_md_dir>
문제은행: <cbt_dir>/bank_*.txt (단원별 bank_01.txt ~ bank_10.txt, 각 1~30번)
검증: 단원당 30문항, 보기 4개, 정답 번호 == answer_key.json(문제보다 먼저 생성한 위치표)
"""
import json, re, sys
from pathlib import Path

UNITS = {
    '01': ('vue_01', 'Introduction of Vue'),
    '02': ('vue_02', 'Basic Syntax 01 · 템플릿·v-bind·v-on·v-model'),
    '03': ('vue_03', 'Basic Syntax 02 · computed·v-if·v-for·watch·lifecycle'),
    '04': ('vue_04', 'Single File Components · Vite'),
    '05': ('vue_05', 'Component State Flow · props·emit'),
    '06': ('vue_06', 'Router'),
    '07': ('vue_07', 'State Management · Pinia'),
    '08': ('vue_08', 'Vue with DRF 01 · CORS·게시글 CR'),
    '09': ('vue_09', 'Vue with DRF 02 · Auth with DRF'),
    '10': ('vue_10', 'Vue with DRF 03 · Auth with Vue·Custom User'),
}
CIRCLE = '①②③④'


def parse(text):
    units, unit, q, mode, fence = {}, None, None, None, False
    for raw in text.splitlines():
        line = raw.rstrip('\n')
        if line.startswith('@@ '):
            unit = line[3:].strip(); units.setdefault(unit, []); continue
        if re.match(r'^# \d+$', line) and not fence:
            q = {'n': int(line[2:]), 'stem': [], 'opts': [], 'ans': None, 'exp': ''}
            units[unit].append(q); mode = None; continue
        if q is None:
            continue
        if line.startswith('```'):
            fence = not fence
            q['stem'].append(line); continue
        if fence:
            q['stem'].append(line); continue
        if line.startswith('Q '):
            q['stem'].append(line[2:]); mode = 'Q'; continue
        m = re.match(r'^([1-4]) (.*)$', line)
        if m and mode in ('Q', 'O'):
            q['opts'].append(m.group(2)); mode = 'O'; continue
        if line.startswith('A '):
            q['ans'] = int(line[2:].strip()); continue
        if line.startswith('E '):
            q['exp'] = line[2:].strip(); continue
        if line.strip() == '':
            continue
        if mode == 'Q':
            q['stem'].append(line); continue
        raise ValueError(f'unparsed line in {unit}#{q["n"]}: {line!r}')
    for u in units.values():
        for q in u:
            q['stem'] = '\n'.join(q['stem']).strip()
    return units


def validate(units, key):
    errs = []
    for u, (slug, _) in UNITS.items():
        qs = units.get(u, [])
        if [q['n'] for q in qs] != list(range(1, 31)):
            errs.append(f'{u}: numbering {[q["n"] for q in qs]}')
            continue
        for q in qs:
            tag = f'{u}#{q["n"]}'
            if len(q['opts']) != 4: errs.append(f'{tag}: {len(q["opts"])} options')
            if not q['exp']: errs.append(f'{tag}: no explanation')
            if q['ans'] != key[u][q['n'] - 1]:
                errs.append(f'{tag}: answer {q["ans"]} != key {key[u][q["n"]-1]}')
            if len(set(q['opts'])) != 4: errs.append(f'{tag}: duplicate options')
    return errs


def longest_bias(units):
    hit = tot = 0
    for qs in units.values():
        for q in qs:
            lens = [len(o) for o in q['opts']]
            if lens.count(max(lens)) == 1:
                tot += 1
                hit += lens.index(max(lens)) + 1 == q['ans']
    return hit, tot


def to_markdown(u, qs, seed, seed2):
    slug, title = UNITS[u]
    out = [f'# Vue {int(u)}단원 CBT — {title} (30문항)', '',
           f'> 출제 범위: [`../{slug}.md`](../{slug}.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제',
           '>',
           f'> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`{seed}`) ①~④ 각 5개, '
           f'함정(`{seed2}`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.',
           '', '---', '', '## 기본 문제 (1~20)', '']
    for q in qs:
        if q['n'] == 21:
            out += ['## 함정 문제 (21~30)', '']
        lines = q['stem'].split('\n')
        out.append(f'### {q["n"]}. {lines[0]}')
        rest = lines[1:]
        if rest:
            out.append('')
            out.extend(rest)
        out.append('')
        for i, o in enumerate(q['opts']):
            out.append(f'- {CIRCLE[i]} {o}')
        out += ['', '---', '']
    out += ['## 정답 및 해설', '']
    for a in range(0, len(qs), 10):
        chunk = qs[a:a + 10]
        out += ['| ' + ' | '.join(str(q['n']) for q in chunk) + ' |',
                '|' + '---|' * len(chunk),
                '| ' + ' | '.join(CIRCLE[q['ans'] - 1] for q in chunk) + ' |', '']
    for q in qs:
        out.append(f'- **{q["n"]}. {CIRCLE[q["ans"] - 1]}** {q["exp"]}')
    return '\n'.join(out) + '\n'


def mock_markdown(units, mock):
    qs = [(u, q) for u in UNITS for q in units[u] if q['n'] in mock[u]]
    out = [f'# Vue 시험 범위 모의고사 — 객관식 {len(qs)}문항', '',
           '> 16기 10회차 Vue 과목평가 범위(1~6단원 본문, 각 교재 \'참고\'·SFC \'추가 주제\' 제외)에서 단원별 최중요 5문항. 선정 목록: `cbt_web/mock.json`',
           '>',
           '> 단답형·서술형 연습은 [`vue_단답서술.md`](vue_단답서술.md).',
           '>',
           '> 문항 옆 `[N단원 n번]`은 단원별 CBT(`vue_NN_CBT.md`)의 원래 번호.',
           '', '---', '']
    unit = None
    for k, (u, q) in enumerate(qs, 1):
        if u != unit:
            unit = u
            out += [f'## {int(u)}단원 · {UNITS[u][1]}', '']
        lines = q['stem'].split('\n')
        out.append(f'### {k}. [{int(u)}단원 {q["n"]}번] {lines[0]}')
        if lines[1:]:
            out.append('')
            out.extend(lines[1:])
        out.append('')
        for i, o in enumerate(q['opts']):
            out.append(f'- {CIRCLE[i]} {o}')
        out += ['', '---', '']
    out += ['## 정답 및 해설', '']
    for a in range(0, len(qs), 10):
        chunk = list(enumerate(qs, 1))[a:a + 10]
        out += ['| ' + ' | '.join(str(k) for k, _ in chunk) + ' |',
                '|' + '---|' * len(chunk),
                '| ' + ' | '.join(CIRCLE[q['ans'] - 1] for _, (_, q) in chunk) + ' |', '']
    for k, (u, q) in enumerate(qs, 1):
        out.append(f'- **{k}. {CIRCLE[q["ans"] - 1]}** ({int(u)}단원 {q["n"]}번) {q["exp"]}')
    return '\n'.join(out) + '\n'


def parse_written(text):
    """written.txt: @@ 단원 / S(단답) 또는 D(서술) 줄로 문항 시작 / Q 본문(``` 블록 가능) / F 형식 / A 정답(|| 로 복수) / M 모범답안 / K 핵심어(| 구분, / 동의어) / E 해설"""
    items, unit, it, fence, mode = [], None, None, False, None
    for line in text.splitlines():
        if line.startswith('@@ '):
            unit = line[3:].strip(); continue
        if not fence and line.strip() in ('S', 'D'):
            it = {'unit': unit, 'type': line.strip(), 'q': [], 'f': '', 'a': [], 'm': '', 'k': [], 'e': ''}
            items.append(it); mode = None; continue
        if it is None:
            continue
        if line.startswith('```'):
            fence = not fence; it['q'].append(line); continue
        if fence:
            it['q'].append(line); continue
        tag, _, rest = line.partition(' ')
        if tag == 'Q': it['q'].append(rest); mode = 'Q'; continue
        if tag == 'F': it['f'] = rest.strip(); continue
        if tag == 'A': it['a'] = [x.strip() for x in rest.split('||') if x.strip()]; continue
        if tag == 'M': it['m'] = rest.strip(); continue
        if tag == 'K': it['k'] = [[y.strip() for y in x.split('/') if y.strip()] for x in rest.split('|') if x.strip()]; continue
        if tag == 'E': it['e'] = rest.strip(); continue
        if line.strip() == '': continue
        if mode == 'Q': it['q'].append(line); continue
        raise ValueError(f'unparsed written line: {line!r}')
    count = {'S': 0, 'D': 0}
    for it in items:
        it['q'] = '\n'.join(it['q']).strip()
        count[it['type']] += 1
        it['no'] = count[it['type']]
        it['id'] = f"{it['unit']}-{it['type']}{it['no']:02d}"
    return items


def validate_written(items):
    errs = []
    for it in items:
        tag = it['id']
        if it['unit'] not in UNITS: errs.append(f'{tag}: unknown unit')
        if not it['q'] or not it['e']: errs.append(f'{tag}: question/explanation missing')
        if it['type'] == 'S' and (not it['a'] or not it['f']): errs.append(f'{tag}: answer/format missing')
        if it['type'] == 'D' and (not it['m'] or len(it['k']) < 2): errs.append(f'{tag}: model answer/keywords missing')
        if it['type'] == 'D' and len(it['m'].replace(' ', '')) < 30: errs.append(f'{tag}: model answer under 30 chars')
    return errs


def written_markdown(items):
    out = ['# Vue 시험 범위 단답형·서술형 연습', '',
           '> 16기 10회차 Vue 과목평가 범위(1~6단원 본문). 단답형은 대소문자·특수문자(`:`, `@`, `/` 등)까지 정확히, 서술형은 30자 이상·정답과 오답을 섞지 않기.',
           '>',
           '> 객관식 모의고사는 [`vue_모의고사_시험범위.md`](vue_모의고사_시험범위.md). 원본: `cbt_web/written.txt`',
           '', '---', '']
    for typ, title in (('S', '단답형'), ('D', '서술형')):
        out += [f'## {title}', '']
        unit = None
        for it in (x for x in items if x['type'] == typ):
            if it['unit'] != unit:
                unit = it['unit']; out += [f'### {int(unit)}단원 · {UNITS[unit][1]}', '']
            lines = it['q'].split('\n')
            out.append(f'**{title} {it["no"]}.** {lines[0]}')
            if lines[1:]:
                out += [''] + lines[1:]
            if it['f']:
                out += ['', f'- 형식: {it["f"]}']
            out += ['', '<details><summary>정답 보기</summary>', '']
            if typ == 'S':
                out.append('- 정답: ' + ' 또는 '.join(f'``{a}``' if '`' in a else f'`{a}`' for a in it['a']))
            else:
                out.append(f'- 모범 답안: {it["m"]}')
                out.append('- 핵심어: ' + ', '.join(' / '.join(k) for k in it['k']))
            out += [f'- 해설: {it["e"]}', '', '</details>', '', '---', '']
    return '\n'.join(out) + '\n'


def main():
    cbt, repo = Path(sys.argv[1]), Path(sys.argv[2])
    keyfile = json.loads((cbt / 'answer_key.json').read_text(encoding='utf-8'))
    seed, seed2 = keyfile['seed'], keyfile['extra_seed']
    key = {u: keyfile['key'][u] + keyfile['extra'][u] for u in keyfile['key']}
    text = ''.join(f.read_text(encoding='utf-8') + '\n' for f in sorted(cbt.glob('bank_*.txt')))
    units = parse(text)
    errs = validate(units, key)
    if errs:
        print('VALIDATION FAILED'); print('\n'.join(errs)); sys.exit(1)
    oos_file = json.loads((cbt / 'oos.json').read_text(encoding='utf-8'))
    units_out = set(oos_file['units_out'])
    oos = {u: set(oos_file['questions'].get(u, [])) | (set(range(1, 31)) if u in units_out else set()) for u in UNITS}
    mock = {u: v for u, v in json.loads((cbt / 'mock.json').read_text(encoding='utf-8')).items() if u in UNITS}
    for u in UNITS:
        nums = mock.setdefault(u, [])
        if len(set(nums)) != len(nums) or not all(1 <= n <= 30 for n in nums):
            errs.append(f'{u}: mock.json numbers must be distinct and in 1..30, got {nums}')
        if set(nums) & oos[u]:
            errs.append(f'{u}: mock includes out-of-scope {sorted(set(nums) & oos[u])}')
    written = parse_written((cbt / 'written.txt').read_text(encoding='utf-8'))
    errs += validate_written(written)
    if errs:
        print('VALIDATION FAILED'); print('\n'.join(errs)); sys.exit(1)
    hit, tot = longest_bias(units)
    print(f'ok: {sum(len(v) for v in units.values())} questions, answer == pre-made key for all')
    print(f'"정답이 가장 긴 보기" 비율: {hit}/{tot} = {hit/tot:.0%} (무작위 기대값 25%)')

    data = {'seed': seed, 'seed2': seed2, 'units': [
        {'id': u, 'slug': UNITS[u][0], 'title': UNITS[u][1], 'out': u in units_out,
         'questions': [{'n': q['n'], 'stem': q['stem'], 'opts': q['opts'], 'ans': q['ans'], 'exp': q['exp'],
                        'trap': q['n'] > 20, 'mock': q['n'] in mock[u], 'oos': q['n'] in oos[u]}
                       for q in units[u]]}
        for u in UNITS],
        'written': [{k: it[k] for k in ('id', 'unit', 'type', 'no', 'q', 'f', 'a', 'm', 'k', 'e')} for it in written]}
    (cbt / 'questions.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')

    repo.mkdir(parents=True, exist_ok=True)
    for u in UNITS:
        (repo / f'{UNITS[u][0]}_CBT.md').write_text(to_markdown(u, units[u], seed, seed2), encoding='utf-8')

    (repo / 'vue_모의고사_시험범위.md').write_text(mock_markdown(units, mock), encoding='utf-8')
    (repo / 'vue_단답서술.md').write_text(written_markdown(written), encoding='utf-8')
    in_scope = sum(1 for u in UNITS for q in units[u] if q['n'] not in oos[u])
    print(f'시험 범위 문항: {in_scope} / 300, 단답형 {sum(i["type"] == "S" for i in written)} · 서술형 {sum(i["type"] == "D" for i in written)}')
    seq = [q['ans'] for u in UNITS for q in units[u] if q['n'] in mock[u]]
    print('모의고사:', len(seq), '문항, 정답 분포', [seq.count(i) for i in range(1, 5)],
          '| 3연속', '있음' if any(seq[i] == seq[i+1] == seq[i+2] for i in range(len(seq) - 2)) else '없음')

    tpl = (cbt / 'template.html').read_text(encoding='utf-8')
    blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    (cbt / 'vue_cbt.html').write_text(tpl.replace('__BANK_JSON__', blob), encoding='utf-8')
    print('written: questions.json, markdown x10 + 모의고사 + 단답서술, vue_cbt.html')


if __name__ == '__main__':
    main()
